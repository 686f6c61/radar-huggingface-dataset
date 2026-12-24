# Lucasgitguy-co/forma3d-tiny-2

## Resumen

Forma3D Tiny 2 es un prototipo de investigación de image-to-3D desarrollado por Lucasgitguy-co, consistente en un ajuste fino (finetune) del modelo Forma3D Tiny. El modelo recibe una imagen de un objeto centrado sobre fondo negro y predice una nube de Gaussianas 3D (formato PLY), supervisada mediante proxies de malla derivados. Con 306.321 parámetros según la model card (429.201 según los metadatos del Hub), es un modelo extremadamente pequeño orientado a validar una arquitectura y un pipeline de entrenamiento, no a producción.

La arquitectura utiliza una rejilla cúbica de 16 celdas de lado con ancho 64, sin condicionamiento por texto ni decodificador de malla nuevo respecto a la versión base. El checkpoint seleccionado corresponde al paso 7800 de 8000 pasos de entrenamiento. Su relevancia es limitada fuera del ámbito de investigación: sirve como referencia reproducible de un enfoque de supervisión por proxy de malla y Gaussian splatting, con métricas publicadas y evaluación sobre datos retenidos.

El modelo se publica bajo licencia Apache 2.0, en formatos PyTorch (`model.pt`) y safetensors (`model.safetensors`), y cuenta con una versión posterior (`forma3d-tiny-3`) indicada en la propia model card.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (modelo de predicción de Gaussian splatting con rejilla cúbica 16³ y ancho 64; sin detalle de backbone) |
| Parámetros totales | 306.321 según la model card; 429.201 según metadatos del Hub |
| Parámetros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponible (modelo de visión a 3D, sin componente de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | `model.pt` (PyTorch) y `model.safetensors` (safetensors, equivalente tensor a tensor) |

## Arquitectura y entrenamiento

El modelo mantiene la arquitectura de Forma3D Tiny: una rejilla cúbica de 16 celdas de lado con ancho 64 que produce Gaussianas isotrópicas a partir de renders ortográficos de objetos centrados sobre fondo negro. La supervisión se realiza mediante proxies de malla: los objetivos son muestras isotrópicas de superficie comprimidas a una Gaussiana por celda ocupada. El ajuste fino parte de la revisión `e80b8d895cc2e405894473abe4ce40b3472eaca7` de `Lucasgitguy-co/forma3d-tiny`, con el optimizador reiniciado desde cero y 8000 pasos totales, de los cuales se selecciona el paso 7800.

Los datos de entrenamiento provienen de `allenai/objaverse` (CC0) y `scenario-labs/3d-collection` (CC BY). La model card indica que se excluyeron los IDs de assets, grupos de origen conocidos y hashes exactos de malla de los 96 assets conocidos de la versión v1, aunque pueden permanecer casi duplicados. No se empleó profesor 3D preentrenado, ni entrenamiento con fotos naturales, ni renderizado diferenciable. La división de test por grupos de objetos es del 15 % y no interviene en la selección del checkpoint; el 20 % de los grupos de desarrollo se usa para validación. No se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Generación de una nube de Gaussianas 3D (PLY) a partir de una imagen de un objeto centrado sobre fondo negro.
- Predicción de ocupación por celdas de una rejilla cúbica 16³.
- Inspección visual mediante la herramienta `image3d preview`, que genera una imagen PNG del PLY resultante.
- Sin condicionamiento por texto ni prompts textuales.
- Sin decodificador de malla: la salida es Gaussian PLY, no una malla.
- Sin capacidades de tool calling, agentes, razonamiento multi-paso ni multilingüismo.
- Sin visión general: la entrada debe ser un render ortográfico de un objeto centrado, no una foto natural en el sentido de entrenamiento de un modelo general.

## Casos de uso

- Validación de una línea de investigación en image-to-3D: el modelo sirve como baseline reproducible para comparar aproximaciones de supervisión por proxy de malla frente a otros métodos, ya que publica métricas de validación y checkpoint exacto.
- Reproducción de experimentos académicos: con `training/` y `COMMANDS.md` documentados, permite replicar el finetune desde Forma3D Tiny y verificar las métricas de ocupación IoU publicadas.
- Generación de nubes de Gaussianas de objetos simples en prototipos internos: la salida PLY puede cargarse en visores 3D para inspección cualitativa, siempre que la entrada sea un render centrado sobre fondo negro.
- Pipeline de evaluación automática de proxies 3D: los scripts de `image3d` y la métrica de ocupación IoU por vistas permiten integrar un evaluador consistente en experimentos de reconstrucción desde una sola vista.
- Investigación en compresión de representaciones 3D: el modelo ilustra cómo una rejilla fija de 16³ celdas comprime muestras de superficie a una Gaussiana por celda ocupada, útil como referencia metodológica.
- Docencia y divulgación sobre Gaussian splatting y supervisión indirecta: el tamaño reducido (306.321 parámetros) permite entrenar y ejecutar el modelo en hardware modesto, incluido un Mac con MPS, lo que facilita demostraciones en aula o laboratorio.

## Benchmarks y rendimiento

La model card publica la siguiente comparación entre el checkpoint base y el finetune, evaluados ambos sobre los mismos datos proxy retenidos (36 grupos de test, 156 vistas):

| Métrica | Forma3D Tiny (base) | Forma3D Tiny 2 (seleccionado) |
|---|---:|---:|
| Pérdida media de test | 0,616513 | 0,570490 |
| IoU medio de ocupación por vista (umbral 0,5) | 0,286327 | 0,327870 |

No se publican resultados de benchmarks estándar de image-to-3D (PSNR, Chamfer Distance, F-score) en la información disponible. La propia model card advierte de que estas métricas se calculan sobre renders proxy y no establecen fotorrealismo, calidad de vistas noveles, calidad de malla, fidelidad de textura, jugabilidad ni reconstrucción 3D de propósito general.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 306.321 parámetros (en torno a 1,2 MB en fp32) y una rejilla 16³, el requisito es mínimo y cabe en cualquier GPU consumer actual, y también en CPU o en Apple Silicon vía MPS (la propia model card muestra `--device mps`).
- GPU recomendadas: cualquiera; el ejemplo del autor usa MPS. No hay requisitos específicos de A100, H100 ni RTX 4090.
- Cabe en GPU consumer: sí, con amplio margen, por el tamaño del modelo.
- Opciones de despliegue: el paquete propio `image3d` con comandos `image3d generate` y `image3d preview`, sobre Python 3.11 con `uv pip install ".[data]"`. No consta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Forma3D Tiny 2 | 306.321 (card) / 429.201 (Hub) | No aplica | Pérdida test 0,570490; IoU 0,327870 | Apache 2.0 | Hugging Face, con versión posterior `forma3d-tiny-3` |
| Forma3D Tiny | No disponible en la información | No aplica | Pérdida test 0,616513; IoU 0,286327 | Apache 2.0 (según base_model) | Hugging Face |
| Otros modelos image-to-3D generalistas | No disponible | No aplica | No disponible | No disponible | No disponible |

No se dispone de datos sobre modelos comparables de la misma categoría en la información proporcionada. La única comparación directa disponible es con su versión base, Forma3D Tiny, que el finetune mejora en pérdida e IoU sobre la misma evaluación proxy.

## Limitaciones y advertencias

- Prototipo de investigación: la model card lo etiqueta como `research-prototype`; no está pensado para producción ni para reconstrucción 3D general.
- Entrada muy restringida: requiere renders ortográficos de objetos centrados sobre fondo negro; no se entrenó con fotos naturales ni con renderizado diferenciable.
- Salida sin malla: el resultado es un PLY de Gaussianas isotrópicas; no hay decodificador de malla ni texturizado.
- Sin condicionamiento por texto: no acepta prompts textuales.
- Métricas limitadas: las publicadas (pérdida y ocupación IoU) se calculan sobre renders proxy y no garantizan fotorrealismo, calidad de vistas noveles, fidelidad de textura ni utilidad en videojuegos.
- Riesgo de duplicados en entrenamiento: la model card admite que pueden quedar casi duplicados tras excluir los 96 assets conocidos de v1.
- Riesgo de alucinación geométrica: un modelo de 306.321 parámetros con rejilla 16³ tiene resolución espacial muy baja, por lo que la geometría predicha será gruesa y poco fiel en objetos complejos.
- Licencia: pesos y código publicados bajo Apache 2.0, pero los datasets subyacentes imponen atribución (CC BY para Scenario; CC0 para Objaverse), y se exige conservar `NOTICE`, `THIRD_PARTY.md` y `ATTRIBUTIONS.json`.
- Idiomas: no aplica; el modelo no procesa texto.
- Estado del proyecto: existe una versión posterior (`forma3d-tiny-3`), por lo que este checkpoint puede estar desactualizado respecto a la línea activa del autor.

## Enlaces

- Hugging Face: https://huggingface.co/Lucasgitguy-co/forma3d-tiny-2
- Colección 3D models: https://huggingface.co/collections/Lucasgitguy-co/3d-models-6aec32e4523500e7a7a8cabd
- Modelo base Forma3D Tiny: https://huggingface.co/Lucasgitguy-co/forma3d-tiny
- Informe técnico (relativo en la model card): `docs/paper.md`, `docs/paper.pdf`, `docs/citation.bib`
- Índice de modelos: `docs/MODEL_INDEX.md`
- Herramienta de calibración: https://github.com/Gitguy268/lvw-calibrate
- Datasets: https://huggingface.co/datasets/allenai/objaverse y https://huggingface.co/datasets/scenario-labs/3d-collection
