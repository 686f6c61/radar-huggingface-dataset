# Holuboid/dr-atlas-gemma

## Resumen

Dr.Atlas Gemma es un repositorio de redistribución que contiene un único archivo del modelo Gemma 3 1B IT de Google, convertido al formato LiteRT (anteriormente TensorFlow Lite) para su ejecución en dispositivos Android mediante la librería MediaPipe. El autor, Holuboid, lo publica para que la aplicación Dr.Atlas pueda descargar el modelo bajo demanda y ejecutarlo de forma totalmente local y offline en el teléfono del usuario. No se trata de un fine-tuning ni de una modificación: el archivo se redistribuye sin cambios, con verificación de tamaño y hash SHA-256 antes de su uso.

El modelo subyacente es Gemma 3 1B IT, un transformer decoder-only de aproximadamente 1.000 millones de parámetros desarrollado por Google, en su variante instruction-tuned. La versión redistribuida está cuantizada en q4 (4 bits) con una ventana de clave-valor de 2048 tokens, lo que reduce el peso del archivo a unos 554 MB. Es relevante por su enfoque de despliegue edge: inferencia en el propio dispositivo sin conexión, sin envío de datos a servidores externos.

El uso previsto en la aplicación es muy acotado: el modelo únicamente elige entre textos preparados previamente por la app y responde con letras, sin generar texto libre para el usuario. Esto convierte al repositorio en un artefacto de distribución más que en un modelo entrenado, y explica su escasa tracción (14 descargas, 0 likes) y la ausencia de benchmarks o documentación técnica propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 3), empaquetado en LiteRT |
| Parametros totales | ~1.000 millones (modelo base Gemma 3 1B IT) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 tokens de ventana KV (q4_ekv2048) |
| Tipos de cuantizacion | q4 (4 bits), según el nombre del archivo |
| Idiomas soportados | no disponible en la información proporcionada |
| Licencia | Gemma Terms of Use (licencia "gemma") |
| Formato de pesos | .task (LiteRT / MediaPipe), 554.661.246 bytes |
| Modelo base | google/gemma-3-1b-it |
| Libreria de despliegue | MediaPipe |
| Tamano del repositorio | 0,6 GB |
| Hash SHA-256 | ddfaf1210d8b4d1b812b5fadb6652999e852c8be6dd9abe353b9213a25262c10 |

## Arquitectura y entrenamiento

La arquitectura corresponde a Gemma 3 1B IT, un transformer decoder-only con atención multi-cabeza estándar y mecanismos propios de la familia Gemma 3 (normalización RMSNorm, activaciones GeGLU y atención con RoPE). El repositorio no aporta detalles adicionales sobre el entrenamiento del modelo base; se trata de la variante instruction-tuned publicada originalmente por Google, cuyo proceso de alineación (SFT y RLHF) no se documenta en esta model card.

La innovación técnica relevante aquí no está en el entrenamiento, sino en el empaquetado: la conversión a LiteRT con cuantización q4 y una ventana KV de 2048 tokens permite ejecutar el modelo en un teléfono Android mediante MediaPipe, con inferencia completamente local. El autor no ha modificado el archivo y la app verifica su integridad mediante tamaño y SHA-256. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni técnicas de decodificación especulativa en esta redistribución.

## Capacidades

- Generación de texto y razonamiento básico heredados de Gemma 3 1B IT.
- En el contexto de Dr.Atlas, selección entre opciones preparadas por la app: el modelo responde con letras, no con texto libre.
- Ejecución offline en el dispositivo, sin conexión a red.
- Capacidades multilingües del modelo base no documentadas en esta ficha.
- Soporte de tool calling, agentes o visión: no disponible en la información proporcionada.
- Modo thinking: no disponible.

## Casos de uso

- Clasificación de opciones en una app de salud: el modelo elige entre respuestas predefinidas, un uso restringido que encaja con su ventana de 2048 tokens y su cuantización q4.
- Asistente offline en Android: al ejecutarse con MediaPipe en el propio teléfono, permite funciones sin conexión y sin enviar datos a servidores.
- Distribución verificable de modelos: el repositorio sirve como ejemplo de redistribución con comprobación de hash y tamaño antes del uso.
- Prototipado de inferencia edge: útil para desarrolladores que quieran probar Gemma 3 1B en dispositivos móviles con LiteRT.
- Aplicaciones de privacidad estricta: al no salir los datos del dispositivo, encaja en escenarios donde no se permite el envío a la nube.
- Integración en apps Android existentes: el formato .task es directamente consumible por MediaPipe, lo que simplifica el despliegue.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el archivo pesa ~554 MB; se recomienda al menos 1-2 GB de RAM libre en el dispositivo para la inferencia con ventana KV de 2048 tokens.
- GPU recomendadas: no aplica a GPU de servidor; está pensado para aceleradores móviles (CPU/GPU/NPU del teléfono) vía MediaPipe.
- ¿Cabe en GPU consumer? No es su objetivo; el despliegue es en dispositivos Android.
- Opciones de despliegue: MediaPipe / LiteRT en Android. No se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Holuboid/dr-atlas-gemma | ~1B | 2048 (KV) | .task (LiteRT) | Gemma | Hugging Face, 14 descargas |
| litert-community/Gemma3-1B-IT | ~1B | no disponible | LiteRT | Gemma | Hugging Face (fuente original) |
| google/gemma-3-1b-it | ~1B | no disponible | safetensors | Gemma | Hugging Face |

La comparativa se limita a variantes del mismo modelo base, ya que no se dispone de datos de rendimiento para contrastar con alternativas de otros fabricantes.

## Limitaciones y advertencias

- El repositorio no es un modelo entrenado ni ajustado: es una redistribución de un archivo de Google, sin mejoras propias.
- Uso muy restringido en la app: el modelo solo elige entre textos preparados y responde con letras; no genera texto libre.
- Licencia Gemma Terms of Use: prohíbe los usos de la sección 3.2 y la Política de Usos Prohibidos de Gemma; si se redistribuye, deben acompañarse los términos y el archivo NOTICE.
- Dr.Atlas no está afiliado ni respaldado por Google.
- Riesgo de alucinación inherente al modelo base, aunque el uso acotado en la app lo mitiga parcialmente.
- Idiomas soportados y sesgos conocidos: no disponible en la información proporcionada.
- Ventana de contexto limitada a 2048 tokens (KV), adecuada solo para interacciones cortas.
- Escasa validación comunitaria: 14 descargas y 0 likes, sin benchmarks publicados.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Holuboid/dr-atlas-gemma
- Modelo fuente: https://huggingface.co/litert-community/Gemma3-1B-IT
- Modelo base: https://huggingface.co/google/gemma-3-1b-it
- Términos de uso de Gemma: https://ai.google.dev/gemma/terms
- Política de usos prohibidos: https://ai.google.dev/gemma/prohibited_use_policy
