# arnabsanyal/chameleon

## Resumen
Chameleon es un metodo de cuantizacion post-entrenamiento (PTQ) para modelos de difusion de texto a imagen, desarrollado por Arnab Sanyal y Sandeep Chinchali y presentado en ICLR 2027. No es un modelo generativo nuevo: el repositorio de Hugging Face contiene unicamente los artefactos de calibracion que produce el cuantizador, es decir, los ficheros JSON que registran que formato numerico (INT8, FP8 E4M3/E5M2 o formatos microscaling MX) elige para cada capa y cada bucket de timestep.

La seleccion de formato se enruta dinamicamente segun la curtosis de las activaciones y la relacion senal-ruido del proceso de difusion. El metodo se aplica en tiempo de carga sobre checkpoints publicos de SDXL base 1.0, SDXL-Turbo y PixArt-alpha XL/2 1024-MS, sin redistribuir pesos nuevos. Su relevancia radica en que permite reducir el coste de inferencia de modelos de difusion en configuraciones W8A8 y W4A8 manteniendo o mejorando la calidad medida con FID y CLIP frente a la linea base FP16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica (artefactos de calibracion para cuantizacion de modelos de difusion: SDXL, SDXL-Turbo y PixArt-alpha) |
| Parametros totales | No disponible (depende del backbone; el repositorio no contiene pesos) |
| Parametros activos | No aplica |
| Longitud de contexto | No aplica (modelo text-to-image) |
| Tipos de cuantizacion | INT8, FP8 E4M3, FP8 E5M2 y formatos microscaling MX; configuraciones W8A8 y W4A8 |
| Idiomas soportados | No disponible (prompts en texto; no se especifica cobertura linguistica) |
| Licencia | MIT (los checkpoints base conservan sus propias licencias) |
| Formato de pesos | JSON de calibracion (no contiene pesos); los pesos base se descargan de sus repositorios originales |

## Arquitectura y entrenamiento
Chameleon no entrena un modelo de difusion, sino que define un adaptador de formato dinamico aplicado a checkpoints preentrenados. Para cada capa y para cada uno de los 10 buckets de timestep, el calibrador elige un formato numerico entre INT8, FP8 E4M3/E5M2 y MX, guiandose por la curtosis de las activaciones y la SNR de difusion. Los artefactos almacenan la tabla de formatos por canal de pesos y una LUT de activaciones: 372 capas x 10 buckets para SDXL y 282 capas x 10 buckets para PixArt-alpha.

En el caso de PixArt-alpha en W4A8, la seleccion de pesos es input-aware, es decir, depende de la entrada. En SDXL-Turbo (ruta de pocos pasos) no hay fichero de calibracion propio: los formatos de pesos se pliegan de forma determinista en tiempo de carga sobre las activaciones calibradas de MixDQ, cuyos configs se obtienen mediante un script del repositorio de codigo en lugar de redistribuirse. El repositorio incluye tambien `results/table1.json` con FID y CLIP de todas las filas de la Tabla 1 (24.576 imagenes COCO-2014 por fila), incluyendo comparativas con Q-Diffusion, PTQ4DM, MixDQ y Q-DiT, y un fichero `SHA256SUMS` con checksums.

## Capacidades
- Cuantizacion post-entrenamiento de modelos de difusion text-to-image en configuraciones W8A8 y W4A8.
- Seleccion dinamica de formato numerico por capa y por bucket de timestep.
- Soporte de formatos FP8 (E4M3 y E5M2), INT8 y microscaling MX.
- Seleccion de pesos input-aware en PixArt-alpha W4A8.
- Reproduccion de resultados sin recalibrar, gracias a las LUT embebidas en los JSON.
- Evaluacion reproducible con FID y CLIP sobre COCO-2014 val (24.576 imagenes por fila).
- No es un modelo de lenguaje: no ofrece generacion de texto, razonamiento, codigo, tool calling ni capacidades de agente.

## Casos de uso
- Despliegue de SDXL en produccion con menor huella de memoria: cargar el checkpoint base y aplicar los artefactos W8A8 o W4A8 en tiempo de carga para reducir el coste de inferencia sin recalibrar.
- Generacion de imagenes a 1024² con SDXL en 50 pasos y CFG 7.5: usar `chameleon_sdxl_w4a8.json` para obtener FID 14.43 frente a 16.16 en FP16.
- Generacion rapida con SDXL-Turbo a 1 paso y 512²: aplicar los formatos plegados sobre las activaciones de MixDQ para obtener FID 20.93 (W8A8) o 21.29 (W4A8) frente a 21.63 en FP16.
- Inferencia de PixArt-alpha a 20 pasos y CFG 4.5: emplear la variante input-aware W4A8, que reporta FID 22.24 frente a 27.63 en FP16.
- Reproduccion de experimentos academicos: regenerar las filas de la Tabla 1 del paper sin ejecutar el proceso de calibracion, usando los JSON y `results/table1.json`.
- Integracion en pipelines de evaluacion de cuantizacion: comparar Chameleon con Q-Diffusion, PTQ4DM, MixDQ y Q-DiT sobre el mismo conjunto de 24.576 imagenes COCO-2014.
- Investigacion en formatos numericos de bajo bit: servir como referencia de seleccion por curtosis y SNR para nuevos metodos PTQ en difusion.

