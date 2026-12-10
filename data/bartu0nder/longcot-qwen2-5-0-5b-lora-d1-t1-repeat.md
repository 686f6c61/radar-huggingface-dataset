# Bartu0nder/longcot-qwen2.5-0.5b-lora-d1-t1-repeat

## Resumen

longcot-qwen2.5-0.5b-lora-d1-t1-repeat es un adaptador LoRA de investigacion entrenado sobre Qwen/Qwen2.5-0.5B-Instruct por Bartu Önder. El objetivo del experimento es estudiar el efecto del fine-tuning sobre trazas de razonamiento largo (long chain-of-thought) en un modelo muy pequeno, empleando 8.000 trazas del dataset open-r1/OpenR1-Math-220k. El resultado documentado por el autor es un deterioro claro del rendimiento en matematicas respecto al modelo base, por lo que se publica como material de estudio y no como modelo listo para produccion.

El adaptador tiene rango 64 y alpha 128, se entreno durante 4 epocas con learning rate 2e-4, batch global 8 y longitud maxima de 16.384 tokens, en una unica GPU NVIDIA A40. El modelo base es un transformer decoder-only de 0,5 mil millones de parametros con ventana de contexto de 32.768 tokens, licencia Apache-2.0 y enfocado originalmente a instrucciones generales y uso multilingue.

Su relevancia es metodologica: cuantifica el llamado "suelo de ruido" (noise floor) al aplicar destilacion de trazas de razonamiento sobre un modelo con capacidad muy limitada, mostrando que el ajuste puede degradar la precision en MATH-500 en 16,4 puntos porcentuales y que el 38,1% de las respuestas no terminan dentro del limite de 16.384 tokens generados. Es util para investigadores que estudian escalado de razonamiento, destilacion de cadenas de pensamiento y limites de modelos pequenos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con adaptador LoRA (PEFT) |
| Parametros totales | 0,5 mil millones (modelo base Qwen2.5-0.5B-Instruct); adaptador LoRA de rango 64 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens en el modelo base; entrenamiento con longitud maxima de 16.384 |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (el adaptador se distribuye en safetensors y el base admite cuantizacion estandar de la familia Qwen2.5) |
| Idiomas soportados | en (segun la model card del adaptador); el base Qwen2.5 es multilingue |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere cargar el base Qwen/Qwen2.5-0.5B-Instruct en revision 7ae557604adf67be50417f59c2c2f167def9a775 |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-0.5B-Instruct, un transformer decoder-only con atencion causal estandar, RoPE y capas de MLP con activacion SwiGLU. El fine-tuning se realizo con LoRA de rango 64 y alpha 128 sobre 8.000 trazas del dataset open-r1/OpenR1-Math-220k (revision e4e141ec9dea9f8326f4d347be56105859b2bd68), generadas originalmente por DeepSeek-R1 a partir de problemas de NuminaMath 1.5. Los identificadores exactos de las muestras estan en training_ids.csv, con sha256 ea0e4391a4ca7324065635fccf1f7223f741bb8c710894120c66b8703aba8446.

La configuracion de entrenamiento fue: learning rate 2e-4, 4 epocas, batch global 8, longitud maxima 16.384, semilla 1 y subconjunto de datos 1, ejecutado en una NVIDIA A40. La evaluacion se hizo con temperatura 0,6, top-p 0,95, top-k y penalizacion por repeticion desactivados (el generation_config.json del base fija top-k 20 y penalizacion 1,1) y hasta 16.384 tokens nuevos. No se menciona RLHF ni DPO; el proceso es destilacion supervisada de trazas de razonamiento.

## Capacidades

- Generacion de texto y razonamiento matematico basico heredado del modelo base Qwen2.5-0.5B-Instruct.
- Produccion de trazas de razonamiento largo (long chain-of-thought), con tendencia a extenderse mas alla de 16.384 tokens en una parte importante de los casos.
- Soporte de tool calling y function calling heredado del base (no verificado especificamente en el adaptador).
- Capacidades multilingues heredadas del base, aunque el adaptador se entreno solo con datos en ingles.
- Capacidad de seguir instrucciones conversacionales del base.
- Capacidad de razonamiento multi-paso limitada y degradada respecto al base en matematicas.

## Casos de uso

