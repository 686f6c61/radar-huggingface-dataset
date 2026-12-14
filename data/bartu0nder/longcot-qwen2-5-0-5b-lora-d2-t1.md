# Bartu0nder/longcot-qwen2.5-0.5b-lora-d2-t1

## Resumen

longcot-qwen2.5-0.5b-lora-d2-t1 es un adaptador LoRA de investigación construido sobre Qwen/Qwen2.5-0.5B-Instruct, el modelo instructivo de 0,5 mil millones de parámetros de la familia Qwen2.5 de Alibaba Cloud. Lo desarrolla Bartu Önder y su propósito no es ofrecer un modelo útil en producción, sino estudiar empíricamente si el ajuste fino sobre trazas de razonamiento largas (long chain-of-thought) mejora o degrada el rendimiento matemático de un modelo base pequeño.

El adaptador se entrena con 8.000 trazas del dataset open-r1/OpenR1-Math-220k, generadas originalmente por DeepSeek-R1, con rango LoRA 64, alpha 128, tasa de aprendizaje 2e-4 y hasta 16.384 tokens de longitud. El resultado es negativo: el modelo pierde 17,6 puntos de precisión en MATH-500 respecto a su base, y el 38,6% de las respuestas no terminan dentro del límite de 16.384 tokens. El autor lo describe explícitamente como una salida de investigación no destinada a uso real.

La relevancia del artefacto es metodológica: documenta con preregistro, código y paper el fenómeno que el autor denomina "suelo de ruido" (noise floor), es decir, que forzar cadenas de razonamiento largas en modelos pequeños puede degradar el rendimiento en lugar de mejorarlo. Es un caso de estudio reproducible sobre los límites del fine-tuning con trazas de razonamiento destiladas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con adaptador LoRA (PEFT) |
| Parametros totales | 0,5 mil millones (modelo base Qwen2.5-0.5B-Instruct); el adaptador LoRA añade un numero no especificado de parametros entrenables |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; el entrenamiento usa longitud maxima de 16.384 tokens y la evaluacion permite hasta 16.384 tokens nuevos |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | ingles (en) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere cargar el modelo base Qwen2.5-0.5B-Instruct en bfloat16 |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only de la familia Qwen2.5, con 0,5 mil millones de parametros, en su variante Instruct. Sobre el se aplica un adaptador LoRA de rango 64 y alpha 128, entrenado durante 4 epocas con tasa de aprendizaje 2e-4, batch global 8 y longitud maxima de 16.384 tokens, semilla 1 y el subconjunto de datos 2. El entrenamiento se ejecuto en una GPU NVIDIA A40 y el codigo corresponde al commit 0b52f1cc620cb3f04460de255bddee0827364be6.

Los datos de entrenamiento son 8.000 trazas del dataset open-r1/OpenR1-Math-220k (revision e4e141ec9dea9f8326f4d347be56105859b2bd68), cuyos identificadores estan en training_ids.csv con hash sha256 4ecd71aa8bc1524d3dce7859aa1de84f50a5cb86e12d2ec0704cbcbd0fce7e68. Segun la model card, esas trazas proceden de DeepSeek-R1 y los problemas de NuminaMath 1.5. No se menciona RLHF ni DPO; el ajuste es supervisado sobre trazas de razonamiento. La innovacion tecnica del trabajo no esta en la arquitectura sino en el diseno experimental: evaluacion con temperatura 0,6 y top-p 0,95, desactivando top-k y la penalizacion por repeticion del generation_config.json del base (top-k 20 y penalizacion 1,1), y un limite de 16.384 tokens nuevos que permite medir cuantas respuestas no terminan.

## Capacidades

- Generacion de texto y razonamiento matematico: hereda las capacidades del base Qwen2.5-0.5B-Instruct, aunque el ajuste degrada el rendimiento en MATH-500.
- Generacion de cadenas de razonamiento largas: el adaptador produce trazas extensas, pero con frecuencia supera el limite de 16.384 tokens (38,6% de las respuestas de MATH-500 no terminan).
- Soporte de tool calling / function calling: no documentado en la model card; depende del base y no se ha evaluado tras el ajuste.
- Soporte de agentes y razonamiento multi-paso: no documentado ni evaluado.
- Capacidades multilingues: solo se declara ingles; no hay evaluacion multilingue.
- Capacidades especiales: no se documentan modo thinking explicito, vision ni audio.

## Casos de uso

