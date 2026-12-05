# mlboydaisuke/DeepSeek-V4-Pro-Qwen3.5-4B-LiteRT

## Resumen

DeepSeek-V4-Pro-Qwen3.5-4B-LiteRT es una conversión al formato LiteRT-LM del checkpoint Jackrong/DeepSeek-V4-Pro-Qwen3.5-4B, un modelo de 4B parámetros descrito por su autor original como un modelo de razonamiento ligero destilado de DeepSeek-V4-Pro en modo "Max Effect". La conversión la publica el usuario mlboydaisuke y su objetivo es claro: llevar un modelo de razonamiento a inferencia en dispositivo (on-device) dentro del ecosistema LiteRT-LM de Google AI Edge, con pesos mayoritariamente int8 empaquetados en un único fichero `.litertlm` de 4.367.794.176 bytes.

El interés de esta ficha no está en el modelo base sino en el artefacto de despliegue: un solo fichero que se ejecuta con el CLI `litert-lm` en macOS (Apple M4 Max, GPU y CPU) y en Android (Pixel 11 Pro con GPU, Galaxy S26 con CPU), sin necesidad de servidores ni runtimes de Python pesados. El autor documenta velocidades concretas, como 9,16 tok/s en decodificación sobre la CPU de un Galaxy S26, y un consumo de memoria residente que alcanza los 6,45 GB en ese mismo dispositivo.

