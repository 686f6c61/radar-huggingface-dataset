# alansangeeth/expense-tracker-gemma

## Resumen

`alansangeeth/expense-tracker-gemma` no es un modelo entrenado, sino un repositorio de redistribución que aloja dos copias sin modificar de modelos Gemma de Google en formato LiteRT/MediaPipe (`.task`). Lo publica el desarrollador alansangeeth para que su aplicación Android Expense Tracker pueda descargar los pesos y ejecutar chat de IA en el dispositivo (on-device). Los dos ficheros son `Gemma3-1B-IT` (cuantizado q4, con prefill múltiple y ventana de clave-valor de 2048) y `gemma-3n-E2B-it` (int4), ambos procedentes de los repositorios oficiales de litert-community y Google.

El interés de esta ficha es, por tanto, indirecto: sirve como punto de acceso a dos modelos Gemma empaquetados para inferencia local en Android mediante MediaPipe/LiteRT, un stack que evita depender de la nube. El repositorio ocupa 3,7 GB y no incluye pesos en safetensors ni GGUF, sino artefactos `.task` listos para el runtime de LiteRT-LM.

Conviene subrayar que el autor no aporta model card técnica propia, ni benchmarks, ni datos de entrenamiento: la información disponible se limita a la procedencia y los hashes SHA-256 de los ficheros. Cualquier dato de arquitectura o rendimiento debe consultarse en los repositorios originales de Google.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Gemma 3 (1B) y Gemma 3n (E2B), empaquetados en LiteRT/MediaPipe; detalles internos no disponibles en este repo |
| Parámetros totales | 1B (Gemma3-1B-IT) y E2B (gemma-3n-E2B-it); el número exacto de parámetros de E2B no está disponible en la información proporcionada |
| Parámetros activos | no disponible |
| Longitud de contexto | 2048 tokens de ventana KV en el fichero Gemma3-1B-IT (según el nombre `ekv2048`); para gemma-3n-E2B-it no disponible |
| Tipos de cuantización | q4 (Gemma3-1B-IT) e int4 (gemma-3n-E2B-it) |
| Idiomas soportados | no disponible en este repositorio (los modelos Gemma originales son multilingües; consultar repos oficiales) |
| Licencia | Gemma Terms of Use (licencia "gemma") |
| Formato de pesos | `.task` (LiteRT/MediaPipe), no safetensors ni GGUF |

## Arquitectura y entrenamiento

Este repositorio no entrena ni modifica ningún modelo: redistribuye dos artefactos `.task` generados por Google y la comunidad LiteRT a partir de Gemma 3 y Gemma 3n. El fichero `Gemma3-1B-IT_multi-prefill-seq_q4_ekv2048.task` (554.661.246 bytes) proviene de `litert-community/Gemma3-1B-IT` y está cuantizado a 4 bits con soporte de prefill múltiple y ventana KV de 2048 tokens. El fichero `gemma-3n-E2B-it-int4.task` (3.136.226.711 bytes) procede de `google/gemma-3n-E2B-it-litert-preview` y está cuantizado a int4.

No se dispone de información sobre tokens de entrenamiento, composición del dataset, RLHF/DPO ni innovaciones de atención en esta fuente; esos detalles corresponden a las model cards originales de Gemma 3 y Gemma 3n. La innovación relevante aquí es el empaquetado LiteRT/MediaPipe, que permite ejecutar los modelos en Android con aceleración por GPU/NPU del dispositivo.

## Capacidades