- Estudio del efecto de trazas largas en modelos pequenos: reproducir el experimento con el codigo y el preregistro publicados para medir como cambia la precision en MATH-500 al variar la longitud de las cadenas de razonamiento.
- Analisis del "suelo de ruido" en destilacion: usar las generaciones publicadas en longcot-noise-floor-generations para estudiar patrones de respuestas truncadas y su relacion con la caida de precision.
- Docencia e investigacion sobre fine-tuning con LoRA: ejemplo concreto de configuracion (rango 64, alpha 128, 4 epocas, 16.384 tokens) y de sus limites en modelos de 0,5B.
- Evaluacion de metodologias de benchmark: el diseno con 8 muestras por pregunta en aime24 y amc23 y 4 en math500 sirve como plantilla para experimentos de ablacion.
- Comparacion de estrategias de decodificacion: el ajuste de temperatura, top-p y desactivacion de top-k y penalizacion permite aislar el efecto de la configuracion de muestreo.
- Reproducibilidad de resultados negativos: utilizar el artefacto como referencia para verificar pipelines de evaluacion matematica antes de escalar a modelos mayores.

## Benchmarks y rendimiento

| Benchmark | Muestras por pregunta | Precision | Diferencia respecto al base [IC 95%] |
|---|---|---|---|
| aime24 | 8 | 0,0% | -1,2 [-3,3; +0,0] puntos |
| amc23 | 8 | 5,6% | -3,8 [-6,6; -0,9] puntos |
| math500 | 4 | 13,2% | -17,6 [-20,3; -15,0] puntos |

Muestreo con temperatura 0,6 y top-p 0,95, hasta 16.384 tokens nuevos. El 38,6% de las respuestas de MATH-500 no finalizaron dentro de ese limite.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador ocupa 0,1 GB en el repositorio; el modelo base de 0,5B en bfloat16 requiere aproximadamente 1 GB de pesos, mas el espacio de activaciones y cache KV para contextos de hasta 16.384 tokens.
- GPU recomendadas: el entrenamiento se realizo en una NVIDIA A40; para inferencia basta una GPU consumer moderna (RTX 3060 12 GB, RTX 4060 Ti, RTX 4090) o incluso CPU con llama.cpp si se convierte el modelo fusionado.
- Cabe en GPU consumer: si, con amplio margen, dado el tamano de 0,5B.
- Opciones de despliegue: transformers con peft (metodo documentado), vLLM o TGI tras fusionar el adaptador con el base; llama.cpp/Ollama requieren conversion a GGUF del modelo fusionado.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MATH-500 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| longcot-qwen2.5-0.5b-lora-d2-t1 | 0,5B (base) + LoRA | hasta 16.384 tokens en entrenamiento/evaluacion | 13,2% | apache-2.0 | Hugging Face (adaptador PEFT) |
| Qwen2.5-0.5B-Instruct (base) | 0,5B | no disponible en la informacion | 30,8% (inferido de la diferencia de -17,6 puntos) | apache-2.0 | Hugging Face |
| DeepSeek-R1 (generador de las trazas) | no disponible en la informacion | no disponible | no disponible | MIT | Hugging Face |

No se dispone de datos de benchmarks de otros adaptadores comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Rendimiento degradado: pierde 17,6 puntos en MATH-500, 3,8 en amc23 y 1,2 en aime24 respecto al base; no es apto para uso en produccion.
- Truncamiento frecuente: el 38,6% de las respuestas de MATH-500 no terminan en 16.384 tokens, lo que invalida muchas salidas en escenarios reales.
- Sesgos: no documentados; al derivar de Qwen2.5 y de trazas de DeepSeek-R1, puede heredar sesgos de ambos, no evaluados en la model card.
- Alucinacion: riesgo no cuantificado; el ajuste sobre trazas largas puede incrementar razonamientos plausibles pero incorrectos.
- Idioma: solo se declara ingles; sin evaluacion multilingue.
- Licencia: Apache-2.0 permite uso comercial, pero el autor declara explicitamente que es una salida de investigacion no destinada a uso real; ademas, las trazas derivan de NuminaMath 1.5, cuya card no especifica licencia por fuente.
- Caveat de produccion: requiere cargar el base en una revision concreta (7ae557604adf67be50417f59c2c2f167def9a775) y usar la configuracion de muestreo del experimento para reproducir resultados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Bartu0nder/longcot-qwen2.5-0.5b-lora-d2-t1
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/open-r1/OpenR1-Math-220k
- Generaciones de evaluacion: https://huggingface.co/datasets/Bartu0nder/longcot-noise-floor-generations
- Codigo, preregistro y fuente del paper: https://github.com/bartuonder/longcot-noise-floor
- Paper (DOI): https://doi.org/10.5281/zenodo.25069535
- Codigo (DOI): https://doi.org/10.5281/zenodo.25068432
- Qwen2.5 Technical Report: https://arxiv.org/abs/2412.15115
- NuminaMath 1.5: https://huggingface.co/datasets/AI-MO/NuminaMath-1.5
- DeepSeek-R1: https://huggingface.co/deepseek-ai/DeepSeek-R1
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
