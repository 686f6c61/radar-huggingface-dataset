# BashCache/llada-instruct-wikitext-calib-20-snr-weighted-adapters

## Resumen

`BashCache/llada-instruct-wikitext-calib-20-snr-weighted-adapters` es un adaptador LoRA (PEFT) publicado por el usuario BashCache sobre un checkpoint derivado de GSAI-ML/LLaDA-8B-Instruct, un modelo de difusion para generacion de texto de 8.000 millones de parametros. El adaptador acompana a un modelo base podado estructuralmente mediante puntuaciones K-FAC ponderadas por SNR, calibrado con WikiText-2 y con un objetivo de dispersidad del 23 %. Se ha ajustado sobre WikiText-2, C4 y Alpaca.

El problema que aborda es el de comprimir y reajustar un modelo de difusion de texto de tamano 8B tras una poda estructural agresiva, recuperando calidad mediante un adaptador de bajo rango (r=8, alpha=32, dropout 0,1) en lugar de reentrenar todos los pesos. Es relevante para quien investiga la poda de modelos de difusion de lenguaje combinada con PEFT, y para quien quiera reproducir experimentos de calibracion sensible a la relacion senal-ruido (SNR).

Los artefactos se distribuyen en formato safetensors dentro de un repositorio de 0,1 GB, con la libreria PEFT como dependencia de carga. No hay informacion publicada sobre licencia, idiomas soportados, pipeline, benchmarks ni numero de descargas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre un transformer de difusion de texto (LLaDA) podado estructuralmente |
| Parametros totales | 8B en el modelo base (LLaDA-8B-Instruct); parametros del adaptador no disponibles |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (repo PEFT de 0,1 GB) |

## Arquitectura y entrenamiento

El adaptador se monta sobre `BashCache/llada-instruct-wikitext-calib-20-snr-weighted`, derivado de GSAI-ML/LLaDA-8B-Instruct, un modelo de lenguaje de difusion de 8B parametros. La poda estructural se ha guiado con puntuaciones K-FAC ponderadas por SNR usando WikiText-2 como conjunto de calibracion, con un objetivo de dispersidad del 23 %. El adaptador LoRA emplea rango 8, alpha 32 y dropout 0,1, configuracion de bajo rango tipica para recuperar capacidad tras la eliminacion estructural de pesos.

El ajuste del adaptador se ha realizado sobre tres fuentes: WikiText-2, C4 y Alpaca. No se indica el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si se aplicaron tecnicas de preferencia como RLHF o DPO. Tampoco se detallan innovaciones adicionales como decodificacion especulativa o mecanismos de atencion lineal. La calibracion por SNR en el contexto de K-FAC sugiere un enfoque de poda que prioriza canales o matrices con mayor contribucion a la salida del modelo.

## Capacidades

- Generacion de texto autoregresiva o por difusion, heredada del modelo base LLaDA-8B-Instruct.
- Ajuste sobre instrucciones gracias al dataset Alpaca incluido en el entrenamiento del adaptador.
- Recuperacion de rendimiento tras poda estructural del 23 % en el modelo base.
- No se documentan capacidades de tool calling ni de function calling.
- No se documentan capacidades de agentes ni de razonamiento multi-paso.
- No se documentan capacidades multilingues.
- No se documenta modo de pensamiento (thinking), vision ni audio.

## Casos de uso

- Investigacion en poda de modelos de difusion de lenguaje: el adaptador permite evaluar la perdida y recuperacion de calidad tras eliminar un 23 % de los pesos estructurales del modelo base, comparando metricas de perplejidad en WikiText-2 y C4.
- Reproduccion de experimentos de calibracion SNR: sirve como referencia para validar que la ponderacion K-FAC por SNR produce mejor comportamiento que la poda uniforme o no ponderada en modelos de 8B.
- Evaluacion de PEFT de bajo rango tras compresion: el rango 8 y alpha 32 permiten analizar cuanta capacidad recupera un adaptador pequeno frente a un ajuste completo del modelo podado.
- Prototipado de pipelines de compresion: las herramientas de PEFT permiten cargar el adaptador sobre safetensors y medir latencia y memoria en GPU consumer tras la reduccion de parametros.
- Clasificacion o generacion en tareas de instrucciones exploratorias: el ajuste sobre Alpaca sugiere uso experimental en prompts de instruccion, con validacion previa de calidad porque no hay benchmarks publicados.
- Estudio de degradacion en dominios especificos: al haberse ajustado sobre C4 y WikiText-2, el adaptador puede usarse para medir el gap entre dominios web y conjuntos de calibracion en tareas de generacion de texto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base es de 8B; en precision FP16/FP32 requiere mas de 16 GB de VRAM, y cuantizado a 4 bit puede aproximarse a 6-8 GB. No hay datos especificos del adaptador; el repo PEFT solo ocupa 0,1 GB.
- GPU recomendadas: para LLaDA-8B-Instruct los requisitos clasicos son A100 40/80 GB, H100 80 GB o GPU de 24 GB para variantes cuantizadas. No hay datos del autor.
- En GPU consumer: probablemente cabe en RTX 3090/4090 de 24 GB si se cuantiza; en configuraciones de 8-16 GB depende de la cuantizacion y de la implementacion de difusion de texto, que es mas costosa que la generacion autoregresiva. No disponible mas detalle.
- Opciones de despliegue: PEFT/Transformers para cargar el adaptador sobre el modelo base; no se documenta compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| BashCache/llada-instruct-wikitext-calib-20-snr-weighted-adapters | LoRA sobre 8B base | No disponible | No disponible | Hugging Face (0 descargas) |
| BashCache/llada-instruct-wikitext-calib-20-snr-weighted | 8B base podado | No disponible | No disponible | Hugging Face |
| GSAI-ML/LLaDA-8B-Instruct | 8B | No disponible | No disponible | Hugging Face |

No se dispone de datos publicados de rendimiento, contexto ni licencia para establecer una comparativa cuantitativa fiable con alternativas de la misma categoria.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al derivar de un modelo ajustado parcialmente con Alpaca, puede heredar sesgos de ese dataset.
- Riesgo de alucinacion: no medido; la generacion por difusion de texto puede producir alucinaciones y, tras una poda del 23 %, la calidad puede degradarse frente al modelo original.
- Limitaciones de contexto e idioma: no disponible; el respaldo del autor no especifica contexto ni idiomas cubiertos.
- Licencia: no disponible, por lo que no se puede confirmar si permite uso comercial.
- Caveat de produccion: se trata de un adaptador PEFT acoplado a un checkpoint concreto; debe cargarse sobre `BashCache/llada-instruct-wikitext-calib-20-snr-weighted` para funcionar. No existe validacion publicada de rendimiento.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que limita la evidencia comunitaria de calidad.

## Enlaces

- Hugging Face: https://huggingface.co/BashCache/llada-instruct-wikitext-calib-20-snr-weighted-adapters
- Modelo base intermedio: https://huggingface.co/BashCache/llada-instruct-wikitext-calib-20-snr-weighted
- Modelo base original: https://huggingface.co/GSAI-ML/LLaDA-8B-Instruct
