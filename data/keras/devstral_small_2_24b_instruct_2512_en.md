# keras/devstral_small_2_24b_instruct_2512_en

## Resumen

Devstral Small 2 24B Instruct 2512 es un modelo de lenguaje de tipo decoder, instruction-tuned, desarrollado por Mistral AI y publicado en formato Keras Hub por el equipo de Keras. Forma parte de la familia Devstral 2, orientada especificamente a tareas de ingenieria de software y flujos agénticos: el modelo esta disenado para usar herramientas, explorar bases de codigo, editar multiples ficheros y actuar como motor de asistentes de programacion. Con 24.010 millones de parametros, 40 capas y una ventana de contexto de 256.000 tokens, se posiciona como una alternativa de peso medio para agentes de codigo.

Arquitectonicamente sigue la familia Mistral3 / Ministral 3, con atencion de consultas agrupadas (32 cabezas de consulta y 8 de clave/valor), un vocabulario de 131.072 tokens y un codificador visual Pixtral que le permite aceptar imagenes ademas de texto. Esta publicado bajo licencia Apache 2.0 en lo que respecta a los pesos, y el codigo Keras bajo Apache 2.

El modelo es relevante porque combina contexto muy largo, capacidades multimodales y un enfoque declarado hacia SWE-bench Verified, lo que lo hace candidato para pipelines de agentes de codigo en produccion. La ficha siguiente recoge unicamente los datos disponibles en la model card y en la informacion proporcionada; los apartados sin datos se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (Mistral3 / Ministral 3) con atencion de consultas agrupadas y codificador visual Pixtral |
| Parametros totales | 24,01 mil millones (24.01B) |
| Parametros activos | no disponible (no es MoE segun la informacion) |
| Longitud de contexto | 256.000 tokens (256k) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el preset se etiqueta como `_en`) |
| Licencia | Apache 2.0 (pesos); codigo Keras bajo Apache 2 |
| Formato de pesos | Keras Hub (preset `devstral_small_2_24b_instruct_2512_en`); tamano del repo 48,9 GB |

## Arquitectura y entrenamiento

El modelo es un decoder transformer de 40 capas con atencion de consultas agrupadas (32 cabezas de consulta, 8 de clave/valor) y un vocabulario de 131.072 tokens. Comparte la arquitectura Mistral3 / Ministral 3 e incorpora un codificador visual Pixtral, lo que le permite procesar imagenes junto con texto. La ventana de contexto alcanza los 256.000 tokens, un valor notable para tareas de exploracion de repositorios y edicion multi-fichero.

La model card indica que el modelo esta instruction-tuned y orientado a tareas agénticas de ingenieria de software, con enfasis en uso de herramientas y edicion de codigo. No se detallan en la informacion proporcionada el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se especifican innovaciones adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto y codigo, con enfasis en tareas de ingenieria de software.
- Razonamiento agéntico multi-paso: exploracion de bases de codigo, edicion de multiples ficheros y uso de herramientas.
- Soporte de tool calling / function calling orientado a flujos de agentes de codigo.
- Entrada multimodal: acepta imagenes mediante el codificador Pixtral (marcador `[IMG]` en el prompt).
- Instrucciones en formato `[INST] ... [/INST]`.
- Generacion por lotes (batched prompts) y muestreo configurable (greedy, Top-K, etc.).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente de codigo en IDE: el modelo puede recibir el contexto de un fichero o de varios y generar parches o funciones completas, aprovechando la ventana de 256k tokens para mantener visibles dependencias y tests.
- Agente de resolucion de issues: dado un repositorio y una descripcion de bug, el modelo puede usar herramientas para localizar el fichero afectado, proponer un parche y verificar con tests, un flujo alineado con SWE-bench Verified.
- Revision de codigo automatizada: puede analizar diffs y multiples ficheros a la vez y generar comentarios tecnicos, gracias a su contexto largo y a su entrenamiento orientado a SWE.
- Depuracion asistida por capturas: con el codificador Pixtral, puede interpretar capturas de pantalla de errores o de la interfaz y correlacionarlas con el codigo para proponer causas.
- Migracion y refactorizacion multi-fichero: el modelo puede planificar y ejecutar cambios coordinados en varios ficheros dentro de un mismo contexto, reduciendo la perdida de coherencia entre ediciones.
- Generacion de tests: puede producir pruebas unitarias a partir de una funcion o de un modulo, usando el contexto del repositorio para respetar convenciones y dependencias existentes.
- Automatizacion en CI/CD: integrado via Keras Hub o la API de Mistral, puede conectarse a pipelines para sugerir correcciones o abrir pull requests con cambios propuestos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona resultados fuertes en SWE-bench Verified, pero no se proporcionan cifras concretas en el material facilitado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa, un modelo de 24B en bfloat16 requiere del orden de 48 GB solo para pesos, mas memoria para KV cache y activaciones; con contexto de 256k el KV cache puede ser muy elevado.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por tamano, cabria esperar GPUs de 80 GB (A100, H100) o configuraciones multi-GPU para contexto completo en bfloat16.
- GPU de consumo: un modelo de 24B en bfloat16 no cabe en GPUs consumer de 24 GB; requeriria cuantizacion, cuyos formatos no se detallan.
- Opciones de despliegue: Keras Hub con backend JAX, TensorFlow o PyTorch (segun la documentacion de Keras). No se confirman en la informacion otros runners como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Devstral Small 2 24B Instruct 2512 | 24,01B | 256k | Si (Pixtral) | Apache 2.0 | Keras Hub / Hugging Face |
| Mistral Small 3 (referencia de la familia Mistral) | no disponible | no disponible | no disponible | no disponible | no disponible |
| Devstral Small (version anterior) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la informacion proporcionada para establecer una comparativa cuantitativa con alternativas concretas de la misma categoria.

## Limitaciones y advertencias

- El modelo esta orientado a tareas de ingenieria de software y flujos agénticos; la model card advierte que no esta pensado como asistente de proposito general.
- Riesgo de alucinacion en la generacion de codigo y en la interpretacion de repositorios grandes; conviene validar los parches con tests.
- El preset se etiqueta como `_en`, por lo que el soporte multilingue no esta confirmado y el rendimiento en castellano puede ser inferior.
- La ventana de 256k tokens implica un coste elevado de memoria para KV cache en produccion.
- Aunque los pesos son Apache 2.0, deben revisarse las condiciones de uso comercial y las politicas de Mistral AI antes de desplegar en produccion.
- No se dispone de informacion sobre sesgos, datos de entrenamiento ni evaluaciones de seguridad en el material proporcionado.

## Enlaces

- Hugging Face: https://huggingface.co/keras/devstral_small_2_24b_instruct_2512_en
- Model card original de Mistral AI: https://huggingface.co/mistralai/Devstral-Small-2-24B-Instruct-2512
- Documentacion de la API Keras Hub para Mistral3: https://keras.io/keras_hub/api/models/mistral3/
- Guia de inicio de KerasHub: https://keras.io/guides/keras_hub/getting_started/
- Guia de publicacion de modelos KerasHub: https://keras.io/guides/keras_hub/upload/
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Licencia del codigo Keras Hub: https://github.com/keras-team/keras-hub/blob/master/LICENSE
- Mistral AI: https://mistral.ai/
- Keras: https://keras.io/
