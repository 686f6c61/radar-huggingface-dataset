# Blaize-AI/Dehazeformert_ResideIN

## Resumen

Dehazeformer-t - RESIDE-IN es una version optimizada del modelo DehazeFormer (variante tiny), una red de transformers de vision disenada para la eliminacion de niebla en imagenes individuales (single image dehazing). El modelo original fue desarrollado por Yuda Song, Zhuqing He, Hui Qian y Xin Du, y esta adaptacion ha sido realizada por Blaize-AI para su ejecucion sobre aceleradores de IA Blaize Xplorer mediante el Blaize Picasso SDK.

El modelo resuelve el problema de la restauracion de imagenes degradadas por niebla, estimando la transmision y la luz atmosferica para recuperar la escena subyacente. Se trata de una tarea de vision por computador clasica con aplicaciones en conduccion autonoma, vigilancia, fotografia computacional y sistemas de asistencia en condiciones meteorologicas adversas.

La relevancia de esta version concreta radica en su despliegue en hardware de borde (edge AI). El acelerador GSP (Graph Streaming Processor) de Blaize emplea una arquitectura basada en grafos orientada a eficiencia energetica y baja latencia, lo que permite ejecutar dehazing en tiempo real en dispositivos con restricciones de consumo. El repositorio contiene unicamente el artefacto compilado en formato `.bm` (Blaize model) con cuantizacion AMP a resolucion 256x256, no los pesos en formato estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (DehazeFormer, variante tiny) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada 256x256) |
| Tipos de cuantizacion | AMP (mezcla INT8/BF16); el repositorio solo incluye la variante AMP |
| Idiomas soportados | no aplica (procesamiento de imagen) |
| Licencia | MIT |
| Formato de pesos | `.bm` (Blaize model, compilado para GSP); no incluye safetensors ni GGUF |

## Arquitectura y entrenamiento

DehazeFormer es una arquitectura basada en Vision Transformer especificamente disenada para dehazing. Introduce mejoras sobre el transformer estandar de vision orientadas a esta tarea, como normalizacion y activaciones adaptadas, mecanismos de atencion con ventanas y un diseno de skip connections que mejora la reconstruccion de detalles finos en imagenes con niebla densa. La variante "tiny" reduce el numero de parametros y coste computacional para facilitar el despliegue.

El entrenamiento se realizo sobre el dataset RESIDE (REalistic Single Image DEhazing), concretamente sobre el conjunto ITS (Indoor Training Set) de la version RESIDE-Standard. RESIDE es el benchmark de referencia para dehazing e incluye imagenes sinteticas con niebla generadas mediante el modelo fisico de scattering atmosferico, junto con sus correspondientes imagenes limpias de referencia. No se dispone de informacion sobre el numero exacto de tokens o muestras, la composicion detallada del dataset ni el uso de tecnicas de RLHF o DPO (no aplicables en este dominio). La adaptacion de Blaize consiste en optimizaciones especificas de hardware para el GSP, sin modificacion del codigo fuente del modelo original.

## Capacidades

- Eliminacion de niebla en imagenes individuales (single image dehazing) a resolucion de entrada 256x256.
- Restauracion de contraste, color y detalle en escenas degradadas por scattering atmosferico.
- Inferencia optimizada para hardware de borde Blaize GSP con baja latencia y eficiencia energetica.
- Ejecucion mediante el Blaize Picasso SDK y la utilidad `blaize-modeltool`.
- No soporta tool calling, function calling ni razonamiento multi-paso (no es un modelo de lenguaje).
- No dispone de capacidades multilingues, vision general, audio ni modo de razonamiento extendido.
- Capacidad limitada a la tarea especifica de dehazing; no es un modelo de proposito general.

## Casos de uso

