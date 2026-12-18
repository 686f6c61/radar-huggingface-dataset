# arnabsanyal/Chameleon-PixArt-XL-2-1024-MS

## Resumen

Chameleon · PixArt-XL-2-1024-MS es un conjunto de artefactos de calibración para cuantización post-entrenamiento del modelo de difusión PixArt-α XL-2 1024-MS, desarrollado por Arnab Sanyal y Sandeep Chinchali (ICLR 2027). No contiene pesos nuevos: el repositorio almacena las decisiones de calibración (formatos de peso por capa y tablas de activación por bucket de timestep) que Chameleon aplica al cargar el checkpoint público de PixArt-α.

El método mantiene fijo el ancho de bits y elige dinámicamente el formato numérico por capa y por bucket de timestep, guiándose por la curtosis de las activaciones y la relación señal-ruido del proceso de difusión. Se publican dos configuraciones: W8A8 y W4A8, ambas sobre las 282 capas lineales del Diffusion Transformer.

La relevancia radica en que, según la Tabla 1 del paper, Chameleon obtiene mejor FID que FP16 y que Q-DiT en ambas configuraciones (24,33 en W8A8 y 22,24 en W4A8 frente a 27,63 de FP16), con CLIP comparable o superior, sin recalibrar y reproduciendo byte a byte las imágenes con el mismo stack de software.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Transformer (DiT), base PixArt-α XL-2 1024-MS |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo text-to-image; resolución 1024×1024) |
| Tipos de cuantizacion | W8A8 (INT8-sym, INT8-asym, MXINT8) y W4A8 (INT4-asym, NF4, FP4 E2M1); activaciones FP8 E5M2 / FP8 E4M3 |
| Idiomas soportados | en |
| Licencia | MIT |
| Formato de pesos | JSON de calibración (no contiene pesos; el checkpoint base se descarga aparte) |

## Arquitectura y entrenamiento

El modelo base es PixArt-α XL-2 1024-MS, un Diffusion Transformer para generación de texto a imagen a 1024×1024. Chameleon no reentrena ni modifica los pesos: cuantiza el checkpoint público en el momento de la carga. Sobre las 282 capas lineales del DiT, la calibración elige un tamaño de grupo (de 32 a 288 canales de entrada) y un formato de peso por capa: en W8A8 resultó INT8-asym en todas las capas con grupos de 32 (280 capas) o 64 (2 capas); en W4A8, INT4-asym en 213 capas y NF4 en 69, todas con grupos de 32, sin ninguna capa mantenida a mayor precisión.

Para las activaciones, cada capa dispone de una tabla de búsqueda por bucket de timestep (10 buckets por capa, 2.820 entradas en total), enrutada según la curtosis de la activación y la SNR de difusión, y escalada por muestra en tiempo de ejecución. De esas 2.820 entradas, 2.789 usan FP8 E5M2 y 31 usan FP8 E4M3. En W4A8, la selección de (tamaño de grupo, formato) es input-aware: minimiza el error de salida de la capa sobre las entradas de calibración.

## Capacidades

- Generación de imágenes texto-a-imagen a 1024×1024 a partir de prompts en inglés.
- Cuantización post-entrenamiento W8A8 y W4A8 sin recalibración en inferencia (las tablas están precalculadas).
- Selección dinámica de formato numérico por capa y por bucket de timestep.
- Escalado de activaciones por muestra en tiempo de ejecución.
- Reproducibilidad byte a byte de las imágenes de la Tabla 1 con el mismo stack de software y batch size 30.
- No soporta tool calling, agentes, visión de entrada, audio ni modo thinking: es exclusivamente un pipeline text-to-image.

## Casos de uso

