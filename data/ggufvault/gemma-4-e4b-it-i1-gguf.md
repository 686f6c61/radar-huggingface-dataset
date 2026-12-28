# ggufvault/gemma-4-E4B-it-i1-GGUF

## Resumen
`ggufvault/gemma-4-E4B-it-i1-GGUF` es un paquete de cuantizaciones GGUF del modelo multimodal `google/gemma-4-E4B-it`, publicado por el usuario ggufvault. El modelo base es un sistema de generacion de texto e imagen (`Gemma4ForConditionalGeneration`) con alrededor de 8.000 millones de parametros (7.518.069.290 en los metadatos del Hub) que acepta entradas texto-imagen y esta orientado a tareas conversacionales y de imagen-a-texto.

La relevancia de este repositorio radica en que permite ejecutar el modelo en local mediante llama.cpp, Ollama, LM Studio, Jan u Open WebUI, sin depender de infraestructura en la nube. Incluye cuantizaciones iMatrix (`IQ4_NL`, `IQ4_XS`, `IQ3_M`) y un proyector multimodal (`mmproj`) necesario para procesar imagenes.

El autor distribuye tambien cuantizaciones K-Quants estandar (`Q8_0`, `Q6_K`, `Q5_K_M`, `Q4_K_M`) en un repositorio separado, `ggufvault/gemma-4-E4B-it-GGUF`. La licencia declarada es Apache 2.0 y la plantilla de chat embebida corresponde al formato Gemma 4 Turn Format, preparada para `--jinja`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma4ForConditionalGeneration (transformers) |
| Parametros totales | 7.518.069.290 segun metadatos del Hub; 8.00B si se incluye el proyector multimodal |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS, IQ3_M (iMatrix); Q8_0, Q6_K, Q5_K_M, Q4_K_M en el repo hermano |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) con fichero mmproj para la parte visual |

Otros datos relevantes: pipeline `image-text-to-text`; plantilla de chat Gemma 4 Turn Format de 18.566 caracteres incrustada en `tokenizer.chat_template`; tokens de parada `<turn|>` y `<eos>`; valores por defecto de generacion `temperature=1.0`, `top_p=0.95`, `top_k=64`; tamano del repositorio completo 17,5 GB; descargas 7.124; likes 3; creado el 14 de diciembre de 2026 y actualizado el 28 de diciembre de 2026.

## Arquitectura y entrenamiento
El modelo base sigue la arquitectura de transformers `Gemma4ForConditionalGeneration`, es decir, un modelo multimodal que combina un tronco de lenguaje (familia Gemma 4) con un proyector visual (`mmproj` en el ecosistema llama.cpp). El repositorio es una cuantizacion, no un entrenamiento: el autor empaqueta los pesos del modelo base con su plantilla de chat y el proyector multimodal.

La cuantizacion se realizo con llama.cpp usando matrices de importancia ponderadas (iMatrix) y una estrategia de proteccion de tensores llamada `sota_protect`. El corpus de calibracion es `bartowski_v6`, descrito como un mezcla hibrida de chat, herramienta, codigo y cadena de pensamiento (Chat + Tool + Code + CoT), compuesta por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. Los parametros de calibracion indicados son `--chunks 40` y `--chunk 512`, aproximadamente 20.480 tokens. No se proporcionan detalles sobre el entrenamiento original del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO).

## Capacidades
- Generacion de texto conversacional multi-turno con la plantilla de chat Gemma 4 Turn Format.
- Comprension de imagenes (image-text-to-text) mediante el proyector`mmproj`.
- Soporte de tool calling y function calling segun la plantilla de chat incluida (el autor menciona "fixed tool-calling loops").
- Capacidad de cadena de pensamiento (CoT) segun los sesgos de calibracion.
- Ejecucion local con llama.cpp, Ollama, LM Studio, Jan y Open WebUI.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- No se documentan superficialmente capacidades de vision detalladas, audio ni idiomas distintos al de la plantilla.

