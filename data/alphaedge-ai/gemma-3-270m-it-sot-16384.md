# alphaedge-ai/gemma-3-270m-it-sot-16384

## Resumen

`alphaedge-ai/gemma-3-270m-it-sot-16384` es una variante "trimmed" (poda de vocabulario) del modelo `google/gemma-3-270m-it`, publicada por el usuario `alphaedge-ai` en Hugging Face. El proceso de trimming reduce el vocabulario original de Gemma 3 (262.144 tokens) a 16.384 tokens seleccionados para el idioma sesotho austral (Southern Sotho, código ISO `st`), lo que recorta el numero de parametros totales de 268.098.176 a 110.811.776 (una reduccion del 58,67 %) y el tamano del repositorio a unos 0,2 GB.

El modelo conserva la arquitectura `gemma3_text` del modelo base y mantiene el formato de chat instructivo, pero su tabla de embeddings y su cabeza de salida estan reindexadas al vocabulario reducido. Esto lo hace interesante para despliegues muy ligeros en entornos con recursos limitados y para aplicaciones centradas en sesotho austral, a costa de perder cobertura multilingue fuera de ese idioma.

La relevancia practica es doble: por un lado demuestra una tecnica de compresion de vocabulario aplicable a modelos pequenos; por otro, permite ejecutar un modelo conversacional de ~111 M de parametros en hardware muy modesto (incluso CPU) con una huella de memoria minima.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (`gemma3_text`), derivada de Gemma 3 |
| Parametros totales | 110.811.776 (frente a 268.098.176 del modelo base) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantizacion no documentada) |
| Idiomas soportados | Sesotho austral (`st`) |
| Licencia | Gemma Terms of Use |
| Formato de pesos | safetensors |
| Tamano del vocabulario | 16.384 tokens (reduccion del 93,75 % respecto a 262.144) |
| Tamano del repositorio | ~0,2 GB |
| Modelo base | `google/gemma-3-270m-it` |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura `gemma3_text` del Gemma 3 de 270 M de parametros, un transformer decoder-only con atencion por capas y normalizacion RMSNorm, disenado por Google para inferencia en dispositivos con recursos reducidos. No se ha reentrenado: el autor aplica la tecnica de *trimming* descrita en el blog de Hugging Face "Introduction to Trimming", que consiste en seleccionar un subconjunto del vocabulario original (aqui 16.384 tokens) y reindexar las matrices de embeddings y la cabeza de salida para conservar solo las filas y columnas correspondientes.

La seleccion del vocabulario se realizo mediante mineria sobre 83.329 textos del dataset `lbourdois/fineweb-2-trimming`, orientados al sesotho austral. Al no haber reentrenamiento, no hay datos nuevos de preentrenamiento, RLHF ni DPO especificos de esta variante: las capacidades conversacionales provienen del ajuste instructivo original de `gemma-3-270m-it`. El efecto principal del trimming es la reduccion de parametros (58,67 %) y de memoria, con una degradacion potencial en idiomas distintos del sesotho austral debido a la eliminacion de tokens poco frecuentes en ese idioma.

## Capacidades

- Generacion de texto conversacional en sesotho austral, con plantilla de chat instructiva (`apply_chat_template`).
- Razonamiento basico y respuesta a instrucciones heredados del ajuste instructivo del modelo base.
- Generacion de codigo y matematicas basicas (capacidades residuales del modelo base, aunque degradadas por la perdida de tokens no incluidos en el vocabulario reducido).
- Soporte de conversaciones multi-turno mediante la plantilla de chat de Gemma.
- Capacidades multilingues muy limitadas: el vocabulario reducido esta optimizado para `st`, por lo que otros idiomas pueden fallar o producir tokens desconocidos.
- No se documenta soporte de tool calling, function calling, agentes ni modo "thinking" en la informacion disponible.
- No se documentan capacidades de vision ni audio (el modelo es solo texto, `gemma3_text`).

## Casos de uso

