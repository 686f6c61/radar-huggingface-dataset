# Codeninja026/Liver_Tumor_Segmentation_Models_ACET

## Resumen

ACET-Net es un conjunto de modelos de segmentacion 3D de higado y tumores hepaticos en imagenes medicas, publicado por el usuario Codeninja026 en Hugging Face. El repositorio agrupa los pesos de inferencia del modelo completo ACET-Net, dos ablaciones entrenadas con las semillas 44 a 48, y un localizador de higado basado en una 3D U-Net de Stage 1. La nomenclatura ACET corresponde a "Anatomy-Conditioned Error Transport", una propuesta orientada a mejorar la deteccion de lesiones pequenas en segmentacion volumetrica.

El modelo se entrena sobre los conjuntos publicos LiTS y 3DIRCADb, y el repositorio incluye tanto los exports de inferencia como archivos ZIP64 con los historiales completos de entrenamiento (checkpoints, configuraciones y artefactos de las ejecuciones). El tamano del repositorio es de 32,1 GB, lo que refleja la inclusion de estos archivos de entrenamiento ademas de los pesos.

Es relevante para investigadores en imagen medica que necesiten reproducir o comparar metodos de segmentacion 3D con enfasis en lesiones pequenas, ya que el autor publica codigo de fabrica del modelo, scripts de entrenamiento, evaluacion y una aplicacion web de demostracion. No obstante, se trata de artefactos de investigacion no validados para uso clinico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACET-Net (red de segmentacion 3D condicionada por anatomia) y ablaciones; localizador Stage 1 basado en 3D U-Net |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modelo de vision 3D, no de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos en `.pt`, sin cuantizaciones publicadas) |
| Idiomas soportados | no disponible (no aplica; entrada de imagenes medicas) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`.pt`), con archivos `config.json` por semilla y archivos ZIP64 de entrenamiento |

## Arquitectura y entrenamiento

ACET-Net es una arquitectura de segmentacion 3D disenada para la tarea de segmentacion de tumores hepaticos con especial atencion a lesiones pequenas. El nombre completo del proyecto, "Anatomy-Conditioned Error Transport for Small Lesion-Aware 3D Liver Tumor Segmentation", indica que el metodo condiciona la prediccion en informacion anatomica (presumiblemente la mascara de higado) y transporta errores para mejorar la sensibilidad en lesiones de menor tamano. El repositorio incluye ademas un localizador de higado de Stage 1 basado en 3D U-Net, que actua como etapa previa para delimitar la region hepatica.

El entrenamiento se realizo sobre los datasets publicos LiTS y 3DIRCADb, combinados en una copia de Kaggle atribuida por el autor. Se publican exports de inferencia para el modelo completo y dos ablaciones, con semillas 44 a 48, cada una con sus pesos y configuracion. El autor advierte explicitamente que el entrenamiento es estocastico y que no se ha establecido un reentrenamiento bit a bit exacto. No se dispone de informacion sobre numero de tokens, composicion detallada del dataset, ni sobre uso de RLHF o DPO (no aplica a un modelo de segmentacion).

## Capacidades

- Segmentacion 3D de higado y tumores hepaticos en volumenes de imagen medica (TC abdominal, segun los datasets LiTS y 3DIRCADb).
- Localizacion previa del higado mediante el localizador Stage 1 (3D U-Net).
- Deteccion orientada a lesiones pequenas gracias al mecanismo de condicionamiento anatomico y transporte de errores.
- Exportaciones de inferencia para el modelo completo y dos ablaciones entrenadas, utiles para estudios comparativos.
- Incluye aplicacion web de demostracion con comandos para Windows, Linux y Docker.
- No dispone de capacidades de lenguaje, tool calling, agentes ni multilingues; es un modelo puramente de vision 3D.

## Casos de uso

