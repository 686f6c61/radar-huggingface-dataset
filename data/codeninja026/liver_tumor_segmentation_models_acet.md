# Codeninja026/Liver_Tumor_Segmentation_Models_ACET

## Resumen

ACET-Net es un modelo de segmentacion 3D de tumores hepaticos en tomografias computerizadas (CT), desarrollado por el autor Codeninja026 en el contexto de un estudio sobre deteccion de lesiones pequenas. El repositorio de Hugging Face, de 33,5 GB, no contiene un modelo de lenguaje sino un archivo de investigacion: checkpoints congelados entrenados sobre el conjunto LiTS, la evaluacion externa auditada de 180 casos del conjunto TCIA Colorectal-Liver-Metastases y los enlaces de reproducibilidad del estudio. La propuesta tecnica, "Anatomy-Conditioned Error Transport" (transporte de error condicionado por anatomia), se evalua frente a una 3D U-Net propia y a variantes ablacionadas (sin rama anatomica y sin rama de verificacion).

Es relevante ahora porque publica resultados de segmentacion de metastasis colorrectales en un conjunto externo (Dice tumoral de 0,5812 con la variante completa) junto con las metricas internas de LiTS (Dice 0,737), algo poco habitual en artefactos de investigacion de imagen medica, donde a menudo solo se reportan metricas del conjunto de entrenamiento. Los pesos se distribuyen en formato PyTorch (`.pt`) con ficheros `config.json` por semilla, y la licencia MIT permite reutilizacion con atribucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal convolucional 3D de segmentacion (ACET-Net, variante de tipo U-Net con condicionamiento anatomico y rama de verificacion); detalles de capas no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no aplica (entrada volumetrica de CT; dimensiones del parche no disponibles) |
| Tipos de cuantizacion | no disponible (pesos distribuidos en precision completa de PyTorch) |
| Idiomas soportados | no disponible (modalidad de imagen medica, no texto) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`.pt`) con `config.json` por semilla; archivos ZIP64 con los historiales de entrenamiento |

## Arquitectura y entrenamiento

ACET-Net es una red de segmentacion volumetrica 3D para CT abdominal, disenada especificamente para lesiones hepaticas pequenas. La model card describe tres componentes principales en la variante completa: una rama de localizacion de higado (Stage 1 localizer en la aplicacion web), el mecanismo de transporte de error condicionado por anatomia y una rama de verificacion. El estudio publica ablaciones de cada componente: ACET-anatomy-off (sin condicionamiento anatomico) y ACET-verification-off (sin verificacion), ademas de una 3D U-Net de referencia del mismo autor. El repositorio no detalla el numero de capas, canales, funcion de perdida ni resolucion de entrenamiento; esos datos estan, segun la model card, en las configuraciones incluidas en los archivos de entrenamiento y en el repositorio de GitHub.

El entrenamiento utiliza exclusivamente los 131 pares CT/etiqueta del conjunto LiTS (Liver Tumor Segmentation Benchmark), respetando los terminos originales de la fuente. No se emplean datos del conjunto colorrectal en el entrenamiento: la evaluacion externa se hace sobre 180 casos preparados de TCIA Colorectal-Liver-Metastases (DOI 10.7937/QXK2-QG03) descritos por Simpson et al. (Scientific Data, 2024). Cada modelo se evalua con cinco historiales completos de 20 epocas, y el Dice tumoral de validacion se promedia sobre esos cinco historiales. No se indica uso de RLHF, DPO ni tecnicas de ajuste por preferencias, algo esperable en un modelo de segmentacion. Se reportan tambien ASD (distancia media de superficie), HD95 (distancia de Hausdorff al percentil 95) y RVD (diferencia volumetrica relativa) por semilla.

## Capacidades

- Segmentacion 3D de tumores hepaticos en CT a partir de un volumen de entrada; produce una mascara volumetrica de la lesion.
- Localizacion previa del higado mediante el Stage 1 localizer incluido en la aplicacion web del repositorio.
- Evaluacion de metastasis colorrectales fuera de dominio (conjunto externo TCIA de 180 casos), con metricas agregadas publicadas.
- Ablaciones reproducibles: variantes sin rama anatomica, sin verificacion y 3D U-Net de referencia, utiles para analisis comparativo de componentes.
- Flujo de inferencia en dos etapas (Stage 1 -> transferencia de ROI -> Stage 2) demostrado en la aplicacion web del autor.
- No dispone de tool calling, function calling, capacidades de agentes, razonamiento multi-paso, ni procesamiento de texto, audio o vision natural.
- No es multilingue en el sentido habitual: trabaja con datos de imagen y metadata, no con lenguaje natural.

