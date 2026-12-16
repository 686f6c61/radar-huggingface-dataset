# Aryan-05d/Depth-Estimation-Challenge

## Resumen

Depth-Estimation-Challenge es un modelo de estimacion monocular de profundidad desarrollado por Aryan-05d para la competicion DLP Week 11 Depth Estimation Challenge. Su particularidad es que no trabaja sobre imagenes RGB convencionales, sino sobre escenas callejeras degradadas por atenuacion de luz extrema y ruido de sensor, un escenario tipico de camaras de vigilancia, vehiculos nocturnos o robots que operan sin iluminacion adecuada.

El sistema combina un modulo de restauracion fisica basado en estadistica robusta (estiramiento de percentil 99,5, correccion gamma y denoising Non-Local Means en el canal de luma) con un ensemble de dos familias de redes: un Depth-Anything-V2-Base afinado con un stem residual y una cabeza de refinamiento espacial, y un ConvNeXt-Small adaptado a 6 canales con decodificador U-Net multi-escala. La salida es un mapa de profundidad inversa relativa en `uint8 [0, 255]`, donde los valores altos indican proximidad.

Con 154 millones de parametros y un repositorio de 0,6 GB, el modelo esta pensado para investigacion y prototipado en vision por computador, no como un producto listo para produccion. Su licencia MIT facilita su reutilizacion, aunque la ausencia de benchmarks publicos frente a modelos de referencia limita la comparacion objetiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ensemble: Depth-Anything-V2-Base (ViT, parches 336x336) + ConvNeXt-Small con decodificador U-Net multi-escala |
| Parametros totales | 154.027.522 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin versiones cuantizadas publicadas) |
| Idiomas soportados | en (etiqueta de idioma del Hub; el modelo procesa imagenes, no texto) |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria pytorch) |

## Arquitectura y entrenamiento

El modelo es un ensemble de dos ramas de vision. La rama principal, `EnhancedDepthAnythingV2`, parte de Depth-Anything-V2-Base con parches ViT alineados a 336x336 y anade un `ResidualEnhanceStem` aprendido a la entrada y una `SpatialRefineHead` a la salida. La rama secundaria, `ConvNeXtUNet6Ch`, adapta un encoder ConvNeXt-Small a 6 canales de entrada: RGB restaurado, gris escalado en bruto y dos mapas de coordenadas (Y y X), seguido de un decodificador U-Net multi-escala. La inferencia aplica Test-Time Augmentation mediante promediado con volteo horizontal (`ensemble_alpha = 1.00`).

Antes de la red se ejecuta un modulo de restauracion fisica, `restore_lowlight_ycrcb`, que aplica un estiramiento de intensidad basado en el percentil 99,5, correccion gamma de 0,55 y denoising Non-Local Means con preservacion de bordes sobre luma, mas suavizado gaussiano sobre croma. No se dispone de informacion sobre el volumen de tokens o imagenes de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de ajuste fino supervisado o refuerzo. Tampoco se documentan innovaciones como decodificacion especulativa o atencion lineal, que no aplican a este tipo de modelo.

## Capacidades

- Estimacion monocular de profundidad relativa o inversa sobre imagenes RGB, con salida `uint8 [0, 255]` donde los valores altos corresponden a objetos cercanos.
- Restauracion de imagenes en condiciones de baja iluminacion y ruido de sensor mediante el modulo `restore_lowlight_ycrcb`, que devuelve tambien la imagen RGB restaurada.
- Inferencia con Test-Time Augmentation (promediado con volteo horizontal) para reducir varianza en la prediccion.
- Procesamiento de escenas callejeras, aunque la arquitectura no esta restringida a ese dominio.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues, al no ser un modelo de lenguaje.
- No dispone de modo de razonamiento explicito, vision multimodal ni procesamiento de audio.

## Casos de uso

