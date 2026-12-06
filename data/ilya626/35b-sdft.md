# Ilya626/35B-SDFT

## Resumen

35B-SDFT es un modelo de generacion de texto experimental publicado por el usuario Ilya626 en Hugging Face. Se trata de un fine-tune (mediante LoRA fusionado) del modelo base Qwen/Qwen4-35B-A3B, una arquitectura de mezcla de expertos (MoE) de la familia Qwen4. El autor lo distribuye unicamente en formato GGUF cuantizado a IQ4_XS, con dos variantes: una pensada para KoboldCpp sin cabecera MTP embebida y otra que conserva el MTP original.

El modelo se presenta explicitamente como experimental y no apto para produccion. Su interes es acotado: sirve como banco de pruebas para experimentar con fine-tunes sobre la base Qwen4-35B-A3B y para evaluar el comportamiento de la cuantizacion IQ4_XS en un MoE de gran tamano. No hay documentacion sobre el dataset de entrenamiento, el proceso de ajuste ni los objetivos de la variante SDFT.

La informacion disponible es muy limitada: no se publican idiomas soportados, benchmarks, ni detalles del entrenamiento. El repositorio tiene 0 descargas y 1 like en el momento de la consulta, lo que refleja su caracter marginal dentro del ecosistema.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (heredada de Qwen4-35B-A3B) |
| Parametros totales | 55.518.065.792 (55,5 mil millones, segun safetensors) |
| Parametros activos | no disponible (el modelo base se denomina 35B-A3B; el dato exacto de activos no se publica en esta ficha) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_XS (unica disponible) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el repo base, no en este) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen4-35B-A3B, un transformer con mezcla de expertos. Sobre esa base se aplico un ajuste fino mediante LoRA, que posteriormente se fusiono en los pesos del modelo y se cuantizo a IQ4_XS. El autor describe el resultado como "refinado", pero no detalla en que consiste ese refinamiento ni que hiperparametros se usaron.

No se publica informacion sobre el dataset de entrenamiento, el numero de tokens, la composicion de los datos ni si hubo etapas de RLHF o DPO. La variante "SDFT" del nombre no se explica en la model card. La unica innovacion tecnica mencionada es la presencia de una cabecera MTP (multi-token prediction) embebida en el archivo original, que se elimina en la version para KoboldCpp para preservar la compatibilidad con esa herramienta.

## Capacidades

- Generacion de texto conversacional, segun el tag `conversational` del repositorio.
- Razonamiento y generacion de codigo: capacidades heredadas del modelo base Qwen4-35B-A3B, no verificadas en esta variante.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (no se declaran idiomas).
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Evaluacion de fine-tunes sobre Qwen4-35B-A3B: el modelo sirve para comparar el comportamiento de un LoRA fusionado frente al base en tareas concretas, en un entorno de laboratorio.
- Pruebas de cuantizacion IQ4_XS en MoE de gran tamano: permite medir la perdida de calidad y el rendimiento de esta cuantizacion en un modelo de 55,5 mil millones de parametros.
- Experimentacion con KoboldCpp: la variante sin MTP esta pensada para cargarse y generar en KoboldCpp 1.126.1, lo que facilita pruebas de generacion local.
- Banco de pruebas de guardrails: dado que el autor advierte que las protecciones pueden fallar, sirve para estudiar casos de evasion en entornos controlados.
- Investigacion sobre estabilidad de fine-tunes fusionados: util para analizar como afecta la fusion de LoRA a la coherencia del modelo base.
- Docencia y demostraciones: al ser un GGUF pequeno en disco (63,2 GB de repo) para su tamano, puede usarse en talleres sobre cuantizacion y despliegue local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con cuantizacion IQ4_XS, un modelo de 55,5 mil millones de parametros requiere aproximadamente 30-35 GB de VRAM, sin contar el contexto.
- GPU recomendadas: A100 40 GB, H100 80 GB o dos RTX 4090 en paralelo. Una unica RTX 4090 (24 GB) no es suficiente para cargar el modelo completo en VRAM.
- Cabe en GPU de consumo: no en una sola; posible con configuraciones multi-GPU o con offloading parcial a RAM.
- Opciones de despliegue: KoboldCpp (verificado por el autor con la version 1.126.1), llama.cpp y otras herramientas compatibles con GGUF. vLLM y TGI no estan confirmados para este archivo.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Estado |
|---|---|---|---|---|---|
| 35B-SDFT (este) | 55,5 mil millones | no disponible | Apache 2.0 | GGUF IQ4_XS | Experimental |
| Qwen4-35B-A3B (base) | 35B-A3B (activos no disponibles) | no disponible | Apache 2.0 | safetensors | Modelo base oficial |
| Otros fine-tunes de Qwen4 | no disponible | no disponible | variable | variable | no disponible |

La comparativa con alternativas de la misma categoria no es posible con la informacion disponible, salvo la referencia al modelo base.

## Limitaciones y advertencias

- El autor declara explicitamente que el modelo es experimental y no apto para produccion.
- Las guardrails pueden ser violadas o resultar ineficaces; puede generar contenido inseguro, inapropiado o incorrecto.
- No se documenta el dataset de entrenamiento, por lo que se desconocen sesgos potenciales.
- Riesgo de alucinacion no cuantificado.
- Idiomas soportados no declarados; el comportamiento multilingue es incierto.
- Longitud de contexto no disponible.
- Solo se distribuye en cuantizacion IQ4_XS, lo que limita la precision maxima alcanzable.
- La licencia Apache 2.0 permite uso comercial, pero el caracter experimental y la falta de garantias desaconsejan su uso en entornos productivos.
- El repositorio tiene 0 descargas y 1 like, sin comunidad ni soporte documentado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Ilya626/35B-SDFT
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
