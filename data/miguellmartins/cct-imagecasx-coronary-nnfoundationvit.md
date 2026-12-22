# miguellmartins/cct-imagecasx-coronary-nnfoundationvit

## Resumen

`miguellmartins/cct-imagecasx-coronary-nnfoundationvit` es un modelo de segmentacion binaria de arterias coronarias en angio-TC coronaria (CCTA), publicado por el usuario miguellmartins. Se construye afinando el backbone fundacional `MIC-DKFZ/nnFoundationViT`, un Primus ViT de 674 millones de parametros preentrenado de forma autosupervisada sobre 2,1 millones de volumenes, mediante el entrenador `PretrainedTrainer_Primusx` de nnU-Net 2.9.0.

El modelo resuelve la extraccion automatica de la mascara de arterias coronarias (1 = arteria coronaria) a partir de volumenes NIfTI en unidades Hounsfield, y reporta un Dice de test de 0,923 sobre los 160 escaneos de test del split oficial de ImageCAS-X (fold 0). Su relevancia radica en que aplica un modelo fundacional de imagen medica 3D a una tarea clinica concreta, con scripts de inferencia y visualizacion incluidos en el repositorio (2,2 GB).

La licencia es restrictiva: pesos preentrenados bajo CC BY-SA 4.0, escaneos de ImageCAS bajo CC BY-NC 4.0 y etiquetas de ImageCAS-X bajo CC BY 4.0, por lo que el uso queda limitado a investigacion no comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Primus ViT (nnFoundationViT) con encoder y decoder completos, entrenado con nnU-Net 2.9.0 |
| Parametros totales | 674 M (red base nnFoundationViT) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de segmentacion 3D por parches de 192³) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de imagen, sin componente de texto) |
| Licencia | other (pesos CC BY-SA 4.0; datos ImageCAS CC BY-NC 4.0; etiquetas ImageCAS-X CC BY 4.0) |
| Formato de pesos | checkpoint nnU-Net (`checkpoint_final`), sin estado del optimizador |
| Tamano del repositorio | 2,2 GB |
| Modalidad de entrada | CCTA en NIfTI, unidades Hounsfield |
| Salida | mascara binaria NIfTI (1 = arteria coronaria) |

## Arquitectura y entrenamiento

El modelo es un Vision Transformer 3D de tipo Primus ViT (nnFoundationViT) con 674 M de parametros, preentrenado de forma autosupervisada sobre 2,1 millones de volumenes por MIC-DKFZ. El ajuste fino se realiza sobre la red completa (encoder y decoder) con el entrenador `PretrainedTrainer_Primusx` de nnU-Net 2.9.0, usando AdamW con tasa de aprendizaje 1e-4, 50 epocas de calentamiento y 1000 epocas totales, parches de 192³ y funcion de perdida combinada Dice + entropia cruzada, ejecutado en 2 GPU.

Los datos de entrenamiento son ImageCAS-X en su formulacion binaria (mascaras de arteria coronaria de ImageCAS-X sobre los escaneos de ImageCAS), con el split oficial fold 0: 560 escaneos de entrenamiento y 80 de validacion. El checkpoint publicado es `checkpoint_final` (epoca 1000). No se documenta en la informacion disponible el uso de RLHF, DPO ni tecnicas de decodificacion especulativa, que no aplican a un modelo de segmentacion.

## Capacidades

- Segmentacion binaria 3D de arterias coronarias en angio-TC coronaria (CCTA).
- Procesamiento de volumenes NIfTI en unidades Hounsfield mediante el script `prepare_ct.py` (incluye comprobacion de idoneidad del escaneo y conversion desde DICOM).
- Inferencia por lotes sobre una carpeta o un archivo `.zip` de escaneos, con salida en `<output folder>/<model>/<case>.nii.gz`.
- Ejecucion conjunta con otros modelos del proyecto mediante `--models nnFoundationViT COLIPRI`.
- Visualizacion automatica de predicciones: imagenes e `index.html` en `<output folder>/figures/` mediante `visualize_predictions.py`.
- No dispone de generacion de texto, razonamiento, codigo, tool calling, agentes ni capacidades multilingues.

## Casos de uso

