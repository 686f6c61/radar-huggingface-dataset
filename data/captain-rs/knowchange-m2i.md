# CAPTAIN-RS/KnowChange-M2I

## Resumen

KnowChange-M2I es un conjunto de checkpoints de difusion para la etapa mask-to-image del framework KnowChange, presentado en el articulo "Real-World Knowledge-Guided Change Data Synthesis for Remote Sensing" (AAAI 2027). Lo desarrolla el grupo CAPTAIN-RS y resuelve un problema concreto: la escasez de datos etiquetados de cambio en teledeteccion. Dado un par compuesto por una imagen pre-cambio, una mascara semantica y un tipo de cambio deseado, el sistema sintetiza la imagen post-cambio correspondiente.

El modelo no es autonomo: es un componente de generacion que debe integrarse en el pipeline KnowChange junto con el modelo L2M (layout-to-mask), un backend de vision-lenguaje y los activos base de inpainting HySCDG. Incluye un UNet2DConditionModel ajustado con entrada de inpainting de 9 canales (3,46 GB) y un ControlTextNetModel con condicionamiento textual (1,46 GB), sumando 865.925.124 parametros en formato safetensors.

Es relevante ahora porque aborda la sintesis de datos de cambio realistas y guiados por conocimiento en lugar de aumentacion generica, una linea activa en teledeteccion para entrenar detectores de cambio binario (BCD) con datos sinteticos. La licencia es MIT, pero el checkpoint no incluye pipeline base completo, tokenizer, text encoder, VAE ni scheduler.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | UNet2DConditionModel con entrada de inpainting de 9 canales + ControlTextNetModel con condicionamiento textual (difusion) |
| Parametros totales | 865.925.124 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de difusion, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en |
| Licencia | MIT |
| Formato de pesos | safetensors (config.json + diffusion_pytorch_model.safetensors por componente) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de difusion con dos componentes. El UNet es un UNet2DConditionModel ajustado que acepta una entrada de inpainting de 9 canales, lo que permite condicionar la generacion sobre la imagen pre-cambio y la mascara. El segundo componente, denominado ControlTextNetModel, es un ControlNet especifico del proyecto con condicionamiento textual; el autor advierte explicitamente que no es un ControlNet estandar condicionado por imagen y que requiere la implementacion KnowChange y su parche de Diffusers.

El entrenamiento se enmarca en el pipeline completo KnowChange: primero se razona con conocimiento vision-lenguaje sobre cambios plausibles, despues la etapa L2M genera la mascara post-cambio y finalmente M2I sintetiza la imagen post-cambio. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO (no aplicables a un modelo de difusion). El repositorio incluye codigo de entrenamiento en Train_M2I y un dataset asociado (Know-BCD-SEC-HR). El entorno documentado es Python 3.10.20, PyTorch 2.4.0 y CUDA 12.1, con un parche propio sobre Diffusers.

## Capacidades

- Generacion de imagenes de teledeteccion post-cambio condicionada por imagen pre-cambio y mascara semantica.
- Inpainting con entrada de 9 canales, lo que permite preservar regiones no modificadas.
- Condicionamiento textual mediante ControlTextNetModel para guiar el tipo de cambio.
- Integracion en un pipeline de sintesis de datos guiado por conocimiento vision-lenguaje (con L2M y backend VLM).
- Soporte de multiples backends de vision-lenguaje en el codigo: Qwen, MIMO, Doubao y GLM.
- Capacidades multilingues: no disponible (el modelo esta etiquetado solo para ingles).
- Tool calling / function calling: no disponible (no es un modelo de lenguaje).
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Aumentacion de datasets de deteccion de cambio binario (BCD): generar pares pre/post-cambio sinteticos para ampliar conjuntos etiquetados escasos y entrenar detectores con mas variedad de escenarios.
- Simulacion de cambios urbanos: dado un recorte pre-cambio y una mascara de nueva edificacion, sintetizar la imagen post-cambio para estudiar la evolucion del suelo construido.
- Monitorizacion de deforestacion: generar escenarios de perdida de cobertura vegetal condicionados por mascaras para validar algoritmos de alerta temprana.
- Evaluacion de robustez de modelos de cambio: crear casos sinteticos controlados (tipo de cambio, localizacion, extension) para probar la sensibilidad de detectores existentes.
- Investigacion en sintesis condicionada: usar el par UNet + ControlTextNet como banco de pruebas para estudiar condicionamiento textual en difusion aplicada a teledeteccion.
- Generacion de datos para zonas con poca cobertura: sintetizar cambios plausibles en regiones sin observaciones historicas suficientes, siempre que se disponga de imagen pre-cambio y mascara.
- Docencia y prototipado: construir demos de sintesis de cambio con el pipeline completo KnowChange y los backends VLM disponibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; por el tamano de pesos (unos 4,9 GB en safetensors entre ambos componentes) se requiere ademas cargar el pipeline base de inpainting, el text encoder y el VAE, por lo que el consumo real sera notablemente superior.
- GPU recomendadas: no disponible; por el tipo de modelo de difusion se recomienda al menos una GPU con 16-24 GB de VRAM para el pipeline completo, aunque el autor no lo especifica.
- Cabe en GPU consumer: no disponible con confirmacion del autor; previsiblemente en modelos con 24 GB o mas si se anade el resto de componentes.
- Opciones de despliegue: implementacion propia KnowChange con parche de Diffusers; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a difusion).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de sintesis de cambio en teledeteccion ni resultados que permitan una comparacion cuantitativa.

## Limitaciones y advertencias

- No es un modelo autonomo: requiere el pipeline KnowChange, el checkpoint L2M, un backend VLM y los activos base HySCDG de inpainting.
- El repositorio no incluye pipeline base completo, tokenizer, text encoder, VAE ni scheduler; hay que obtenerlos por separado.
- El ControlTextNetModel no es un ControlNet estandar y no funciona como sustituto directo en Diffusers sin el parche del proyecto.
- No se incluye estado de entrenamiento reanudable: no hay estado de optimizador ni de scheduler de learning rate.
- Solo esta etiquetado para ingles; el rendimiento en otros idiomas no esta documentado.
- Riesgo de alucinacion visual: puede generar cambios fisicamente implausibles o inconsistentes con la mascara; requiere validacion humana.
- Sesgos potenciales derivados de la distribucion del dataset de entrenamiento (Know-BCD-SEC-HR), no documentados en detalle.
- Licencia MIT para el checkpoint, pero las licencias del modelo base y los terminos de los datos de origen son independientes y deben respetarse.
- No es un modelo de deteccion de cambio: es un componente de generacion de datos.
- Entorno muy especifico (Python 3.10.20, PyTorch 2.4.0, CUDA 12.1); no se garantiza compatibilidad con otras versiones de Diffusers.

## Enlaces

- Hugging Face: https://huggingface.co/CAPTAIN-RS/KnowChange-M2I
- Codigo: https://github.com/LINGQI711/KnowChange
- Paper: https://arxiv.org/abs/2608.24263
- Project page: https://knowchange.vercel.app/
- Checkpoint L2M: https://huggingface.co/CAPTAIN-RSLM/KnowChange-L2M
- Dataset: https://huggingface.co/datasets/CAPTAIN-RSLM/Know-BCD-SEC-HR
- Codigo de inferencia: https://github.com/LINGQI711/KnowChange/tree/main/Inference
- Codigo de entrenamiento: https://github.com/LINGQI711/KnowChange/tree/main/Train_M2I
- Entry point Qwen: https://github.com/LINGQI711/KnowChange/blob/main/Inference/scripts/KnowChange_qwen.py
