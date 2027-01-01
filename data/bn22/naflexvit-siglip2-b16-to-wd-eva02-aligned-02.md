# bn22/naflexvit-siglip2-b16-to-wd-eva02-aligned-02

## Resumen

`bn22/naflexvit-siglip2-b16-to-wd-eva02-aligned-02` es un checkpoint de timm derivado de `timm/naflexvit_base_patch16_siglip.v2_webli` (backbone NaFlexViT base con patch de 16 px, variante SigLIP 2, 92,9 millones de parametros) que produce embeddings de imagen de 768 dimensiones geometricamente alineados con el espacio de embeddings agrupados (pooled) de `SmilingWolf/wd-eva02-large-tagger-v3`. El modelo lo publica el usuario `bn22` y resuelve un problema concreto de interoperabilidad: comparar directamente vectores de un backbone SigLIP con los de un backbone EVA02-large, algo que sin alineacion da resultados degenerados (en la evaluacion publicada, el NAFLEX sin alinear obtiene R@1 = 0 frente a 0,883 del modelo alineado).

La caracteristica tecnica principal es que la alineacion se obtiene **sin entrenamiento ni gradientes**: se ajusta un mapa ortogonal mediante Procrustes en forma cerrada (alternado, conjuntamente con una proyeccion isometrica 1024→768 del espacio EVA02) y se pliega dentro de los pesos existentes (`attn_pool.proj`), mientras se anulan los pesos residuales del MLP de pooling. El state dict conserva exactamente las claves y formas del modelo original (`num_classes=0`), por lo que se carga con el one-liner habitual de timm. Licencia Apache 2.0, tamano de repositorio 0,4 GB y pipeline declarado `image-feature-extraction`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision transformer NaFlexViT (SigLIP 2 NaFlex), backbone con patch de 16 px y extraccion de caracteristicas con pooling por atencion (`attn_pool`); sin cabeza de clasificacion (`num_classes=0`) |
| Parametros totales | 92.930.304 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (modelo de vision; entrada de imagen a 384x384 px segun la receta de preprocesado) |
| Tipos de cuantizacion | no disponible (se distribuyen pesos completos; no se mencionan versiones cuantizadas) |
| Idiomas soportados | no disponible (modelo de embeddings de imagen, sin capacidades de texto) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors; carga mediante timm (`timm.create_model`) |

## Arquitectura y entrenamiento

El modelo parte de `timm/naflexvit_base_patch16_siglip.v2_webli`, un transformer de vision con atencion por pooling que opera sobre imagenes redimensionadas a 384x384 px. Sobre ese backbone congelado no se realiza ningun tipo de ajuste supervisado ni RLHF/DPO: la adaptacion es puramente numerica y determinista. Concretamente, se anulan los pesos residuales del MLP de pooling (lo que modifica los embeddings respecto al checkpoint upstream) y se incorpora al peso `attn_pool.proj` un mapa ortogonal ajustado por Procrustes alternado, obtenido de forma conjunta con una proyeccion isometrica 1024→768 del espacio EVA02-large (`Z`, `mu_y`). No se anaden modulos, capas ni claves nuevas al state dict.

La unica evaluacion publicada emplea un conjunto calibrado `bn22/CLIP-UNSAFE-DS` con n = 1024 (ajuste sobre 819). Los resultados frente a EVA02 en ese espacio son: coseno medio 0,465 con desviacion 0,094, R@1 = 0,883, R@5 = 0,927, R@10 = 0,98, rango mediano 0, CKA = 0,738 y acuerdo relativo 0,54. Las referencias reportadas son una linea base de regresion ridge (coseno medio 0,31; R@1 = 0,761; CKA = 0,524) y el NAFLEX crudo sin alinear (coseno medio 0,002; R@1 = 0). El preprocesado es critico: composicion alfa sobre blanco, relleno a cuadrado en blanco, redimensionado bicubico a 384x384, recorte central y normalizacion con media y desviacion 0,5 en orden RGB (el intercambio a BGR solo aplica a los modelos tagger de WD).

