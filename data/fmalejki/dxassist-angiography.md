# Fmalejki/dxassist-angiography

## Resumen

DxAssist Angiography (v0.3.0) es un paquete de dos modelos U-Net exportados a ONNX Runtime para segmentacion de angiografias coronarias, desarrollado por Fmalejki como parte de la tesis de ingenieria del proyecto DxAssist. El primero segmenta 25 segmentos anatomicos vasculares segun la nomenclatura SYNTAX, empleando un U-Net con encoder ResNet-34; el segundo detecta regiones sospechosas de estenosis mediante un U-Net con encoder ConvNeXt-Tiny, acompanado de una calibracion isotonica piecewise-linear de la precision por region. Ambos operan sobre imagenes en escala de grises de 512x512 pixeles y se distribuyen como ficheros ONNX junto a un `seg_config.json` con umbrales y mapa de clases.

El modelo es relevante como ejemplo de pipeline de segmentacion medica ligero y desplegable en entornos sin GPU dedicada, ya que la exportacion a ONNX permite inferencia en CPU con ONNX Runtime. Su alcance es estrictamente experimental: no es un dispositivo medico ni ha sido validado clinicamente. El repositorio ocupa 0,2 GB y la licencia es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | U-Net con encoder ResNet-34 (anatomia) y U-Net con encoder ConvNeXt-Tiny (estenosis) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modelo de vision, no de texto) |
| Tipos de cuantizacion | no disponible (exportado a ONNX; no se especifican variantes cuantizadas) |
| Idiomas soportados | no disponible (entrada de imagen, no texto) |
| Licencia | MIT |
| Formato de pesos | ONNX (`seg_model_anat.onnx`, `seg_model_sten.onnx`) |
| Entrada | Imagen en escala de grises de 512x512, 1 canal |
| Umbral de inferencia | 0,65 (segun `seg_config.json`) |
| Salidas | 25 segmentos anatomicos SYNTAX; regiones sospechosas de estenosis con curva de calibracion isotonica |
| Tamano del repositorio | 0,2 GB |

## Arquitectura y entrenamiento

El paquete contiene dos redes independientes con arquitectura U-Net. El modelo anatomico (`seg_model_anat.onnx`, run `anat_ft_s2`) usa un encoder ResNet-34 y produce una segmentacion multiclase de 25 segmentos vasculares definidos por la clasificacion SYNTAX. El modelo de estenosis (`seg_model_sten.onnx`, run `sten_cnx_ft_s0`) usa un encoder ConvNeXt-Tiny y segmenta regiones sospechosas de estenosis; su salida se acompana de una calibracion isotonica piecewise-linear de la precision por region, que reduce el Brier de test de 0,474 (con `max_probability` en bruto) a 0,170.

No se dispone de informacion sobre el numero de tokens, la composicion del dataset de entrenamiento, el esquema de aumentacion ni si se aplicaron tecnicas de ajuste fino especificas mas alla de los nombres de run indicados. La model card menciona que los datos provienen del conjunto ARCADE, que no proporciona identificadores de paciente. No se reporta uso de RLHF/DPO (no aplica a un modelo de segmentacion).

## Capacidades

- Segmentacion de 25 segmentos anatomicos vasculares coronarios segun la nomenclatura SYNTAX.
- Deteccion y segmentacion de regiones sospechosas de estenosis con puntuacion calibrada por region.
- Procesamiento de imagenes de angiografia coronaria en escala de grises a 512x512.
- Inferencia mediante ONNX Runtime, apta para CPU y GPU.
- Calibracion isotonica piecewise-linear integrada para la precision de region en estenosis.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues (es un modelo de vision puro).

## Casos de uso