La relevancia actual es doble: por un lado, demuestra que un transformer híbrido con atención lineal (Gated DeltaNet, según las etiquetas del repo) puede cuantizarse a int8 y ejecutarse en móviles; por otro, expone con transparencia las incompatibilidades del runtime (LiteRT-LM 0.20.0 rechaza el fichero en GPU por el layout del estado de convolución corta), lo que resulta muy útil para quien planee desplegar modelos LiteRT en producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con Gated DeltaNet (etiquetas del repo: `hybrid`, `gated-deltanet`, `qwen3_5`) |
| Parámetros totales | 4B (según el nombre del modelo base) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 4.096 tokens |
| Tipos de cuantización | int8 mayoritario (fichero `int8_gpu_composite`) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.litertlm` (LiteRT-LM, un único fichero con sección TFLiteWeights separada) |

## Arquitectura y entrenamiento

El modelo base es un transformer de 4B parámetros con arquitectura híbrida que combina atención con Gated DeltaNet, un mecanismo de atención lineal con estado recurrente que reduce el coste de contexto largo frente a la atención cuadrática clásica. Las etiquetas del repositorio (`qwen3_5`, `hybrid`, `gated-deltanet`) apuntan a una variante de la familia Qwen 3.5, y el nombre del checkpoint indica que fue destilado desde DeepSeek-V4-Pro en modo "Max Effect", es decir, entrenado para imitar las trazas de razonamiento del modelo profesor. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

La conversión a LiteRT-LM se realizó con `litert-torch` para la versión 0.19.x del runtime. El fichero resultante contiene únicamente la parte de texto del checkpoint original, por lo que no acepta entrada de imágenes, y conserva el modo de pensamiento activado por defecto. Un detalle técnico relevante es que el estado de la convolución corta se almacena en formato channels-first (`[1, 8192, 3]`), lo que provoca el rechazo del fichero en la GPU de LiteRT-LM 0.20.0, que solo acepta ese estado en channels-last.

## Capacidades

- Generación de texto con razonamiento explícito: el modelo "piensa" antes de responder por defecto, y el CLI imprime esa traza entre las marcas `[thought]` y `[/thought]`.
- Razonamiento matemático: el autor valida el modelo con preguntas aritméticas como "What is 17 times 23?" y con las primeras 100 preguntas del test de GSM8K.
- Razonamiento multi-turno: se documenta una prueba de recuerdo de nombres a lo largo de tres turnos.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling: la model card menciona que las versiones de LiteRT-LM anteriores a 0.19.0 devolvían las llamadas a herramientas de Qwen3.5 como texto plano, lo que implica que el modelo base sí soporta tool calling y que el runtime 0.19.x lo gestiona correctamente.
- Sin visión: el fichero contiene solo la parte de texto del checkpoint original.
- Sin audio ni otras modalidades: no disponible.

## Casos de uso

- Asistentes de razonamiento en móvil sin conexión: el modelo se ejecuta íntegramente en el dispositivo con LiteRT-LM, de modo que aplicaciones Android pueden ofrecer respuestas razonadas sin enviar datos a la nube; encaja por su tamaño de 4B en int8 y su contexto de 4.096 tokens.
- Verificación aritmética y cálculo mental en apps de productividad: las pruebas del autor con multiplicaciones y GSM8K demuestran que el modelo resuelve problemas de varios pasos, útil para calculadoras con explicación o tutores de matemáticas.
- Prototipado rápido en macOS: el comando `uvx --from litert-lm==0.19.2 litert-lm run` permite probar el modelo en un Apple M4 Max con GPU o CPU sin instalar entornos de Python, ideal para evaluar viabilidad antes de portar a móvil.
- Agentes conversacionales multi-turno en el borde: la prueba de recuerdo de nombres en tres turnos sugiere que puede mantener estado conversacional dentro de su ventana de 4.096 tokens, suficiente para diálogos acotados de atención al cliente o domótica.
- Evaluación de pipelines LiteRT en CI: el fichero sirve como caso de prueba para validar versiones del runtime, ya que el autor documenta qué versiones funcionan (0.19.0 a 0.19.2 en GPU) y cuáles fallan (0.18.x, 0.20.0), lo que permite construir tests de regresión de despliegue.
- Investigación sobre cuantización int8 en transformers híbridos: comparar las 92 respuestas correctas sobre 100 de GSM8K del fichero int8 frente al modelo bf16 original (también 92) ofrece un punto de referencia para estudiar la pérdida de precisión de la cuantización en arquitecturas con estado recurrente.

## Benchmarks y rendimiento

| Benchmark | Este fichero (int8, LiteRT-LM) | Modelo original (bf16, MLX-LM) |
|---|---|---|
| GSM8K test, primeras 100 preguntas (greedy, thinking on, máx. 3.584 tokens) | 92/100 correctas | 92/100 correctas |
| Aciertos comunes | 89 | 89 |
| Aciertos exclusivos | 3 | 3 |
| Fallos por límite de tokens durante el pensamiento | 6 de 8 fallos | no disponible |

Datos de velocidad:

| Dispositivo | Backend | Runtime | Rendimiento |
|---|---|---|---|
| Galaxy S26 (SM-S942Q, Android 16) | CPU (XNNPACK) | LiteRT-LM v0.19.0 compilado para Android | 9,16 tok/s en decodificación |
| Galaxy S26 | CPU | LiteRT-LM v0.19.0 | Pico de 6,45 GB de memoria residente |
| Pixel 11 Pro (Android 17) | GPU | LiteRT-LM v0.19.0 | Reducción de hasta 6,96 GB de memoria disponible |

## Requisitos de hardware

- VRAM/memoria estimada: el fichero pesa 4,37 GB en disco; en ejecución, el pico medido es de 6,45 GB de memoria residente en la CPU del Galaxy S26, y en la GPU del Pixel 11 Pro la memoria disponible cayó hasta 6,96 GB.
- GPU recomendadas: Apple M4 Max (GPU y CPU verificadas con LiteRT-LM 0.19.2); GPU del Pixel 11 Pro (verificada); GPU del Galaxy S26 no verificada (un fichero Qwen3.5-4B int8 reinició el teléfono en un intento con GPU el 2026-08-24).
- ¿Cabe en GPU de consumo? No se espera que quepa en la GPU de un teléfono de 8 GB; no hay datos de GPUs de escritorio NVIDIA en la información disponible.
- Opciones de despliegue: CLI `litert-lm` (versiones 0.19.0 a 0.19.2 en GPU; cualquier versión reciente en CPU), binario `litert_lm_main` y `litert_lm_advanced_main` compilados para Android, y el paquete `litert-lm` de PyPI. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 9,16 tok/s en decodificación sobre CPU de Galaxy S26; no se proporcionan cifras de prefill ni de latencia en el fragmento disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4-Pro-Qwen3.5-4B-LiteRT | 4B | 4.096 | `.litertlm` int8 | Apache 2.0 | Hugging Face, 169 descargas |
| Jackrong/DeepSeek-V4-Pro-Qwen3.5-4B (original) | 4B | no disponible | bf16 (safetensors, presumiblemente) | no disponible | Hugging Face |
| Qwen3-0.6B (referencia de runtime) | 0,6B | no disponible | LiteRT-LM | no disponible | Usado por el autor solo como caso de prueba de fallo en Android |

No se dispone de datos de benchmarks de otros modelos de 4B en la información proporcionada, por lo que la comparativa de rendimiento se limita a la equivalencia entre el fichero int8 y el original bf16 en GSM8K.

## Limitaciones y advertencias

- Contexto corto: 4.096 tokens limita conversaciones largas, documentos extensos y agentes con historial amplio; seis de los ocho fallos en GSM8K se debieron a agotar el límite de tokens mientras el modelo seguía pensando.
- Modo de pensamiento por defecto: incrementa el consumo de tokens y puede producir trazas extrañas, como el sufijo `Paris.cw` al final del pensamiento en la pregunta sobre la capital de Francia, heredado del modelo original.
- Incompatibilidad con LiteRT-LM 0.20.0 en GPU: el fichero se rechaza en la creación del motor por el layout channels-first del estado de convolución corta; hay que usar 0.19.0 a 0.19.2 en GPU.
- Fallo silencioso del CLI: con versiones incompatibles, `litert-lm run` imprime "An error occurred" y sale con código 0, lo que puede ocultar errores en pipelines automatizados.
- Versiones antiguas problemáticas: LiteRT-LM 0.18.1 en GPU de Mac generó un pensamiento de 4.074 caracteres `!` sin respuesta, y las versiones anteriores a 0.19.0 devuelven tool calls como texto plano.
- Sin verificación en iPhone/iOS ni en teléfonos Mali o de 8 GB; no se espera que quepa en la GPU de un móvil de 8 GB.
- Sin capacidades de visión: el fichero solo contiene la parte de texto del checkpoint original.
- Idiomas soportados no documentados: no hay garantía de calidad multilingüe más allá del inglés de las pruebas.
- Riesgo de alucinación: no se han publicado evaluaciones de factualidad; el modelo es un destilado de 4B y su fiabilidad en dominios especializados no está medida.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar la licencia del checkpoint base Jackrong/DeepSeek-V4-Pro-Qwen3.5-4B, que no se detalla en la información disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mlboydaisuke/DeepSeek-V4-Pro-Qwen3.5-4B-LiteRT
- Fichero de pesos: https://huggingface.co/mlboydaisuke/DeepSeek-V4-Pro-Qwen3.5-4B-LiteRT/blob/main/DeepSeek-V4-Pro-Qwen3.5-4B_int8_gpu_composite_v0190.litertlm
- Registro de comprobaciones: https://huggingface.co/mlboydaisuke/DeepSeek-V4-Pro-Qwen3.5-4B-LiteRT/blob/main/checks.md
- Modelo base: https://huggingface.co/Jackrong/DeepSeek-V4-Pro-Qwen3.5-4B
- Repositorio LiteRT-LM: https://github.com/google-ai-edge/LiteRT-LM
- Commit del build Android usado: https://github.com/google-ai-edge/LiteRT-LM/commit/771b06e1a2c7f70a399a718599109facf37e38fd
- Pull request de LiteRT sobre layout de estado: https://github.com/google-ai-edge/LiteRT/pull/11565
- Issue de LiteRT-LM sobre crash en Pixel 8a: https://github.com/google-ai-edge/LiteRT-LM/issues/3986
- Herramienta uv: https://github.com/astral-sh/uv
