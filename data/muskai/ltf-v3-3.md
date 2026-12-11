# MuskAI/LTF-v3.3

## Resumen

LTF-v3.3 es un detector de imagenes generadas por IA desarrollado por MuskAI (con codigo y paper asociados al laboratorio HuiGuanLab). El modelo aborda el problema de distinguir imagenes reales de imagenes sinteticas de alta resolucion, un reto creciente a medida que los generadores de difusion producen salidas cada vez mas realistas. Su relevancia actual radica en que opera sobre imagenes completas de alta resolucion mediante un esquema jerarquico de multiple-instance learning (MIL), en lugar de clasificar la imagen entera como un unico vector.

Tecnicamente, LTF emplea un backbone CLIP ViT-L/14 congelado y una arquitectura de dos niveles de MIL: un nivel local que divide la imagen en bloques de 224x224 y otro nivel global que combina vistas. La fusion final se realiza mediante pool-logit gated fusion. El checkpoint publicado corresponde a la epoca 20 de entrenamiento y se evaluo historicamente sobre los ocho subconjuntos de GenImage (100.000 imagenes).

El modelo se distribuye como repositorio PyTorch autonomo (1,0 GB) con runtime propio, sin necesidad de conversion a Transformers. Esta pensado para investigacion en deteccion de procedencia de imagenes, no como clasificador de produccion calibrado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CLIP ViT-L/14 congelado + MIL jerarquico de dos niveles (L1 local, L2 global) con pool-logit gated fusion |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; procesa bloques de 224x224 y vista global) |
| Tipos de cuantizacion | no disponible (se distribuye en PyTorch float; no se documentan variantes GGUF/INT8) |
| Idiomas soportados | en, zh |
| Licencia | no disponible en el Hub; el repositorio fuente (HuiGuanLab/LTF) es MIT; componentes CLIP bajo licencia OpenAI CLIP |
| Formato de pesos | PyTorch (`weights/epoch_20.pth`, state_dict) + backbone `backbones/ViT-L-14.pt` |

## Arquitectura y entrenamiento

LTF combina un backbone CLIP ViT-L/14 congelado con un esquema de multiple-instance learning en dos niveles. El nivel L1 opera sobre bloques locales no solapados de 224x224 (con completado de bordes derecho e inferior) y aplica atencion por cabeza sobre los tiles; el nivel L2 agrega vistas globales y asigna pesos por vista. La prediccion final se obtiene mediante pool-logit gated fusion de ambas ramas. Durante el entrenamiento se emplea cross-shuffle, una tecnica que mezcla informacion entre instancias para forzar al modelo a aprender senales locales y globales de forma conjunta.

El checkpoint publicado es `weights/epoch_20.pth` (SHA256 `32e9fa2e...580031`), recuperado del commit `65c18ee...d704`. La model card advierte que no se guardaron snapshots del codigo de entrenamiento original y que la reproducibilidad bit a bit no esta garantizada; solo se verifica la identidad del checkpoint y la compatibilidad del runtime. No se detalla el numero exacto de tokens ni la composicion completa del dataset de entrenamiento mas alla de los ocho subconjuntos de GenImage usados en evaluacion.

## Capacidades

- Clasificacion binaria de imagenes: etiqueta 0 = real, 1 = fake, con puntuaciones separadas para las ramas L1, L2 y fusion.
- Deteccion de imagenes generadas por IA en alta resolucion mediante tiling adaptativo al tamano de la imagen.
- Salida interpretable: el demo expone limites de tiles, atencion por cabeza (L1), pesos de vista (L2), crops de atencion top-4 y atencion MIL intra-tile.
- Procesamiento de imagenes RGB sin recompresion de los bytes de entrada.
- Inferencia en CPU y GPU (parametro `--device cuda:0`), con control de chunk size para imagenes grandes.
- API Python (`LTFDetector`) y demo Gradio local o desplegable como Space.
- Soporte de idiomas de documentacion en ingles y chino; la tarea es independiente del idioma de la imagen.

## Casos de uso

