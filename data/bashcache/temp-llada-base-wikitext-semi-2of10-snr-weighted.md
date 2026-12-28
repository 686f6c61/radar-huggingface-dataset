# BashCache/temp-llada-base-wikitext-semi-2of10-snr-weighted

## Resumen

Repositorio de pesos podados de forma semicontrolada de LLaDA-8B-Base, un modelo de lenguaje de difusion de gran escala (large language diffusion model) de 8.000 millones de parametros desarrollado originalmente por GSAI-ML. El autor del repositorio, BashCache, aplica una poda semicontrolada que anula 2 de cada 10 pesos de entrada consecutivos en todas las matrices de atencion y MLP (ratio keep:group de 8:10), manteniendo la forma densa original con ceros en las posiciones eliminadas.

La relevancia de la ficha radica en que documenta un experimento de compresion sobre un modelo de difusion de texto, una arquitectura alternativa a los transformers autorregresivos que genera tokens mediante un proceso de difusion enmascarada. La puntuacion de importancia de cada peso se obtiene con aproximaciones K-FAC ponderadas por SNR y calibradas sobre WikiText-2, y los adaptadores LoRA enmascarados se publican en un repositorio hermano.

El repositorio ocupa 16,0 GB en el Hub y contiene 8.015.581.184 parametros en formato safetensors con codigo personalizado. No se publican resultados de evaluacion, ni idiomas soportados, ni licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion (LLaDA, generacion por difusion enmascarada); pesos almacenados en forma densa con ceros en posiciones podadas |
| Parametros totales | 8.015.581.184 (8,02 mil millones) |
| Parametros activos | No aplica (no es un modelo MoE); tras la poda, 2 de cada 10 pesos de entrada estan a cero en cada matriz de atencion y MLP (ratio 8:10) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en la informacion proporcionada; los pesos se publican en safetensors |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors; requiere codigo personalizado (custom_code) para su carga |

## Arquitectura y entrenamiento

LLaDA-8B-Base es un modelo de difusion de lenguaje: en lugar de generar tokens de forma autorregresiva, enmascara parcialmente la secuencia y la reconstruye de forma iterativa mediante un proceso de difusion enmascarada. El modelo base procede de GSAI-ML y este repositorio no lo reentrena, sino que lo poda de forma semicontrolada: en cada matriz de atencion y MLP, de cada 10 pesos de entrada consecutivos se anulan 2 y se conservan 8 (keep:group = 8:10). Los pesos se almacenan en forma densa, con ceros explicitos en las posiciones penalizadas, lo que mantiene las dimensiones originales y la compatibilidad con el codigo de LLaDA.

La seleccion de pesos se realizo con puntuaciones de importancia calculadas mediante aproximaciones K-FAC ponderadas por SNR y calibradas con el conjunto de evaluacion WikiText-2. Los adaptadores LoRA enmascarados asociados a esta poda se publican en un repositorio separado (`BashCache/temp-llada-base-wikitext-semi-2of10-snr-weighted-adapters`). No se documenta el numero de tokens de entrenamiento, la composicion del corpus ni si hubo etapas de RLHF o DPO; el modelo base procedente de GSAI-ML fue entrenado solo como modelo base.

## Capacidades

- Generacion de texto mediante difusion enmascarada (no autorregresiva), heredada de LLaDA-8B-Base.
- Modelo base sin ajuste instructivo: no se documenta un modo de conversacion ni seguimiento de instrucciones.
- Capacidad de reconstruccion iterativa de secuencias enmascaradas, util para tareas de denoising y de generacion condicionada.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso especifico.
- No se documenta capacidad multilingue especifica; los idiomas no estan declarados.
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Investigacion en compresion de modelos de difusion de texto: el repositorio permite reproducir experimentos de poda semicontrolada 8:10 sobre LLaDA y comparar el impacto de la calibracion SNR-KFAC frente a metodos de importancia uniformes.
- Estudio de tecnicas de poda estructurada y semicontrolada: los ceros explicitos en posiciones fijas permiten medir la degradacion de la perplejidad en WikiText-2 con el mismo pipeline de evaluacion que el modelo original.
- Analisis de transferencia de adaptadores LoRA: combinado con los adaptadores enmascarados del repositorio hermano, sirve para estudiar si el ajuste fino de bajo rango compensa la perdida de capacidad tras la poda.
- Evaluacion de inferencia con pesos dispersos: al mantener la forma densa, el resultado puede cargarse con el codigo estandar de LLaDA y medir si el ahorro de carga y memoria justifica el despliegue en GPU de consumo.
- Reproducibilidad de experimentos de cuantizacion: el modelo podado es un punto de partida para comparar safetensors frente a GGUF y cuantizaciones de 4 y 8 bits en modelos de difusion.
- Benchmark interno de modelos de difusion de lenguaje: permite construir comparativas entre LLaDA-8B-Base pruned y no pruned en tareas de generacion de codigo y matematicas que el modelo base ya cubria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo indica el calibrado con WikiText-2 para obtener las puntuaciones SNR-KFAC, sin cifras de perplejidad, MMLU, HumanEval ni GSM8K. No se debe asumir que el rendimiento de LLaDA-8B-Base se mantenga tras una poda del 20 % de los pesos sin datos empiricos.

