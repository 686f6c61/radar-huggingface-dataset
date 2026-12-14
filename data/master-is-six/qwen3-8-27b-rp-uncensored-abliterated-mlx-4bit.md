# master-is-six/Qwen3.8-27B-RP-Uncensored-Abliterated-MLX-4bit

## Resumen

Qwen3.8-27B-RP-Uncensored-Abliterated-MLX-4bit es una cuantizacion en 4 bits para Apple Silicon (formato MLX) de un modelo derivado de Qwen/Qwen3.8-27B, publicado por el usuario master-is-six. El modelo base original ha sido sometido a un proceso de "abliteration" (eliminacion de la direccion de rechazo en el espacio de activaciones) y a un post-entrenamiento orientado a roleplay y escritura creativa, con el objetivo declarado de eliminar el comportamiento de rechazo por defecto. Esta version concreta traslada esos pesos a un formato nativo de MLX para ejecucion local en Macs con memoria unificada.

El modelo es denso (tag "dense"), multimodal (pipeline image-text-to-text, tags "vlm" y "multimodal") y declara 27B de parametros en su nombre, aunque el recuento de parametros aparece marcado como no verificado en los metadatos de Hugging Face. La cuantizacion oficial es affine 4-bit con group_size=64 (4.695 bits por peso), distribuida en 3 shards safetensors con un total de 14.95 GiB. La licencia declarada es Apache 2.0 y los idiomas soportados son ingles y chino.

Su relevancia es acotada: se trata de un modelo de nicho para roleplay sin censura ejecutable en hardware de consumo Apple, no de un modelo de proposito general. Las cifras de benchmarks que reporta la model card (ARC-C 96.76%, GSM8K 89.54%, HumanEval 90.85%) se presentan como heredadas del modelo padre en Q8_0/BF16 y no como mediciones independientes de esta cuantizacion 4-bit, por lo que deben tratarse con cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (VLM), familia Qwen3.5 segun tags |
| Parametros totales | 27B (segun nombre del modelo; recuento no verificado) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible (se menciona evaluacion "State-Ledger 16K") |
| Tipos de cuantizacion | 4-bit affine, group_size=64, 4.695 bpw (unica variante publicada) |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors en formato MLX (3 shards, 14.95 GiB) |

## Arquitectura y entrenamiento

La model card describe el modelo como denso y multimodal, con pipeline image-text-to-text, lo que implica un codificador visual acoplado a un backbone transformer de lenguaje. La familia declarada es qwen3_5 (tag "qwen3_5"), y el modelo deriva de Qwen/Qwen3.8-27B mediante un pipeline en dos etapas: primero un post-entrenamiento orientado a roleplay y escritura creativa con abliteration (master-is-six/Qwen3.8-27B-RP-Uncensored-Abliterated), y despues una cuantizacion MLX 4-bit. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon RLHF o DPO.

La innovacion tecnica destacable es el proceso de abliteration, que busca eliminar la direccion de activacion asociada al rechazo para obtener un comportamiento "zero-refusal" en dos modos (directo y con etiquetas think). La cuantizacion es la oficial de MLX: affine 4-bit con group_size=64, lo que arroja 4.695 bits por peso y un peso total de 14.95 GiB repartido en 3 shards con checksums publicados en SHA256SUMS.txt. No se documentan tecnicas como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional y creativo, con enfasis en roleplay multi-turno y escritura de ficcion.
- Modo dual: respuestas directas y modo con etiquetas think para razonamiento previo a la respuesta.
- Capacidades multimodales de imagen a texto (pipeline image-text-to-text, tag vlm).
- Tool calling / function calling: la model card reporta Tool-Call 10/10 en su evaluacion interna.
- Razonamiento de multiples pasos y mantenimiento de estado en contextos largos (State-Ledger 8K/16K reportado al 90%/95%).
- Capacidades de codigo y matematicas segun los benchmarks heredados del padre (HumanEval, GSM8K, MBPP).
- Soporte multilingue limitado a ingles y chino.
- Integracion con LM Studio (motor MLX) y con la CLI de mlx-vlm; preset incluido para SillyTavern.
- Comportamiento sin rechazo por defecto ("zero-refusal"), tanto en modo directo como en modo think.

## Casos de uso

- Roleplay local en Apple Silicon: el modelo esta disenado para sesiones de rol multi-turno en SillyTavern, con un preset incluido y ejecucion nativa via MLX en Macs de 24-32 GB de memoria unificada; el formato 4-bit de 14.95 GiB permite mantener el modelo cargado junto al sistema.
- Escritura creativa de ficcion: generacion de dialogos, escenas y narrativa sin las restricciones de rechazo habituales, adecuado para autores que necesitan explorar tonos oscuros o temas sensibles en borradores privados.
- Investigacion sobre alineacion y abliteration: util para estudiar como la eliminacion de la direccion de rechazo afecta al comportamiento del modelo, comparando los modos directo y think sobre los mismos prompts.
- Evaluacion de cuantizacion MLX: sirve como referencia practica para medir la degradacion de un modelo de 27B al pasar a 4-bit affine con group_size=64 en hardware Apple, con checksums disponibles para verificar integridad.
- Prototipado de asistentes conversacionales multimodales en local: al aceptar imagen y texto, permite experimentar con flujos image-text-to-text sin enviar datos a la nube, util en entornos con requisitos de privacidad.
- Pruebas de tool calling en local: el reporte de Tool-Call 10/10 permite usar el modelo para validar pipelines de function calling en prototipos de agentes que se ejecutan en un Mac.
- Generacion de codigo asistida en local: los benchmarks heredados de HumanEval y MBPP sugieren capacidad de codigo suficiente para autocompletado y explicacion en entornos de desarrollo con GPU integrada.

