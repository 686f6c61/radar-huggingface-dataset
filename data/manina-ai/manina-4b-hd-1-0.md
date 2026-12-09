# manina-ai/Manina-4B-HD-1.0

## Resumen

Manina-4B-HD-1.0 es un modelo de visión-lenguaje de 4.660 millones de parámetros (4,66 B) especializado en *GUI grounding*: localizar elementos de interfaz (botones, iconos, campos de texto) sobre capturas de pantalla en crudo, tanto de móvil como de escritorio y web. Lo desarrolla manina-ai como un ajuste fino del modelo base Qwen/Qwen3.5-4B, y su tesis central es resolver la localización en un **único paso hacia delante** en lugar de generar dígitos de coordenadas token a token.

La innovación clave es una cabeza de lectura espacial externa (`manina_locator`, distribuida como `locator.safetensors`) que predice directamente la presencia del objetivo, una caja delimitadora normalizada `[x1, y1, x2, y2]`, un punto de clic `(x, y)` y una puntuación de calidad de localización, operando sobre un presupuesto visual máximo de **1.280 tokens** (32×32 px por token visual fusionado, sin recortes ni zoom iterativo).

Es relevante ahora porque demuestra que un modelo de 4 B puede superar a modelos de 8 B en la tarea de grounding móvil (96,81 % en ScreenSpot-v2 mobile frente al 96,6 % de UI-Venus-1.5-8B), lo que abarata el despliegue de agentes de interfaz en dispositivos y entornos con recursos limitados. La versión 1.0 se mantiene con la cabeza congelada por reproducibilidad del paper asociado (arXiv:2612.00985); para uso con `llama.cpp`/GGUF el autor redirige a la 1.1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer visión-lenguaje (base Qwen3.5-4B) con cabeza de lectura espacial externa `manina_locator` |
| Parametros totales | 4.659.865.088 (4,66 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (presupuesto visual máximo de 1.280 tokens visuales) |
| Tipos de cuantizacion | no disponible para esta versión; el autor remite a Manina-4B-HD-1.1-GGUF para cuantizaciones GGUF |
| Idiomas soportados | no disponible como listado formal; evaluado en inglés y chino simplificado |
| Licencia | manina-research-1.0 (etiqueta `license: other`) |
| Formato de pesos | safetensors (transformers); incluye `locator.safetensors` |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un transformer visión-lenguaje, y le añade una cabeza de lectura espacial ligera (`manina_locator`) que se ejecuta sobre las representaciones visuales fusionadas. En lugar de decodificar las coordenadas como texto, la cabeza emite directamente cuatro valores de caja normalizada, un punto de clic y una confianza de localización. El presupuesto visual está fijado en 1.280 tokens, con una resolución efectiva de 32×32 px por token visual fusionado, y el pipeline es de un solo paso, sin recortes de zoom ni ensembles en tiempo de test.

El autor declara entrenamiento con **cero capturas de pantalla, registros o trazas de interacción de usuarios finales**, y un aislamiento estricto respecto a las imágenes de evaluación de ScreenSpot-v2. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. La innovación técnica destacable es precisamente el *readout* espacial de una pasada, que evita la generación autorregresiva de coordenadas y el coste de múltiples pasos de zoom.

## Capacidades

- Localización de elementos de interfaz (*GUI grounding*) en una sola pasada sobre capturas de móvil, escritorio y web.
- Predicción de caja delimitadora normalizada `[x1, y1, x2, y2]`, punto de clic `(x, y)` y confianza de localización.
- Detección de presencia del objetivo (si el elemento solicitado existe o no en la pantalla).
- Grounding bilingüe: mantiene más del 93 % de acierto en una pasada tanto en inglés (92,6 %+) como en chino simplificado denso (93,9 %+) en interfaces reales de teléfono.
- Rendimiento específicamente alto en iconos móviles sin etiqueta textual (93,36 %) y en texto móvil (99,31 %).
- Orientado a agentes móviles y *computer use*: la salida de punto de clic está pensada para accionar directamente la interfaz.
- Integración sencilla vía `transformers` con el wrapper `manina_hd.py` (~139 líneas, dependencias: `torch`, `transformers`, `safetensors`, `Pillow`).
- No se documentan en la información disponible capacidades de tool calling, agentes multi-paso, audio ni modo de razonamiento explícito.

## Casos de uso

- **Automatización de pruebas de interfaz móvil**: dado un selector en lenguaje natural ("botón compartir en la barra superior"), el modelo devuelve el punto de clic sobre la captura, lo que permite generar scripts de test end-to-end sin localizadores frágiles basados en el árbol de accesibilidad.
- **Agentes de teléfono en local**: con 4,66 B y un presupuesto visual de 1.280 tokens, encaja en el flujo de un agente que captura pantalla y decide el siguiente toque; el repositorio enlaza un ejemplo de agente sobre iPhone/ESP32.
- **Asistencia a usuarios en aplicaciones densas**: en super-apps con chino simplificado e inglés mezclados, el modelo mantiene más del 93 % de acierto en una pasada, útil para guiar a un usuario paso a paso sobre su propia pantalla.
- **RPA de escritorio y web**: con el 94,91 % en escritorio y el 90,62 % en web de ScreenSpot-v2, sirve para automatizar formularios y flujos internos donde los selectores DOM no están disponibles o cambian con frecuencia.
- **Verificación visual en CI**: la confianza de localización permite descartar predicciones dudosas y marcar regresiones de UI cuando un elemento deja de localizarse con fiabilidad.
- **Etiquetado y anotación de datasets de UI**: el modelo puede preanotar cajas y puntos de clic sobre capturas para que anotadores humanos solo revisen, acelerando la construcción de corpus de grounding.
- **Demostración interactiva de bajo coste**: el Space ZeroGPU del autor reporta verificación en navegador en torno a 300 ms, adecuado para prototipos y demos públicas.

## Benchmarks y rendimiento

Evaluación single-pass, greedy, sin recortes ni ensembles, sobre ScreenSpot-v2:

| Modelo | Params | Tokens vis. máx. | Texto móvil (290) | Icono móvil (211) | Total móvil (501) | Escritorio (334) | Web (437) | Total (1.272) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| GUI-Owl-1.5-4B | 4B | — | — | — | 94,3 % | — | — | — |
| UI-Venus-1.5-2B | 2B | — | — | — | 95,4 % | — | — | — |
| UI-Venus-1.5-8B | 8B | — | — | — | 96,6 % | — | — | — |
| Qwen/Qwen3.5-4B (`computer_use`, presupuesto igualado) | 4B | 1.280 | 99,31 % | 89,57 % | 95,21 % (477) | 93,41 % | 90,39 % | 93,08 % (1.184) |
| Qwen/Qwen3.5-4B (`computer_use`, 3,1× presupuesto) | 4B | 4.000 | 99,31 % | 88,15 % | 94,61 % (474) | 94,01 % | 91,53 % | 93,40 % (1.188) |
| **Manina-4B-HD-1.0** (`support_kl`) | 4B | 1.280 | 99,31 % | 93,36 % | **96,81 % (485)** | 94,91 % (317) | 90,62 % (396) | 94,18 % (1.198) |
| **Manina-4B-HD-1.0** (`support_kl_iou`) | 4B | 1.280 | 99,31 % | 92,89 % | 96,61 % (484) | **95,21 % (318)** | 91,08 % (398) | **94,34 % (1.200)** |

Datos adicionales declarados por el autor: tercer puesto en el leaderboard público iOSWorld (solo visión), y reducción del 36,4 % en la tasa de error de iconos móviles respecto a Qwen/Qwen3.5-4B con el mismo presupuesto visual. Las predicciones ítem a ítem están incluidas en el repositorio (`screenspot_v2_predictions.jsonl`, `.eval_results/screenspot_v2.yaml`).

## Requisitos de hardware

- **VRAM estimada**: los pesos en safetensors ocupan unos 9,4 GB en el repositorio, lo que corresponde a pesos en bf16/fp16 para 4,66 B de parámetros; en fp16 se necesita del orden de 9-10 GB de VRAM solo para pesos, más el estado de activación y el procesador visual.
- **GPU recomendadas**: A100 40 GB, H100 o L40S para despliegue concurrente y lotes; una RTX 4090 (24 GB) o RTX 3090 (24 GB) cubre inferencia en fp16 de una sola petición con margen.
- **GPU de consumo**: cabe en tarjetas de 16 GB (RTX 4080, RTX 4060 Ti 16 GB) en fp16 con margen ajustado; en 12 GB requeriría cuantización, que esta versión 1.0 no ofrece de forma nativa.
- **Despliegue**: la vía soportada es `transformers` con el wrapper `manina_hd.py`. Esta versión **no** es compatible directamente con `convert_hf_to_gguf.py` ni, por tanto, con `llama.cpp`, LM Studio u Ollama; el autor remite a Manina-4B-HD-1.1 y a Manina-4B-HD-1.1-GGUF para esos entornos.
- **Latencia**: el autor reporta verificación en navegador en torno a 300 ms por localización sobre su Space ZeroGPU. No se publican cifras de throughput por GPU en la información disponible.

## Comparativa con modelos similares

| Modelo | Params | Enfoque | ScreenSpot-v2 móvil | ScreenSpot-v2 total | Licencia | Disponibilidad |
|---|---:|---|---:|---:|---|---|
| **Manina-4B-HD-1.0** | 4,66 B | Cabeza espacial, 1 pasada, 1.280 tokens vis. | 96,81 % | 94,18 % (94,34 % con `support_kl_iou`) | manina-research-1.0 | Hugging Face, safetensors |
| UI-Venus-1.5-8B | 8 B | Grounding GUI generativo | 96,6 % | no disponible | no disponible | Hugging Face |
| UI-Venus-1.5-2B | 2 B | Grounding GUI generativo | 95,4 % | no disponible | no disponible | Hugging Face |
| GUI-Owl-1.5-4B | 4 B | Grounding GUI generativo | 94,3 % | no disponible | no disponible | Hugging Face |
| Qwen/Qwen3.5-4B (`computer_use`) | 4 B | Modelo base con prompt de computer use | 95,21 % (1.280 tok) | 93,08 % (1.280 tok) | según Qwen | Hugging Face |

La ventaja de Manina es de eficiencia: iguala o supera a un modelo del doble de tamaño con un presupuesto visual cuatro veces menor que el usado por el base en la configuración de 4.000 tokens. El coste es una arquitectura de salida propietaria (cabeza externa) que limita la portabilidad a ecosistemas GGUF en esta versión.

## Limitaciones y advertencias

- **Compatibilidad restringida**: la decodificación de coordenadas depende exclusivamente de `locator.safetensors`; no es convertible con `convert_hf_to_gguf.py` ni usable directamente en `llama.cpp`, LM Studio u Ollama. Para esos entornos hay que migrar a la 1.1.
- **Licencia no comercial por defecto**: la licencia `manina-research-1.0` está etiquetada como `other`; es necesario revisar `LICENSE` antes de cualquier uso comercial. Existe una API comercial aparte (Manina Lite, 640 tokens) ofrecida por el autor.
- **Idiomas**: no hay listado formal de idiomas soportados; la evidencia empírica se limita a inglés y chino simplificado. El rendimiento en otras lenguas no está documentado.
- **Tarea acotada**: el modelo está especializado en grounding de un solo objetivo por captura; no se documentan capacidades de razonamiento multi-paso, tool calling ni diálogo general, por lo que no debe usarse como sustituto de un VLM de propósito general.
- **Riesgo de alucinación de objetivo**: al predecir presencia y caja en una sola pasada, una confianza mal calibrada puede producir clics sobre elementos inexistentes; conviene umbralizar `pred.confidence` en producción.
- **Sesgos**: no se documenta ningún análisis de sesgo demográfico, cultural o de diseño de interfaz en la información disponible.
- **Contexto**: la longitud de contexto textual no está publicada; el presupuesto visual está limitado a 1.280 tokens, lo que puede penalizar interfaces con elementos muy pequeños o densos.
- **Reproducibilidad frente a mantenimiento**: la cabeza se mantiene congelada en la 1.0 por fidelidad al paper, lo que implica que las mejoras de compatibilidad llegan solo en versiones posteriores.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/manina-ai/Manina-4B-HD-1.0
- Paper: https://arxiv.org/abs/2612.00985
- Demo interactiva (Space): https://huggingface.co/spaces/henryht11111/Manina-4B-HD-1.0-Demo
- Repositorio del agente móvil (ESP32/iPhone): https://github.com/onehumanbeing/esp32-iphone-agent
- API comercial Manina Lite: https://manina.ai/llm
- Versión con soporte GGUF: https://huggingface.co/manina-ai/Manina-4B-HD-1.1
- Pesos GGUF oficiales: https://huggingface.co/manina-ai/Manina-4B-HD-1.1-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
