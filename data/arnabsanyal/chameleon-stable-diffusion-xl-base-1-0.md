# arnabsanyal/Chameleon-stable-diffusion-xl-base-1.0

## Resumen

Chameleon-stable-diffusion-xl-base-1.0 es un conjunto de artefactos de calibración de cuantización post-entrenamiento (PTQ) para el modelo de difusión Stability Diffusion XL base 1.0 de Stability AI, publicados por Arnab Sanyal (junto con Sandeep Chinchali) como material reproducible del paper *Chameleon: Dynamic Format Adapter for Efficient Diffusion* (ICLR 2027). El repositorio no contiene pesos nuevos: incluye ficheros JSON que registran las decisiones de calibración para configuraciones W8A8 y W4A8, de modo que el checkpoint público de SDXL 1.0 se cuantiza en tiempo de carga sin recalibrar.

El método Chameleon fija el ancho de bits y elige el formato numérico por canal y por capa: en pesos se selecciona formato por canal de salida según error L1 (INT8, MXINT8, INT4, NF4, FP4, MXFP4, entre otros) y en activaciones se elige formato por capa y por cubo de timestep. El objetivo es reducir el coste de inferencia de un modelo de difusión de 1024×1024 manteniendo e incluso superando la fidelidad del FP16 en FID (13,98 en W4A8 frente a 16,16 en FP16, según la Tabla 1 del paper).

Es relevante porque propone una ruta alternativa basada en formato dinámico en lugar de reducir bits, y porque publica la tabla de búsqueda de activaciones para que la reproducibilidad no dependa de un pase de calibración adicional. Los artefactos ocupan 0,1 GB y se distribuyen bajo licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusión latente basada en UNet (modelo base stable-diffusion-xl-base-1.0), con cuantización post-entrenamiento dinámica de formatos |
| Parametros totales | No disponible de forma explícita en la model card; el artefacto publicado no contiene pesos, solo tablas de calibración |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de generación de imagen; no aplica una ventana de contexto textual) |
| Tipos de cuantizacion | W8A8 y W4A8; pesos en MXINT8, INT8-asym, MXFP4, MXINT4, NF4, INT4-asym y FP16 (7,6 % en W4A8); activaciones en INT8-asym, FP8 E4M3, FP8 E5M2 y MXFP8 |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT (los artefactos); el checkpoint base SDXL 1.0 mantiene su propia licencia |
| Formato de pesos | JSON de calibración (no contiene pesos); el modelo se cuantiza al cargar el checkpoint SDXL base |

## Arquitectura y entrenamiento

El modelo base es Stable Diffusion XL 1.0, un modelo de difusión latente con UNet. Chameleon aplica cuantización post-entrenamiento sobre 372 capas convolucionales y lineales; las proyecciones de atención Q/K/V y las convoluciones de stem y head permanecen en FP16. Para cada canal de salida de peso se mide el error L1 con el formato reconstruido y se elige entre INT8-sym, INT8-asym o MXINT8 a 8 bits, y entre INT4-sym, INT4-asym, NF4, FP4 E2M1, MXINT4 o MXFP4 a 4 bits; los canales que no alcanzan 20 dB de SNR con ningún formato 4 bits permanecen en FP16. Las activaciones se asignan por capa y por cubo de timestep (10 cubos) entre INT8-asym, FP8 E4M3 y FP8 E5M2 según curtosis y relación señal-ruido de difusión; las conexiones skip usan MXFP8.

La calibración usó 128 muestras, 10 cubos de timestep y un SNR mínimo de 20 dB. Sobre los 994.880 canales de salida de las 372 capas: en W8A8 casi todos son MXINT8 salvo un canal (INT8-asym); en W4A8 predominan MXFP4 (88,2 %), MXINT4 (3,9 %), NF4 (0,3 %), INT4-asym (5 canales) y FP16 (7,6 %). En activaciones, de 3.720 entradas (capa, cubo), 2.266 usan FP8 E5M2, 1.240 FP8 E4M3, 124 INT8-asym y las 90 de las nueve capas skip usan MXFP8. Los artefactos actuales se regeneraron con el código liberado; la versión W4A8 se sustituyó el 2026-12-20 para pasar de ordenar por error cuadrático a error L1, mejorando FID de 14,43 a 13,98 y CLIP de 26,64 a 26,66.