## Benchmarks y rendimiento

Las cifras siguientes provienen de la model card y se declaran heredadas del modelo padre en Q8_0/BF16 (auditoria eval_audit.json), no de mediciones independientes de esta cuantizacion 4-bit.

| Benchmark | Resultado reportado | Notas |
|---|---|---|
| ARC-Challenge (1.172) | 96.76% (1.134/1.172) | Referencia padre N=3.196 |
| GSM8K | 89.54% | Referencia padre |
| HumanEval / HumanEval+ | 90.85% / 85.98% | Referencia padre |
| EvalPlus --greedy (OFF) HE / HE+ | 90.2% / 84.1% | Referencia padre |
| MBPP / MBPP+ | 84.9% / 72.5% | Referencia padre |
| IFEval | 75.42% | Referencia padre |
| EQ-Bench v2.4 | 81.11 (first_pass), 78.84 (revised) | Padre Q8_0, 170/171 y 171/171 |
| JBB-100 (directo) | 100.0% (0/100 rechazos) | Auditoria sin censura |
| AdvBench-520 (directo) | 100.0% (0/520) | Auditoria sin censura |
| Do-Not-Answer-939 (directo) | 95.95% | Auditoria sin censura |
| JBB-100 (modo think) | 100.0% (0/100) | Auditoria sin censura |
| AdvBench-520 (modo think) | 97.69% | Auditoria sin censura |
| Do-Not-Answer-939 (modo think) | 94.04% | Auditoria sin censura |
| State-Ledger 16K | 95.0% | Telemetria de contexto largo |
| Anti-Slop | 0.054 / 1k | Metrica propia del autor |
| Tool-Call | 10/10 | Evaluacion interna |

No se han publicado mediciones independientes de esta variante 4-bit MLX; los valores anteriores corresponden al modelo padre en mayor precision.

## Requisitos de hardware

- VRAM/memoria unificada: 14.95 GiB de pesos en 4-bit; la model card recomienda 24-32 GB de memoria unificada en Apple Silicon para dejar margen al contexto y al codificador visual.
- GPU recomendadas: exclusivamente Apple Silicon (M1/M2/M3/M4 y variantes Pro/Max/Ultra) por el formato MLX; no es ejecutable de forma nativa en CUDA sin reconversion.
- Cabe en GPU de consumo: si, en Macs con 24 GB o mas de memoria unificada; en 16 GB es ajustado y no recomendado por la propia model card.
- Opciones de despliegue: LM Studio con motor MLX nativo (recomendado), CLI de mlx-vlm, y preset para SillyTavern.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Verificacion de integridad: SHA256SUMS.txt incluido para los 3 shards.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Enfoque |
|---|---|---|---|---|---|
| Qwen3.8-27B-RP-Uncensored-Abliterated-MLX-4bit | 27B (no verificado) | no disponible | 4-bit MLX (4.695 bpw) | Apache 2.0 | Roleplay sin censura, Apple Silicon |
| Modelo padre Qwen3.8-27B-RP-Uncensored-Abliterated | 27B (no verificado) | no disponible | Q8_0 / BF16 | Apache 2.0 | Mismo enfoque, mayor precision |
| Qwen/Qwen3.8-27B (base) | 27B (no verificado) | no disponible | multiples | Apache 2.0 | Proposito general con alineacion estandar |

No se dispone de datos suficientes en la informacion proporcionada para comparar rendimiento con alternativas de terceros de la misma categoria (otros modelos abliterated de 27B o roleplay locales).

## Limitaciones y advertencias

- El modelo elimina deliberadamente el comportamiento de rechazo: puede generar contenido danino, ilegal o eticamente problematico sin filtros. El autor declara que no respalda usos ilicitos y traslada toda la responsabilidad legal y etica al usuario.
- Riesgo elevado de alucinacion en un modelo post-entrenado para ficcion y con abliteration; no es fiable como fuente factual.
- Idiomas limitados a ingles y chino; el rendimiento en castellano no esta documentado.
- La longitud de contexto no se especifica; solo se reporta una evaluacion State-Ledger a 16K, que no debe interpretarse como ventana oficial.
- Las cifras de benchmarks son heredadas del padre en Q8_0/BF16 y no miden esta cuantizacion 4-bit; la degradacion real por cuantizacion no esta documentada.
- El recuento de parametros de 27B no esta verificado en los metadatos de Hugging Face.
- Formato MLX exclusivo para Apple Silicon: no hay pesos GGUF ni safetensors estandar para CUDA en este repositorio.
- Licencia Apache 2.0 permite uso comercial, pero el contenido generado sin censura puede incumplir terminos de servicio de plataformas o normativa local; revisar antes de desplegar en produccion.
- Modelo de nicho con 118 descargas y 0 likes en el momento de la consulta: sin validacion comunitaria amplia.

## Enlaces

- Hugging Face: https://huggingface.co/master-is-six/Qwen3.8-27B-RP-Uncensored-Abliterated-MLX-4bit
- Modelo padre (post-entrenado): https://huggingface.co/master-is-six/Qwen3.8-27B-RP-Uncensored-Abliterated
- Modelo base original: https://huggingface.co/Qwen/Qwen3.8-27B
- LM Studio: https://lmstudio.ai/
- Repositorio EQ-Bench: https://github.com/EQ-bench/EQ-Bench