- Generación de imágenes en producción con requisitos de memoria reducidos: usar la configuración W4A8 reduce el peso de los pesos lineales del DiT a 4 bits, permitiendo desplegar PixArt-α 1024-MS en GPUs con menos VRAM que la versión FP16.
- Reproducción de resultados de investigación: cargar los JSON de calibración con el repositorio de Chameleon y el checkpoint base permite reproducir exactamente las filas de la Tabla 1 del paper (FID y CLIP sobre COCO-2014 val).
- Evaluación comparativa de métodos de cuantización: el repositorio incluye `results.json` con FID y CLIP de todas las filas de PixArt-α, útil como referencia para comparar nuevos esquemas de cuantización.
- Servicio de generación de imágenes por lotes: con 20 pasos de inferencia, CFG 4.5 y batch size 30, el pipeline está pensado para generar 24.576 imágenes por ejecución, adecuado para pipelines de evaluación o generación masiva.
- Integración en pipelines de difusión existentes: al no requerir pesos nuevos, se puede adoptar Chameleon sobre un despliegue de PixArt-α ya existente cambiando únicamente la carga de cuantización.
- Investigación en cuantización mixta de DiT: los JSON de decisiones de calibración sirven como estudio de caso de selección input-aware de formatos (INT4-asym frente a NF4) y de enrutado de activaciones por bucket de timestep.
- Generación de datasets sintéticos de imágenes a 1024×1024 con menor huella de memoria que FP16, manteniendo FID inferior al modelo sin cuantizar según la Tabla 1.

## Benchmarks y rendimiento

Resultados de la Tabla 1 del paper: 20 pasos, CFG 4.5, 1024×1024, clean-FID frente a COCO-2014 val y CLIP score frente a los captions generadores, sobre 24.576 imágenes por fila.

| Metodo | Bits | FID ↓ | CLIP ↑ |
|---|---|---:|---:|
| FP16 | W16A16 | 27.63 | 25.99 |
| Q-DiT | W8A8 | 27.69 | 25.99 |
| Chameleon | W8A8 | 24.33 | 25.81 |
| Q-DiT | W4A8 | 23.53 | 25.73 |
| Chameleon | W4A8 | 22.24 | 26.09 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Depende del checkpoint base PixArt-α XL-2 1024-MS y de la configuración W8A8 o W4A8.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: el repositorio de código de Chameleon (`chameleon_dit_generation.py`) con los JSON de calibración; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible; el paper usa 20 pasos de inferencia, CFG 4.5 y batch size 30 para las ejecuciones de la Tabla 1.

## Comparativa con modelos similares

| Modelo | Bits | FID ↓ | CLIP ↑ | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| FP16 (PixArt-α base) | W16A16 | 27.63 | 25.99 | MIT | checkpoint público |
| Q-DiT | W8A8 | 27.69 | 25.99 | no disponible | no disponible |
| Q-DiT | W4A8 | 23.53 | 25.73 | no disponible | no disponible |
| Chameleon | W8A8 | 24.33 | 25.81 | MIT | JSON de calibración |
| Chameleon | W4A8 | 22.24 | 26.09 | MIT | JSON de calibración |

## Limitaciones y advertencias

- El repositorio no contiene pesos: es necesario descargar el checkpoint base PixArt-alpha/PixArt-XL-2-1024-MS, que queda bajo su propia licencia.
- Solo soporta prompts en inglés (idioma declarado: en).
- No es un modelo de lenguaje: no tiene capacidades de razonamiento, código, tool calling ni agentes.
- Riesgo de alucinación visual y sesgos heredados del checkpoint base PixArt-α y de sus datos de entrenamiento; no se documentan análisis específicos de sesgo en la información disponible.
- La reproducibilidad byte a byte de la Tabla 1 depende de usar el mismo stack de software y batch size 30.
- La licencia MIT del repositorio cubre los artefactos de calibración; el uso comercial del modelo generado depende de la licencia del checkpoint base.
- Los resultados de FID y CLIP provienen de una única evaluación sobre COCO-2014 val; no se documentan evaluaciones en otros dominios.

## Enlaces

- Hugging Face: https://huggingface.co/arnabsanyal/Chameleon-PixArt-XL-2-1024-MS
- Modelo base: https://huggingface.co/PixArt-alpha/PixArt-XL-2-1024-MS
- Paper (arXiv 2609.33496): https://arxiv.org/abs/2609.33496
- OpenReview (ICLR 2027): https://openreview.net/forum?id=mRLcwDPSTy
- Página del proyecto: https://arnabsanyal.com/iclr2027/chameleon.html
- Código (GitHub): https://github.com/arnabsanyal/Chameleon
- Colección en Hugging Face: https://huggingface.co/collections/arnabsanyal/chameleon-6b24f227116c0ba77d4fa619
- Dataset de muestras COCO: https://huggingface.co/datasets/arnabsanyal/chameleon-coco-samples
