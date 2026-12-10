# Blaize-AI/NanoSAMCombined_SA1B

## Resumen

NanoSAMCombined_SA1B es un modelo de segmentación de instancias por prompt de punto (point-prompted instance segmentation) publicado por Blaize-AI. Combina el codificador de imágenes ResNet18 de NanoSAM, destilado del codificador de MobileSAM, con el decodificador de máscaras de MobileSAM en una única red de segmentación. El modelo parte del trabajo original de NVIDIA AI-IOT (NanoSAM) y de los pesos preentrenados de MobileSAM, y ha sido optimizado por Blaize para su despliegue en aceleradores Xplorer mediante el SDK Picasso.

La relevancia del modelo reside en su orientación a inferencia en el borde (edge AI): la arquitectura GSP de Blaize está diseñada para reducir latencia y consumo energético en cargas de segmentación. No es un modelo de lenguaje ni un modelo generativo de texto, sino un segmentador de imágenes que recibe una imagen y un punto de prompt y devuelve la máscara del objeto correspondiente.

El repositorio contiene una única variante en BF16 con resolución de entrada de 1024×1024, empaquetada en formato `.bm` para el runtime de Blaize. No se dispone de información sobre el número de parámetros, la longitud de contexto (no aplica) ni resultados de benchmarks en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red de segmentación promptable: codificador de imágenes ResNet18 (NanoSAM, destilado de MobileSAM) + decodificador de máscaras MobileSAM |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de texto) |
| Tipos de cuantizacion | BF16 (variante publicada); la model card menciona además INT8 y AMP como métodos soportados por el SDK |
| Idiomas soportados | no disponible (no es un modelo lingüístico) |
| Licencia | Apache-2.0 (pesos del modelo); el dataset SA-1B se rige por LicenseRef-SA-1B-Dataset-Research-License |
| Formato de pesos | `.bm` (formato propietario de Blaize Picasso SDK) |

## Arquitectura y entrenamiento

El modelo es una red de segmentación de dos componentes: un codificador de imágenes ResNet18 procedente de NanoSAM, que a su vez fue destilado del codificador de MobileSAM, y el decodificador de máscaras de MobileSAM. La combinación produce una red única que acepta una imagen y un prompt de punto y genera la máscara de instancia correspondiente. La arquitectura sigue el paradigma de Segment Anything (SAM): codificación de la imagen una vez y decodificación de máscaras guiada por prompts.

El entrenamiento se apoya en el dataset SA-1B (Segment Anything 1-Billion), compuesto por 11 millones de imágenes y 1.100 millones de máscaras agnósticas de clase. Según la model card, MobileSAM fue destilado sobre el 1 % de las imágenes de SA-1B, y NanoSAM hereda esa destilación. No se especifica en la información disponible el número exacto de tokens, épocas ni si hubo etapas de ajuste fino adicionales por parte de Blaize; la contribución de Blaize declarada es la optimización específica de hardware para los aceleradores Xplorer con el SDK Picasso.

## Capacidades

- Segmentación de instancias guiada por prompt de punto sobre imágenes de entrada de 1024×1024 píxeles.
- Generación de máscaras agnósticas de clase, sin etiquetado semántico de categorías.
- Codificación de imagen única con decodificación de máscara por prompt, adecuada para múltiples consultas sobre la misma imagen.
- Ejecución optimizada en aceleradores Blaize Xplorer mediante el SDK Picasso y el runtime GSP.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo puramente visual.
- No dispone de capacidades multilingües ni de generación de texto.
- No se documentan modos especiales como thinking, visión aumentada o audio.

## Casos de uso

