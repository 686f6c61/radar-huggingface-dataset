# fdehfdsadfsa/unicarl-xl-secondstep

## Resumen

uniCARL-XL (second step, también llamado unicarl preview 2) es una red neuronal de registro deformable 3D para imágenes médicas (CT, CBCT y RM) perteneciente a la familia uniGradICON, desarrollada en el marco del proyecto uniGradICON del grupo uncbiag. El modelo resuelve el problema del registro de imágenes médicas: estimar una transformación deformable que alinea una imagen móvil con una imagen fija, tarea fundamental en planificación quirúrgica, radioterapia y análisis longitudinal.

Se trata de los pesos que carga la herramienta `unicarl-register` en la rama `unicarl-xl255` de uniGradICON (commit `ba11e62d`). El repositorio ocupa 2,6 GB, lo que sugiere una red de gran tamaño orientada a registro 3D de alta resolución. La relevancia radica en que es un modelo fundacional de registro entrenado con 18 fuentes públicas heterogéneas (CT, RM, PET/CT, microscopía y RM de difusión), lo que permite generalizar entre modalidades sin reentrenamiento.

No se dispone de información sobre arquitectura exacta, número de parámetros ni longitud de contexto; la model card solo documenta el uso, los datos de entrenamiento y la licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (red de registro deformable 3D de la familia uniGradICON) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible (modelo de imagen, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de imagen médica) |
| Licencia | Apache-2.0 |
| Formato de pesos | pesos PyTorch en repositorio de 2,6 GB; fichero `secondstep_50k` con sha256 `ca331db44875620ec1ef08935c2deca4c6aa6b36b9972674b45003445592f4cc` |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna más allá de describirla como una red de registro deformable 3D para CT, CBCT y RM dentro de la familia uniGradICON. El entrenamiento se realizó con `training_scripts/unicarl/datasets.py` de ICON, rama `shard-datasets-attention`, con `public = True`, lo que indica el uso de 18 fuentes públicas.

Las fuentes de entrenamiento son: CT (Pediatric-CT-SEG, AbdomenAtlas, AbdomenCT-1K); RM (DukeLivers, BraTS-Reg, OASIS-1, imágenes de entrenamiento de LUMIR); CT y RM de TCIA (HaN-Seg, CPTAC-UCEC, CPTAC-SAR y un conjunto propio con CMB-CRC, CPTAC-PDA, TCGA-BLCA, CC-Tumor-Heterogeneity, CMB-GEC y CPTAC-SAR); PET/CT (FDG-PET-CT-Lesions, autoPET); microscopía (cerebros de ratón fMOST, BICCN, Zeng y Luo, CC BY 4.0); RM de difusión (ABCD Study, como potencias de grado de armónicos esféricos invariantes a rotación); y datos sintéticos (vistas de anatomix). No se indica el número de tokens ni de iteraciones, ni si hubo etapas de ajuste fino adicionales.

## Capacidades

- Registro deformable 3D entre imágenes médicas de CT, CBCT y RM.
- Alineación de una imagen móvil con una imagen fija mediante una transformación deformable, exportable a fichero HDF5 (`--transform_out transform.hdf5`).
- Generalización entre modalidades gracias al entrenamiento con CT, RM, PET/CT, microscopía y RM de difusión.
- Manejo de imágenes en formato NIfTI (`.nii.gz`) como entrada.
- Integración mediante la herramienta de línea de comandos `unicarl-register`, que descarga los pesos y verifica su sha256.
- No se documentan capacidades de generación de texto, razonamiento, código, tool calling, agentes ni multilingüismo.

## Casos de uso

- Planificación de radioterapia: alinear CT de planificación con CBCT de verificación diaria mediante `unicarl-register`, obteniendo una transformación deformable que permite propagar contornos y dosis entre sesiones.
- Registro longitudinal en oncología: alinear estudios de RM de un mismo paciente tomados en fechas distintas (por ejemplo, seguimiento de tumores cerebrales con datos tipo BraTS-Reg) para cuantificar cambios de volumen.
- Fusión PET/CT: alinear imágenes PET/CT con CT o RM de referencia para localizar lesiones con precisión anatómica, aprovechando el entrenamiento con FDG-PET-CT-Lesions.
- Segmentación asistida por atlas: usar la transformación deformable para propagar etiquetas de un atlas anotado a una imagen del paciente, reduciendo el trabajo de anotación manual.
- Registro de imágenes de microscopía: alinear cerebros de ratón fMOST para estudios de conectómica o neuroanatomía comparada, dado que el modelo se entrenó con datos BICCN.
- Análisis de RM de difusión: registrar mapas de difusión representados como potencias de armónicos esféricos (datos ABCD), útil en estudios de desarrollo cerebral.
- Investigación en registro multimodal: servir como modelo base para comparar métodos de registro deformable en conjuntos públicos de TCIA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. El repositorio de 2,6 GB sugiere que los pesos en precisión de entrenamiento pueden ocupar varios GB; no se especifica la precisión ni el consumo en inferencia.
- GPU recomendadas: no disponible. El registro deformable 3D de alta resolución suele requerir GPU con memoria suficiente para volúmenes 3D; no hay datos concretos en la model card.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: paquete `unigradicon` instalado desde el repositorio de GitHub (rama/commit `ba11e62d`) y la herramienta `unicarl-register`. No se documentan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de imagen).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Como referencia de la misma familia, la model card menciona uniGradICON (MICCAI 2024) y la rama `unicarl-xl255`, pero no ofrece cifras comparativas de parámetros, contexto ni rendimiento.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| uniCARL-XL second step | no disponible | no disponible | no disponible | Apache-2.0 | Hugging Face |
| uniGradICON | no disponible | no disponible | no disponible | Apache-2.0 (según la model card) | GitHub / Hugging Face |
| Otros modelos de registro deformable | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La model card no documenta sesgos, tasas de alucinación ni métricas de error del registro.
- Algunas fuentes de entrenamiento tienen términos no comerciales o de uso restringido: AbdomenAtlas, LUMIR, OASIS, BraTS-Reg y ABCD (bajo certificación de uso de datos del NIMH Data Archive). Aunque los pesos se publican bajo Apache-2.0, el uso comercial debe evaluarse con cuidado por las condiciones de los datos de entrenamiento.
- El modelo está diseñado para imágenes médicas 3D; no es un modelo de lenguaje y no debe usarse para tareas de texto.
- No se especifican requisitos de preprocesado, resolución de entrada ni límites de tamaño de volumen; el usuario debe consultar el código de uniGradICON.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y la fecha de creación es 2026-12-18, lo que indica un modelo muy reciente y sin validación comunitaria documentada.
- La licencia Apache-2.0 se aplica a los pesos y al código de uniGradICON según la model card; no se detallan restricciones adicionales de uso clínico.

## Enlaces

- Hugging Face: https://huggingface.co/fdehfdsadfsa/unicarl-xl-secondstep
- Repositorio uniGradICON (commit referenciado): https://github.com/uncbiag/uniGradICON/tree/ba11e62df5f4809954b64fa4939bf98cfe4f1e3b
- Repositorio uniGradICON (principal): https://github.com/uncbiag/uniGradICON
- Paper uniGradICON (MICCAI 2024): L. Tian et al., *uniGradICON: A foundation model for medical image registration* (no se proporciona URL directa en la información disponible).