## Capacidades

- Extraccion de caracteristicas de imagen: `model(images)` devuelve tensores `(B, 768)` directamente utilizables para similitud coseno, kNN o recuperacion.
- Alineacion geometrica con el espacio de embeddings pooled de `wd-eva02-large-tagger-v3`, lo que permite comparaciones cruzadas entre modelos con significado metrico.
- Integracion nativa con timm: carga con `timm.create_model("hf-hub:...", pretrained=True)` y `num_classes=0`.
- Proyeccion auxiliar de embeddings EVA02 a 768 dimensiones mediante `wd_eva02_projection.npz` (`Z` de forma 1024x768 y `mu_y`).
- No dispone de generacion de texto, razonamiento, codigo, matematicas, vision-lenguaje, tool calling, agentes ni modo de razonamiento.

## Casos de uso

- Deduplicacion e indexacion de imagenes por similitud visual: usar el modelo como extractor de features de 768 dimensiones y construir un indice kNN o FAISS sobre la coleccion; es adecuado por su coste reducido (92,9 M de parametros) y la ausencia de cabecera de clasificacion.
- Migracion progresiva desde pipelines EVA02: al estar alineado con el espacio pooled de `wd-eva02-large-tagger-v3`, se pueden sustituir los embeddings EVA02 por los de este modelo sin reentrenar los indices ni los umbrales de similitud ya calibrados.
- Sistemas de moderacion o etiquetado automatico que comparten espacio con el tagger WD: aunque el modelo no etiqueta, sus embeddings se pueden comparar directamente con los del tagger para recuperar candidatos o filtrar antes de ejecutar el etiquetado con EVA02.
- Recuperacion visual (busqueda inversa): indexar las imagenes con este backbone y consultar con imagenes nuevas; la evaluacion publicada muestra R@1 de 0,883 en el espacio alineado frente a 0 en el espacio crudo en la tarea de correspondencia evaluada.
- Analisis de similitud entre conjuntos de datos: calcular CKA o correlacion de rangos entre representaciones de dos modelos (aqui CKA = 0,738 y acuerdo relativo = 0,54 frente a EVA02) para auditar pipelines de vision.
- Prototipado de clasificadores cero-shot o basados en prototipos: usar los embeddings de 768 dimensiones como entrada a clasificadores ligeros (regresion logistica, centroides) sin desplegar un modelo generativo.
- Extraccion de features en entornos con poca VRAM: el modelo cabe en GPU de consumo y puede ejecutarse en lote sobre CPU si el throughput no es critico, lo que permite procesar colecciones en maquinas sin acelerador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible (no hay MMLU, HumanEval, GSM8K ni metricas de clasificacion estandar). La unica evaluacion publicada es la de alineacion de embeddings frente a EVA02 sobre `bn22/CLIP-UNSAFE-DS`:

| Metodo | cos_mean | cos_std | R@1 | R@5 | R@10 | rango mediano | CKA | acuerdo relativo |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| EVA02→PCA-768 + Procrustes sobre NAFLEX | 0,464 | 0,095 | 0,888 | 0,927 | 0,98 | 0 | 0,738 | 0,54 |
| Procrustes alternado conjunto (este modelo) | 0,465 | 0,094 | 0,883 | 0,927 | 0,98 | 0 | 0,738 | 0,54 |
| Regresion ridge (linea base) | 0,31 | 0,099 | 0,761 | 0,898 | 0,961 | 0 | 0,524 | 0,561 |
| NAFLEX crudo, sin alinear (referencia) | 0,002 | 0,034 | 0 | 0,01 | 0,049 | 95 | 0,738 | 0,54 |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita en la informacion proporcionada. Con 92,9 M de parametros en pesos f16 el modelo ocupa aproximadamente 186 MB de pesos, mas activaciones de una imagen a 384x384 y batch tipico (estimacion orientativa, no publicada).
- GPU recomendadas: no se indican en la documentacion; cualquier GPU con al menos unos pocos GB de VRAM resulta suficiente por tamano del modelo. No hay resultados publicados para A100, H100 ni RTX 4090.
- GPU de consumo: por numero de parametros (92,9 M) es esperable que quepa en cualquier GPU de consumo actual e incluso en portatiles, pero no se aporta medicion oficial.
- Opciones de despliegue: timm (via `timm.create_model("hf-hub:...", pretrained=True)`), PyTorch estandar. Para exportacion a ONNX u otros runtimes no hay instrucciones en la informacion disponible.
- Latencia y throughput: no disponibles; no se publican mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Dimension de embedding | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `bn22/naflexvit-siglip2-b16-to-wd-eva02-aligned-02` | 92,9 M | imagen 384x384 | 768 | Apache 2.0 | Hugging Face, timm |
| `timm/naflexvit_base_patch16_siglip.v2_webli` (origen) | 92,9 M | imagen 384x384 | 768 | no disponible en la informacion | Hugging Face, timm |
| `SmilingWolf/wd-eva02-large-tagger-v3` (referencia de espacio) | no disponible | imagen | 1024 (pooled) | no disponible en la informacion | Hugging Face |

La diferencia operativa frente al checkpoint de origen es que aqui los embeddings estan alineados con el espacio de EVA02 (R@1 = 0,883 frente a 0) a costa de anular el MLP residual de pooling. Frente al tagger EVA02-large, este modelo tiene menos dimensiones (768 frente a 1024) y menor coste computacional, pero no realiza etiquetado.

## Limitaciones y advertencias

- Al anular los pesos residuales del MLP de pooling se modifican los embeddings respecto al checkpoint upstream `timm/naflexvit_base_patch16_siglip.v2_webli`; no se debe asumir equivalencia con el modelo de origen.
- La alineacion se calibro en un unico conjunto (`bn22/CLIP-UNSAFE-DS`, n = 1024, ajuste sobre 819); la generalizacion a otros dominios de imagen no esta demostrada y el acuerdo relativo reportado (0,54) sugiere que parte de la estructura semantica no coincide con EVA02.
- El preprocesado es obligatorio y especifico (alfa sobre blanco, relleno a cuadrado en blanco, bicubico a 384x384, recorte central, media/std 0,5, orden RGB). Usar BGR o un relleno distinto degrada el resultado.
- No hay model card con sesgos documentados; al ser un extractor de features sin supervision adicional, hereda los sesgos del preentrenamiento SigLIP 2 (no descritos en la informacion disponible).
- Riesgo de alucinacion no aplica al no generar texto, pero el uso como predictor de similitud puede producir falsos positivos en dominios no representados en el conjunto de calibracion.
- Sin datos publicados de idiomas, benchmarks estandar, cuantizaciones ni latencias; no hay evidencia de soporte comercial o mantenimiento continuo. Descargas y likes en el Hub: 0, lo que indica ausencia de adopcion verificada.
- La licencia Apache 2.0 permite uso comercial con atribucion y conservacion del aviso de licencia; conviene revisar igualmente las condiciones de los modelos cuyos espacios se han usado como referencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bn22/naflexvit-siglip2-b16-to-wd-eva02-aligned-02
- Modelo de origen: https://huggingface.co/timm/naflexvit_base_patch16_siglip.v2_webli
- Modelo de referencia EVA02: https://huggingface.co/SmilingWolf/wd-eva02-large-tagger-v3
- Conjunto de calibracion: https://huggingface.co/bn22/CLIP-UNSAFE-DS
- Referencias citadas en la model card: Schonemann '66, Kabsch '76, Grave et al. '19, Moschella et al. ICLR '23, Huh et al. ICML '24 (sin enlaces directos en la informacion disponible).
