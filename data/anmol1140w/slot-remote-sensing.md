# ANMOL1140W/slot-remote-sensing

## Resumen

slot-remote-sensing es un modelo de vision por computador centrado en objetos (object-centric) para clasificacion de cobertura terrestre en imagenes satelitales. Lo desarrolla Anmol Srivastava (usuario ANMOL1140W) y se basa en Slot Attention, una arquitectura que descompone cada escena en un conjunto fijo de representaciones latentes interpretables llamadas slots, en lugar de procesar la imagen como un todo monolítico.

El modelo se preentrena de forma auto-supervisada como autoencoder sobre EuroSAT RGB (parches de 64x64 pixeles) y posteriormente se afina para clasificacion en 10 clases de cobertura terrestre. Con solo 0,38M parametros en el clasificador (0,61M en el autoencoder completo) alcanza un 96,30% de accuracy y un macro F1 de 0,9619 en el conjunto de test reservado, superando en 1,81 puntos porcentuales a su contrapartida ViT-MAE de 1,46M parametros.

Su relevancia actual radica en que demuestra que arquitecturas object-centric ligeras pueden competir con transformers de vision en dominios especializados como la teledeteccion, ofreciendo ademas interpretabilidad mediante mapas de atencion por slot. Es un modelo pequeno, entrenable en una sola GPU consumer de gama alta, y publicado bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Autoencoder con Slot Attention (CNN encoder + slot attention + broadcast decoder) |
| Parametros totales | 0,61M (autoencoder completo); 0,38M (clasificador) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (entrada de imagen 64x64 RGB) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de vision) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (.pth) |

## Arquitectura y entrenamiento

La arquitectura consta de cuatro componentes. Un backbone CNN espacial de 4 capas (hidden_dim=64) que produce una rejilla de 256 tokens de 16x16, con un SoftPositionEmbed de 4 direcciones. Un modulo de Slot Attention con 7 slots (slot_dim=64, 3 iteraciones, inicializacion aprendida tipo BO-QSA) que aplica softmax competitivo entre slots, actualizacion GRU y un MLP residual. Un decodificador de difusion espacial que proyecta cada slot a una rejilla de 8x8 y la sobremuestrea a 64x64 RGB con mascaras alfa softmax. Y una cabeza de clasificacion SlotClassifier que hace pooling por atencion sobre los 7 slots, seguido de LayerNorm y una capa Linear(64, 10).

El preentrenamiento es auto-supervisado (reconstruccion) durante 100 epocas, alcanzando un MSE de validacion de 0,1196. El afinamiento para clasificacion se realizo durante 50 epocas, logrando el mejor accuracy de validacion (96,85%) en la epoca 44. Los datos provienen de EuroSAT RGB con particiones estratificadas 80/10/10 (21.600 / 2.700 / 2.700 imagenes) del dataset de Kaggle apollo2506/eurosat-dataset. El entrenamiento se ejecuto en una NVIDIA RTX A4500 de 20 GB en RunPod. La innovacion principal es el uso de queries aprendidas (BO-QSA) para la inicializacion de slots y el pooling por atencion para clasificacion, que aporta interpretabilidad espacial.

## Capacidades

- Clasificacion de imagenes satelitales en 10 clases de cobertura terrestre: AnnualCrop, Forest, HerbaceousVegetation, Highway, Industrial, Pasture, PermanentCrop, Residential, River y SeaLake.
- Descomposicion object-centric de escenas en 7 slots interpretables con mascaras de atencion espacial.
- Representacion latente auto-supervisada reutilizable para tareas downstream.
- Extraccion de caracteristicas mediante el autoencoder preentrenado.
- No soporta tool calling, function calling ni razonamiento multi-paso.
- No dispone de capacidades multilingues ni de generacion de texto.
- No incluye modo thinking, vision general, audio ni otras modalidades.

## Casos de uso

- Clasificacion automatica de cobertura terrestre en pipelines de teledeteccion: el modelo procesa parches de 64x64 RGB y asigna una de las 10 clases de EuroSAT, adecuado para monitorizacion de uso del suelo a gran escala gracias a su bajo coste computacional (0,38M parametros).
- Monitorizacion de deforestacion y cambios en masa forestal: la clase Forest y las mascaras por slot permiten identificar regiones boscosas en imagenes Sentinel-2 recortadas, con interpretabilidad sobre que zonas activan cada slot.
- Deteccion de expansion urbana: las clases Residential e Industrial permiten seguir el crecimiento de nucleos urbanos en series temporales de imagenes satelitales.
- Analisis de masas de agua y rios: las clases River y SeaLake facilitan el seguimiento de cauces y lagos, util en gestion hidrologica y deteccion de sequias.
- Agricultura de precision: las clases AnnualCrop, PermanentCrop, Pasture y HerbaceousVegetation permiten inventariar usos agricolas del suelo para planificacion de cultivos y subvenciones.
- Educacion e investigacion en aprendizaje object-centric: el modelo sirve como referencia reproducible (codigo, logs y checkpoints publicos) para estudiar Slot Attention y BO-QSA en dominios reales con recursos limitados.
- Prototipado en GPU consumer: al requerir solo 0,61M parametros, cabe en cualquier GPU consumer moderna y permite iteracion rapida en experimentos de investigacion.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Val MSE Loss (preentrenamiento, mejor) | 0,1196 (epoca 100) |
| Val Accuracy (mejor) | 96,85% (epoca 44) |
| Val Loss (mejor) | 0,1319 (epoca 38) |
| Val Macro F1 (mejor) | 0,9676 (epoca 44) |
| Test Accuracy (held-out 2.700) | 96,30% |
| Test Macro F1 | 0,9619 |

