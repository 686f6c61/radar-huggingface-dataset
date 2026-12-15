# miguellmartins/imagecasx-sle-models

## Resumen

`miguellmartins/imagecasx-sle-models` es un repositorio de modelos de segmentacion de imagen medica desarrollado por el usuario miguellmartins. Contiene cuatro modelos nnU-Net v2 entrenados para segmentar el lumen coronario en imagenes de angio-TC coronaria (CCTA), junto con los encoders preentrenados de tres de ellos. El repositorio se publica como soporte de dos tareas de Science's Last Exam (SLE) cuyas imagenes descargan estos pesos al construirse.

Los cuatro modelos se entrenaron sobre el fold 0 del dataset binario `Dataset103_ImageCASXBinary`, con 560 casos de entrenamiento y 80 de validacion de ImageCAS-X, sin exposicion a casos de test. Tres de los modelos parten de encoders preentrenados de gran escala (nnFoundationCNN, COLIPRI y Merlin) y uno es un nnU-Net U-Net entrenado desde cero. El repositorio ocupa 6,9 GB y usa el formato safetensors propio de nnU-Net.

Es relevante porque compara de forma controlada, sobre el mismo dataset y protocolo, el rendimiento de encoders fundacionales de imagen medica frente a un baseline U-Net clasico en una tarea clinica concreta (segmentacion de lumen coronario), con licencias mixtas que condicionan su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | nnU-Net v2 (U-Net 3D) con cuatro variantes de encoder: U-Net desde cero, ResEnc-L CNN, Primus-M ViT e I3D ResNet152 |
| Parametros totales | No disponible de forma agregada; encoders: 102M (nnFoundationCNN), 144M (COLIPRI), 122M (Merlin); el nnU-Net base no especifica cifra |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; parches de entrada por modelo: 96x160x160, 192x192x192, 160x160x160 y 112x128x128 (z, y, x) |
| Tipos de cuantizacion | No disponible; checkpoints en safetensors de nnU-Net |
| Idiomas soportados | No aplica (modelo de vision) |
| Licencia | Mixta: CC BY-NC 4.0 (nnU-Net, COLIPRI, Merlin), CC BY-SA 4.0 (nnFoundationCNN), MIT (encoders COLIPRI y Merlin) |
| Formato de pesos | safetensors (formato de checkpoint de nnU-Net v2) |

## Arquitectura y entrenamiento

Los cuatro modelos siguen el pipeline de nnU-Net v2 para segmentacion 3D `3d_fullres`. El modelo base es un U-Net 3D entrenado desde cero. Las otras tres variantes sustituyen el encoder por redes preentrenadas: nnFoundationCNN (ResEnc-L CNN de 102M parametros, preentrenada de forma auto-supervisada sobre 2,1 millones de volumenes de MRI, CT y PET), COLIPRI (ViT Primus-M de 144M parametros, preentrenado con TC de torax e informes) y Merlin (I3D ResNet152 de 122M parametros, preentrenado con TC abdominal e informes, con el decoder U-Net de sus autores).

Todos se entrenaron durante 1000 epocas de 250 batches de 2 parches sobre el fold 0 de `Dataset103_ImageCASXBinary` (560 casos de entrenamiento, 80 de validacion). El checkpoint `checkpoint_best.safetensors` corresponde a la epoca con mejor media movil de pseudo-Dice en validacion e incluye el estado del optimizador. Los datos de entrenamiento proceden de ImageCAS (Zeng et al. 2023, CC BY-NC 4.0) con etiquetas de ImageCAS-X version 3 (Bransby y Paulsen, CC BY 4.0).

## Capacidades

- Segmentacion 3D de lumen coronario en imagenes CCTA.
- Inferencia con nnU-Net v2 mediante `nnUNetv2_predict_from_modelfolder` (commit `9920db7` en las imagenes SLE).
- Cuatro variantes con distintos compromisos de tamano de parche y encoder.
- Soporte de planes y metadatos de nnU-Net (`plans.json`, `dataset.json`, `dataset_fingerprint.json`).
- No soporta generacion de texto, tool calling, agentes ni capacidades multilingues.
- No dispone de modo thinking, vision generativa ni audio.

## Casos de uso