- Investigacion en segmentacion de tumores hepaticos: el modelo se puede cargar con `hf download` para reproducir experimentos sobre LiTS o 3DIRCADb y comparar con baseline 3D U-Net.
- Estudios de ablacion: los exports de las dos ablaciones por semilla permiten analizar el impacto de componentes del metodo ACET en la segmentacion de lesiones pequenas.
- Evaluacion comparativa de metodos: el codigo del repositorio GitHub incluye scripts de evaluacion que permiten regenerar tablas y figuras del manuscrito.
- Prototipado de pipelines de imagen medica: el localizador Stage 1 puede usarse como etapa de preprocesado para acotar la region hepatica antes de aplicar el modelo completo.
- Demostracion interactiva: la aplicacion web incluida (con soporte Docker) permite probar el modelo con el localizador Stage 1 y ACET-Net semilla 44 sobre volumenes de prueba.
- Docencia y formacion: el archivo de entrenamiento completo (checkpoints, historiales, configuraciones) sirve como material didactico para estudiar el ciclo completo de entrenamiento de una red de segmentacion 3D.
- Auditoria de reproducibilidad: los archivos SHA256SUMS y el manifiesto de los ZIP64 permiten verificar la integridad de los artefactos publicados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el tamano del repositorio es de 32,1 GB, pero incluye archivos de entrenamiento; el peso real por modelo no se detalla).
- GPU recomendadas: no disponible; al tratarse de segmentacion 3D volumetrica, se espera necesidad de GPU con memoria suficiente para volumenes 3D, pero no hay datos publicados.
- Cabe en consumer GPU: no disponible.
- Opciones de despliegue: carga directa con PyTorch (`.pt` + `config.json`), aplicacion web con soporte Windows, Linux y Docker; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| ACET-Net (este repo) | Segmentacion 3D de higado/tumores | no disponible | no aplica | no disponible | MIT | Hugging Face + GitHub |
| 3D U-Net (Stage 1 incluido) | Localizador hepatico 3D | no disponible | no aplica | no disponible | MIT (en este repo) | Incluido |
| Otros metodos LiTS/3DIRCADb | Segmentacion 3D | no disponible | no aplica | no disponible | variable | no disponible |

No se dispone de datos suficientes para establecer una comparativa cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- Los modelos son artefactos de investigacion y no han sido validados para uso clinico; no deben emplearse en diagnostico ni en decisiones medicas.
- El entrenamiento es estocastico y no se ha establecido un reentrenamiento bit a bit exacto, lo que limita la reproducibilidad exacta.
- No se publican metricas de rendimiento (Dice, sensibilidad, etc.) en la informacion disponible.
- El uso de los datasets LiTS y 3DIRCADb esta sujeto a los terminos de las fuentes originales y al aviso de atribucion del autor.
- La licencia MIT del repositorio no exime del cumplimiento de las condiciones de uso de los datos de origen.
- No hay informacion sobre sesgos, dominios de generalizacion (por ejemplo, otros tipos de escaner o protocolos) ni sobre comportamiento fuera de distribucion.
- El repositorio es muy grande (32,1 GB) por la inclusion de archivos de entrenamiento; la descarga selectiva de un solo modelo y su `config.json` es la via recomendada.

## Enlaces

- Hugging Face: https://huggingface.co/Codeninja026/Liver_Tumor_Segmentation_Models_ACET
- Repositorio GitHub: https://github.com/Codeninja026/Anatomy-Conditioned-Error-Transport-for-Small-Lesion-Aware-3D-Liver-Tumor-Segmentation
- Guia de reproducibilidad: https://github.com/Codeninja026/Anatomy-Conditioned-Error-Transport-for-Small-Lesion-Aware-3D-Liver-Tumor-Segmentation/blob/main/REPRODUCIBILITY.md
- Guia de la aplicacion web: https://github.com/Codeninja026/Anatomy-Conditioned-Error-Transport-for-Small-Lesion-Aware-3D-Liver-Tumor-Segmentation/blob/main/web_app_full_model/README.md
- Descargador de pesos: https://github.com/Codeninja026/Anatomy-Conditioned-Error-Transport-for-Small-Lesion-Aware-3D-Liver-Tumor-Segmentation/blob/main/web_app_full_model/scripts/download_weights.py
- Aviso de atribucion de datasets: https://github.com/Codeninja026/Anatomy-Conditioned-Error-Transport-for-Small-Lesion-Aware-3D-Liver-Tumor-Segmentation/blob/main/DATASET_ATTRIBUTION.md
- Copia combinada en Kaggle: https://www.kaggle.com/datasets/codeninjalucky/livetumor-dataset-lits-3dircadb1-combined
- Directorio de archivos de entrenamiento: https://huggingface.co/Codeninja026/Liver_Tumor_Segmentation_Models_ACET/tree/main/training_archives