- Segmentacion automatica de arterias coronarias en estudios de investigacion: el modelo genera la mascara binaria de la arteria coronaria directamente desde el volumen CCTA en NIfTI, evitando la delineacion manual en conjuntos de cientos de escaneos.
- Preprocesado para cuantificacion de placa o estenosis: la mascara de arteria coronaria sirve como region de interes para pipelines posteriores de analisis de calcificaciones o lumen.
- Evaluacion comparativa de modelos fundacionales en imagen medica: el repositorio permite lanzar `nnFoundationViT` junto a `COLIPRI` con `--models`, facilitando la comparacion en el mismo conjunto de escaneos.
- Control de calidad de adquisiciones CCTA: `prepare_ct.py check` valida que los volumenes esten en Hounsfield y en el formato correcto antes de la inferencia, integrándose en un paso previo de un pipeline de imagen.
- Generacion de figuras para publicaciones o informes: `visualize_predictions.py` produce imagenes e indice HTML con las predicciones superpuestas, util para revision cualitativa de resultados.
- Docencia y formacion en imagen cardiovascular: el flujo de descarga, preparacion, prediccion y visualizacion permite reproducir un caso completo de segmentacion coronaria con un solo comando por etapa.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto |
|---|---|---|
| Dice de test | 0,923 | Media sobre los 160 escaneos de test del split oficial de ImageCAS-X (fold 0) |

No se han publicado en la informacion disponible resultados adicionales (HD95, sensibilidad, especificidad, comparativas con otros modelos).

## Requisitos de hardware

- GPU NVIDIA obligatoria segun la model card ("On a computer with an NVIDIA GPU and Python 3.12"); no se documenta soporte CPU.
- VRAM estimada: no disponible de forma explicita; el entrenamiento uso 2 GPU con parches de 192³ y una red de 674 M de parametros, por lo que la inferencia requiere una GPU con memoria suficiente para volumenes 3D de ese tamano (no se especifica la cifra exacta).
- GPU recomendadas: no disponible; la model card no enumera modelos concretos (A100, H100, RTX 4090, etc.).
- Encaje en GPU de consumo: no disponible.
- Opciones de despliegue: scripts propios del repositorio (`predict_hf.py`, `prepare_ct.py`, `visualize_predictions.py`) sobre nnU-Net 2.9.0 y PyTorch, con dependencias fijadas en `requirements.txt`; no se documenta vLLM, llama.cpp, Ollama ni TGI (no aplican a segmentacion 3D).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| cct-imagecasx-coronary-nnfoundationvit | 674 M | Segmentacion coronaria CCTA | Parches 192³, NIfTI HU | Dice 0,923 (160 test, ImageCAS-X fold 0) | other (CC BY-SA 4.0 pesos; CC BY-NC 4.0 datos) | Hugging Face, repo 2,2 GB |
| MIC-DKFZ/nnFoundationViT | 674 M | Backbone fundacional de imagen medica 3D | Volumenes 3D | no disponible | no disponible en la informacion | Hugging Face |
| COLIPRI | no disponible | Segmentacion coronaria (referenciado en el repo) | CCTA | no disponible | no disponible en la informacion | Referenciado en `predict_hf.py` |

No se dispone en la informacion proporcionada de datos de rendimiento de los modelos comparables.

## Limitaciones y advertencias

- Licencia restrictiva: los pesos son CC BY-SA 4.0, los escaneos de entrenamiento ImageCAS son CC BY-NC 4.0 y las etiquetas ImageCAS-X son CC BY 4.0; el uso queda limitado a investigacion no comercial y debe revisarse antes de redistribuir.
- Requiere el proyecto y los entrenadores nnU-Net especificos (`cct-ai-benchmark`, `src/cct_ai_fm_benchmark/nnunet_trainers.py`) para cargar el modelo; no es un checkpoint nnU-Net estandar.
- Solo acepta CCTA en NIfTI y en unidades Hounsfield; los DICOM deben convertirse y los escaneos no idoneos deben filtrarse con `prepare_ct.py check` segun `PREPARING_CTS.md`.
- No se documentan sesgos, tasas de alucinacion ni comportamiento fuera de dominio; al ser un modelo de segmentacion, el riesgo principal es una mascara incorrecta en adquisiciones atipicas.
- El rendimiento reportado (Dice 0,923) corresponde exclusivamente al split oficial fold 0 de ImageCAS-X; no hay validacion externa documentada.
- No se especifican requisitos de VRAM ni GPU concretas, lo que dificulta planificar el despliegue.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin evidencia de uso comunitario.
- No dispone de capacidades de texto, tool calling ni multilingues.

## Enlaces

- Hugging Face: https://huggingface.co/miguellmartins/cct-imagecasx-coronary-nnfoundationvit
- Backbone preentrenado: https://huggingface.co/MIC-DKFZ/nnFoundationViT
- Documentacion de preparacion de escaneos: `PREPARING_CTS.md` (incluido en el repositorio)
- Scripts de inferencia y visualizacion: `predict_hf.py`, `visualize_predictions.py`, `prepare_ct.py`, `requirements.txt` (incluidos en el repositorio)