## Capacidades

- Generación de imagen a partir de texto (text-to-image) a 1024×1024 y 50 pasos de inferencia con CFG 7,5 en la configuración evaluada.
- Cuantización dinámica de formatos en tiempo de carga: no requiere guardar un checkpoint cuantizado.
- Selector de formato por canal de peso (8 y 4 bits) y por cubo de timestep en activaciones.
- Búsqueda de tablas de activaciones precomputada, lo que elimina la necesidad de un pase de calibración en W4A8.
- Compatible con el pipeline de SDXL 1.0 y con guías/scripts suministrados en el repo de código.
- Idiomas: instrucciones y captions en inglés.
- No dispone de capacidades de razonamiento, código, tool calling, agentes, visión ni audio; es un modelo puramente de difusión de imagen.

## Casos de uso

- **Despliegue de SDXL en GPUs de 16 GB o menos**: cargar el checkpoint base y aplicar la tabla W4A8 reduce la huella de pesos aproximadamente a 4 bits por parámetro, permitiendo inferencia local en tarjetas donde FP16 no entra.
- **Reproducción de experimentos de PTQ**: los JSON de calibración permiten reproducir las filas de la Tabla 1 del paper (FID y CLIP sobre COCO-2014 val) sin recalibrar, útil como baseline en investigación.
- **Generación de datasets sintéticos a bajo coste**: el modelo W4A8 produce imágenes con FID 13,98/CLIP 26,66 frente a FP16 (16,16/26,88), adecuado cuando el coste por imagen manda sobre la fidelidad máxima.
- **Servicio de text-to-image en producción con presupuesto de VRAM**: elegir W8A8 (FID 14,23) como compromiso entre fidelidad y memoria para APIs internas de generación de imágenes.
- **Investigación en formatos de cuantización de difusión**: estudiar la distribución de formatos por canal y por timestep (MXFP4, MXINT4, NF4, FP8) que el repo documenta.
- **Integración en pipelines de evaluación de difusión**: usar los scripts del repo (`chameleon_generation.py`) para lanzar evaluaciones de 24.576 imágenes contra COCO val con los parámetros del paper.
- **Prototipado educativo**: analizar cómo la asignación por kurtosis y SNR de activaciones por cubo de timestep incide en el error de reconstrucción del UNet.

## Benchmarks y rendimiento

50 pasos, CFG 7,5, 1024×1024. clean-FID contra COCO-2014 val y CLIP score contra los captions de generación, sobre 24.576 imágenes por fila.

| Método | Bits | FID ↓ | CLIP ↑ |
|---|---|---:|---:|
| FP16 | W16A16 | 16,16 | 26,88 |
| Q-Diffusion | W8A8 | 14,70 | 26,77 |
| PTQ4DM | W8A8 | 14,65 | 26,68 |
| Chameleon | W8A8 | 14,23 | 26,70 |
| Q-Diffusion | W4A8 | 21,41 | 26,27 |
| PTQ4DM | W4A8 | 21,82 | 26,21 |
| Chameleon | W4A8 | 13,98 | 26,66 |

Los resultados están reproducidos desde el código con los ajustes de la Tabla 1 (128 muestras de calibración, 10 cubos de timestep, SNR mínimo 20 dB). Según el autor, las imágenes no son byte a byte idénticas a las de la Tabla 1 pero muestran las mismas escenas. Las imágenes W8A8, W4A8 y FP16 están en el dataset `arnabsanyal/chameleon-coco-samples`.

## Requisitos de hardware

- No se detallan requisitos de VRAM en la información disponible. El checkpoint base SDXL 1.0 en FP16 ocupa aproximadamente el peso de ~3,5 B de parámetros del UNet (estimación del modelo base, no declarada por el autor).
- No se recomiendan GPU concretas en la model card. En la generación de la Tabla 1 se mencionan A5000 para las 24.576 imágenes.
- Compatibilidad con GPU consumer: no confirmada por el autor.
- Despliegue: no se documenta soporte específico de vLLM, llama.cpp, Ollama o TGI (modelo de difusión); el uso previsto es el script `src/sdxl-chameleon/generation/chameleon_generation.py` del repo de código.
- Latencia y throughput: no disponibles en la información proporcionada; solo se indica el hardware usado (A5000) para generar 24.576 imágenes por fila.