## Casos de uso

- Investigacion en segmentacion de metastasis hepaticas: usar los checkpoints de LiTS para reproducir el protocolo de evaluacion externa sobre los 180 casos de TCIA y comparar contra el baseline 3D U-Net incluido en el mismo repositorio.
- Ablaciones academicas: cargar `ACET-anatomy-off` o `ACET-verification-off` junto con la `config.json` de cada semilla para medir cuantitativamente la contribucion de cada rama en articulos propios o revisiones.
- Desarrollo de aplicaciones de investigacion en imagen medica: la aplicacion web incluida (con comandos para Windows, Linux y Docker) sirve de base para prototipos de visor de segmentacion con el flujo Stage 1 -> ROI -> Stage 2.
- Benchmark de metodos de segmentacion 3D: los pesos y los historiales de entrenamiento completos permiten entrenar variantes propias bajo las mismas condiciones y comparar con las cifras publicadas (Dice 0,737 en LiTS; 0,5812 en colorrectal externo).
- Validacion de tuberias de inferencia clinica de investigacion: usar los checkpoints congelados para comprobar un pipeline PACS/DICOM propio antes de invertir en entrenamiento, dada la licencia MIT.
- Analisis de robustez fuera de dominio: emplear la brecha de rendimiento entre LiTS (0,737) y el conjunto colorrectal externo (0,5812) como referencia para estudios de generalizacion; la distancia de rendimiento es una fuente de datos concreta para investigacion sobre dominio shift.

## Benchmarks y rendimiento

Resultados publicados en la model card (ACET-Net y baseline propio 3D U-Net, mas filas de contexto de Song et al., Sensors 2025, 25, 1814):

| Metodo | LiTS tumor Dice | Precisión | Recall | TCIA colorrectal externo tumor Dice |
|---|---:|---:|---:|---:|
| ACET-full (este repositorio) | 0,737 ± 0,030 | 0,741 ± 0,058 | 0,735 ± 0,005 | 0,5812 ± 0,0113 |
| ACET-anatomy-off | 0,746 ± 0,008 | 0,761 ± 0,019 | 0,733 ± 0,005 | 0,5799 ± 0,0071 |
| ACET-verification-off | 0,741 ± 0,017 | 0,746 ± 0,035 | 0,738 ± 0,001 | 0,5789 ± 0,0048 |
| 3D U-Net (mismo autor) | 0,746 ± 0,005 | 0,774 ± 0,014 | 0,721 ± 0,005 | 0,5716 ± 0,0074 |
| ELANRes-MSCA-UNet (Song et al., Table 8) | 0,729 | 0,564 | 0,508 | no disponible |
| U-Net (Song et al., Table 4) | 0,583 | 0,552 | 0,383 | no disponible |

Notas del autor: la comparacion con Song et al. es descriptiva, no head-to-head, porque difieren split, preprocesamiento, region de inferencia y agregacion. El ASD medio es alto por colas severas (falsos negativos o falsos positivos grandes); la mediana de pacientes dentro de cada semilla esta en torno a 5,8-6,5 mm. Las cifras de ASD, HD95 y RVD por semilla estan en los CSV del repositorio de GitHub, no en la model card.

## Requisitos de hardware

- VRAM estimada: no disponible; depende del volumen de entrada y del tamano de parche, que la model card no detalla. El repositorio ocupa 33,5 GB por incluir cuatro archivos ZIP64 con historiales de entrenamiento completos, no porque un checkpoint individual pese eso.
- GPUs recomendadas: no disponible; al ser una red 3D de segmentacion con inferencia sobre volumen completo, conviene una GPU con al menos 16-24 GB (RTX 3090/4090, A100, H100) para volumenes de CT de cuerpo completo, aunque no hay cifras publicadas.
- GPU consumer: plausible en RTX 4090 con inferencia por bloques o ROI (la aplicacion usa el localizer Stage 1 y una transferencia de ROI), pero la model card no publica requisitos de VRAM ni tiempos.
- Opciones de despliegue: script propio del repositorio de GitHub (`hf download` de un modelo y su `config.json`), aplicacion web del autor con comandos para Windows, Linux y Docker, y el descargador de pesos `download_weights.py`. No hay soporte declarado para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles. La model card enlaza un GIF de demostracion del flujo completo Stage 1 -> ROI -> Stage 2 pero no publica tiempos por caso.

## Comparativa con modelos similares