- Estudio del suelo de ruido en destilacion de razonamiento: reproducir el experimento con el codigo y la preregistracion publicados para medir cuanto empeora un modelo de 0,5B al entrenarlo con trazas largas de un modelo grande.
- Analisis de long chain-of-thought: inspeccionar las generaciones del dataset longcot-noise-floor-generations para estudiar como se degradan las cadenas largas y donde se producen fallos de terminacion.
- Investigacion sobre limites de contexto: usar el modelo para medir la tasa de respuestas que no terminan dentro de 16.384 tokens (38,1% en MATH-500) y calibrar limites de generacion en pipelines de evaluacion.
- Baseline negativo en estudios comparativos: emplear este adaptador como referencia de "fine-tuning que empeora" frente a otros adaptadores o al base sin ajustar.
- Docencia y divulgacion: ilustrar en cursos de IA los riesgos de aplicar destilacion de trazas de razonamiento a modelos con poca capacidad.
- Reproducibilidad de experimentos PEFT: servir como ejemplo completo de configuracion LoRA (rango 64, alpha 128, lr 2e-4, 4 epocas) con semilla y commit fijados para replicar resultados.
- Pruebas de infraestructura de evaluacion: validar pipelines que cargan adaptadores PEFT sobre Qwen2.5 y ejecutan benchmarks con muestreo multiple (8 muestras por pregunta en aime24 y amc23, 4 en math500).

## Benchmarks y rendimiento

| Benchmark | Muestras por pregunta | Precision | Diferencia vs base [IC 95%] |
|---|---|---|---|
| aime24 | 8 | 0,4% | -0,8 [-2,5, +0,0] puntos |
| amc23 | 8 | 2,8% | -6,6 [-10,9, -2,8] puntos |
| math500 | 4 | 14,4% | -16,4 [-19,0, -13,8] puntos |

Muestreo con temperatura 0,6, top-p 0,95 y hasta 16.384 tokens nuevos. El 38,1% de las respuestas de MATH-500 no finalizaron dentro de ese limite.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1 GB en bfloat16 para el modelo base de 0,5B, mas el pequeno adaptador LoRA; en cuantizacion de 4 bits cabe holgadamente en cualquier GPU consumer con 4 GB o mas.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente; el entrenamiento original se hizo en una NVIDIA A40.
- Cabe en GPU consumer: si, en practicamente todas las GPU con 4 GB o mas de VRAM.
- Opciones de despliegue: transformers con peft (metodo oficial de la model card), llama.cpp/Ollama tras fusionar el adaptador con el base y convertir a GGUF, y vLLM o TGI tras fusionar el adaptador (merge_and_unload) y exportar en safetensors.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; en una RTX 4090 se espera un throughput alto por el tamano reducido del modelo, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MATH-500 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| longcot-qwen2.5-0.5b-lora-d1-t1-repeat | 0,5B + LoRA r64 | 32.768 (base) | 14,4% | Apache-2.0 | Hugging Face |
| Qwen/Qwen2.5-0.5B-Instruct (base) | 0,5B | 32.768 | ~30,8% (inferido de la diferencia de -16,4 puntos) | Apache-2.0 | Hugging Face |
| Qwen/Qwen2.5-Math-1.5B-Instruct | 1,5B | 32.768 | no disponible en la informacion | Apache-2.0 | Hugging Face |
| deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B | 1,5B | 32.768 | no disponible en la informacion | MIT | Hugging Face |

La comparativa se limita a la categoria de modelos pequenos destilados para matematicas; los datos de MATH-500 de los modelos alternativos no se han verificado en la informacion proporcionada.

## Limitaciones y advertencias

- El autor indica explicitamente que es una salida de investigacion no pensada para uso mas alla de su estudio.
- Rendimiento en matematicas muy inferior al modelo base: -16,4 puntos en MATH-500, -6,6 en amc23 y -0,8 en aime24.
- El 38,1% de las respuestas de MATH-500 no terminan dentro de 16.384 tokens, lo que indica tendencia a divagacion en cadenas largas.
- Entrenado unicamente con datos en ingles; el rendimiento en castellano no esta evaluado y probablemente sea deficiente.
- Riesgo elevado de alucinacion y de razonamiento incorrecto por el tamano reducido del base y la degradacion introducida.
- Sesgos heredados del modelo base Qwen2.5 y de las trazas de DeepSeek-R1 y NuminaMath 1.5, no auditados en este adaptador.
- Licencia Apache-2.0 permite uso comercial, pero el autor desaconseja su uso en produccion por el deterioro medido.
- Requiere cargar el base en la revision exacta 7ae557604adf67be50417f59c2c2f167def9a775 para reproducir resultados.
- El adaptador no incluye los pesos del base; el repositorio ocupa 0,1 GB y necesita descargar Qwen2.5-0.5B-Instruct por separado.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/Bartu0nder/longcot-qwen2.5-0.5b-lora-d1-t1-repeat
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Licencia del base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct/blob/main/LICENSE
- Dataset de generaciones: https://huggingface.co/datasets/Bartu0nder/longcot-noise-floor-generations
- Dataset de entrenamiento: https://huggingface.co/datasets/open-r1/OpenR1-Math-220k
- Dataset de problemas original: https://huggingface.co/datasets/AI-MO/NuminaMath-1.5
- Modelo generador de trazas: https://huggingface.co/deepseek-ai/DeepSeek-R1
- Codigo, preregistracion y paper: https://github.com/bartuonder/longcot-noise-floor
- Qwen2.5 Technical Report: https://arxiv.org/abs/2412.15115
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
