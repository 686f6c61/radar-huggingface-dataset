# mhshoisob/AdversarialPolypWeights

## Resumen

Repositorio de pesos entrenados del proyecto AdversarialPolypBenchmark, un banco de pruebas centrado en la segmentacion de polipos colorrectales en imagenes de endoscopia. No se trata de un modelo unico, sino de una coleccion de checkpoints correspondientes a 16 arquitecturas de segmentacion distintas, cada una entrenada sobre 5 conjuntos de datos publicos del dominio clinico: ClinicDB, ColonDB, ETIS, KVASIR y SUN-SEG.

El repositorio lo publica el usuario mhshoisob bajo licencia Apache 2.0 y ocupa 13.3 GB, lo que refleja la suma de los 80 ficheros de pesos (16 modelos x 5 datasets) en formato PyTorch (`.pth`). El objetivo declarado es reproducir y comparar el rendimiento de arquitecturas ligeras y basadas en transformer bajo evaluacion adversarial, un escenario relevante para desarrolladores que trabajan en deteccion temprana de cancer colorrectal asistida por IA.

Su relevancia actual radica en que agrupa en un unico lugar pesos comparables de familias muy distintas (UNet, UNeXt, EGE-UNet, EMCAD, SwinUNet, TransUNet, PolypPVT, entre otras), lo que facilita la reproducibilidad de experimentos frente a modelos segmentadores medicos publicados de forma dispersa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Coleccion de 16 arquitecturas de segmentacion (CNN y transformer): MK_UNet_T, UltraLight_VM_UNet, EGE_UNet, CMUNeXt_S, MK_UNet_M, UNeXt, EMCAD_B0, PolypPVT, EMCAD_B2, SwinUNet, SSFormer, PraNet, UNet, AttUNet, PVT_CASCADE, TransUNet |
| Parametros totales | no disponible (varia por modelo; no se publican conteos individuales) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modelos de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos en precision nativa PyTorch, sin versiones cuantizadas publicadas) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | PyTorch (`.pth`) |

## Arquitectura y entrenamiento

El repositorio agrupa checkpoints de 16 arquitecturas de segmentacion semantica, que combinan disenos puramente convolucionales (UNet, AttUNet, UNeXt, CMUNeXt_S, EGE_UNet) con variantes hibridas y basadas en atencion (TransUNet, SwinUNet, SSFormer, PolypPVT, PVT_CASCADE, MK_UNet_T/M, EMCAD_B0/B2, UltraLight_VM_UNet, PraNet). Cada modelo se entrena de forma independiente sobre uno de los cinco datasets de referencia del benchmark (ClinicDB, ColonDB, ETIS, KVASIR, SUN-SEG).

El proyecto se denomina AdversarialPolypBenchmark, lo que sugiere evaluacion bajo perturbaciones adversariales, si bien la model card no detalla el esquema de ataque, la funcion de perdida ni el numero de epocas o imagenes de entrenamiento. No se indica si se aplico aumentacion de datos, entrenamiento multi-dataset conjunto ni tecnicas de regularizacion especificas. Los scripts de entrenamiento y evaluacion se publican en el repositorio de GitHub enlazado, que es la fuente a consultar para detalles concretos del pipeline.

## Capacidades

- Segmentacion binaria de polipos colorrectales en imagenes endoscopias (clasificacion pixel a pixel de lesion frente a fondo).
- 16 arquitecturas distintas entrenadas de forma comparativa sobre los mismos cinco datasets, lo que permite analisis de ablacion entre familias CNN y transformer.
- Pesos especificos por dataset: para cada combinacion modelo-dataset existe un checkpoint `.pth` independiente.
- Modelos ligeros (UltraLight_VM_UNet, UNeXt, CMUNeXt_S) orientados a despliegue en entornos con recursos limitados.
- Modelos basados en transformer (SwinUNet, TransUNet, PolypPVT, SSFormer) para escenarios donde prima la precision.
- No dispone de capacidades de generacion de texto, razonamiento, tool calling ni agentes.

## Casos de uso

