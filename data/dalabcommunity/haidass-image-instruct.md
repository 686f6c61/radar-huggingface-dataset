# DALabCommunity/Haidass-Image-Instruct

## Resumen

Haidass-Image-Instruct 0.2.0 es un modelo de generación de imágenes texto-a-imagen de 0,6B parámetros desarrollado por DALabCommunity. Se trata de un post-entrenamiento del checkpoint `60463` de Haidass-Image-Base-v1_0.6B_512px, realizado sobre NPUs Huawei Ascend 910B. El modelo integra un backbone DiT con flow-matching, un LoRA de escritura para texto visible en inglés y una cabeza de conteo para selección de número de objetos, junto con un codificador de texto congelado Qwen/Qwen3-0.6B.

La relevancia de esta versión 0.2.0 radica en la incorporación de soporte automático de prompts en chino: los prompts que contienen texto chino fuera de comillas se traducen localmente en CPU a inglés antes del enrutado y la generación, usando el modelo de traducción tencent/Hy-MT3-1.8B-GGUF (Q8_0) sobre llama.cpp `b12992`, mientras que el texto entrecomillado destinado a aparecer en la imagen se preserva literalmente. Los pesos de generación de imágenes y el fichero `requirements.txt` son idénticos byte a byte a la versión 0.1.0, por lo que los prompts en inglés mantienen compatibilidad total y no activan el traductor.

El modelo está pensado para generación de imágenes a 512×512 con control de conteo de objetos y renderizado de texto en inglés, y su licencia es qwen-research (etiquetada como "other"), lo que restringe su uso comercial. El repositorio ocupa 5,7 GB y se distribuye en formato safetensors para la librería diffusers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT con flow-matching (backbone), LoRA de escritura y cabeza de conteo; codificador de texto Qwen3-0.6B congelado |
| Parametros totales | 0,6B (modelo de imagen) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible para los pesos de imagen; el traductor chino usa GGUF Q8_0 |
| Idiomas soportados | en, zh |
| Licencia | other (qwen-research) |
| Formato de pesos | safetensors (dit.safetensors, vae/, writing_lora/, counting_head/) |

## Arquitectura y entrenamiento

El modelo combina un backbone DiT entrenado con flow-matching para la generación de imágenes a 512×512, un adaptador LoRA específico para el renderizado de texto visible en inglés y una cabeza de conteo que permite seleccionar el número de objetos representados. El codificador de texto es Qwen/Qwen3-0.6B, que se mantiene congelado durante la inferencia y se descarga en el primer uso. El post-entrenamiento se realizó sobre el checkpoint `60463` del modelo base Haidass-Image-Base-v1_0.6B_512px en NPUs Huawei Ascend 910B.

La innovación principal de la versión 0.2.0 es el frontend de prompts en chino (`zh_frontend/`): un pipeline local que detecta texto chino fuera de comillas, lo traduce a inglés en CPU mediante tencent/Hy-MT3-1.8B-GGUF (Q8_0, ~1,92–1,94 GB descargados en caché en el primer uso) sobre llama.cpp `b12992`, y conserva el texto entrecomillado sin traducir para que aparezca literalmente en la imagen. Los prompts en inglés omiten por completo el traductor (cero descargas adicionales, sin proceso de traducción) y producen imágenes idénticas píxel a píxel a la versión 0.1.0, según la verificación de 31/31 imágenes de comparación en CPU Windows. El modelo incluye además un modo batch con fichero `cases.json` y flags para desactivar selectivamente la cabeza de conteo (`--count-head off`), el LoRA de escritura (`--writing-lora off`), el enrutado (`--routing none`) o la traducción (`--translate off`).

## Capacidades

- Generación de imágenes texto-a-imagen a resolución 512×512 con backbone DiT y flow-matching.
- Renderizado de texto visible en inglés dentro de la imagen mediante el LoRA de escritura (por ejemplo, carteles con texto entrecomillado).
- Control de conteo de objetos mediante la cabeza de conteo dedicada (por ejemplo, "tres manzanas rojas sobre una mesa de madera").
- Soporte de prompts en inglés y en chino, con traducción automática local del chino al inglés en CPU y preservación del texto entrecomillado.
- Composición espacial, paisajes, arquitectura, interiores, retratos, animales, ilustración, productos y comida, según la galería de 48 imágenes del autor.
- API Python (`Generator`) con gestión de contexto (`with Generator(...) as model:`) y descarga diferida del codificador de texto.
- Modo batch mediante fichero `cases.json` con semillas por caso.
- Uso offline con `HF_HUB_OFFLINE=1` y rutas locales para el codificador de texto y el traductor.
- No se documentan capacidades de tool calling, agentes, visión de entrada, audio ni modo de razonamiento.

## Casos de uso