## Benchmarks y rendimiento
clean-FID frente a COCO-2014 val y CLIP score frente a las captions generadoras; 24.576 imagenes por fila.

| Backbone | Metodo | Bits | FID ↓ | CLIP ↑ |
|---|---|---|---:|---:|
| SDXL (50 pasos, CFG 7.5, 1024²) | FP16 | W16A16 | 16.16 | 26.88 |
| | Chameleon | W8A8 | 14.23 | 26.70 |
| | Chameleon | W4A8 | 14.43 | 26.64 |
| SDXL-Turbo (1 paso, sin CFG, 512²) | FP16 | W16A16 | 21.63 | 26.63 |
| | Chameleon | W8A8 | 20.93 | 26.62 |
| | Chameleon | W4A8 | 21.29 | 26.85 |
| PixArt-alpha (20 pasos, CFG 4.5, 1024²) | FP16 | W16A16 | 27.63 | 25.99 |
| | Chameleon | W8A8 | 24.33 | 25.81 |
| | Chameleon | W4A8 | 22.24 | 26.09 |

`results/table1.json` contiene ademas las filas de Q-Diffusion, PTQ4DM, MixDQ y Q-DiT, no reproducidas aqui.

## Requisitos de hardware
- El repositorio no incluye pesos: los requisitos de VRAM dependen del backbone (SDXL base, SDXL-Turbo o PixArt-alpha XL/2 1024-MS) y de la configuracion de cuantizacion.
- VRAM estimada para inferencia: no disponible en la informacion proporcionada.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no disponible; depende del backbone y del soporte de kernels para FP8/MX/INT8.
- Opciones de despliegue: el repositorio de codigo proporciona scripts de generacion para SDXL (`src/sdxl-chameleon/generation/chameleon_generation.py`) y PixArt-alpha (`src/chameleon-dit/generation/chameleon_dit_generation.py`); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Metodo | Backbone evaluado | Bits | FID ↓ | CLIP ↑ | Licencia | Disponibilidad |
|---|---|---|---:|---:|---|---|
| FP16 (linea base) | SDXL / SDXL-Turbo / PixArt-alpha | W16A16 | 16.16 / 21.63 / 27.63 | 26.88 / 26.63 / 25.99 | Segun backbone | Checkpoints publicos |
| Chameleon | SDXL / SDXL-Turbo / PixArt-alpha | W8A8 y W4A8 | 14.23-14.43 / 20.93-21.29 / 22.24-24.33 | 25.81-26.85 | MIT | Artefactos JSON en HF |
| Q-Diffusion | Mismos backbones | No disponible | No disponible | No disponible | No disponible | En `results/table1.json` |
| PTQ4DM | Mismos backbones | No disponible | No disponible | No disponible | No disponible | En `results/table1.json` |
| MixDQ | Mismos backbones | No disponible | No disponible | No disponible | No disponible | Configs en su repositorio |
| Q-DiT | Mismos backbones | No disponible | No disponible | No disponible | No disponible | En `results/table1.json` |

## Limitaciones y advertencias
- El repositorio no contiene pesos del modelo: es un conjunto de artefactos de calibracion; sin el checkpoint base y el codigo de Chameleon no es utilizable.
- Los checkpoints base (SDXL base 1.0, SDXL-Turbo, PixArt-alpha) se descargan de sus propios repositorios y quedan sujetos a sus licencias, que pueden restringir el uso comercial aunque los artefactos de Chameleon sean MIT.
- SDXL-Turbo no tiene fichero de calibracion propio: depende de las configuraciones de MixDQ obtenidas mediante `third_party/mixdq/fetch_configs.sh`, lo que anade una dependencia externa al flujo de reproduccion.
- Los resultados de FID y CLIP se miden sobre COCO-2014 val con 24.576 imagenes; el rendimiento en otros dominios o resoluciones no esta documentado.
- No se especifican idiomas soportados ni cobertura multilingue de los prompts.
- No se proporcionan datos de latencia, throughput ni requisitos de VRAM.
- El modelo no es un LLM: no tiene capacidades de razonamiento, codigo, tool calling ni agentes.
- Al ser un trabajo academico reciente (ICLR 2027), el ecosistema de soporte y la validacion independiente son limitados.

## Enlaces
- Repositorio de Hugging Face: https://huggingface.co/arnabsanyal/chameleon
- Paper (arXiv): https://arxiv.org/abs/2609.33496
- OpenReview: https://openreview.net/forum?id=mRLcwDPSTy
- Codigo: https://github.com/arnabsanyal/Chameleon
- Pagina del proyecto: https://arnabsanyal.com/iclr2027/chameleon.html
- Muestras generadas: https://huggingface.co/datasets/arnabsanyal/chameleon-coco-samples
- Modelo base SDXL: https://huggingface.co/stabilityai/stable-diffusion-xl-base-1.0
- Modelo base SDXL-Turbo: https://huggingface.co/stabilityai/sdxl-turbo
- Modelo base PixArt-alpha: https://huggingface.co/PixArt-alpha/PixArt-XL-2-1024-MS