- Generación de texto conversacional en local (chat on-device) mediante LiteRT-LM.
- Ejecución sin conexión a red, adecuada para aplicaciones móviles con datos sensibles.
- Capacidades multilingües heredadas de Gemma (no verificadas en este repositorio).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades de visión: no disponible (Gemma 3 y 3n originales incluyen visión, pero no se confirma en estos artefactos).
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Chat financiero on-device en la app Expense Tracker: el modelo Gemma3-1B-IT q4 con ventana de 2048 tokens permite mantener conversaciones multi-turno sobre gastos sin enviar datos a la nube, lo que reduce riesgos de privacidad.
- Clasificación y etiquetado de transacciones: el modelo de 1B puede procesar descripciones de movimientos bancarios y asignar categorías en el propio dispositivo, con latencia baja y sin coste de API.
- Asistente de presupuestos offline: gemma-3n-E2B-it int4, con mayor capacidad que el 1B, puede responder preguntas sobre hábitos de gasto en escenarios sin conectividad.
- Extracción de entidades de recibos o SMS: el modelo puede identificar importes, comercios y fechas en texto libre dentro de la app, aprovechando la inferencia local.
- Prototipado de funciones de IA en Android: desarrolladores que quieran integrar LiteRT-LM pueden reutilizar estos `.task` como referencia de empaquetado y despliegue con MediaPipe.
- Educación financiera personal: respuestas explicativas sobre categorías de gasto o ahorro generadas localmente, sin depender de servicios externos.
- Distribución de artefactos para apps: el repositorio sirve como CDN de pesos para que la app descargue los ficheros verificables por SHA-256.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/RAM: el fichero de 1B q4 ocupa unos 554 MB en disco; el de E2B int4 ocupa unos 3,1 GB. La RAM necesaria en ejecución es superior al tamaño del fichero y no está especificada.
- GPU recomendadas: no disponible; el stack LiteRT/MediaPipe está orientado a GPU/NPU de dispositivos Android, no a GPUs de servidor.
- ¿Cabe en GPU consumer? Los artefactos están pensados para móviles; para escritorio habría que reconvertir a otro runtime (no disponible en este repo).
- Opciones de despliegue: LiteRT-LM y MediaPipe (Android). vLLM, llama.cpp, Ollama o TGI no son compatibles con el formato `.task`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este repo (Gemma3-1B-IT q4) | 1B | 2048 (KV) | `.task` LiteRT | Gemma Terms | Hugging Face |
| litert-community/Gemma3-1B-IT | 1B | según repo original | LiteRT | Gemma Terms | Hugging Face |
| google/gemma-3n-E2B-it-litert-preview | E2B | no disponible | LiteRT | Gemma Terms | Hugging Face |
| Gemma 3 1B en GGUF (comunidad) | 1B | variable | GGUF | Gemma Terms | Hugging Face |

La comparativa se limita a variantes del mismo modelo en distintos formatos; no se dispone de datos de rendimiento para comparar con alternativas de otros fabricantes.

## Limitaciones y advertencias

- No es un modelo original: el autor no aporta entrenamiento, ajuste ni evaluación; cualquier uso debe remitirse a los repositorios de Google.
- Sesgos: no documentados en esta fuente; heredados de Gemma.
- Riesgo de alucinación: inherente a los modelos de lenguaje; no evaluado aquí.
- Contexto limitado a 2048 tokens en el fichero de 1B, lo que restringe conversaciones largas.
- Idiomas soportados no verificados en este repositorio.
- Licencia Gemma Terms of Use y Gemma Prohibited Use Policy: restricciones para uso comercial y usos prohibidos; revisar antes de producción.
- Formato `.task` no portable a runtimes de servidor habituales (vLLM, llama.cpp, TGI).
- Repositorio con 0 descargas y 1 like: sin validación comunitaria ni mantenimiento demostrado.

## Enlaces

- Repositorio: https://huggingface.co/alansangeeth/expense-tracker-gemma
- Origen Gemma3-1B-IT: https://huggingface.co/litert-community/Gemma3-1B-IT
- Origen gemma-3n-E2B-it: https://huggingface.co/google/gemma-3n-E2B-it-litert-preview
- Términos Gemma: https://ai.google.dev/gemma/terms
- Política de uso prohibido: https://ai.google.dev/gemma/prohibited_use_policy