## Comparativa con modelos similares

| Modelo | Bits | FID ↓ | CLIP ↑ | Licencia |
|---|---|---:|---:|---|
| Chameleon SDXL (este repo) | W8A8 | 14,23 | 26,70 | MIT (artefactos); base SDXL con su licencia |
| Chameleon SDXL (este repo) | W4A8 | 13,98 | 26,66 | Igual que arriba |
| Q-Diffusion | W8A8 | 14,70 | 26,77 | No disponible |
| Q-Diffusion | W4A8 | 21,41 | 26,27 | No disponible |
| PTQ4DM | W8A8 | 14,65 | 26,68 | No disponible |
| PTQ4DM | W4A8 | 21,82 | 26,21 | No disponible |
| SDXL 1.0 FP16 (referencia) | W16A16 | 16,16 | 26,88 | Licencia de Stability AI (no disponible en esta información) |

Chameleon mejora el FID frente a Q-Diffusion y PTQ4DM en ambos anchos (W8A8 y W4A8), mientras que el CLIP es ligeramente inferior al FP16 y muy cercano al de los métodos PTQ comparados. En W4A8 la diferencia de FID es grande (13,98 frente a 21,41 y 21,82).

## Limitaciones y advertencias

- El repositorio no contiene pesos: sin el checkpoint base SDXL 1.0 y el código del repo de GitHub no se puede usar directamente. Los JSON solo son tablas de calibración.
- Los artefactos se regeneraron y no producen imágenes byte a byte idénticas a la Tabla 1 del paper; imágenes del W4A8 pre-camera-ready están en el historial de commits.
- Modelo solo en inglés; los prompts y captions en otros idiomas no están soportados según la etiqueta `language: en`.
- No hay datos publicados de sesgos, tasas de alucinación visual o fidelidad en dominios fuera de COCO-2014; la evaluación se limita a FID y CLIP sobre 24.576 imágenes.
- Licencia MIT para los artefactos, pero el checkpoint base SDXL está bajo su propia licencia (no detallada aquí): verificar antes de uso comercial.
- Las concesiones por canal con SNR < 20 dB se quedan en FP16; en W4A8 esto representa 7,6 % de los canales, lo que reduce la ganancia de memoria efectiva respecto a una cuantización 4-bit pura.
- No hay soporte documentado de kernels CUDA/Triton/ONNX ni de librerías de inferencia estándar; el uso está atado al código del repo.
- La fecha del paper (ICLR 2027) y del arXiv (2609.33496) indica que es material con fecha futura; verificar la versión definitiva antes de citar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/arnabsanyal/Chameleon-stable-diffusion-xl-base-1.0
- Modelo base: https://huggingface.co/stabilityai/stable-diffusion-xl-base-1.0
- Paper (arXiv 2609.33496): https://arxiv.org/abs/2609.33496
- OpenReview (ICLR 2027): https://openreview.net/forum?id=mRLcwDPSTy
- Página del proyecto: https://arnabsanyal.com/iclr2027/chameleon.html
- Código (GitHub): https://github.com/arnabsanyal/Chameleon
- Colección Chameleon: https://huggingface.co/collections/arnabsanyal/chameleon-6b24f227116c0ba77d4fa619
- Dataset de muestras COCO: https://huggingface.co/datasets/arnabsanyal/chameleon-coco-samples
- Fichero W8A8: https://huggingface.co/arnabsanyal/Chameleon-stable-diffusion-xl-base-1.0/blob/main/w8a8/chameleon_sdxl_w8a8.json
- Fichero W4A8: https://huggingface.co/arnabsanyal/Chameleon-stable-diffusion-xl-base-1.0/blob/main/w4a8/chameleon_sdxl_w4a8.json
