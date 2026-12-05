# elrashid/Llama-3.2-3B-Instruct-BNB-NF4-4bit

## Resumen

Llama-3.2-3B-Instruct-BNB-NF4-4bit es una version cuantizada del modelo Llama-3.2-3B-Instruct, publicada por el usuario elrashid en Hugging Face. No se trata de un modelo entrenado desde cero, sino de una copia serializada de los pesos del modelo base alpindale/Llama-3.2-3B-Instruct tras aplicarles cuantizacion NF4 (NormalFloat 4-bit) mediante la libreria bitsandbytes. El objetivo es reducir el espacio en disco y la memoria necesaria para la inferencia, manteniendo el comportamiento del modelo original.

El modelo base pertenece a la familia Llama 3.2 de Meta, concretamente a la variante de 3.000 millones de parametros ajustada para instrucciones. Esta ficha describe la version cuantizada, que conserva la licencia Llama 3.2 del modelo original. El repositorio ocupa 2,4 GB y contiene 3.212.749.824 parametros segun los metadatos de safetensors.

La relevancia de esta publicacion es limitada: se trata de una conversion mecanica con herramientas estandar (bitsandbytes 0.50.2, torch 2.13.0, transformers 5.20.2) y sin datos de evaluacion propios. Resulta util para quienes quieran cargar el modelo en 4 bits sin ejecutar la cuantizacion en el momento de la carga, pero no aporta mejoras tecnicas sobre el modelo base ni sobre otras cuantizaciones equivalentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada del modelo base Llama 3.2) |
| Parametros totales | 3.212.749.824 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | NF4 (NormalFloat 4-bit) con bitsandbytes; aritmetica en bfloat16 |
| Idiomas soportados | no disponible en la informacion proporcionada |
| Licencia | llama3.2 |
| Formato de pesos | safetensors (cuantizados con bitsandbytes_nf4) |

## Arquitectura y entrenamiento

La arquitectura corresponde integramente al modelo base Llama-3.2-3B-Instruct, un transformer decoder-only denso de aproximadamente 3.200 millones de parametros. Esta publicacion no modifica la arquitectura ni realiza entrenamiento adicional: unicamente aplica cuantizacion de pesos en formato NF4 mediante bitsandbytes 0.50.2, con torch 2.13.0 y transformers 5.20.2. Segun la model card, la cuantizacion se realiza en memoria en cada carga a partir del modelo fuente y los ficheros publicados son una copia guardada de esos pesos cuantizados, reproducibles con la misma herramienta y configuracion.

No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens, ni sobre procesos de RLHF o DPO en la informacion proporcionada; esos detalles pertenecen al modelo base y no se reproducen aqui. La unica innovacion tecnica de esta publicacion es el propio esquema de cuantizacion NF4, que reduce el peso en disco a 2,4 GB y permite inferencia en 4 bits manteniendo calculos en bfloat16.

## Capacidades

- Generacion de texto y seguimiento de instrucciones, heredadas del ajuste instruct del modelo base.
- Razonamiento basico y respuesta a preguntas, condicionado por el tamano de 3B parametros.
- Generacion de codigo y matematicas a nivel de modelo pequeno; no hay evaluaciones publicadas en esta publicacion.
- Soporte de tool calling y function calling: no confirmado en la informacion proporcionada para esta conversion.
- Capacidades de agente y razonamiento multi-paso: no confirmadas en la informacion proporcionada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Prototipado local en equipos con poca VRAM: al ocupar 2,4 GB en disco y cargarse en 4 bits, permite probar el comportamiento instruct de Llama 3.2 en GPUs de consumo sin cuantizar manualmente el modelo.
- Despliegue en entornos con memoria limitada: util para servir un asistente de texto en una unica GPU pequena cuando no se necesita maxima calidad.
- Evaluacion comparativa de cuantizaciones: sirve como referencia para medir la degradacion de NF4 frente a otros esquemas (GGUF Q4, AWQ, GPTQ) sobre el mismo modelo base.
- Generacion de texto offline: tareas de resumen o redaccion asistida en portatiles con GPU integrada o dedicada de gama media.
- Pipelines de CI para pruebas de integracion: permite validar codigo que consume modelos Llama con un artefacto ligero y reproducible.
- Experimentacion docente: material practico para explicar cuantizacion de pesos y carga con transformers y bitsandbytes en entornos academicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,5 a 3,5 GB para los pesos en 4 bits, mas overhead de activaciones y cache KV (dependiente de la longitud de contexto).
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para contextos moderados; A100, H100 o L40S para despliegues con concurrencia.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090.
- Opciones de despliegue: transformers con bitsandbytes (metodo nativo de esta publicacion); vLLM, llama.cpp u Ollama requeririan convertir los pesos a sus formatos propios, no incluidos en el repositorio.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| elrashid/Llama-3.2-3B-Instruct-BNB-NF4-4bit | 3.212.749.824 | no disponible | NF4 4-bit (bitsandbytes) | llama3.2 | Hugging Face |
| alpindale/Llama-3.2-3B-Instruct (base) | ~3.200 millones | no disponible | sin cuantizar | llama3.2 | Hugging Face |
| Otras cuantizaciones GGUF de Llama 3.2 3B Instruct | ~3.200 millones | no disponible | Q4_K_M y variantes | llama3.2 | Hugging Face |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Es una conversion mecanica sin evaluacion propia: no hay evidencia publicada de que la calidad se mantenga respecto al modelo base.
- La cuantizacion NF4 introduce perdida de precision; el impacto exacto en tareas de razonamiento y codigo no esta medido en esta publicacion.
- Riesgo de alucinacion inherente a un modelo de 3B parametros, agravado potencialmente por la cuantizacion.
- Idiomas soportados no documentados en esta publicacion; conviene verificar el comportamiento multilingue antes de usarlo en produccion.
- La licencia llama3.2 impone restricciones de uso comercial y obligaciones de atribucion; es necesario revisar sus terminos antes de desplegar.
- El repositorio tiene 0 descargas y 0 likes, sin senales de validacion por parte de la comunidad.
- Para usar vLLM, llama.cpp u Ollama sera necesario convertir los pesos, ya que el formato publicado es especifico de bitsandbytes.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/elrashid/Llama-3.2-3B-Instruct-BNB-NF4-4bit
- Modelo base: https://huggingface.co/alpindale/Llama-3.2-3B-Instruct
- Libreria bitsandbytes: https://github.com/bitsandbytes-foundation/bitsandbytes
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