## Requisitos de hardware

- VRAM estimada para inferencia: en safetensors de precision completa (bf16), el modelo ocupa aproximadamente 16 GB de memoria de pesos, mas el overhead de activaciones y el proceso iterativo de difusion. Con cuantizacion inferida a 8 bits serian unos 8 GB y a 4 bits unos 4-5 GB, aunque no se publican cuantizaciones oficiales.
- GPU recomendadas: A100 40/80 GB o H100 para inferencia en bf16 sin cuantizar; los repositorios LLaDA de 8B suelen necesitar entre 16 y 20 GB, por lo que una RTX 4090 (24 GB) es la opcion de consumo mas realista en precision completa; en 8 bits entra en tarjetas de 16 GB como RTX 4080 o RTX 4060 Ti.
- Cabe en GPU de consumo: si, en RTX 4090 y superiores; en configuraciones de menos de 24 GB requiere cuantizacion adicional no publicada en este repositorio.
- Opciones de despliegue: el repositorio tiene `custom_code`, por lo que la carga requiere el codigo de LLaDA y compatibilidad con el Hub; no se documenta integracion con vLLM, llama.cpp, Ollama ni TGI (los modelos de difusion de texto no suelen estar soportados en estos runtimes).
- Latencia y throughput: no disponibles; la generacion por difusion enmascarada implica varias iteraciones de denoising, con coste proporcional al numero de pasos configurados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BashCache/temp-llada-base-wikitext-semi-2of10-snr-weighted | 8,02B (20 % de pesos podados) | No disponible | Sin benchmarks publicados | No disponible | Hugging Face, safetensors con custom_code |
| GSAI-ML/LLaDA-8B-Base (modelo base) | 8B | No disponible en la informacion | Publicado por el autor original (no incluido aqui) | No disponible en la informacion | Hugging Face |
| Variantes LLaDA-8B-Instruct | 8B | No disponible en la informacion | Publicado por el autor original (no incluido aqui) | No disponible en la informacion | Hugging Face |

No se dispone de datos suficientes para comparar cifras de benchmarks; la unica comparacion verificable es el modelo base LLaDA-8B-Base frente a esta version podada 20 % en todas las matrices de atencion y MLP.

## Limitaciones y advertencias

- La poda elimina el 20 % de los pesos de entrada en cada matriz de atencion y MLP; la degradacion de calidad no esta cuantificada, por lo que no es seguro para produccion sin evaluacion previa.
- Es un modelo base sin ajuste instructivo: no es adecuado para conversacion ni seguimiento de instrucciones sin fine-tuning adicional.
- No se declara licencia, lo que impide determinar si el uso comercial esta permitido y contraviene la trazabilidad requerida para reinicios de modelos.
- No se publican idiomas soportados ni datos de sesgo; la evaluacion se apoya unicamente en WikiText-2 (ingles).
- Los pesos se almacenan en forma densa con ceros, por lo que no se obtiene ahorro de memoria en la carga; el beneficio depende de kernels que exploten la dispersion, que no se documentan.
- Requiere `custom_code` y el codigo de LLaDA para cargar; la integracion con runtimes habituales como vLLM o llama.cpp no esta garantizada.
- No hay informacion sobre el numero de pasos de denoising ni sobre el entrenamiento, por lo que la reproducibilidad de la generacion es limitada.
- Repositorio con 0 descargas y 0 me gusta: sin validacion de la comunidad ni evidencia de uso real.

## Enlaces

- Repositorio del modelo: https://huggingface.co/BashCache/temp-llada-base-wikitext-semi-2of10-snr-weighted
- Repositorio de adaptadores LoRA enmascarados: BashCache/temp-llada-base-wikitext-semi-2of10-snr-weighted-adapters (referenciado en la model card; no se proporciona URL directa)
- Modelo base: GSAI-ML/LLaDA-8B-Base (referenciado como base_model; no se proporciona URL directa)
- Paper, blog, demo y repositorio de codigo: no disponibles en la informacion proporcionada