- Segmentación interactiva en herramientas de anotación: el modelo permite que un anotador haga clic sobre un objeto y obtenga su máscara de forma inmediata, acelerando la creación de datasets de segmentación en flujos de etiquetado asistido.
- Preprocesado en pipelines de visión industrial: sobre un acelerador Xplorer en línea de producción, el modelo puede aislar piezas o defectos a partir de un punto de referencia para su posterior clasificación o medición.
- Robótica de borde: integrado en un robot con acelerador Blaize, permite seleccionar y aislar objetos señalados por un operador o por un detector previo, con latencia reducida gracias al diseño GSP.
- Segmentación en dispositivos de vigilancia o domótica: al ejecutarse en hardware de bajo consumo, puede aislar regiones de interés (personas, vehículos, mascotas) a partir de un punto para activar alertas o recortes.
- Asistencia a la edición de imagen: en aplicaciones de retoque o recorte, el usuario señala un píxel y el modelo devuelve la máscara del objeto para aplicar selecciones precisas sin segmentación manual.
- Investigación en destilación de modelos: sirve como referencia de un segmentador tipo SAM destilado y cuantizado, útil para estudiar el equilibrio entre precisión y eficiencia en el borde.
- Automatización de recuento y medición: combinado con un detector de puntos, permite segmentar instancias individuales para contar objetos o estimar áreas en imágenes aéreas o de microscopía.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Requiere un acelerador Blaize Xplorer y el SDK Picasso instalado y configurado; no se documenta ejecución en GPU convencional.
- VRAM estimada para inferencia: no disponible (el modelo se ejecuta en el acelerador GSP, no en GPU).
- GPU recomendadas: no aplica según la información disponible; el despliegue está ligado al hardware Blaize.
- Compatibilidad con GPU de consumo: no disponible; el formato `.bm` es específico del runtime de Blaize.
- Opciones de despliegue: SDK Picasso de Blaize; la utilidad `blaize-modeltool` permite inspeccionar el modelo. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Entrada | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NanoSAMCombined_SA1B (este) | Segmentador promptable (ResNet18 + decodificador MobileSAM) | 1024×1024 | BF16 (INT8/AMP vía SDK) | Apache-2.0 | Solo acelerador Blaize Xplorer |
| MobileSAM | Segmentador promptable (ViT-T + decodificador) | 1024×1024 | FP32/FP16 | Apache-2.0 | Pesos PyTorch públicos |
| NanoSAM (NVIDIA) | Segmentador promptable (ResNet18 + decodificador) | 1024×1024 | FP32/FP16 | Apache-2.0 | Pesos PyTorch públicos |
| SAM (Meta) | Segmentador promptable (ViT-B/L/H) | 1024×1024 | FP32/FP16 | Apache-2.0 | Pesos públicos |

No se dispone de datos de rendimiento comparativo (mIoU, latencia) en la información proporcionada para cuantificar las diferencias frente a MobileSAM, NanoSAM o SAM.

## Limitaciones y advertencias

- Modelo exclusivamente visual: no procesa texto ni mantiene conversaciones; no debe evaluarse como un LLM.
- Requiere hardware Blaize Xplorer y el SDK Picasso; no es ejecutable en entornos estándar de PyTorch o GPU sin conversión adicional.
- El formato de pesos `.bm` es propietario y no interoperable con runtimes convencionales como ONNX Runtime, TensorRT o llama.cpp.
- Segmentación agnóstica de clase: no asigna etiquetas semánticas a las máscaras; requiere un clasificador o detector externo para identificar objetos.
- El dataset SA-1B está sujeto a la LicenseRef-SA-1B-Dataset-Research-License, con posibles restricciones para uso comercial que el usuario debe revisar.
- La model card advierte que Blaize no modifica el código fuente del modelo original, solo realiza optimizaciones de hardware, y no ofrece garantías sobre los modelos de terceros ni sobre posibles infracciones de propiedad intelectual.
- No se documentan sesgos específicos, tasas de alucinación (no aplica en el sentido generativo) ni limitaciones idiomáticas.
- No se dispone de información sobre precisión (mIoU) ni sobre degradación por cuantización BF16 frente al modelo original.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Blaize-AI/NanoSAMCombined_SA1B
- Repositorio original NanoSAM (NVIDIA AI-IOT): https://github.com/NVIDIA-AI-IOT/nanosam
- Pesos preentrenados MobileSAM: https://github.com/ChaoningZhang/MobileSAM
- Dataset SA-1B (Meta AI): https://ai.meta.com/datasets/segment-anything/
- Sitio de Blaize: https://www.blaize.com
