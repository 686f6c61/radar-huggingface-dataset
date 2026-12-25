# adirik/prism-flux2-klein-4B

## Resumen

PRISM-Flux (repo `adirik/prism-flux2-klein-4B`) es una adaptación de código abierto del framework PRISM (*A Unified Framework for Photorealistic Reconstruction and Intrinsic Scene Modeling*, arXiv:2504.14219), construida sobre el modelo base `black-forest-labs/FLUX.2-klein-base-4B`. Lo publica la investigadora Alara Dirik y propone un único modelo generativo de 4.000 millones de parámetros capaz de manejar de forma conjunta siete modalidades alineadas a nivel de píxel: RGB, albedo, normales, profundidad, irradiancia, rugosidad y metallic.

El problema que resuelve es la descomposición intrínseca y el renderizado inverso de escenas: en lugar de encadenar modelos separados para estimar mapas PBR, este modelo unifica en un solo DiT de flujo rectificado las tareas de texto a RGBX, RGB a X (descomposición), X a RGB (renderizado directo), relighting y edición enmascarada. Es relevante ahora porque los pipelines de gráficos 3D, videojuegos y edición de imagen necesitan mapas PBR coherentes y alineados; unificar todo en un modelo de 4B con licencia Apache 2.0 simplifica el despliegue y evita la inconsistencia entre estimadores independientes.