- Vision nocturna para vehiculos autonomos: el modelo estima profundidad a partir de camaras que operan con poca luz, donde los modelos de profundidad convencionales fallan por el ruido y la atenuacion; el modulo de restauracion previo permite obtener mapas utilizables en condiciones adversas.
- Robotica de interior con iluminacion deficiente: robots que navegan en almacenes o tuneles pueden usar el mapa de profundidad para evitar obstaculos sin depender de sensores LiDAR, aprovechando la robustez frente a ruido de sensor.
- Vigilancia y seguridad: camaras de CCTV en exteriores nocturnos pueden alimentar el modelo para estimar distancias relativas de personas y vehiculos, lo que facilita el analisis de escenas sin necesidad de hardware especializado.
- Reconstruccion 3D aproximada: a partir de mapas de profundidad relativos se pueden generar nubes de puntos o mallas para visualizacion y analisis de escenas capturadas en condiciones pobres de luz.
- Investigacion en vision por computador: el codigo y los pesos permiten reproducir el pipeline de restauracion y ensemble como linea base para experimentos sobre profundidad en dominios degradados.
- Prototipado de asistencia a la conduccion: integracion en sistemas de alerta de colision basados en camara monocular, usando la profundidad relativa para estimar la proximidad de obstaculos en entornos nocturnos.
- Evaluacion comparativa de tecnicas de denoising: el modulo `restore_lowlight_ycrcb` puede aislarse para medir su impacto en tareas de vision posteriores, sirviendo como referencia en estudios de preprocesado.

## Benchmarks y rendimiento

Los unicos resultados publicados en la model card corresponden a la validacion interna de la competicion sobre 836 imagenes, con metrica RMSE calculada a 128x128 mediante `imgs2csv.py`:

| Variante | RMSE de competicion |
|---|---:|
| Model 1 (`EnhancedDepthAnythingV2` + TTA) | 14,140 |
| Model 2 (`ConvNeXtUNet6Ch` + TTA) | 16,798 |
| Ensemble final + TTA | 14,140 |

No se han publicado resultados de benchmarks estandar (como MMLU, HumanEval o GSM8K, que no aplican a un modelo de vision) ni comparaciones con modelos de profundidad de referencia en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un ensemble de 154 millones de parametros en precision completa (fp32), el peso ronda los 0,6 GB; en fp16 o bf16 se situa en torno a 0,3 GB. Sumando activaciones y el coste del TTA, se estima un consumo de entre 1,5 y 3 GB de VRAM, aunque no se proporcionan cifras oficiales.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM deberia poder ejecutar la inferencia; se recomiendan RTX 3060 o superiores para uso comodo, y A100 o H100 para procesamiento por lotes a gran escala.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3050, RTX 3060, RTX 4060 o superiores, siempre que se disponga de al menos 4 GB de VRAM.
- Opciones de despliegue: al estar implementado en PyTorch con un script `modeling_depth.py` descargable desde el Hub, el despliegue se realiza mediante carga directa con `huggingface_hub` y `from_pretrained`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a modelos de vision de este tipo.
- Latencia y throughput: no disponibles. El uso de TTA duplica aproximadamente el coste de inferencia respecto a una pasada simple.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Depth-Estimation-Challenge | 154 M | no aplica | RMSE 14,140 en validacion interna | MIT | Hugging Face |
| Depth-Anything-V2-Base | no disponible en la informacion | no aplica | no disponible en la informacion | no disponible en la informacion | Hugging Face |
| ConvNeXt-Small (encoder base) | no disponible en la informacion | no aplica | no disponible en la informacion | no disponible en la informacion | Hugging Face |

No se dispone de datos suficientes en la informacion proporcionada para establecer una comparativa cuantitativa fiable con alternativas de la misma categoria. El modelo se apoya en Depth-Anything-V2-Base y ConvNeXt-Small como componentes, pero no se documentan sus metricas ni condiciones de licencia en esta ficha.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan, pero al entrenarse sobre escenas callejeras es probable que el rendimiento se degrade en interiores, escenas aereas u otros dominios no representados.
- Riesgo de alucinacion: en modelos de profundidad se manifiesta como mapas de profundidad incoherentes o bordes mal definidos en regiones con poca textura o iluminacion extrema; no se cuantifica en la informacion disponible.
- Limitaciones de contexto o idioma: el modelo solo procesa imagenes y no tiene capacidad de lenguaje; la etiqueta de idioma `en` es meramente administrativa.
- Restricciones de licencia: la licencia MIT permite uso comercial, modificacion y redistribucion con atribucion, sin restricciones adicionales conocidas.
- Caveats para produccion: el modelo se desarrollo para una competicion y no se ha validado fuera del conjunto de prueba de la misma; no hay benchmarks publicos frente a modelos de referencia, no se ofrecen pesos cuantizados y la dependencia de un script Python externo (`modeling_depth.py`) implica que la integracion requiere cargar codigo remoto del Hub.
- El ensemble final iguala el RMSE de la rama principal (14,140), por lo que la rama ConvNeXt no aporta mejora medible en la metrica de competicion segun los datos publicados.

## Enlaces

- Hugging Face: https://huggingface.co/Aryan-05d/Depth-Estimation-Challenge
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion proporcionada.
