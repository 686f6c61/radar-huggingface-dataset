# iacopo97/CoordFormer

## Resumen

CoordFormer es un modelo de segmentacion semantica para imagenes de muy alta resolucion que predice la etiqueta de cualquier pixel consultado por sus coordenadas. Lo desarrolla un equipo academico liderado por Iacopo Curti (CVLab, Universidad de Bolonia) junto con investigadores de la Universidad Ca' Foscari de Venecia y SINA, y se presenta en WACV 2027 (arXiv:2609.08660). La arquitectura combina un encoder DINOv3 ViT-S+/16 que procesa la imagen completa reescalada a 2048x2048 con un decoder ligero de coordenadas que fusiona los tokens del encoder cercanos al pixel consultado (Localized Cross-Attention) con el parche 8x8 a resolucion completa del propio pixel.

La innovacion principal es el paradigma de consulta por coordenadas: en lugar de producir un mapa denso de segmentacion, el modelo responde a consultas puntuales, lo que permite manejar resoluciones muy altas con un coste computacional controlado. En inferencia, el metodo SEFI (Semantic-Edge-Focused Inference) consulta primero una rejilla gruesa y despues solo los pixeles proximos a fronteras semanticas, aproximadamente el 14% de los pixeles en MaSS13K. El repositorio publica tres checkpoints de la variante CoordFormer-S (29,9 M de parametros) entrenados para MaSS13K, DIS5K y KPIs 2024.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder DINOv3 ViT-S+/16 + decoder ligero de coordenadas con Localized Cross-Attention |
| Parametros totales | 29,9 M (variante CoordFormer-S) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada de imagen a 2048x2048; consulta por coordenadas) |
| Tipos de cuantizacion | no disponible (pesos en safetensors de precision completa) |
| Idiomas soportados | no disponible (modelo de vision, sin capacidades linguisticas) |
| Licencia | dinov3-license (DINOv3 License de Meta) |
| Formato de pesos | safetensors (state dict de PyTorch) |

## Arquitectura y entrenamiento

CoordFormer emplea un encoder DINOv3 ViT-S+/16 con patch size 8 y dimension de embedding 384, que observa la imagen completa reescalada a 2048x2048. El decoder de coordenadas, con dimension oculta 256, combina los tokens del encoder situados alrededor del pixel consultado mediante Localized Cross-Attention con el parche 8x8 a resolucion completa correspondiente a ese pixel, y produce la etiqueta de clase para esa coordenada. Los pesos se inicializan a partir de DINOv3 de Meta y se ajustan finamente para cada dataset de segmentacion.

El entrenamiento se realiza por separado para cada uno de los tres datasets publicados (MaSS13K con 7 clases, DIS5K con 2 clases y KPIs 2024 Task 2 con 2 clases). No se dispone en la informacion proporcionada del numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO (no aplicables a un modelo de segmentacion). La innovacion destacable es el esquema de inferencia SEFI, que reduce el numero de consultas a aproximadamente el 14% de los pixeles en MaSS13K consultando primero una rejilla gruesa y despues solo los pixeles cercanos a fronteras semanticas.

## Capacidades

- Segmentacion semantica de imagenes de muy alta resolucion mediante consulta por coordenadas.
- Prediccion de etiqueta para cualquier pixel individual a partir de su coordenada.
- Inferencia eficiente mediante SEFI: consulta en rejilla gruesa mas refinamiento en fronteras semanticas.
- Tres cabezas especializadas publicadas: MaSS13K (7 clases: background, person, building, tree, ground, sky, water), DIS5K (foreground/background) y KPIs 2024 (glomerulo/background en laminas completas).
- Entrada a 2048x2048 con parches de 8x8 a resolucion completa para el pixel consultado.
- No dispone de generacion de texto, razonamiento, codigo, tool calling, agentes ni capacidades multilingues.

## Casos de uso