## Casos de uso
- Asistente conversacional local: desplegar el GGUF IQ4_XS en Ollama o LM Studio para conversaciones multi-turno sin conexion, usando la plantilla Jinja2 incluida.
- Descripcion de imagenes en escritorio: integrar el modelo con el proyector `mmproj` en llama.cpp para generar descripciones y responder preguntas sobre capturas o fotografias.
- Agentes locales con function calling: aprovechar el soporte de tool calling de la plantilla Gemma 4 para agentes de automatizacion que invocan herramientas via JSON.
- Generacion de codigo asistida en local: usar la cuantizacion IQ4_NL para autocompletar o generar fragmentos de codigo en entornos con recursos limitados.
- Investigacion en dispositivos de borde: evaluar el rendimiento de cuantizaciones iMatrix en GPUs de consumo o CPUs sin enviar datos a un servidor.
- Analisis de documentos con imagenes: proceso de capturas o escaneos combinando texto e imagen en un pipeline de extraccion.
- Prototipado de interfaces conversacionales: conectar el modelo a Open WebUI o Jan para pruebas rapidas de producto con la API compatible de llama.cpp.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona la etiqueta `eval-results` y una seccion titulada "Calibration & Benchmarks", pero no incluye cifras numericas de MMLU, HumanEval, GSM8K u otros.

## Requisitos de hardware
- VRAM estimada: no disponible de forma exacta; el repositorio completo pesa 17,5 GB, pero el modelo en IQ4_NL/IQ4_XS requiere previsiblemente menos de 8 GB de VRAM para los pesos, mas el proyector visual.
- GPU recomendadas: no especificadas por el autor. Por tamano, encaja en RTX 4090, RTX 3090 o GPUs con 12-24 GB de VRAM; las cuantizaciones IQ3_M podrian caber en GPUs de 8 GB.
- GPU de consumo: es previsible que las cuantizaciones IQ4 y IQ3 quepan en tarjetas de consumo modernas con 8-12 GB de VRAM.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; los pesos tambien son compatibles con transformers al ser GGUF, aunque su uso principal es llama.cpp.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| `ggufvault/gemma-4-E4B-it-i1-GGUF` (este) | 8.00B | no disponible | apache-2.0 | GGUF (IQ4_NL, IQ4_XS, IQ3_M) | Cuantizacion iMatrix con mmproj |
| `ggufvault/gemma-4-E4B-it-GGUF` | 8.00B | no disponible | apache-2.0 | GGUF (Q8_0, Q6_K, Q5_K_M, Q4_K_M) | Cuantizacion K-Quant estandar del mismo autor |
| `google/gemma-4-E4B-it` | 8.00B aprox. | no disponible | apache-2.0 | safetensors | Modelo base original en transformers |
| `google/gemma-4-E4B` | no disponible | no disponible | apache-2.0 | no disponible | Modelo base pre-entrenado |

## Limitaciones y advertencias
- Al ser una cuantizacion iMatrix de baja precision (IQ3_M / IQ4_XS), puede haber perdida de calidad frente a los pesos originales en tareas sensibles a precision numerica.
- El modelo puede alucinar contenido en tareas de vision o texto, especialmente con cuantizaciones agresivas.
- No se documentan sesgos conocidos ni idiomas soportados en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar los terminos del modelo base `google/gemma-4-E4B-it` en su ficha original.
- El proyector visual (`mmproj`) debe cargarse correctamente para que funcione la parte multimodal; sin el, el modelo actua solo como modelo de texto.
- El tamano del repositorio (17,5 GB) incluye todas las cuantizaciones; descargar solo los ficheros necesarios para el despliegue.
- La plantilla de chat debe aplicarse con `--jinja` para respetar el formato de turnos y los tokens de parada.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/ggufvault/gemma-4-E4B-it-i1-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Repositorio hermano con K-Quants: https://huggingface.co/ggufvault/gemma-4-E4B-it-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
