# Alex01837178373/fbp-distilled-onnx

## Resumen

`fbp-distilled-onnx` es un paquete de modelos ONNX destilados para puntuar el atractivo facial en dos escalas simultaneas: SCUT-FBP5500 (rango 1-5) y MEBeauty (rango 1-10). Lo publica el usuario Alex01837178373 en Hugging Face bajo licencia MIT, y esta disenado para ejecutarse en navegador mediante `onnxruntime-web` con backend WebGPU o WASM.

El modelo no es una red neuronal unica, sino una familia de seis variantes destiladas de un ensamblado docente de 315 millones de parametros y cinco backbones (FaRL, PE-Core, DINOv3-ConvNeXt, SigLIP2 y VGGFace2), entrenado sobre 11.365 caras procedentes de SCUT-FBP5500, MEBeauty y 4.996 caras curadas de FFHQ-256 con particiones sin fuga de datos. Las variantes van desde MobileNetV3-Small (1,79 M de parametros, 3,60 MB) hasta DINOv3-ViT-Small (21,69 M, 43,69 MB).

La relevancia actual del proyecto reside en su enfoque de despliegue: todos los ficheros `.onnx` son autocontenidos, con normalizacion ImageNet incrustada en el grafo, entrada RGB en `[0,1]`, eje de lote dinamico para TTA con volteo horizontal y salidas tanto continuas como distribuciones de probabilidad sobre las escalas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Familia de CNN y ViT destilados: MobileNetV3-Large, MobileNetV3-Small, MobileNetV4-Small, ResNet-18, DINOv3-ViT-Small |
| Parametros totales | Entre 1,79 M (nano) y 21,69 M (pro), segun variante |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | FP32 y FP16 (los ficheros FP16 y FP32 de MobileNetV3-Large comparten metricas) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | ONNX autocontenido (sin ficheros `.data` externos) |

## Arquitectura y entrenamiento

El proyecto aplica destilacion de conocimiento desde un ensamblado docente de 315 M de parametros y cinco backbones heterogeneos (FaRL, PE-Core, DINOv3-ConvNeXt, SigLIP2 y VGGFace2) hacia seis arquitecturas ligeras de estudiante. El conjunto de entrenamiento combina SCUT-FBP5500, MEBeauty y 4.996 caras curadas de FFHQ-256, sumando 11.365 rostros, con particiones held-out disenadas para evitar fuga de datos. No se documenta el numero exacto de tokens ni si hubo etapas de RLHF o DPO, algo esperable en un modelo de vision.

Cada variante recibe una imagen RGB de 224x224 en formato NCHW con valores en `[0,1]`; la normalizacion ImageNet esta integrada en el grafo ONNX. El eje de lote es dinamico, lo que permite pasar `[2, 3, 224, 224]` con la imagen original y su version volteada horizontalmente para TTA en una sola inferencia. Las salidas son cuatro tensores: `scut_score` y `scut_probs` (escala 1-5, cinco clases), y `meb_score` y `meb_probs` (escala 1-10, diez clases). La model card recomienda una mezcla en z-scores calibrada sobre FFHQ con pesos 0,65 para MEBeauty y 0,35 para SCUT.

## Capacidades

- Puntuacion de atractivo facial en dos escalas simultaneas: SCUT-FBP5500 (1-5) y MEBeauty (1-10).
- Salida de distribucion de probabilidad sobre cada escala (`scut_probs` de 5 clases, `meb_probs` de 10 clases), ademas de la puntuacion continua.
- Inferencia en navegador con `onnxruntime-web` sobre WebGPU o WASM.
- Eje de lote dinamico que permite TTA con volteo horizontal en una sola pasada.
- Preprocesado integrado: normalizacion ImageNet dentro del grafo y entrada RGB en `[0,1]`.
- No dispone de generacion de texto, razonamiento, codigo, tool calling, agentes ni capacidades multilingues; es un modelo puramente de vision.

## Casos de uso

- **Aplicacion web de analisis facial en el navegador**: integracion directa con `onnxruntime-web` y WebGPU para puntuar fotos subidas por el usuario sin enviar imagenes a un servidor, gracias a que todos los `.onnx` son autocontenidos y pesan entre 3,6 y 43,7 MB.
- **Filtrado y ordenacion de bancos de imagenes**: uso de las variantes `medium_mnv3l_fp16` (9,09 MB) o `small_mnv4s_fp16` (5,66 MB) para procesar lotes grandes de caras en pipelines de curacion de datasets o catalogos fotograficos, con un coste de inferencia muy bajo.
- **Investigacion academica sobre percepcion de atractivo**: comparacion de dos escalas (SCUT y MEBeauty) en el mismo rostro y acceso a las distribuciones de probabilidad para estudios estadisticos sobre sesgos de percepcion.
- **Prototipado rapido en dispositivos moviles**: la variante `nano_mnv3s_fp16` (1,79 M de parametros, 3,60 MB) esta pensada para WebGPU movil, permitiendo demos interactivas en telefonos sin backend dedicado.
- **Aplicaciones de edicion fotografica con feedback en tiempo real**: el modelo puede puntuar variantes de una misma cara tras retoques (luz, encuadre, filtros) y mostrar la variacion en las dos escalas, aprovechando la TTA con volteo para reducir varianza.
- **Integracion en pipelines de evaluacion de calidad de datos**: como filtro previo en conjuntos de imagenes de personas, usando la variante `pro_dinov3_vits_fp16` (43,69 MB) cuando se prioriza precision (PC 0,9251 en SCUT, 0,8184 en MEBeauty) sobre tamano.
- **Comparacion con el docente**: el paquete permite evaluar la brecha entre estudiantes destilados y el ensamblado de 315 M (PC 0,9505 en SCUT, 0,8649 en MEBeauty) en las mismas particiones held-out.