| Modelo | Tipo | Licencia | Disponibilidad | Dice tumoral LiTS | Dice externo colorrectal |
|---|---|---|---|---:|---:|
| ACET-full (este repo) | CNN 3D de segmentacion con condicionamiento anatomico | MIT | Hugging Face + GitHub | 0,737 ± 0,030 | 0,5812 ± 0,0113 |
| 3D U-Net (mismo autor) | CNN 3D U-Net baseline | MIT (en el mismo repo) | Incluido en el repositorio | 0,746 ± 0,005 | 0,5716 ± 0,0074 |
| ELANRes-MSCA-UNet (Song et al.) | CNN 3D con modulos de atencion | no disponible | Articulo (Sensors 2025) | 0,729 | no disponible |
| U-Net (Song et al.) | CNN 2D/3D clasica | no disponible | Articulo (Sensors 2025) | 0,583 | no disponible |

No se han identificado en la informacion proporcionada otros modelos comparables con pesos abiertos y evaluacion externa colorrectal; las filas de Song et al. son de contexto y no una comparacion con condiciones alineadas.

## Limitaciones y advertencias

- Uso clinico no validado: la model card indica explicitamente que son artefactos de investigacion sin validacion para uso clinico.
- Dominio de entrenamiento restringido: solo LiTS (131 pares CT/etiqueta); el rendimiento fuera de dominio cae de 0,737 a 0,5812 de Dice tumoral en el conjunto colorrectal externo.
- Resultados internos del repositorio: dentro de sus propias semillas, la variante completa no supera a la 3D U-Net ni a ACET-anatomy-off en Dice interno y precision; las diferencias estan dentro de desviaciones estandar pequenas, por lo que la ventaja de la variante completa es mas clara en el conjunto externo.
- ASD medio sensible a colas: pocos casos con fallos grandes o falsos positivos extensos disparan la media; hay que mirar medianas por paciente (5,8-6,5 mm) para una lectura realista.
- Datos de pacientes: el repositorio no incluye imagenes originales ni identificadores; solo metricas agregadas y conteos de auditoria. Quien necesite inferencia debe descargar LiTS y TCIA bajo sus propios terminos.
- Restricciones de licencia: la licencia del repositorio es MIT, pero los datos LiTS tienen terminos propios que deben respetarse; el conjunto TCIA se cita con DOI 10.7937/QXK2-QG03.
- Riesgo de alucinacion no aplica en el sentido linguistico; el riesgo equivalente es sobre-segmentacion o perdida de lesiones pequenas, agravado por el comportamiento en cola descrito en ASD.
- Repositorio con cero descargas y cero likes en el momento de la consulta; la fecha de actualizacion es muy reciente (2026-12-28) y no hay validacion independiente por terceros en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Codeninja026/Liver_Tumor_Segmentation_Models_ACET
- Directorio de archivos de entrenamiento: https://huggingface.co/Codeninja026/Liver_Tumor_Segmentation_Models_ACET/tree/main/training_archives
- Repositorio de codigo en GitHub: https://github.com/Codeninja026/Anatomy-Conditioned-Error-Transport-for-Small-Lesion-Aware-3D-Liver-Tumor-Segmentation
- Guia de reproducibilidad: https://github.com/Codeninja026/Anatomy-Conditioned-Error-Transport-for-Small-Lesion-Aware-3D-Liver-Tumor-Segmentation/blob/main/REPRODUCIBILITY.md
- Guia de la aplicacion web: https://github.com/Codeninja026/Anatomy-Conditioned-Error-Transport-for-Small-Lesion-Aware-3D-Liver-Tumor-Segmentation/blob/main/web_app_full_model/README.md
- Descargador de pesos: https://github.com/Codeninja026/Anatomy-Conditioned-Error-Transport-for-Small-Lesion-Aware-3D-Liver-Tumor-Segmentation/blob/main/web_app_full_model/scripts/download_weights.py
- Demo del flujo Stage 1 -> ROI -> Stage 2 (GIF): https://github.com/Codeninja026/Anatomy-Conditioned-Error-Transport-for-Small-Lesion-Aware-3D-Liver-Tumor-Segmentation/blob/main/assets/demo/acet_9mm_workflow.gif
- Conjunto LiTS (CodaLab): https://competitions.codalab.org/competitions/17094
- Conjunto TCIA Colorectal-Liver-Metastases: https://www.cancerimagingarchive.net/collection/colorectal-liver-metastases/
- DOI del conjunto TCIA: https://doi.org/10.7937/QXK2-QG03
- Articulo de descripcion del conjunto (Simpson et al., Scientific Data 2024): https://doi.org/10.1038/s41597-024-02981-2
- Articulo de contexto comparativo (Song et al., Sensors 2025, 25, 1814): https://doi.org/10.3390/s25061814