- Segmentacion automatica de lumen coronario en estudios CCTA: el modelo genera mascaras binarias 3D del lumen a partir de volumenes de TC, sustituyendo la delineacion manual en flujos de analisis de estenosis.
- Investigacion comparativa de encoders fundacionales: el repositorio permite reproducir la comparacion controlada entre U-Net clasico, nnFoundationCNN, COLIPRI y Merlin sobre el mismo fold y protocolo.
- Evaluacion de modelos en tareas SLE: las dos tareas de Science's Last Exam descargan estos pesos al construirse, por lo que sirven como referencia reproducible en benchmarks clinicos.
- Pipeline de preprocesado para cuantificacion de placa: las mascaras de lumen pueden alimentar calculos de area, diametro y grado de estenosis en herramientas de analisis vascular.
- Validacion de generalizacion en imagen medica: al no haber visto casos de test, el repositorio sirve para evaluar tecnicas de transferencia con encoders preentrenados en dominios distintos (MRI, PET, TC abdominal).
- Formacion y docencia en segmentacion 3D: los planes, curvas de entrenamiento (`progress.png`) y checkpoints permiten estudiar el flujo completo de nnU-Net v2 en un caso real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo indica que el checkpoint seleccionado es el de mejor media movil de pseudo-Dice en validacion, sin cifras concretas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Los parches de entrada van de 96x160x160 a 192x192x192, lo que condiciona el consumo; el encoder mas grande (COLIPRI, 144M) y el parche mayor (nnFoundationCNN, 192x192x192) son los mas exigentes.
- GPU recomendadas: no disponible. Por el tamano de los parches 3D y los encoders de 100M-144M parametros, se requiere una GPU con memoria suficiente para volumenes 3D; no se especifica modelo concreto.
- Cabe en GPU consumer: no disponible; no se indica.
- Opciones de despliegue: nnU-Net v2 (`nnUNetv2_predict_from_modelfolder`), con checkpoints en safetensors; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a segmentacion de imagen).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros del encoder | Contexto / parche | Licencia | Disponibilidad |
|---|---|---|---|---|
| nnU-Net (este repo) | U-Net desde cero | 96x160x160 | CC BY-NC 4.0 | Hugging Face |
| nnFoundationCNN (este repo) | 102M | 192x192x192 | CC BY-SA 4.0 | Hugging Face |
| COLIPRI (este repo) | 144M | 160x160x160 | CC BY-NC 4.0 | Hugging Face |
| Merlin (este repo) | 122M | 112x128x128 | CC BY-NC 4.0 | Hugging Face |

No se dispone de comparativas con modelos externos de segmentacion de lumen coronario en la informacion proporcionada.

## Limitaciones y advertencias

- Licencias mixtas: los modelos nnU-Net, COLIPRI y Merlin son CC BY-NC 4.0 (uso no comercial); nnFoundationCNN es CC BY-SA 4.0 (obliga a compartir derivados con la misma licencia). El uso comercial requiere revisar `LICENSE.md` y los avisos de los encoders.
- Los datos de entrenamiento (ImageCAS) son CC BY-NC 4.0, lo que refuerza la restriccion no comercial.
- Entrenado solo en el fold 0 y sin casos de test vistos: el rendimiento en datos externos no esta validado en la informacion disponible.
- No se publican metricas de benchmarks ni cifras de Dice.
- Modelo especifico de segmentacion de lumen coronario en CCTA; no es un modelo de proposito general.
- Riesgo de alucinacion no aplica en el sentido de generacion de texto, pero si existe riesgo de falsos positivos/negativos en la segmentacion, relevante en contexto clinico.
- La configuracion `pretrain_info.checkpoint_path` apunta por defecto a `/app/models/pretrained/`; fuera de las imagenes SLE hay que redirigirla al directorio `pretrained/` del repositorio.
- `COLIPRITrainer` y `MerlinTrainer` no forman parte de nnU-Net; su codigo se distribuye con las tareas SLE.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/miguellmartins/imagecasx-sle-models
- Dataset: https://huggingface.co/datasets/miguellmartins/imagecasx-sle-data
- Encoder nnFoundationCNN: https://huggingface.co/MIC-DKFZ/nnFoundationCNN
- Encoder COLIPRI: https://huggingface.co/microsoft/colipri
- Encoder Merlin: https://huggingface.co/stanfordmimi/Merlin
- Licencia: LICENSE.md (en el repositorio)
