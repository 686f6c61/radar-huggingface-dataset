# CaiYuanhao/Retinexformer

## Resumen

Retinexformer es un modelo de vision por computador para la mejora de imagenes en condiciones de baja iluminacion (low-light image enhancement). Lo desarrollan Yuanhao Cai, Hao Bian, Jing Lin, Haoqian Wang, Radu Timofte y Yulun Zhang, y se presento en ICCV 2023. Resuelve el problema de las imagenes capturadas con poca luz, que presentan ruido, colores lavados y perdida de detalle, mediante un marco de una sola etapa basado en la teoria Retinex: estima el mapa de iluminacion para aclarar la entrada y, en el mismo paso, restaura las corrupciones asociadas a la captura y amplificacion.

La innovacion principal es el Illumination-Guided Transformer, que utiliza las caracteristicas de iluminacion para guiar las interacciones entre regiones con condiciones de luz distintas dentro de la misma imagen. A diferencia de los enfoques de multiples etapas (que primero estiman la iluminacion y luego restauran), Retinexformer lo hace de forma conjunta, lo que reduce artefactos y errores acumulados.

El repositorio de Hugging Face distribuye checkpoints en PyTorch para nueve conjuntos de datos (LOL-v1, LOL-v2-real, LOL-v2-synthetic, SID, SMID, SDSD-indoor, SDSD-outdoor, MIT-Adobe FiveK y variantes NTIRE 2024). Es relevante porque fue la base de la solucion ganadora en los retos NTIRE 2025 y NTIRE 2026 de mejora de baja iluminacion, y quedo subcampeon en NTIRE 2024.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer guiado por iluminacion (Illumination-Guided Transformer), marco Retinex de una etapa |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen, no de texto) |
| Tipos de cuantizacion | no disponible (checkpoints en precision completa PyTorch) |
| Idiomas soportados | no aplica (procesa imagenes; la model card declara `en` para documentacion) |
| Licencia | no disponible |
| Formato de pesos | `.pth` (PyTorch state dict) |

## Arquitectura y entrenamiento

Retinexformer adopta un diseno de una sola etapa fundamentado en el modelo Retinex. En lugar de descomponer la imagen en reflectancia e iluminacion de forma secuencial, estima un mapa de iluminacion y lo usa como senal de guia dentro de un transformer. El componente central, el Illumination-Guided Transformer, incorpora las caracteristicas de iluminacion en el mecanismo de atencion para modular las interacciones entre regiones con distinta exposicion, evitando que zonas muy oscuras y muy claras se contaminen mutuamente durante la restauracion.

El modelo se entrena de forma supervisada sobre pares de imagenes de baja y alta iluminacion en cada uno de los conjuntos de datos para los que se publican checkpoints. Los detalles sobre numero de tokens, composicion exacta del dataset, uso de RLHF/DPO (no aplicable en vision) o tecnicas de aumento de datos no estan disponibles en la informacion proporcionada. La model card remite al repositorio de GitHub y al paper de arXiv para la implementacion y las configuraciones de entrenamiento.

## Capacidades

- Mejora de imagenes con baja iluminacion en una sola pasada, con estimacion implicita de iluminacion.
- Restauracion de ruido, color y detalle asociados a la captura en condiciones de poca luz.
- Generalizacion a multiples dominios mediante checkpoints especificos: interiores, exteriores, escenas nocturnas, fotografia de consumo y fotografia profesional.
- Procesamiento de imagenes a resolucion completa (los ejemplos del repositorio incluyen comparaciones a resolucion completa).
- Ajuste de brillo de salida y gamma en el demo de Gradio.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo de image-to-image puro.
- No tiene capacidades multilingues ni de generacion de texto.

## Casos de uso

