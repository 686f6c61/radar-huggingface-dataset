# 1aurent/vit_large_patch16_224.cervixfm

## Resumen

CervixFM es un backbone de extraccion de caracteristicas visuales basado en Vision Transformer (ViT-Large/16) con entrenamiento auto-supervisado al estilo DINOv2, especializado en imagenes de citologia cervical. Lo desarrolla un equipo academico liderado por Shenghua Cheng, Hua Ye y Xiuli Liu (paper publicado como preprint en Research Square y enviado a Nature Communications), y esta pensado como modelo fundacional para tareas de analisis de frotis cervicales, desde clasificacion de celulas hasta deteccion de lesiones precursoras de cancer de cuello uterino.

El modelo tiene 303,7 millones de parametros, procesa imagenes de 224x224x3 con parches de 16x16 y produce embeddings de 1024 dimensiones a partir del token CLS. No es un modelo generativo ni conversacional: es un extractor de features que se usa como encoder congelado o ajustado finamente para downstream tasks de clasificacion y segmentacion en patologia digital.

Su relevancia actual radica en que aplica el paradigma de los modelos fundacionales auto-supervisados (tipo DINOv2) a un dominio medico muy especifico con escasez de datos etiquetados, permitiendo reutilizar representaciones aprendidas de grandes volumenes de imagenes citologicas sin anotaciones. El repo de Hugging Face es un re-upload en formato timm del checkpoint oficial, verificado bit a bit (342/342 tensores identicos por sha256) contra el original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-Large/16), estilo DINOv2, auto-supervisado |
| Parametros totales | 303.777.024 (~304 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision; entrada fija 224x224x3) |
| Tipos de cuantizacion | no disponible (pesos safetensors en fp32/fp16 segun timm) |
| Idiomas soportados | no disponible (modelo de vision, sin capacidades linguisticas) |
| Licencia | MIT |
| Formato de pesos | safetensors (repo de 1,2 GB), compatible con timm |

## Arquitectura y entrenamiento

La arquitectura es un ViT-Large/16 con 24 bloques transformer, dimension oculta 1024, 16 cabezas de atencion y FFN con activacion SwiGLU empaquetada (w12/w3 fusionados, ratio 5,34375, hidden empaquetado 5472 = 2 x 2736). Usa LayerScale con init_values=1e-5 y no incorpora registros (registers: 0). El token CLS tras LayerNorm constituye el embedding de imagen de 1024 dimensiones. El preprocesado nativo es `convert("RGB")` -> `ToTensor()` -> `Normalize(mean=[0.485,0.456,0.406], std=[0.229,0.224,0.225])` a 224x224 sin resize ni crop.

El entrenamiento es auto-supervisado al estilo DINOv2 sobre imagenes de citologia cervical. La model card no detalla el numero de tokens, la composicion exacta del dataset ni si hubo etapas de RLHF/DPO (no aplica a un encoder). El checkpoint original se distribuye como CervixFM.pth (1,13 GiB) en Google Drive; el re-upload a timm aplica un remapeo 1:1 de claves (bloques `blocks.{c}.{g}` -> `blocks.{g}`, SwiGLU `w12/w3` -> `fc1/fc2`, descarte del `mask_token` de entrenamiento) y verifica paridad de activaciones capa a capa a tamanos de entrada 224/256/320/384/512 con diferencia maxima 0,0 y coseno 1,0.

## Capacidades

- Extraccion de embeddings de imagen de 1024 dimensiones (token CLS tras LayerNorm).
- Clasificacion de imagenes de citologia cervical mediante cabecera lineal o fine-tuning.
- Feature backbone para segmentacion y deteccion de celulas y lesiones.
- Procesamiento de imagenes a multiples resoluciones de entrada (224/256/320/384/512) gracias a `dynamic_img_size=True`.
- Generacion de features a nivel de WSI: tiles de 256x256 con stride 128, resize bilinear a 224x224 y max-pool sobre los tokens CLS de los parches.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues (es un modelo puramente visual).
- No dispone de modo thinking, vision generativa, audio ni generacion de texto.

## Casos de uso