Comparacion con la contrapartida ViT-MAE (ANMOL1140W/mae-remote-sensing, 1,46M parametros): slot-remote-sensing mejora el mejor accuracy de validacion en +1,81 puntos porcentuales (96,85% frente a 95,04%) con menos de la mitad de parametros en el clasificador.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB (modelo de 0,61M parametros y entrada de 64x64).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el entrenamiento se realizo en una NVIDIA RTX A4500 de 20 GB.
- Cabe holgadamente en cualquier GPU consumer (GTX 1050, RTX 2060, RTX 3060, RTX 4090, etc.) e incluso en CPU para inferencia por lotes pequenos.
- Opciones de despliegue: PyTorch nativo (carga via torch.load y state_dict), exportacion a TorchScript u ONNX no documentada pero viable; no se proporcionan pesos GGUF ni integracion con vLLM, llama.cpp u Ollama (no aplica a vision).
- Latencia y throughput: no disponibles en la informacion proporcionada; por el tamano del modelo se espera inferencia en milisegundos por parche en GPU moderna.

## Comparativa con modelos similares

| Modelo | Parametros (clasificador) | Entrada | Accuracy test | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| slot-remote-sensing | 0,38M | 64x64 RGB | 96,30% | Apache 2.0 | Hugging Face |
| mae-remote-sensing (ViT-MAE) | 1,46M | 64x64 RGB | no disponible (val 95,04%) | no disponible | Hugging Face |
| vim-remote-sensing (Vision Mamba) | no disponible | 64x64 RGB | no disponible | no disponible | Hugging Face |

Los tres modelos pertenecen al mismo autor y estan disenados para la misma tarea (clasificacion EuroSAT RGB), lo que permite una comparacion directa de arquitecturas. No se dispone de datos de benchmarks de modelos externos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Dominio muy restringido: entrenado exclusivamente en EuroSAT RGB (parches de 64x64 de Sentinel-2); no generaliza a otras resoluciones, sensores (SAR, hiperspectral) ni regiones geograficas sin reentrenamiento.
- Numero fijo de slots (7): escenas con mas o menos objetos de los esperados pueden descomponerse de forma suboptima.
- Riesgo de confusion entre clases visualmente similares (por ejemplo, Pasture frente a HerbaceousVegetation, o AnnualCrop frente a PermanentCrop), documentado en la matriz de confusion publicada.
- Sin datos publicados sobre sesgos geograficos o demograficos; EuroSAT cubre principalmente Europa, lo que puede introducir sesgo regional.
- No es un modelo generativo de texto ni un asistente: no soporta instrucciones, tool calling ni conversacion.
- Aunque la licencia es Apache 2.0 (permite uso comercial), el autor no ofrece garantias ni soporte; el modelo tiene 0 descargas y 0 likes en Hugging Face, por lo que no cuenta con validacion de la comunidad.
- El repositorio tiene un tamano de 0.0 GB reportado y fue creado en diciembre de 2026; verificar la integridad de los checkpoints antes de usarlo en produccion.
- Para produccion se recomienda validar sobre datos propios del dominio objetivo y considerar el reentrenamiento del clasificador si la distribucion difiere de EuroSAT.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ANMOL1140W/slot-remote-sensing
- Codigo, demo Streamlit y logs: https://github.com/anmol1140w/slot-remote-sensing
- Contrapartida Vision Mamba: https://huggingface.co/ANMOL1140W/vim-remote-sensing
- Contrapartida ViT-MAE: https://huggingface.co/ANMOL1140W/mae-remote-sensing
- Perfil del autor: https://huggingface.co/ANMOL1140W
- Slot Attention (Locatello et al., 2020): https://arxiv.org/abs/2006.15055
- BO-QSA (Jia et al., 2023): https://arxiv.org/abs/2210.08990
- DINOSAUR (Seitzer et al., 2023): https://arxiv.org/abs/2209.14860
- SlotSAR (Jang et al., 2025): https://arxiv.org/abs/2509.09298
- Dataset EuroSAT en Kaggle: https://www.kaggle.com/datasets/apollo2506/eurosat-dataset