- Generación de ilustraciones para prototipado de producto: el modelo produce imágenes a 512×512 con composición espacial controlada, adecuado para maquetas rápidas de interfaces y materiales de marketing.
- Creación de carteles y rótulos con texto en inglés: el LoRA de escritura permite renderizar texto entrecomillado (por ejemplo, un cartel de enamel con "OPEN LATE") directamente en la imagen, útil para mockups de señalética y packaging.
- Generación con control de conteo: la cabeza de conteo permite solicitar un número concreto de objetos (tres manzanas, por ejemplo), útil en catálogos de producto o ilustración educativa donde el número de elementos es un requisito.
- Flujos de trabajo bilingües en chino e inglés: el frontend `zh_frontend/` traduce prompts en chino en CPU y preserva el texto entrecomillado, lo que permite a equipos con prompts en chino generar imágenes sin reescribir manualmente las descripciones.
- Generación por lotes en pipelines automatizados: el modo batch con `cases.json` y semillas fijas permite reproducir conjuntos de imágenes de forma determinista para pruebas de regresión visual o generación de datasets sintéticos.
- Despliegue en entornos con NPUs Ascend: al haberse post-entrenado y validado en Huawei Ascend 910B, encaja en infraestructuras con aceleradores Ascend donde no hay GPUs NVIDIA disponibles.
- Ejecución local en CPU para prompts en inglés: la ruta en inglés no descarga ni arranca el traductor, lo que permite generar imágenes en máquinas sin GPU para pruebas rápidas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente reporta una verificación de compatibilidad: 31/31 imágenes de comparación en inglés resultaron idénticas píxel a píxel a la versión 0.1.0 en CPU Windows, y los cuatro ficheros de pesos de generación de imágenes son byte-idénticos a 0.1.0.

## Requisitos de hardware

- El modelo de imagen tiene 0,6B parámetros y el repositorio ocupa 5,7 GB, por lo que la inferencia es ligera en comparación con modelos de imagen de mayor tamaño.
- El codificador de texto Qwen/Qwen3-0.6B se descarga en el primer uso y debe estar disponible (o precolocado para uso offline).
- Los prompts en chino requieren además el traductor tencent/Hy-MT3-1.8B-GGUF Q8_0 (~1,92–1,94 GB) y el runtime de llama.cpp `b12992`, que se ejecutan en CPU; los prompts en inglés no los necesitan.
- `--device auto` comprueba CUDA, luego NPU Ascend y finalmente CPU, por lo que el modelo puede ejecutarse en GPU NVIDIA, NPU Ascend o CPU.
- Para GPU NVIDIA debe instalarse previamente la build de PyTorch correspondiente a la versión de CUDA; para NPU Ascend, instalar en un entorno que ya tenga `torch_npu`.
- En Windows, `requirements.txt` instala la build estándar de PyTorch desde PyPI, que es la build de CPU.
- El autor no publica cifras de latencia ni throughput; no disponible.
- Opciones de despliegue documentadas: script `inference.py` con API Python (`Generator`), modo batch y uso offline; no se documentan integraciones con vLLM, TGI, Ollama ni llama.cpp para los pesos de imagen.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparaciones oficiales con otros modelos de imagen en la información proporcionada. La comparación se limita a la versión anterior del propio modelo:

| Modelo | Parametros | Contexto | Idiomas | Traduccion zh | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Haidass-Image-Instruct 0.2.0 | 0,6B | no disponible | en, zh | automatica en CPU | qwen-research (other) | Hugging Face, diffusers |
| Haidass-Image-Instruct 0.1.0 | 0,6B | no disponible | en | no | qwen-research (other) | Hugging Face, diffusers |
| Haidass-Image-Base-v1_0.6B_512px | 0,6B | no disponible | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion disponible.

## Limitaciones y advertencias

- La licencia es qwen-research (etiquetada como "other" en Hugging Face), lo que restringe el uso comercial; debe revisarse el fichero LICENSE antes de cualquier despliegue en producción.
- El modelo genera imágenes a 512×512; no se documentan resoluciones superiores.
- El renderizado de texto se limita al inglés mediante el LoRA de escritura; el texto chino entrecomillado se preserva pero no se documenta su renderizado correcto en la imagen.
- La traducción automática del chino al inglés puede introducir pérdida de matices en prompts complejos; el autor ofrece `--translate off` para pasar el chino directamente al modelo de imagen.
- El traductor chino añade una descarga de ~1,92–1,94 GB y un proceso en CPU en el primer uso; en uso offline debe precolocarse manualmente en `<model_dir>/zh-translator/` o pasarse `--translator-dir`.
- No se documentan sesgos conocidos, tasas de alucinación visual ni evaluaciones de fidelidad prompt-imagen; no disponible.
- No se documentan limitaciones de longitud de prompt ni de contexto del codificador de texto.
- El modelo se distribuye como safetensors para diffusers; no se documentan versiones GGUF ni cuantizaciones para los pesos de imagen.
- No se documentan capacidades de tool calling, agentes ni visión de entrada, por lo que no debe asumirse su disponibilidad en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DALabCommunity/Haidass-Image-Instruct
- Modelo base: https://huggingface.co/DALabCommunity/Haidass-Image-Base-v1_0.6B_512px
- Codificador de texto: https://huggingface.co/Qwen/Qwen3-0.6B
- Traductor chino: https://huggingface.co/tencent/Hy-MT3-1.8B-GGUF
- Detalles técnicos (DETAILS.md): https://huggingface.co/DALabCommunity/Haidass-Image-Instruct/blob/main/DETAILS.md
- README en chino: https://huggingface.co/DALabCommunity/Haidass-Image-Instruct/blob/main/README_zh.md
- Licencia: https://huggingface.co/DALabCommunity/Haidass-Image-Instruct/blob/main/LICENSE