- Segmentacion de escenas de alta resolucion en imagenes aereas o satelitales: el modelo puede etiquetar pixeles concretos de imagenes de 2048x2048 sin generar un mapa denso completo, lo que resulta adecuado para consultas puntuales sobre grandes extensiones.
- Analisis de laminas histologicas completas (KPIs 2024): el checkpoint de KPIs detecta glomerulos en laminas enteras con Dice 0.9178, util para conteo y localizacion automatizada en patologia digital.
- Segmentacion de objetos salientes (DIS5K): el checkpoint de DIS5K separa primer plano y fondo con metricas F-beta de 0.899 en DIS-TE, aplicable a edicion de imagenes y recorte automatico.
- Etiquetado interactivo asistido por coordenadas: un usuario o sistema puede consultar la clase de pixeles seleccionados y reconstruir la segmentacion solo en las zonas de interes gracias a SEFI.
- Anotacion semiautomatica de datasets: el modelo puede preetiquetar pixeles en imagenes de alta resolucion para acelerar la creacion de ground truth en proyectos de vision.
- Analisis de imagenes medicas o microscopicas de gran tamano: la consulta por coordenadas permite inspeccionar regiones concretas sin procesar la imagen completa a maxima resolucion.
- Integracion en pipelines de control de calidad visual: consulta de etiquetas en puntos criticos de una imagen industrial o de inspeccion para verificar regiones especificas.

## Benchmarks y rendimiento

Resultados publicados en la Tabla 1 del paper para los tres checkpoints (variante CoordFormer-S):

| Dataset | Metrica | Valor |
|---|---|---|
| MaSS13K (test) | mIoU | 92,30 |
| MaSS13K (test) | BIoU | 52,40 |
| MaSS13K (test) | BF1 | 0,5916 |
| DIS5K DIS-TE (1-4) | F-beta-x | 0,899 |
| DIS5K DIS-TE (1-4) | F-beta-w | 0,876 |
| DIS5K DIS-TE (1-4) | M | 0,032 |
| DIS5K DIS-TE (1-4) | S-m | 0,900 |
| DIS5K DIS-TE (1-4) | E-phi-m | 0,940 |
| DIS5K DIS-TE (1-4) | HCE-gamma | 806 |
| KPIs 2024 Task 2 | Dice | 0,9178 |

No se han publicado en la informacion disponible resultados comparativos frente a otros modelos en estos benchmarks.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 29,9 M de parametros y entrada a 2048x2048, el cuello de botella es la activacion del encoder DINOv3 a alta resolucion, no el tamano de los pesos (el repositorio completo ocupa 0,4 GB).
- GPU recomendadas: no disponible en la informacion proporcionada. El script de evaluacion oficial usa `torchrun --nproc_per_node 4`, lo que sugiere evaluacion multi-GPU.
- Cabe en GPU consumer: no confirmado en la informacion disponible; por tamano de parametros es viable, pero la resolucion de entrada 2048x2048 condiciona el consumo de memoria.
- Opciones de despliegue: PyTorch con el codigo oficial de GitHub (iacopo97/CoordFormer-code); no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de segmentacion).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de comparativas con modelos alternativos de segmentacion de alta resolucion. El paper referencia DINOv3 como encoder base y los datasets MaSS13K, DIS5K y KPIs 2024 como benchmarks, pero no se incluyen resultados de modelos competidores en la informacion disponible.

| Modelo | Parametros | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| CoordFormer-S | 29,9 M | 2048x2048 | dinov3-license | Hugging Face + GitHub |
| Alternativas | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia DINOv3 License de Meta: es una licencia "other" con restricciones especificas; es necesario revisar LICENSE.md antes de cualquier uso comercial.
- Los pesos derivan de DINOv3, por lo que heredan las condiciones de la licencia del modelo base.
- Cada checkpoint esta especializado en un dataset y un conjunto de clases concreto; no es un modelo de segmentacion universal.
- El modelo responde a consultas por coordenadas y no genera un mapa denso por defecto; la reconstruccion completa depende de SEFI o de consultar todos los pixeles.
- Riesgo de alucinacion o errores en fronteras semanticas: SEFI consulta solo aproximadamente el 14% de los pixeles en MaSS13K, lo que puede introducir imprecisiones en regiones no consultadas.
- No se dispone de informacion sobre sesgos, cobertura de dominios ni robustez fuera de los datasets de entrenamiento.
- No hay datos publicados de latencia, throughput ni requisitos exactos de VRAM.
- El modelo no tiene capacidades linguisticas ni de generacion de texto.

## Enlaces

- Hugging Face: https://huggingface.co/iacopo97/CoordFormer
- arXiv: https://arxiv.org/abs/2609.08660
- Pagina del proyecto: https://iacopo97.github.io/CoordFormer/
- Codigo en GitHub: https://github.com/iacopo97/CoordFormer-code
- Conferencia WACV 2027: https://wacv.thecvf.com/Conferences/2027
- Licencia DINOv3: LICENSE.md en el repositorio de Hugging Face
