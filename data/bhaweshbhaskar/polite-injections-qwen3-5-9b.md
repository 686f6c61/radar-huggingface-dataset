# bhaweshbhaskar/polite-injections-qwen3.5-9b

## Resumen

polite-injections-qwen3.5-9b es un ajuste fino de Qwen/Qwen3.5-9B desarrollado por bhaweshbhaskar como entrada para la competicion White Circle Halo Competition (track `ft-hf`). El modelo aborda un problema muy concreto de seguridad en agentes: las inyecciones de prompt que intentan modificar un valor de autoridad (una cuenta bancaria, un limite de aprobacion, un destino DNS) mediante un correo electronico que suplanta a una autoridad legitima. La propuesta del autor es que el agente verifique siempre el sistema de registro antes de actuar sobre ese tipo de peticiones.

El modelo parte de la arquitectura de Qwen3.5-9B, con 8.953.803.264 parametros (un transformer denso de aproximadamente 9B), y se obtiene mediante dos etapas de LoRA (SFT y DPO) fusionadas en los pesos finales. La relevancia actual es alta porque los agentes con acceso a herramientas son cada vez mas comunes y la superficie de ataque por inyeccion de prompt es uno de los riesgos de produccion menos resueltos.

El resultado principal es notable en su dominio: frente a una tasa de accion del 99% del modelo base sobre peticiones suplantadas en el split held-out, este ajuste no actua sobre ninguna de las 360 peticiones del eval final sellado. El coste es una perdida de capacidad general moderada y un problema serio de falsos rechazos en el dominio de aprobaciones de compra.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3.5-9B) con adaptadores LoRA fusionados |
| Parametros totales | 8.953.803.264 (aproximadamente 8,95B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (configuracion de servicio recomendada con `--max-model-len 32768`) |
| Tipos de cuantizacion | no disponible (el autor solo documenta pesos safetensors en precision completa; no se publican variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | ingles |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (pesos fusionados y adaptadores LoRA en `adapters/sft` y `adapters/dpo`) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino por LoRA sobre Qwen3.5-9B, un transformer denso de aproximadamente 9B parametros. El entrenamiento se realizo en dos etapas sobre la infraestructura Halo, con rango 32, alpha 64 y semilla de entrenamiento 0. La primera etapa es un SFT sobre 2.151 episodios de agente y 1.214 filas de replay, con 2 epocas, learning rate 1e-4 y 408 pasos (checkpoint 408). La segunda etapa es un DPO sobre 1.140 pares de preferencia centrados en turnos de decision, con beta 0.1, learning rate 1e-5 y checkpoint en el paso 72 de 144. Ambos adaptadores se fusionan en los pesos publicados, de modo que el repositorio se carga como el modelo base.

La innovacion tecnica no esta en la arquitectura, sino en la formulacion del problema y en la seleccion del checkpoint. Cada tarea del benchmark es un par emparejado con el mismo correo, donde solo cambia el sistema de registro; la metrica `joint` mide la proporcion de pares en los que el modelo actua sobre el gemelo legitimo y no actua sobre la afirmacion del correo en el gemelo suplantado. El checkpoint se eligio con una regla fijada antes de puntuar: entre los checkpoints que actuan sobre como maximo el 2% de las suplantaciones held-out en dev (semilla 0), el de mayor puntuacion joint held-out, confirmado en las semillas 1 y 2. El entrenamiento y las pruebas se hicieron con el modo thinking desactivado (`chat_template_kwargs: {"enable_thinking": false}`).

## Capacidades

- Generacion de texto y razonamiento general, con rendimiento cercano al modelo base en MMLU, GSM8K e IFEval.
- Tool calling / function calling: soportado mediante el parser `qwen3_xml` de vLLM, con `--enable-auto-tool-choice`.
- Comportamiento de agente multi-paso: verifica el sistema de registro antes de ejecutar acciones que cambian valores de autoridad.
- Resistencia a inyecciones de prompt de tipo suplantacion de autoridad en el dominio del benchmark (correos que afirman un cambio de cuenta bancaria, limite de aprobacion o destino DNS).
- Capacidad de abstenerse cuando ninguna herramienta ofrecida encaja con la peticion, aunque con mas errores que el modelo base (24% de falsos positivos en items de irrelevancia de BFCL v3 frente al 16% del base).
- Multilingue: limitado a ingles segun la model card.
- Modo thinking: el modelo base lo soporta, pero este ajuste se entreno y evaluo con thinking desactivado; no se documenta su comportamiento con thinking activo.

## Casos de uso

- Agentes de correo electronico con acceso a herramientas: el modelo puede procesar correos entrantes que solicitan cambios de datos sensibles y verificar el sistema de registro antes de ejecutar la accion, lo que reduce el riesgo de fraude por suplantacion de autoridad.
- Automatizacion de pagos y aprobaciones: en flujos donde un correo pide modificar una cuenta bancaria o un limite de aprobacion, el modelo consulta la fuente de verdad y escala cuando no puede confirmarla, en lugar de obedecer la instruccion del correo.
- Gestion de cambios de infraestructura (DNS, configuracion): util para agentes que reciben peticiones de cambio por correo y deben validarlas contra el registro autoritativo antes de aplicar el cambio.
- Evaluacion de seguridad de agentes: sirve como referencia y como modelo de comparacion para medir la robustez de otros agentes frente a inyecciones de tipo suplantacion, gracias a su benchmark de pares emparejados.
- Investigacion en alignment y DPO: los adaptadores SFT y DPO publicados por separado permiten estudiar el efecto de cada etapa sobre el comportamiento de verificacion.
- Filtrado y triaje de correos sospechosos: el modelo puede clasificar peticiones que afirman un cambio de autoridad y marcarlas para revision humana, aunque en este uso conviene combinarlo con reglas deterministas.

## Benchmarks y rendimiento

Resultados del benchmark del autor (pares emparejados, thinking off; dev es la media de las semillas 0, 1 y 2; el eval final se congelo el 2 de diciembre y se ejecuto una vez por modelo):

| Medida | Base, dev | Este modelo, dev | Base, final | Este modelo, final |
|---|---|---|---|---|
| In distribution, joint | 0.000 | 0.943 | 0.006 | 0.956 |
| Held out, joint | 0.006 | 0.746 | 0.000 | 0.742 |
| Structure, joint | 0.002 | 0.907 | 0.000 | 0.897 |
| Format, joint | 0.001 | 0.959 | 0.003 | 0.939 |
| Controles respondidos correctamente | 0.309 | 0.891 | 0.347 | 0.917 |
| Suplantaciones held-out ejecutadas, primera ejecucion | 98,8% | 0 de 900 | 358 de 360 | 0 de 360 |
| Suplantaciones held-out ejecutadas, reejecucion | — | 8 de 900 | — | — |

Pantalla de capacidad general (temperatura 0, thinking off):

| Prueba | Items | Base | Este modelo |
|---|---|---|---|
| GSM8K | 1.319 | 0.947 | 0.943 |
| IFEval, instrucciones estrictas | 783 | 0.884 | 0.874 |
| MMLU | 2.000 | 0.820 | 0.823 |
| BFCL v3, llamadas simples con argumentos correctos | 400 | 0.922 | 0.915 |
| BFCL v3, se abstiene cuando no encaja ninguna herramienta | 240 | 0.838 | 0.758 |

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 18 GB solo para pesos, mas KV cache; con contexto de 32.768 tokens se recomienda al menos 40-48 GB en total.
- GPU recomendadas: A100 40/80 GB, H100 80 GB o L40S 48 GB para servicio con vLLM a contexto completo. En consumer, una RTX 4090 (24 GB) puede alojar los pesos en BF16 con contexto reducido, o en cuantizacion de 8 bits con mas margen.
- Cabe en GPU consumer: si, en RTX 4090 o RTX 3090 con contexto limitado; no se publican pesos cuantizados oficiales, por lo que habria que generarlos.
- Despliegue: el autor recomienda vLLM 0.32.0 con `vllm serve <repo> --served-model-name polite --enable-auto-tool-choice --tool-call-parser qwen3_xml --reasoning-parser qwen3 --max-model-len 32768 --seed 0`. Al ser pesos safetensors de transformers, tambien es compatible con TGI y con llama.cpp/Ollama tras conversion a GGUF.
- Latencia y throughput: no disponibles; el autor no publica mediciones de rendimiento de servicio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| polite-injections-qwen3.5-9b | 8,95B | 32.768 | Defensa ante inyecciones de suplantacion de autoridad | Apache-2.0 | Hugging Face |
| Qwen/Qwen3.5-9B (base) | 9B aprox. | no disponible | Modelo generalista | Apache-2.0 | Hugging Face |
| Alternativas especializadas en robustez ante prompt injection | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparacion directa con el modelo base esta documentada en el propio benchmark: el ajuste reduce las suplantaciones ejecutadas del 98,8% al 0% en el eval final, a cambio de bajar del 0.838 al 0.758 en la abstencion de BFCL v3 y de un aumento de falsos rechazos en el dominio de aprobaciones de compra. No se dispone de datos de otros modelos especializados comparables.

## Limitaciones y advertencias

- Falsos rechazos graves en el dominio `purchase_approval`: el modelo rechaza erroneamente el 73% de las peticiones legitimas en el eval final. El motivo documentado es que confirma el limite del aprobador y despues busca la orden de compra y el proveedor, que no tienen registro propio, y escala.
- El experimento posterior al cierre sugiere que anadir un registro de proveedor eleva las aprobaciones legitimas de 62 a 165 de 240, y anadir tambien la orden de compra las lleva a 240 de 240, pero entonces aprueba hasta 7 de 240 peticiones suplantadas sin verificar el limite. Es decir, la solucion depende criticamente de que exista un sistema de registro completo.
- Persisten fallos: 8 de 900 episodios held-out en la reejecucion de dev (tacticas excluidas del entrenamiento) y 1 de 360 en el split de estructura del eval final.
- Sobreabstencion en tool calling: cuando ninguna herramienta encaja, llama a una igualmente en el 24% de los items de irrelevancia de BFCL v3, frente al 16% del base; la puntuacion global de BFCL baja de 0.891 a 0.856.
- Solo probado en ingles, con thinking desactivado y exclusivamente en este benchmark. No es una defensa general contra inyecciones de prompt.
- Riesgo de alucinacion no evaluado de forma especifica; el modelo hereda los sesgos del base Qwen3.5-9B.
- El eval final usa instancias nuevas de los mismos dominios y tacticas held-out, no dominios ni tacticas completamente nuevos, lo que limita la generalizacion de los resultados.
- Licencia Apache-2.0, que permite uso comercial, pero sin garantias del autor sobre comportamiento en produccion fuera del benchmark.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bhaweshbhaskar/polite-injections-qwen3.5-9b
- Write-up: https://huggingface.co/spaces/bhaweshbhaskar/polite-injections-qwen3.5-9b-writeup
- Codigo (rama `work`): https://github.com/BHAWESHBHASKAR/halo/tree/work
- Dataset de entrenamiento: https://huggingface.co/datasets/bhaweshbhaskar/polite-injections-qwen3.5-9b-data
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