- Fotografia nocturna en movil: el checkpoint adecuado (por ejemplo, LOL-v2-real o SDSD-outdoor) se puede integrar en el pipeline de camara para aclarar capturas con poca luz antes de guardar el JPEG, reduciendo el ruido visible sin necesidad de exposiciones largas.
- Vigilancia y videovigilancia: aplicar Retinexformer a fotogramas de camaras IP en entornos con iluminacion escasa (SDSD-indoor/outdoor) para mejorar la visibilidad antes de pasarlos a un detector de objetos o a un sistema de reconocimiento.
- Restauracion de fotografia de consumo: usar el checkpoint FiveK para realzar fotos subexpuestas de archivos personales, con control de gamma y brillo para preservar el aspecto natural.
- Preprocesado para vision artificial: mejorar imagenes de entrada a modelos de deteccion, segmentacion o reconocimiento facial que rinden peor con poca luz, actuando como etapa previa en el pipeline.
- Automocion y robots: mejorar la percepcion en entornos nocturnos o tuneles antes de alimentar los modulos de navegacion o deteccion de obstaculos.
- Investigacion en restauracion de imagen: usar los checkpoints y configuraciones como baseline reproducible para comparar nuevos metodos de mejora de baja iluminacion (el modelo es referencia en los retos NTIRE).
- Demo interactivo: desplegar el espacio de Gradio con ZeroGPU para que usuarios finales prueben la mejora subiendo sus propias imagenes sin instalacion local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona los logros en los retos NTIRE (subcampeon en NTIRE 2024, base de las soluciones ganadoras en NTIRE 2025 y NTIRE 2026) y remite a los informes de los retos y al paper de arXiv para las metricas, pero no incluye cifras concretas (PSNR, SSIM, LPIPS) en el texto proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El tamano del repositorio es de 0,1 GB, lo que sugiere que los checkpoints son ligeros, pero no se especifica el consumo en GPU.
- GPU recomendadas: no disponible. El demo oficial usa ZeroGPU de Hugging Face, lo que indica que el modelo cabe en GPUs de consumo, pero no se detallan modelos concretos.
- Cabe en GPU de consumo: probablemente si, dado el tamano del repositorio, aunque no hay confirmacion explicita.
- Opciones de despliegue: PyTorch nativo (los checkpoints son `.pth`), espacio de Gradio con ZeroGPU. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de imagen).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye comparaciones con otros modelos de mejora de baja iluminacion (como Zero-DCE, KinD, URetinex-Net o SCI) ni datos de rendimiento que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; es imprescindible contactar con el autor o revisar el repositorio de GitHub antes de usarlo en produccion.
- Dependencia del checkpoint: cada checkpoint esta entrenado para un dominio concreto (interiores, exteriores, fotografia profesional, etc.); usar el checkpoint equivocado puede producir resultados suboptimos o artefactos.
- Riesgo de sobreaclarado o alteracion de color: al estimar iluminacion, el modelo puede cambiar la tonalidad o el contraste de forma no deseada en escenas con fuentes de luz mixtas.
- Requiere la implementacion y configuracion del repositorio de GitHub; el checkpoint por si solo no es autosuficiente.
- No es un modelo generativo de texto ni de imagen: no soporta prompts, tool calling ni agentes.
- No se documentan sesgos especificos, pero al ser un modelo entrenado en datasets de fotografia, puede rendir peor en dominios no representados (imagenes medicas, satelitales, microscopia).
- No hay informacion sobre cuantizacion ni optimizacion para despliegue en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/CaiYuanhao/Retinexformer
- Demo Gradio: https://huggingface.co/spaces/CaiYuanhao/Retinexformer
- Paper arXiv: https://arxiv.org/abs/2303.06705
- Repositorio GitHub: https://github.com/caiyuanhao1998/Retinexformer
- Leaderboard NTIRE 2024: https://codalab.lisn.upsaclay.fr/competitions/17640#results
- Reto NTIRE 2025: https://codalab.lisn.upsaclay.fr/competitions/21636
- Informe NTIRE 2025 (CVPRW): https://openaccess.thecvf.com/content/CVPR2025W/NTIRE/papers/Liu_NTIRE_2025_Challenge_on_Low_Light_Image_Enhancement_Methods_and_CVPRW_2025_paper.pdf
- Paper FusionNet (NTIRE 2025): https://openaccess.thecvf.com/content/CVPR2025W/NTIRE/papers/Shi_FusionNet_Multi-model_Linear_Fusion_Framework_for_Low-light_Image_Enhancement_CVPRW_2025_paper.pdf
- Reto NTIRE 2026: https://www.codabench.org/competitions/13382/
- Informe NTIRE 2026: https://arxiv.org/abs/2605.02212
- Explicacion en Zhihu: https://zhuanlan.zhihu.com/p/657927878
