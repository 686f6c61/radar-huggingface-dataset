# CaiYuanhao/Retinexformer

## Resumen

Retinexformer es un modelo de vision por computador para la mejora de imagenes con poca luz (low-light image enhancement), desarrollado por Yuanhao Cai, Hao Bian, Jing Lin, Haoqian Wang, Radu Timofte y Yulun Zhang, y presentado en ICCV 2023. A diferencia de los modelos de lenguaje, se trata de una red imagen-a-imagen (image-to-image) basada en un transformer guiado por iluminacion, que estima la iluminacion de la escena para aclarar la entrada y, en la misma etapa, restaurar las corrupciones asociadas a la captura y amplificacion con poca luz.

El repositorio de Hugging Face distribuye checkpoints de PyTorch (formato `.pth`) para multiples conjuntos de datos (LOL-v1, LOL-v2-real, LOL-v2-synthetic, SID, SMID) y checkpoints de la competicion NTIRE 2024, con un total de nueve checkpoints segun la model card. El modelo ha tenido relevancia competitiva: fue subcampeon en el NTIRE 2024 Low-Light Image Enhancement Challenge y sirvio de base para las soluciones ganadoras de NTIRE 2025 y NTIRE 2026.

El tamano del repositorio es de 0,1 GB, lo que indica un modelo compacto de investigacion, con 146 descargas y 3 likes en el momento de la consulta. La informacion sobre licencia, parametros exactos y contexto no esta disponible en los datos proporcionados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer guiado por iluminacion (Illumination-Guided Transformer) sobre marco Retinex de una etapa |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (etiqueta de idioma "en" en metadatos) |
| Licencia | no disponible |
| Formato de pesos | PyTorch (`.pth`, checkpoints `.pth`) |

## Arquitectura y entrenamiento

Retinexformer emplea un marco Retinex de una sola etapa combinado con un transformer. El modelo estima la iluminacion de la imagen de entrada para aclararla, y al mismo tiempo restaura las corrupciones tipicas de la captura con poca luz y de la posterior amplificacion. El componente clave es un Illumination-Guided Transformer que utiliza las caracteristicas de iluminacion para guiar las interacciones entre regiones de la imagen con condiciones de luz distintas, evitando los artefactos que aparecen cuando se procesan de forma uniforme zonas muy oscuras y zonas ya bien iluminadas.

Los checkpoints distribuidos corresponden a distintos conjuntos de datos de entrenamiento y evaluacion: LOL-v1, LOL-v2-real, LOL-v2-synthetic, SID y SMID, cada uno con su fichero de configuracion en el repositorio de codigo (`Options/RetinexFormer_*.yml`). No se dispone en la informacion proporcionada de datos sobre el numero de tokens o imagenes de entrenamiento, la composicion del dataset ni el uso de tecnicas de ajuste como RLHF o DPO (no aplicables a un modelo de imagen). Tampoco se detallan innovaciones adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Mejora de imagenes con poca luz (low-light image enhancement) mediante estimacion de iluminacion y restauracion en una sola etapa.
- Restauracion de imagenes (image restoration) y correccion de corrupciones asociadas a la captura con poca luz.
- Procesamiento imagen-a-imagen (pipeline `image-to-image`) con salida en formato de imagen (PNG en la demo).
- Interaccion guiada por iluminacion entre regiones con distintas condiciones de luz.
- Ajuste de brillo de salida y parametro Gamma en la demo online.
- Soporte de multiples dominios de datos mediante checkpoints especificos (LOL-v1, LOL-v2-real, LOL-v2-synthetic, SID, SMID y NTIRE 2024).
- No dispone de capacidades de generacion de texto, razonamiento, codigo, matematicas, tool calling, agentes ni procesamiento de audio.

## Casos de uso