- Evaluacion comparativa de segmentadores medicos: entrenar y desplegar cada uno de los 16 modelos sobre un dataset concreto y comparar metricas (Dice, IoU, sensibilidad) en el mismo split, usando los pesos como punto de partida reproducible.
- Prototipado de sistemas de deteccion asistida en endoscopia: integrar uno de los checkpoints (por ejemplo, PolypPVT o EMCAD_B2) en un pipeline de video endoscopico para marcar regiones sospechosas en tiempo real.
- Estudio de robustez adversarial: cargar los pesos como modelos de referencia y someterlos a perturbaciones controladas para medir degradacion de la segmentacion, que es precisamente el objetivo del benchmark.
- Investigacion academica en segmentacion medica: usar los pesos preentrenados como linea base en articulos que comparen arquitecturas CNN frente a transformer en el dominio de polipos.
- Despliegue en dispositivos de borde: seleccionar variantes ligeras (UNeXt, UltraLight_VM_UNet, CMUNeXt_S) para inferencia en hardware modesto dentro de unidades de endoscopia.
- Validacion cruzada entre datasets: reutilizar el mismo modelo entrenado en ClinicDB sobre imagenes de ColonDB o ETIS para analizar generalizacion entre dominios.
- Educacion y demostraciones: el repositorio sirve como material didactico para explicar diferencias arquitectonicas entre familias de segmentadores con pesos reales cargables via `snapshot_download`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tabla de metricas (Dice, IoU, HD95 u otras) para ninguno de los 16 modelos ni de los cinco datasets. Los resultados, si existen, estarian en el repositorio de GitHub del proyecto.

## Requisitos de hardware

- VRAM estimada: los pesos ocupan 13.3 GB en total (80 checkpoints); un checkpoint individual probablemente ocupa una fraccion, aunque no se detalla. La VRAM necesaria por inferencia depende del modelo concreto (las variantes UltraLight y UNeXt son ligeras; SwinUNet y TransUNet son las mas pesadas).
- GPU recomendadas: no disponible en la documentacion. Por el tipo de tareas (segmentacion de imagenes endoscopias de resolucion tipica 256x256 a 512x512) las variantes ligeras deberian caber en GPU consumer como RTX 3060/4060 o superiores; los modelos transformer suelen requerir RTX 3090/4090 o GPUs de datacenter (A100, H100) para lotes grandes.
- Cabe en GPU consumer: previsiblemente si para las variantes ligeras (no confirmado en la model card).
- Opciones de despliegue: los pesos son `.pth` de PyTorch, por lo que el despliegue se realiza con PyTorch nativo; no se publican versiones ONNX, TensorRT ni GGUF. El pipeline de inferencia debe tomarse del repositorio de GitHub.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Datasets | Licencia | Disponibilidad |
|---|---|---|---|---|
| AdversarialPolypWeights (este repo) | Coleccion de 16 segmentadores | ClinicDB, ColonDB, ETIS, KVASIR, SUN-SEG | Apache 2.0 | Hugging Face + GitHub |
| PraNet (checkpoint original) | Segmentador CNN especifico para polipos | Kvasir-SEG, CVC-ClinicDB | Uso academico (revisar repo) | GitHub del autor original |
| TransUNet (checkpoint original) | Segmentador hibrido transformer | Synapse, datasets polipo | MIT/uso academico segun repo | GitHub del autor original |
| PolypPVT | Segmentador basado en PVT | Kvasir-SEG, CVC-ClinicDB | no disponible | Repositorio del proyecto |

El valor diferencial de este repositorio es el empaquetado unificado de 16 arquitecturas comparables bajo una unica licencia permisiva (Apache 2.0) y la organizacion por dataset, algo que los repositorios originales de cada modelo rara vez ofrecen. En contrapartida, otros proyectos como PraNet o TransUNet publican metricas detalladas en sus papers, mientras que este repositorio no incluye resultados.

## Limitaciones y advertencias

- No se publican metricas de rendimiento, por lo que no hay evidencia documentada en el repo sobre la calidad de estos checkpoints.
- No se indica el esquema de entrenamiento (epocas, optimizador, aumentacion, splits exactos), lo que dificulta la reproducibilidad completa sin acudir al codigo en GitHub.
- Destinado exclusivamente a segmentacion de imagenes de polipos; no es un modelo general ni de lenguaje.
- No se detalla la robustez frente a dominios distintos a los cinco datasets publicados.
- Licencia Apache 2.0: aunque permite uso comercial, hay que revisar las condiciones de los datasets originales (ClinicDB, ColonDB, ETIS, KVASIR, SUN-SEG) que pueden tener restricciones medicas o academicas adicionales.
- Uso clinico: estos pesos no han sido validados para diagnostico real; cualquier aplicacion medica requiere validacion prospectiva y aprobacion regulatoria.
- No existe documentacion sobre sesgos: los datasets de polipos estan dominados por imagenes de poblaciones y equipos especificos, lo que puede limitar la generalizacion.
- El repositorio tiene 0 descargas en el momento del analisis y fue creado el 22 de diciembre de 2026; es un proyecto reciente sin verificacion comunitaria.

## Enlaces

- [Hugging Face: mhshoisob/AdversarialPolypWeights](https://huggingface.co/mhshoisob/AdversarialPolypWeights)
- [GitHub: AdversarialPolypBenchmark](https://github.com/shoisob2004037/AdversarialPolypBenchmark)
