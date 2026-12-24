# miguellmartins/imagecasx-sle-models

## Resumen
Repositorio de pesos que contiene tres modelos nnU-Net v2 para la segmentacion del lumen coronario en angio-TC coronaria (CCTA), junto con los codificadores preentrenados en los que se inicializan dos de ellos. Lo publica el usuario miguellmartins y esta pensado para acompanar dos tareas coronarias de Science's Last Exam (SLE), cuyas imagenes descargan este repositorio durante su construccion.

Los tres modelos (nnU-Net desde cero, nnFoundationCNN y COLIPRI) se entrenaron sobre la particion fold 0 del conjunto binario `Dataset103_ImageCASXBinary`, compuesto por 560 casos de entrenamiento y 80 de validacion de ImageCAS-X, sin contacto con casos de test. El repositorio ocupa 10,1 GB e incluye los checkpoints finales en safetensors, los ficheros de planes (`plans.json`, `dataset.json`, `dataset_fingerprint.json`) y las curvas de entrenamiento.

Su relevancia es acotada: no es un modelo de proposito general, sino un paquete reproducible de referencia para segmentacion de lumen coronario con nnU-Net v2 y para evaluar el efecto de inicializar con codificadores preentrenados (CNN de 102M parametros en 2,1M volumenes multimodalidad y ViT de 144M parametros en TC de torax con informes). Las licencias son mixtas (CC BY-NC 4.0, CC BY-SA 4.0 y MIT segun el componente).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | nnU-Net v2 (U-Net 3D); dos variantes con codificador externo: ResEnc-L CNN (102M) y Primus-M ViT (144M) |
| Parametros totales | no disponible para los tres modelos completos (solo se indican 102M para el codificador nnFoundationCNN y 144M para el codificador COLIPRI) |
| Parametros activos | no disponible |
| Longitud de contexto | no aplica (modelo de segmentacion de imagen; parche 3D de 96x160x160, 192x192x192 o 160x160x160 segun variante) |
| Tipos de cuantizacion | no disponible (pesos en safetensors de nnU-Net, sin cuantizaciones publicadas) |
| Idiomas soportados | no disponible (no aplica, modelo de imagen) |
| Licencia | Mixta: nnU-Net CC BY-NC 4.0, nnFoundationCNN CC BY-SA 4.0, COLIPRI CC BY-NC 4.0; codificador COLIPRI (microsoft/colipri) MIT |
| Formato de pesos | safetensors (`fold_0/checkpoint_final.safetensors`) con formato de nnU-Net v2 |

## Arquitectura y entrenamiento
Tres modelos de segmentacion 3D con la tuberia de nnU-Net v2. El primero es un nnU-Net estandar con U-Net 3D entrenado desde cero con parche de 96x160x160. El segundo, nnFoundationCNN, usa como codificador la ResEnc-L CNN de nnFoundation (102M parametros), preentrenada de forma autosupervisada en 2,1M volumenes de RM, TC y PET, con parche de 192x192x192. El tercero, COLIPRI, emplea el codificador de imagen Primus-M ViT de microsoft/colipri (144M parametros), preentrenado en TC de torax con informes, con parche de 160x160x160.

Todos se entrenaron sobre el fold 0 de `Dataset103_ImageCASXBinary` (560 casos de entrenamiento y 80 de validacion de ImageCAS-X), durante 1000 epocas de 250 lotes de 2 parches cada una. Los datos proceden de ImageCAS (Zeng et al. 2023, CC BY-NC 4.0) con etiquetas de ImageCAS-X version 3 (Bransby y Paulsen, CC BY 4.0). El checkpoint guardado tras la ultima epoca no almacena el estado del optimizador. No se documenta uso de RLHF ni tecnicas de ajuste por preferencias, algo ajeno a esta tarea.

## Capacidades
- Segmentacion binaria del lumen coronario en imagenes de angio-TC coronaria (CCTA) en 3D.
- Prediccion mediante la utilidad `nnUNetv2_predict_from_modelfolder -i <imagenes> -o <mascaras> -f 0 -m <carpeta>`.
- Tres variantes comparables con distinto codificador y distinto tamano de parche, para analizar el impacto de la inicializacion con pesos preentrenados.
- Soporte de inferencia reproducible dentro de las imagenes de las dos tareas de SLE (nnU-Net en el commit `9920db7`).
- No dispone de generacion de texto, razonamiento, codigo, tool calling, agentes ni capacidades multilingues.