- Fotografia nocturna en dispositivos moviles: el modelo puede integrarse en un pipeline de camara para aclarar capturas con poca luz y reducir el ruido y los artefactos de amplificacion, usando el checkpoint LOL-v2-real como punto de partida.
- Vigilancia y videovigilancia: mejora de fotogramas de camaras de seguridad en entornos oscuros, donde el modelo restaura detalle en zonas de baja iluminacion sin necesidad de hardware adicional.
- Imagenes medicas o cientificas de baja exposicion: restauracion de capturas con iluminacion insuficiente para facilitar el analisis posterior, aprovechando la capacidad de estimar iluminacion y corregir corrupciones.
- Fotografia astronomica y de paisaje nocturno: mejora de imagenes RAW o JPEG de escenas nocturnas, ajustando el brillo de salida y Gamma para controlar la exposicion final.
- Preprocesado para pipelines de vision por computador: como etapa previa a modelos de deteccion, segmentacion o reconocimiento, para mejorar la visibilidad de escenas oscuras antes de la inferencia.
- Investigacion y competiciones de restauracion de imagen: uso de los checkpoints NTIRE 2024 como linea base reproducible en experimentos de low-light enhancement, dado que el modelo fue subcampeon en la edicion de 2024.
- Demo interactiva en navegador: la demo Gradio con ZeroGPU permite probar los nueve checkpoints sin instalacion local, util para evaluacion rapida de resultados cualitativos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; el tamano del repositorio es de 0,1 GB, lo que sugiere un modelo compacto apto para GPU de consumo, pero no se confirma.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible de forma explicita; la demo online usa ZeroGPU de Hugging Face Spaces, lo que indica que la inferencia puede ejecutarse en hardware de gama moderada.
- Opciones de despliegue: PyTorch (checkpoints `.pth` con la implementacion y configuracion del repositorio de GitHub), demo Gradio en Hugging Face Spaces con aceleracion ZeroGPU. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de imagen).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos de modelos comparables de la misma categoria (mejora de imagenes con poca luz) ni de sus especificaciones. No disponible.

## Limitaciones y advertencias

- La licencia no esta disponible en los datos proporcionados, por lo que no se puede confirmar si el uso comercial esta permitido; conviene consultar el repositorio de GitHub antes de usarlo en produccion.
- El modelo esta especializado en mejora de imagenes con poca luz y no cubre otras tareas de vision ni de lenguaje.
- Los checkpoints estan vinculados a conjuntos de datos concretos (LOL-v1, LOL-v2, SID, SMID, NTIRE 2024); el rendimiento puede degradarse fuera de las condiciones de captura de esos datasets.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion (no aplicable en el sentido de modelos de lenguaje, pero si posible generacion de artefactos visuales) ni limitaciones de idioma.
- Requiere usar la implementacion y configuracion del repositorio de GitHub; los checkpoints `.pth` no son autocontenidos sin el codigo correspondiente.
- No se han publicado benchmarks en la informacion disponible, por lo que no se pueden verificar metricas objetivas de calidad.

## Enlaces

- Hugging Face: https://huggingface.co/CaiYuanhao/Retinexformer
- Paper (arXiv): https://arxiv.org/abs/2303.06705
- Proyecto: https://caiyuanhao1998.github.io/project/Retinexformer/
- GitHub: https://github.com/caiyuanhao1998/Retinexformer
- Demo online (Gradio): https://huggingface.co/spaces/CaiYuanhao/Retinexformer
- Leaderboard NTIRE 2024: https://codalab.lisn.upsaclay.fr/competitions/17640#results
- Articulo en Zhihu: https://zhuanlan.zhihu.com/p/657927878
- Challenge NTIRE 2025: https://codalab.lisn.upsaclay.fr/competitions/21636
- Informe NTIRE 2025 (CVPRW): https://openaccess.thecvf.com/content/CVPR2025W/NTIRE/papers/Liu_NTIRE_2025_Challenge_on_Low_Light_Image_Enhancement_Methods_and_CVPRW_2025_paper.pdf
- Paper FusionNet (NTIRE 2025): https://openaccess.thecvf.com/content/CVPR2025W/NTIRE/papers/Shi_FusionNet_Multi-model_Linear_Fusion_Framework_for_Low-light_Image_Enhancement_CVPRW_2025_paper.pdf
- Challenge NTIRE 2026: https://www.codabench.org/competitions/13382/
- Informe NTIRE 2026 (arXiv): https://arxiv.org/abs/2605.02212