- Cribado de cancer de cuello uterino: usar el encoder como extractor de features congelado y entrenar un clasificador lineal sobre los embeddings CLS para discriminar celulas normales de displasicas en frotis de Papanicolaou.
- Analisis de imagenes de citologia en placa completa (WSI): dividir la lamina en tiles de 256x256 con stride 128, extraer embeddings por tile y agregar por max-pool para obtener una representacion de la lamina completa orientada a clasificacion de grado de lesion.
- Control de calidad de frotis: detectar tiles con baja celularidad o artefactos comparando la distribucion de embeddings frente a un conjunto de referencia sano, aprovechando la sensibilidad del espacio latente DINOv2.
- Segmentacion celular asistida: conectar el backbone a una cabeza tipo UPerNet o Mask2Former para delimitar nucleos y citoplasmas en imagenes de citologia, reutilizando las features multi-resolucion del ViT.
- Preentrenamiento y transferencia en dominios citologicos adyacentes: usar los pesos como inicializacion para fine-tuning en tinciones o preparaciones distintas (p. ej. citologia en base liquida frente a convencional), reduciendo la necesidad de anotaciones.
- Recuperacion de imagenes por similitud: indexar embeddings de tiles o celulas para busqueda de casos morfologicamente similares en un archivo de patologia, util para formacion y control de calidad.
- Investigacion en modelos fundacionales medicos: servir como baseline visual especializado frente a DINOv2 generalista en experimentos de representacion para patologia digital.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~1,2 GB en fp32 (304 M parametros) y ~0,6 GB en fp16; el pico real depende del tamano de batch y de la resolucion de entrada (224 a 512).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para inferencia por lotes pequenos; A100/H100 para procesar WSI completas (miles de tiles) con throughput alto.
- Cabe en GPU de consumo: si, en RTX 3060/4060/4090 y similares con 8 GB o mas, incluso con batch moderado a 224x224.
- Opciones de despliegue: timm (via `timm.create_model` con `hf-hub:1aurent/vit_large_patch16_224.cervixfm`), PyTorch nativo, exportacion a ONNX/TorchScript para servir con Triton u ONNX Runtime; no hay version GGUF ni soporte llama.cpp/Ollama (no es un modelo de lenguaje).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; a 224x224 un ViT-L/16 en una RTX 4090 procesa del orden de cientos de imagenes por segundo en fp16, pero es una estimacion general no verificada para este checkpoint.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CervixFM (este) | 304 M | 224x224 (hasta 512) | Citologia cervical | MIT | Hugging Face (timm) + Google Drive |
| DINOv2 ViT-L/14 | ~304 M | 224x224 (hasta 518) | Vision general | Apache 2.0 (segun variante) | Hugging Face / torch.hub |
| ViT-L/16 ImageNet (timm) | ~304 M | 224x224 | Vision general (supervisado) | Apache 2.0 | Hugging Face / timm |
| UNI (pathology foundation model) | ~307 M (ViT-L/16) | 224x224 | Patologia histologica | No comercial (acceso restringido) | Hugging Face (gated) |

La comparativa con UNI es la mas directa en cuanto a dominio medico, aunque UNI se entrena en histologia y CervixFM en citologia; no se dispone de numeros de benchmark comparativos en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo puramente visual: no genera texto, no razona y no soporta instrucciones en lenguaje natural.
- Entrenado especificamente en citologia cervical; el rendimiento fuera de ese dominio (histologia, radiologia, fotografia general) no esta caracterizado y probablemente sea inferior a DINOv2 generalista.
- No se han publicado metricas de sesgo, calibracion ni robustez frente a variaciones de tincion, escaner o laboratorio; en un contexto clinico esto exige validacion local antes de cualquier uso.
- Riesgo de alucinacion no aplica en sentido generativo, pero si existe riesgo de falsos negativos/positivos al usar los embeddings en clasificadores downstream; no debe usarse como dispositivo medico sin certificacion.
- La licencia MIT permite uso comercial, pero el modelo se distribuye sin garantias y el paper es un preprint no revisado por pares en el momento de la ficha.
- El repo de Hugging Face es un re-upload de terceros (autor 1aurent), no el oficial del equipo de CervixFM; aunque se verifica paridad bit a bit, la fuente canonica es el checkpoint del repositorio GitHub.
- Sin soporte de cuantizacion documentado ni versiones GGUF/ONNX publicadas; el despliegue en produccion requiere conversion manual.
- El preprocesado debe respetarse exactamente (normalizacion ImageNet, sin resize/crop a nivel de parche) para reproducir los resultados del paper.

## Enlaces

- Hugging Face: https://huggingface.co/1aurent/vit_large_patch16_224.cervixfm
- Paper (Research Square preprint): https://doi.org/10.21203/rs.3.rs-8629620/v1
- Repositorio GitHub: https://github.com/yehua201826/CervixFM
- Pesos originales (Google Drive): https://drive.google.com/file/d/1fvAy0-ovoD4WCg8423HWUv8H-P2fdr5l/view?usp=drive_link
- Figura del paper: https://raw.githubusercontent.com/yehua201826/CervixFM/main/asset/Fig_1.png