- Asistencia en lectura de angiografias coronarias: el modelo segmenta los 25 segmentos SYNTAX para ayudar al cardiologo a localizar lesiones de forma rapida y consistente.
- Triaje de regiones sospechosas de estenosis: la salida calibrada permite priorizar imagenes o regiones que requieren revision manual, reduciendo el tiempo de lectura en estudios de alto volumen.
- Investigacion en segmentacion medica: como linea base reproducible en ONNX para comparar arquitecturas (ResNet-34 vs ConvNeXt-Tiny) sobre el conjunto ARCADE.
- Prototipado de herramientas de analisis cuantitativo coronario: el mapa de 25 segmentos puede alimentar calculos de puntuacion SYNTAX en pipelines de investigacion.
- Despliegue en entornos con recursos limitados: al estar exportado a ONNX, puede ejecutarse en CPU en estaciones de trabajo sin GPU dedicada, util en hospitales con infraestructura modesta.
- Educacion y formacion: visualizacion de segmentaciones anatomicas y regiones sospechosas para ensenar anatomia coronaria y criterios de estenosis en entornos simulados.
- Integracion en pipelines de imagen medica: los ficheros ONNX y el `seg_config.json` permiten incorporar el modelo a servidores de inferencia propios con umbral configurable (0,65 por defecto).

## Benchmarks y rendimiento

Resultados reportados en la model card sobre el conjunto de test ARCADE:

| Tarea | Metrica | Valor |
|---|---|---|
| Anatomia (25 segmentos SYNTAX) | Macro Dice | 0,438 (24/24 clases activas) |
| Estenosis | Pixel Dice | 0,597 |
| Estenosis | IoU | 0,426 |
| Estenosis | F1@0,25 | 0,612 |
| Estenosis | F1@0,50 | 0,386 |
| Estenosis | Brier de test (calibrado) | 0,170 |
| Estenosis | Brier de test (max_probability bruto) | 0,474 |

No se han publicado resultados comparativos frente a otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con un repositorio de 0,2 GB y dos U-Net de encoders ResNet-34 y ConvNeXt-Tiny, la inferencia cabe holgadamente en GPUs consumer de 4-8 GB.
- GPU recomendadas: cualquier GPU con soporte ONNX Runtime (CUDA o DirectML); no se requieren A100/H100.
- Cabe en GPU consumer: si, incluidas GTX 1650, RTX 3050, RTX 4060 y superiores.
- Opciones de despliegue: ONNX Runtime (CPU o GPU), integracion en Python via `onnxruntime`; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de vision).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de comparativas publicadas en la informacion proporcionada. Como referencia cualitativa, el modelo se situa en la categoria de segmentacion medica ligera basada en U-Net con encoders preentrenados (ResNet-34, ConvNeXt-Tiny), exportada a ONNX para despliegue sencillo. No se conocen alternativas concretas con las que comparar parametros, contexto ni rendimiento a partir de los datos disponibles.

## Limitaciones y advertencias

- Modelo experimental de investigacion creado para la tesis de ingenieria DxAssist; no es un dispositivo medico ni ha sido validado clinicamente.
- El conjunto ARCADE no proporciona identificadores de paciente, lo que limita la evaluacion por paciente y la generalizacion a entornos clinicos reales.
- El macro Dice de anatomia (0,438) es bajo para uso clinico; 24 de 24 clases activas pero con solapamiento limitado.
- El F1@0,50 de estenosis (0,386) indica precision moderada a umbrales estrictos.
- Riesgo de alucinacion en segmentacion: falsos positivos y falsos negativos en regiones vasculares y estenosis, especialmente con imagenes fuera de la distribucion de entrenamiento.
- No se especifican sesgos conocidos ni composicion demografica del dataset.
- Licencia MIT: permite uso comercial, pero la ausencia de validacion clinica desaconseja cualquier aplicacion medica real sin certificacion adicional.
- No se documentan requisitos de preprocesado mas alla de la entrada 512x512 en escala de grises; el umbral 0,65 y la calibracion isotonica deben respetarse para reproducir los resultados reportados.

## Enlaces

- Hugging Face: https://huggingface.co/Fmalejki/dxassist-angiography
- No se han encontrado otros enlaces (paper, blog, repositorio o demo) en la informacion proporcionada.