- Vision en vehiculos autonomos y ADAS: preprocesar frames de camara en condiciones de niebla para mejorar la deteccion de peatones, senales y obstaculos antes de pasarlos a los modulos de percepcion.
- Vigilancia y videovigilancia inteligente: limpiar imagenes de camaras IP en exteriores con niebla para mejorar la tasa de deteccion y el reconocimiento en sistemas de analitica de video.
- Fotografia computacional en dispositivos moviles o camaras de borde: aplicar dehazing en tiempo real sobre el acelerador GSP para mejorar la calidad de captura en condiciones adversas.
- Drones y robotica de campo: restaurar visibilidad en flujos de video aereo o terrestre donde la niebla degrada la navegacion y el mapeo visual.
- Sistemas de transporte inteligente: mejorar la legibilidad de matriculas y senales de trafico en imagenes capturadas por camaras de carretera con niebla.
- Preprocesado en pipelines de vision por computador: como etapa previa a tareas de segmentacion, deteccion o clasificacion en entornos con baja visibilidad, aprovechando la baja latencia del hardware GSP.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas como PSNR o SSIM sobre RESIDE, ni comparaciones cuantitativas con otros modelos.

## Requisitos de hardware

- Requiere un acelerador Blaize Xplorer AI y el Blaize Picasso SDK instalado y configurado; no es ejecutable en GPU convencional sin reconversion del artefacto.
- El repositorio solo contiene el artefacto `.bm` compilado para GSP; no se incluyen pesos en safetensors, GGUF ni ONNX.
- No cabe en GPU de consumo (RTX 4090, etc.) en su formato actual, ya que el binario esta ligado al hardware Blaize.
- Opciones de despliegue: Blaize Picasso SDK y `blaize-modeltool`; no compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La arquitectura GSP esta orientada a baja latencia y eficiencia energetica, pero no se aportan cifras concretas.
- VRAM estimada: no aplica (ejecucion sobre acelerador GSP, no sobre GPU).

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Dehazeformer-t - RESIDE-IN (esta ficha) | no disponible (tiny) | 256x256 | Dehazing | MIT | Artefacto `.bm` para GSP Blaize |
| DehazeFormer original (IDKiro) | variantes tiny/base/large | variable | Dehazing | MIT | Pesos PyTorch en GitHub |
| Otros modelos de dehazing (p. ej. FFA-Net, AECR-Net) | no disponible | variable | Dehazing | variable | Pesos PyTorch publicos |

La comparacion cuantitativa de rendimiento (PSNR/SSIM) no esta disponible en la informacion proporcionada. La diferencia principal frente al DehazeFormer original es el formato de despliegue: esta version esta compilada y optimizada para hardware Blaize GSP, mientras que el original se distribuye como pesos PyTorch ejecutables en GPU.

## Limitaciones y advertencias

- El repositorio solo contiene el artefacto compilado `.bm`; no se distribuyen pesos en formato estandar, lo que impide su uso fuera de hardware Blaize sin reconversion.
- Dependencia total del Blaize Picasso SDK y del acelerador Xplorer; no es portable a GPU, CPU ni otros aceleradores sin trabajo adicional.
- Entrada fija a 256x256 en la unica variante publicada; no se documentan otras resoluciones ni variantes de cuantizacion (INT8 o BF16) pese a mencionarse en la model card.
- Entrenado sobre RESIDE-ITS (interiores sinteticos); el rendimiento en escenas de exterior reales o dominios no vistos puede degradarse.
- Riesgo de artefactos o alucinacion visual en regiones con niebla muy densa o sin informacion recuperable.
- Sin informacion sobre sesgos especificos, pero al ser un modelo entrenado en un dataset sintetico puede presentar sesgos de dominio.
- Licencia MIT permite uso comercial, pero Blaize declara que el contenido es de terceros y no ofrece garantias ni asume responsabilidad sobre el modelo.
- Cero descargas y cero likes en el momento de la consulta; modelo recien publicado y sin validacion comunitaria.
- No apto para tareas distintas del dehazing (no es un modelo de lenguaje ni de vision general).

## Enlaces

- Hugging Face: https://huggingface.co/Blaize-AI/Dehazeformert_ResideIN
- Repositorio original DehazeFormer: https://github.com/IDKiro/DehazeFormer
- Dataset RESIDE: https://github.com/Boyiliee/RESIDE-dataset-link
- Blaize: https://www.blaize.com