El modelo se distribuye en formato safetensors con un repositorio de 16,0 GB, se integra con la librería DiffSynth y expone un pipeline `Flux2PRISMPipeline` en Python. La información disponible no incluye datos sobre idiomas soportados ni métricas de benchmark.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (Diffusion Transformer) de flujo rectificado, 4B |
| Parametros totales | 4B (según nombre del modelo y base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

PRISM-Flux es un DiT de flujo rectificado de 4B parámetros heredado de `FLUX.2-klein-base-4B`, que aporta el VAE base, el codificador de texto Qwen3-4B, el tokenizador y la arquitectura del DiT. La adaptación añade la capacidad de generar y condicionar sobre siete modalidades alineadas a píxel (RGB, albedo, normal, depth, irradiance, roughness, metallic), de modo que un único modelo cubre texto→RGBX, RGB→X, X→RGB, relighting y edición local con máscaras espaciales.

El runtime de inferencia está adaptado de DiffSynth-Studio. La información disponible no detalla el número de tokens de entrenamiento, la composición del dataset ni si se empleó RLHF, DPO u otras técnicas de alineación; tampoco se especifican innovaciones técnicas adicionales como decodificación especulativa o atención lineal. El uso de `cond_cfg_scale` en el pipeline indica que el modelo aplica CFG tanto a la condición de texto como a las imágenes de condicionamiento intrínseco en modo X→RGB.

## Capacidades

- Generación de imágenes fotorrealistas a partir de texto (modo texto→RGBX), produciendo RGB y los seis mapas intrínsecos alineados.
- Descomposición intrínseca de cualquier fotografía RGB en albedo, normales, profundidad, irradiancia, rugosidad y metallic (RGB→X).
- Renderizado directo (X→RGB) a partir de un subconjunto arbitrario de mapas intrínsecos con un prompt de iluminación opcional.
- Relighting: descomponer RGB→X, eliminar o sustituir el mapa de irradiancia y volver a renderizar bajo una nueva iluminación.
- Edición local enmascarada con consistencia RGBX usando máscaras espaciales arbitrarias.
- Condicionamiento de texto mediante el codificador Qwen3-4B.
- Salida multi-modalidad alineada a píxel, adecuada para pipelines PBR.
- No se indican capacidades de tool calling, agentes, visión general, audio ni soporte multilingüe declarado.

## Casos de uso

- Pipeline de texturizado PBR para videojuegos: dado un concepto en texto, el modelo genera un material con albedo, normal, roughness y metallic alineados, listo para importar en motores como Unreal o Unity sin estimadores separados.
- Edición de producto y catálogo: a partir de una foto de un objeto, se descompone RGB→X, se sustituye la irradiancia y se re-renderiza con una nueva iluminación coherente, evitando el coste de un renderizado 3D.
- Generación de normales y profundidad para posproceso 2D: RGB→X produce mapas de normales y profundidad que alimentan shaders de relieve o efectos de reiluminación en postproducción.
- Edición local con máscaras: la modalidad de edición enmascarada permite sustituir un objeto o región manteniendo la coherencia entre RGB y los seis mapas intrínsecos, útil en retoque publicitario.
- Investigación en reconstrucción intrínseca: diT y renderizado exponen el modelo como banco de pruebas para estudiar la coherencia multimodal y la descomposición de escenas, reproducible con Apache 2.0.
- Prototipado de renderizado basado en imagen: en X→RGB se pueden combinar mapas parciales (por ejemplo, albedo + normal + depth) y un prompt de iluminación para obtener una imagen fotorrealista, útil en herramientas de composición (set extensions).
- Previsualización de escenas en arquitectura e interiorismo: texto→RGBX a 688×512 permite iterar rápidamente sobre composiciones antes de un renderizado 3D definitivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el pipeline de ejemplo usa `torch_dtype=torch.bfloat16`; el repositorio pesa 16,0 GB. No se indica la VRAM exacta para inferencia.
- GPU recomendadas: no disponible en la información; se sugiere hardware con suficiente memoria para un 4B en bfloat16 más el VAE y el codificador Qwen3-4B.
- Cabe en GPU de consumo: no disponible (no se aporta la cifra de VRAM por componente).
- Opciones de despliegue: DiffSynth (`Flux2PRISMPipeline`), CLI `inference.py` y demo Gradio `app.py` del repo de GitHub; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible; los ejemplos usan 30 pasos de inferencia y `cfg_scale` de 1,0 a 4,0.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| adirik/prism-flux2-klein-4B | 4B | no disponible | no disponible | Apache 2.0 | HF + GitHub (alaradirik/prism-flux) |
| black-forest-labs/FLUX.2-klein-base-4B | 4B | no disponible | no disponible | Apache 2.0 | HF |
| Estimadores intrínsecos: no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa directa con alternativas equivalentes de descomposición intrínseca unificada no está disponible en la información proporcionada.

## Limitaciones y advertencias

- No hay datos publicados de idiomas soportados; el codificador de texto es Qwen3-4B, pero el soporte multilingüe no se documenta.
- Riesgo de alucinación en los mapas intrínsecos: el modelo genera mapas estimados por difusión, no medidos, y puede producir normales o roughness inconsistentes en regiones complejas.
- La longitud de contexto y los límites del codificador de texto no se especifican; se desconoce el máximo de tokens del prompt.
- El modelo requiere `requirements.txt` del repositorio GitHub `alaradirik/prism-flux` y la librería `diffsynth`; la dependencia de DiffSynth-Studio limita la portabilidad frente a runtimes estándar de difusión.
- Aunque la licencia es Apache 2.0, los derechos de uso comercial deben atenerse a las condiciones de `FLUX.2-klein-base-4B` y de las dependencias (DiffSynth-Studio, Apache 2.0).
- No se confirma cuantización ni despliegue en consumer GPU; el tamaño del repo (16,0 GB) implica una descarga considerable.
- El modelo se publica con 0 descargas y 2 likes en el momento de la consulta; es un lanzamiento reciente (diciembre de 2026) sin validación comunitaria extensa.

## Enlaces

- Hugging Face: https://huggingface.co/adirik/prism-flux2-klein-4B
- Repositorio GitHub: https://github.com/alaradirik/prism-flux
- Modelo base: https://huggingface.co/black-forest-labs/FLUX.2-klein-base-4B
- Paper PRISM: https://arxiv.org/abs/2504.14219
- DiffSynth-Studio: https://github.com/modelscope/DiffSynth-Studio
- Semantic Scholar: https://api.semanticscholar.org/CorpusID:277955224