- Moderacion de contenido en plataformas: integracion del detector en pipelines de subida de imagenes para marcar posibles sinteticas antes de publicacion, usando la rama fusion con umbral 0,5 como primera senal.
- Verificacion periodistica: analisis de imagenes recibidas de fuentes no verificadas para aportar una senal adicional (no concluyente) sobre su posible origen generativo.
- Investigacion en forense digital: estudio de la atencion por tile y por vista para entender que regiones activan la decision del modelo, gracias a las salidas interpretables del demo.
- Auditoria de datasets: filtrado de imagenes sinteticas en corpus recolectados de la web antes de usarlos para entrenar otros modelos.
- Deteccion en imagenes de alta resolucion: el esquema de tiling con completado de bordes permite procesar imagenes mayores que el input nativo de CLIP sin redimensionar agresivamente.
- Despliegue en entornos con CPU: inferencia sin GPU para lotes pequenos, aceptando mayor latencia cuando hay muchos tiles.
- Evaluacion comparativa de generadores: uso de las puntuaciones por rama para analizar que tipos de generador son mas dificiles de detectar.

## Benchmarks y rendimiento

Resultados historicos registrados en la model card (umbral fijo 0,5, 8 subconjuntos de GenImage, 100.000 imagenes, precision media no ponderada):

| Rama | Precision |
|---|---:|
| L1 | 95,26% |
| L2 | 97,39% |
| Fusion | 98,39% |

Advertencia del autor: son resultados historicos registrados, no se reejecuto el benchmark completo al subir el repositorio, y el subconjunto SD1.4 uso imagenes de validacion oficial durante el entrenamiento, por lo que solapa con la validacion del modelo. No representan ocho generadores completamente held-out.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el backbone es CLIP ViT-L/14 (~1 GB de pesos) mas el runtime MIL, por lo que la huella es moderada pero depende del numero de tiles y del chunk size.
- GPU recomendadas: cualquier GPU con suficiente VRAM para ViT-L/14; se documenta `cuda:0` sin modelos concretos. Para imagenes con muchos tiles conviene reducir `--chunk-size`.
- GPU de consumo: plausible en GPUs consumer modernas (por ejemplo RTX 4090) dado el tamano del backbone, aunque no se confirma oficialmente.
- Despliegue: runtime PyTorch propio (`inference.py`), API Python (`LTFDetector`) y demo Gradio (`demo/app.py`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplica a vision).
- Latencia y throughput: no disponibles; la model card solo advierte que la inferencia en CPU puede ser lenta con muchas tiles.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la informacion disponible, por lo que no es posible establecer una comparativa con alternativas de la misma categoria (detectores de imagenes generadas por IA). Se indica "no disponible".

## Limitaciones y advertencias

- Las puntuaciones no son probabilidades de autenticidad calibradas; un score individual no prueba la procedencia de una imagen.
- Las predicciones pueden variar con el contenido, el generador, la edicion y la compresion de la imagen.
- El benchmark historico incluye solapamiento con validacion (subconjunto SD1.4), por lo que la precision reportada puede estar sobreestimada para ese generador.
- Es un detector de investigacion, no una herramienta de produccion validada; no debe usarse como prueba definitiva.
- La licencia en el Hub figura como "no disponible"; el repositorio fuente es MIT, pero los componentes CLIP retienen la licencia de OpenAI CLIP y las imagenes de ejemplo conservan los terminos de sus datasets originales. Verificar antes de uso comercial.
- El demo publico aplica limites de tamano de imagen y rechaza subidas sobredimensionadas en lugar de redimensionarlas.
- La inferencia en CPU puede ser lenta en imagenes con muchas tiles.
- No se documentan sesgos especificos ni cobertura de idiomas mas alla de en/zh en la documentacion.

## Enlaces

- Hugging Face: https://huggingface.co/MuskAI/LTF-v3.3
- Paper (arXiv): https://arxiv.org/abs/2611.04529
- Pagina del proyecto: https://huiguanlab.github.io/LTF/
- Codigo fuente: https://github.com/HuiGuanLab/LTF
- Demo online: https://huggingface.co/spaces/MuskAI/LTF-Demo
- Licencia del repositorio fuente (MIT): https://github.com/HuiGuanLab/LTF/blob/main/LICENSE
- Licencia OpenAI CLIP: https://github.com/openai/CLIP/blob/main/LICENSE