## Benchmarks y rendimiento

Datos de la model card sobre particiones held-out (PC = coeficiente de correlacion de Pearson; MAE = error absoluto medio):

| Variante | Parametros | Tamano | SCUT-F1 PC (MAE) | MEB-F0 PC (MAE) |
|---|---:|---:|---:|---:|
| `pro_dinov3_vits_fp16.onnx` | 21,69 M | 43,69 MB | 0,9251 (0,1958) | 0,8184 (0,5127) |
| `medium_mnv3l_fp16.onnx` | 4,53 M | 9,09 MB | 0,9223 (0,2039) | 0,7875 (0,5338) |
| `medium_mnv3l_fp32.onnx` | 4,53 M | 18,14 MB | 0,9223 (0,2039) | 0,7875 (0,5338) |
| `compact_rn18_fp16.onnx` | 11,31 M | 22,63 MB | 0,9155 (0,2170) | 0,7984 (0,5284) |
| `small_mnv4s_fp16.onnx` | 2,83 M | 5,66 MB | 0,9141 (0,2101) | 0,7751 (0,5589) |
| `nano_mnv3s_fp16.onnx` | 1,79 M | 3,60 MB | 0,9039 (0,2240) | 0,7877 (0,5462) |
| Docente de 315 M (referencia) | 315 M | no disponible | 0,9505 (0,1629) | 0,8649 (0,4380) |

## Requisitos de hardware

- **VRAM estimada**: entre 3,60 MB y 43,69 MB de pesos segun variante; en inferencia en navegador el consumo depende del backend (WebGPU o WASM) y del tamano de lote, pero es del orden de decenas de MB.
- **GPU recomendadas**: cualquier GPU con soporte WebGPU (integrada o dedicada) es suficiente; para servidor, cualquier GPU con ONNX Runtime, incluso CPU.
- **Consumer GPU**: si, cabe en cualquier GPU de consumo e incluso en telefonos moviles con WebGPU (la variante nano esta disenada para ello).
- **Opciones de despliegue**: `onnxruntime-web` (WebGPU y WASM) como runtime principal; tambien ONNX Runtime en Python, C++ o servidor, o cualquier runtime compatible con ONNX.
- **Latencia y throughput**: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se han encontrado en la informacion proporcionada modelos comparables publicados con la misma tarea dual (SCUT-FBP5500 + MEBeauty) y formato ONNX para navegador. La unica referencia interna es el ensamblado docente de 315 M de parametros descrito en la model card, que sirve como techo de rendimiento (PC 0,9505 en SCUT y 0,8649 en MEBeauty frente a 0,9251 y 0,8184 de la mejor variante destilada).

## Limitaciones y advertencias

- **Riesgo de alucinacion**: no aplica en el sentido generativo, pero las puntuaciones son estimaciones estadisticas y no una verdad objetiva sobre el atractivo.
- **Sesgos conocidos**: los datasets de origen (SCUT-FBP5500, MEBeauty, FFHQ) tienen sesgos demograficos, culturales y de iluminacion; las puntuaciones pueden reflejar esos sesgos. La model card no documenta analisis de sesgo por etnia, genero o edad.
- **Limitaciones de contexto o idioma**: no es un modelo de lenguaje; no procesa texto ni tiene capacidades multilingues.
- **Restricciones de licencia**: licencia MIT, permite uso comercial con atribucion, aunque la model card no detalla condiciones adicionales sobre los datos de entrenamiento.
- **Caveat de produccion**: la puntuacion de atractivo facial es una aplicacion sensible; debe evitarse en contextos de contratacion, vigilancia o cualquier uso que discrimine personas.
- **Dependencia del preprocesado**: el recorte de cara (lado = 2,05 x max(ancho, alto), desplazamiento vertical -0,08 x alto, redimensionado a 224x224) esta documentado como paso previo manual; un recorte incorrecto degrada las predicciones.
- **Calibracion**: la mezcla en z-scores recomendada (0,65 MEBeauty + 0,35 SCUT) esta calibrada sobre FFHQ; en otras distribuciones de imagenes puede requerir recalibracion.
- **Estado del repositorio**: 17 descargas, 0 likes y fechas de creacion en diciembre de 2026; el proyecto es reciente y sin validacion comunitaria amplia.

## Enlaces

- Hugging Face: https://huggingface.co/Alex01837178373/fbp-distilled-onnx
- Model card y ejemplos de codigo: incluidos en la pagina anterior
- No se han encontrado otros enlaces (papers, blogs, repos o demos) en la informacion proporcionada.