- **Aplicaciones conversacionales en sesotho austral**: el modelo puede gestionar dialogos multi-turno en `st` usando la plantilla de chat de Gemma, siendo adecuado para asistentes locales en comunidades donde este idioma es predominante y los recursos de computo son escasos.
- **Despliegue en dispositivos de borde y CPU**: con ~111 M de parametros y un repositorio de 0,2 GB, cabe en memoria de un movil, una Raspberry Pi o un portatil sin GPU, permitiendo inferencia local sin conexion.
- **Prototipado rapido de pipelines de generacion de texto**: al cargarse con `transformers` en segundos y ocupar poca VRAM, sirve para validar plantillas de chat, tokenizadores y flujos de generacion antes de escalar a modelos mayores.
- **Investigacion sobre trimming de vocabularios**: el modelo es un caso reproducible de la tecnica de trimming aplicada a un modelo instructivo, util para estudiar el impacto de la reduccion de vocabulario en el rendimiento por idioma.
- **Filtrado y clasificacion ligera de texto en sesotho**: puede emplearse como generador de resumenes cortos, respuestas FAQ o etiquetado simple en corpus en `st` con latencia muy baja.
- **Educacion y demos offline**: al ser pequeno y ejecutable en CPU, es adecuado para talleres, demostraciones en aulas o entornos sin GPU donde se quiera mostrar un modelo conversacional funcional en un idioma de bajos recursos.
- **Integracion en endpoints compatibles con TGI**: las etiquetas del repositorio incluyen `text-generation-inference` y `endpoints_compatible`, lo que facilita su despliegue en infraestructura de Hugging Face o en servidores TGI propios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- **VRAM estimada para inferencia**: al tratarse de un modelo de ~111 M de parametros, en precision FP16/BF16 ocupa aproximadamente 0,22 GB de pesos; en FP32, unos 0,44 GB. Con cuantizacion a 8 bits o 4 bits (si se aplica externamente) bajaría por debajo de 0,15 GB.
- **GPU recomendadas**: cualquier GPU consumer moderna es sobrada; una RTX 3060, RTX 4090 o incluso una GTX 1650 pueden ejecutarlo con holgura. En entornos de servidor, A100 o H100 no son necesarias, pero funcionan.
- **Cabe en consumer GPU**: si, en practicamente cualquier GPU consumer, e incluso en CPU sin GPU dedicada.
- **Opciones de despliegue**: `transformers` (uso directo segun el ejemplo de la model card), `text-generation-inference` (TGI, etiqueta `endpoints_compatible`), y en principio `llama.cpp` u `Ollama` si se convierte a GGUF, aunque no se documenta una version GGUF oficial en la informacion disponible.
- **Latencia y throughput estimados**: no disponibles en la informacion proporcionada; por el tamano del modelo, se espera una latencia muy baja en GPU y aceptable en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `alphaedge-ai/gemma-3-270m-it-sot-16384` | 110.811.776 | 16.384 | No disponible | Gemma Terms of Use | Hugging Face |
| `google/gemma-3-270m-it` | 268.098.176 | 262.144 | No disponible en la informacion | Gemma Terms of Use | Hugging Face |
| Otros modelos trimmed de Gemma 3 270M | No disponible | No disponible | No disponible | Gemma Terms of Use | No disponible |

La comparativa principal es con su modelo base: la variante trimmed reduce parametros un 58,67 % y vocabulario un 93,75 %, a cambio de especializarse en sesotho austral y perder cobertura multilingue. No se dispone de datos de benchmarks comparativos entre ambas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- **Idioma restringido**: el vocabulario reducido a 16.384 tokens esta optimizado para sesotho austral (`st`); el rendimiento en otros idiomas puede degradarse notablemente porque se han eliminado tokens poco frecuentes en el idioma objetivo.
- **Riesgo de alucinacion**: como todo modelo de 270 M de parametros, la probabilidad de generar contenido incorrecto o inventado es alta, especialmente en tareas de razonamiento o conocimiento factual.
- **Sin datos de contexto**: la longitud de contexto no esta documentada en la informacion proporcionada; no debe asumirse la ventana del modelo base sin verificarla.
- **Restricciones de licencia**: el uso esta sujeto a los Gemma Terms of Use de Google; es necesario revisar las condiciones para uso comercial y redistribucion. El modelo no esta afiliado ni respaldado por Google.
- **Sin benchmarks publicados**: no hay evaluaciones cuantitativas del impacto del trimming en la calidad de las respuestas.
- **Capacidades avanzadas no documentadas**: no se documenta tool calling, agentes, vision ni modo de razonamiento extendido; no deben asumirse en produccion.
- **Modelo de terceros**: publicado por `alphaedge-ai` a partir del modelo de Google; conviene validar la integridad de los pesos antes de usarlo en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/gemma-3-270m-it-sot-16384
- Modelo base: https://huggingface.co/google/gemma-3-270m-it
- Dataset de mineria: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog "Introduction to Trimming": https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Gemma 3 Technical Report (arXiv): https://arxiv.org/abs/2503.19786
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
