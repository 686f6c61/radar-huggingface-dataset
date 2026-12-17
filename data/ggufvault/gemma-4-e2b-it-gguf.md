# ggufvault/gemma-4-E2B-it-GGUF

## Resumen

`ggufvault/gemma-4-E2B-it-GGUF` es la versión cuantizada en formato GGUF del modelo multimodal `google/gemma-4-E2B-it`, publicada por el usuario ggufvault. El modelo base pertenece a la familia Gemma 4 de Google y se distribuye bajo arquitectura `Gemma4ForConditionalGeneration`, con capacidad de entrada imagen-texto (pipeline `image-text-to-text`). Esta ficha describe la variante cuantizada, orientada a despliegue local en runtimes compatibles con llama.cpp.

La relevancia de esta publicación radica en que ofrece cuantizaciones estáticas K-Quants (`Q8_0`, `Q6_K`, `Q5_K_M`, `Q4_K_M`) listas para su uso en Ollama, llama.cpp, LM Studio, Jan y Open WebUI, además de un archivo de proyección multimodal (`mmproj`) para el procesamiento de imágenes. El repositorio ocupa 17,9 GB e incluye la plantilla de chat Jinja2 original del modelo base.

Los metadatos del Hub indican 4.647.450.147 parámetros de pesos, mientras que la model card declara 5,12B de parámetros totales; esta discrepancia se documenta tal cual aparece en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma4ForConditionalGeneration (multimodal, imagen-texto) |
| Parametros totales | 4.647.450.147 segun metadatos del Hub; 5,12B segun la model card |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (estaticas K-Quants); variantes iQuant (IQ4_NL, IQ4_XS, IQ3_M) en repositorio separado |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con archivo mmproj para vision) |

## Arquitectura y entrenamiento

El modelo base emplea la arquitectura `Gemma4ForConditionalGeneration`, una arquitectura multimodal de tipo imagen-texto que combina un componente de lenguaje con un codificador visual y una proyección multimodal (`mmproj`). No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo base.

La cuantización se realizó con llama.cpp mediante cuantizaciones estáticas K-Quants. El corpus de calibración empleado fue `bartowski_v6` (GGUFVault v6 Hybrid), con una mezcla estratificada de chat multi-turno, tool calling, razonamiento matemático (gsm8k) e instrucciones de código Python (python_code_instructions_18k_alpaca), además de `OpenHermes-2.5`. Los parámetros de calibración fueron `--chunks 40` y `--chunk 512`, lo que equivale a unos 20.480 tokens de calibración.

## Capacidades

- Generación de texto y conversación multi-turno mediante la plantilla de chat Gemma 4 Turn Format.
- Procesamiento de imágenes en entrada (pipeline `image-text-to-text`) mediante el archivo `mmproj`.
- Soporte de tool calling y function calling, con plantilla Jinja2 específica para bucles de herramientas.
- Razonamiento de tipo cadena de pensamiento (el corpus de calibración incluye datos CoT).
- Capacidad de matemáticas y código, según la composición del corpus de calibración.
- Compatibilidad con endpoints (tag `endpoints_compatible`).

## Casos de uso

- Asistente multimodal local: el modelo puede recibir una imagen junto con una pregunta en texto y responder de forma conversacional, ejecutándose en local con Ollama o LM Studio gracias a la cuantización GGUF y al archivo mmproj.
- Atención al cliente automatizada: la plantilla de chat soporta conversaciones multi-turno con system prompt y tool calling, lo que permite integrar el modelo en flujos de soporte con llamadas a funciones.
- Generación de código en pipelines locales: el corpus de calibración incluye instrucciones de código Python, lo que lo hace adecuado para asistencia de código en entornos sin conexión.
- Razonamiento matemático asistido: los datos de calibración incluyen gsm8k, lo que orienta el uso del modelo hacia problemas aritméticos de varios pasos.
- Agentes con llamadas a herramientas: la plantilla Jinja2 incluye lógica para formatear parámetros de funciones, lo que facilita la integración en agentes que ejecutan herramientas externas.
- Prototipado y evaluación en estación de trabajo: al ofrecer cuatro niveles de cuantización (Q4_K_M a Q8_0), permite ajustar el equilibrio entre calidad y consumo de memoria en equipos de desarrollo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona el tag `eval-results`, pero no incluye tablas ni cifras concretas de evaluación.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio ocupa 17,9 GB en total con las cuatro cuantizaciones, por lo que cada archivo individual será sustancialmente menor.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; el tamaño de las cuantizaciones Q4_K_M y Q5_K_M permite inferir que podrían caber en GPU de consumo de gama alta, pero no hay datos confirmados en la información proporcionada.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la información proporcionada. Como referencia, el propio modelo base `google/gemma-4-E2B-it` es la alternativa no cuantizada directa, y `ggufvault/gemma-4-E2B-it-i1-GGUF` ofrece cuantizaciones iQuant del mismo modelo.

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| ggufvault/gemma-4-E2B-it-GGUF | 4,65B (Hub) / 5,12B (card) | no disponible | Apache 2.0 | GGUF K-Quants |
| google/gemma-4-E2B-it | no disponible | no disponible | Apache 2.0 | safetensors (base) |
| ggufvault/gemma-4-E2B-it-i1-GGUF | no disponible | no disponible | Apache 2.0 | GGUF iQuant |

## Limitaciones y advertencias

- La model card no detalla sesgos conocidos ni tasas de alucinación del modelo base.
- No se especifican los idiomas soportados, por lo que el rendimiento multilingüe no está documentado.
- La longitud de contexto no está indicada en la información disponible.
- La cuantización introduce pérdida de precisión respecto al modelo original; las cuantizaciones de menor bits (Q4_K_M) pueden degradar tareas sensibles como matemáticas o código.
- Existe una discrepancia entre el número de parámetros de los metadatos del Hub (4,65B) y el declarado en la model card (5,12B).
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base `google/gemma-4-E2B-it`.
- El repositorio incluye la plantilla de chat Jinja2; su uso correcto requiere `--jinja` en el runtime.

## Enlaces

- Hugging Face: https://huggingface.co/ggufvault/gemma-4-E2B-it-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Linaje upstream: https://huggingface.co/google/gemma-4-E2B
- Variante iQuant: https://huggingface.co/ggufvault/gemma-4-E2B-it-i1-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