## Casos de uso
- Investigacion sobre preentrenamiento en imagen medica: comparar los tres codificadores (desde cero, nnFoundationCNN y COLIPRI) sobre el mismo fold para medir la ganancia de inicializar con volumenes autosupervisados o TC de torax con informes.
- Evaluacion de tareas de SLE: servir como pesos de referencia para reproducir las dos tareas coronarias de Science's Last Exam, ya que las imagenes de SLE descargan este repositorio.
- Segmentacion asistida de lumen coronario en estudios de CCTA: obtener mascaras binarias 3D del lumen dentro de un flujo nnU-Net v2 estandar, con parches de 160 a 192 cubos.
- Linea base de comparacion en articulos o tesis: usar el modelo nnU-Net desde cero como referencia minima frente a variantes con codificador preentrenado en el mismo particionado.
- Integracion en pipelines de investigacion hospitalaria: ejecutar `nnUNetv2_predict_from_modelfolder` sobre carpetas de volumenes y generar mascaras en lote, ajustando `pretrain_info.checkpoint_path` al directorio `pretrained/` del repositorio.
- Reproduccion y auditoria de modelos: los ficheros `plans.json`, `dataset.json`, `dataset_fingerprint.json` y `progress.png` permiten verificar configuracion, huella del dataset y curvas de entrenamiento.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card solo indica el esquema de entrenamiento y validacion (560/80 casos, fold 0), sin metricas como Dice, Hausdorff u Hd95.

## Requisitos de hardware
- VRAM estimada: no disponible de forma explicita. Como referencia de orden de magnitud, el repositorio pesa 10,1 GB y los parches 3D llegan a 192x192x192 en la variante nnFoundationCNN, lo que exige GPUs con memoria amplia.
- GPU recomendadas: no disponibles en la informacion proporcionada; por el tamano de parche y del codificador (hasta 144M parametros), se encuadra en GPUs tipo A100/H100 o, como minimo, RTX 4090 con suficiente VRAM para inferencia con parche reducido.
- GPU de consumo: no confirmado; las variantes con parche de 160 y 96 cubos son mas ligeras, pero no hay cifras de consumo de memoria publicadas.
- Despliegue: nnU-Net v2 (commit `9920db7` en las imagenes de SLE), con `nnUNetv2_predict_from_modelfolder`; no se mencionan vLLM, llama.cpp ni Ollama (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Codificador | Parche (z x y x x) | Preentrenamiento | Licencia |
|---|---|---|---|---|
| nnU-Net (este repo) | U-Net de nnU-Net | 96 x 160 x 160 | Desde cero | CC BY-NC 4.0 |
| nnFoundationCNN (este repo) | ResEnc-L CNN, 102M | 192 x 192 x 192 | 2,1M volumenes MRI/CT/PET autosupervisado | CC BY-SA 4.0 |
| COLIPRI (este repo) | Primus-M ViT, 144M | 160 x 160 x 160 | TC de torax con informes | CC BY-NC 4.0 |

Los tres comparten datos de entrenamiento (fold 0 de `Dataset103_ImageCASXBinary`), por lo que la comparativa directa es interna. No hay en la informacion proporcionada otros modelos de segmentacion de lumen coronario con los que comparar parametros, contexto o rendimiento.

## Limitaciones y advertencias
- Licencias mixtas: el modelo nnU-Net y COLIPRI se distribuyen bajo CC BY-NC 4.0, lo que prohibe el uso comercial; el codificador nnFoundationCNN esta bajo CC BY-SA 4.0 (con obligacion de compartir igual) y el codificador de microsoft/colipri bajo MIT. Debe revisarse `LICENSE.md` antes de cualquier despliegue.
- Los datos de entrenamiento derivan de ImageCAS (CC BY-NC 4.0) y etiquetas ImageCAS-X (CC BY 4.0), lo que condiciona igualmente la explotacion.
- Los modelos solo se validaron en el fold 0 con 80 casos de validacion; no hay resultados en test ni metricas publicadas, por lo que el rendimiento clinico no esta demostrado.
- No son dispositivos medicos ni sustituyen la lectura de un radiologo; cualquier uso asistencial requeriria validacion regulatoria adicional.
- Sesgos no documentados: no se informa de sesgos por poblacion, fabricante de escaner o protocolo de adquisicion.
- Riesgo de alucinacion en el sentido de segmentaciones erroneas o fragmentadas: no hay informacion sobre tasas de fallo ni sobre casos de anatomias atipicas.
- La ruta `pretrain_info.checkpoint_path` apunta por defecto a `/app/models/pretrained/` (entorno de las imagenes de SLE); fuera de ese entorno hay que redirigirla al directorio `pretrained/` del repositorio.
- `COLIPRITrainer` no forma parte de nnU-Net; su codigo viaja con las tareas de SLE y no esta incluido en este repositorio.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/miguellmartins/imagecasx-sle-models
- Dataset asociado: https://huggingface.co/datasets/miguellmartins/imagecasx-sle-data
- Codificador nnFoundationCNN: https://huggingface.co/MIC-DKFZ/nnFoundationCNN (commit `59034bb`)
- Codificador COLIPRI: https://huggingface.co/microsoft/colipri (commit `892e42e`)
- Licencias del repositorio: LICENSE.md (en el propio repositorio)
- nnU-Net v2: commit `9920db7` (referencia indicada en la model card; sin URL en la informacion disponible)
