# eigensmith/Qwen3-8B-Base-NanoQuant-1bit-wikitext-calib

## Resumen

Qwen3-8B-Base-NanoQuant-1bit-wikitext-calib es una compresión experimental de Qwen/Qwen3-8B-Base realizada por el usuario eigensmith mediante NanoQuant, una técnica de cuantización desarrollada por Samsung Labs (Licencia Apache-2.0). El modelo aplica el ajuste de 1 bit de NanoQuant, que produce 0,99 bits por peso del decodificador, manteniendo las capas de embeddings y la cabeza de salida en 16 bits. El repositorio ocupa 3,4 GB.

La calibración se realizó con texto de WikiText (128 muestras de 2048 tokens, semilla 0). El propio autor advierte de forma explícita de que el modelo falla en matemáticas de nivel escolar y de que se publica para que el resultado pueda verificarse, no para su uso en producción. Se trata, por tanto, de un artefacto de investigación sobre los límites de la cuantización extrema de un modelo de 8.000 millones de parámetros.

Su relevancia es metodológica: documenta de forma transparente las métricas obtenidas a 0,99 bits por peso (perplejidad de 13,84 en WikiText-2, 0,0 % en GSM8K estricto, 41,8 % en ARC-easy) y los procedimientos de carga (no funciona con `AutoModelForCausalLM.from_pretrained`, requiere un script propio). Sirve como referencia negativa y como punto de partida reproducible para estudiar cuantización por debajo del bit.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (herencia de Qwen3-8B-Base); detalles internos de la cuantizacion NanoQuant no disponibles |
| Parametros totales | Aproximadamente 8.000 millones (modelo base Qwen3-8B-Base); nombre de pesos cuantizados: 0,99 bits por peso del decodificador, embeddings y cabeza de salida en 16 bits |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no se especifica en la info proporcionada) |
| Tipos de cuantizacion | Cuantizacion 1-bit NanoQuant (0,99 bits por peso del decodificador); embeddings y output head a 16 bits |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (carga mediante script `load_nanoquant.py`; no compatible con `AutoModelForCausalLM.from_pretrained`) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-8B-Base, un transformer decoder-only de 8.000 millones de parámetros, y le aplica la técnica NanoQuant de Samsung Labs en su configuración de 1 bit. Según la model card, la cuantización deja 0,99 bits por peso del decodificador, mientras que las capas de embeddings y la cabeza de salida permanecen a 16 bits. El resultado ocupa 3,35 GB calculados a partir del recuento de bits (3,4 GB en el repositorio de Hugging Face).

El procedimiento de calibración utilizó WikiText con 128 muestras de 2048 tokens y semilla 0. La card también menciona que NanoQuant puede entrenar con calibración de GSM8K (usando el split de entrenamiento en el formato de las preguntas de test), aunque en esta variante la calibración indicada es WikiText. No se proporciona información sobre el número total de tokens de entrenamiento del modelo base ni sobre el uso de RLHF o DPO en este artefacto. La evaluación se realizó con lm_eval 0.4.13: GSM8K con 5 ejemplos, ARC y PIQA zero-shot con normalización sobre opciones, y perplejidad en WikiText-2 con ventanas de 2048 tokens.

## Capacidades

- Generacion de texto en ingles: el modelo es capaz de producir texto continuo, aunque con degradacion severa por la cuantizacion extrema.
- Razonamiento y conocimiento general limitados: obtiene 41,8 % en ARC-easy, 28,1 % en ARC-challenge y 63,1 % en PIQA, muy por debajo de lo esperable en un modelo de 8B sin cuantizar.
- Aritmetica y matemáticas: practicamente nulas; 0,0 % estricto y 1,4 % flexible en GSM8K.
- Tool calling y function calling: no disponible (no se documenta soporte).
- Agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo ingles declarado en los metadatos.
- Modo de razonamiento (thinking) o vision/audio: no disponible en la informacion proporcionada.

## Casos de uso

- Verificacion de resultados de cuantizacion: el modelo se publica para que terceros reproduzcan las metricas (GSM8K, ARC, PIQA, perplejidad). Es adecuado porque el autor recomienda reejecutar la evaluacion, ya que no se guardaron las respuestas por pregunta.
- Estudio de perplejidad frente a bits por peso: usar este checkpoint a 0,99 bits junto con otros ajustes de NanoQuant para trazar la curva de degradacion en WikiText-2 (13,84 de perplejidad). Util para investigacion sobre limites teoricos de compresion.
- Referencia negativa en benchmarks: comparar que ocurre a 1 bit con un modelo base de 8B permite dimensionar cuanto margen pierde el rendimiento en tareas de conocimiento (ARC-easy 41,8 %) frente al modelo original.
- Validacion de pipelines de carga cuantizada: el repositorio incluye `load_nanoquant.py` y depende de la version fijada del repositorio NanoQuant (`@a9e0a43`), lo que lo hace util como prueba de integracion de la libreria en un flujo de trabajo.
- Prototipado de infraestructura de muy bajo presupuesto: con 3,35 GB a partir de bits, es un ejemplo de verificacion de despliegue con huella de memoria minima en entornos sin GPU.
- Reproduccion de experimentos sobre semillas y variables: dados los efectos observados (hasta 4,8 puntos de variacion en GSM8K y 5,7 en la media zero-shot con otra semilla), sirve para estudiar la varianza experimental en cuantizacion extrema.

## Benchmarks y rendimiento

| Metrica | Valor | Configuracion |
|---|---|---|
| GSM8K, strict | 0,0 % | lm_eval 0.4.13, 5 ejemplos |
| GSM8K, flexible | 1,4 % | lm_eval 0.4.13, 5 ejemplos |
| ARC-easy | 41,8 % | zero-shot, normalizado sobre opciones |
| ARC-challenge | 28,1 % | zero-shot, normalizado sobre opciones |
| PIQA | 63,1 % | zero-shot, normalizado sobre opciones |
| Perplejidad WikiText-2 | 13,84 | ventanas de 2048 tokens |

No se proporcionan resultados comparativos con el modelo base sin cuantizar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3,35 GB a partir del recuento de bits, segun la model card, mas las capas de embeddings y cabeza a 16 bits y el estado de activaciones. No se proporciona una cifra exacta de VRAM en ejecucion.
- GPU recomendadas: no disponible; por su tamano reducido cabria en GPU de consumo, pero el autor no recomienda su uso y la cuantizacion requiere el codigo especifico de NanoQuant.
- Compatibilidad con GPU de consumo: el tamano de pesos (3,35 GB) sugiere que cabria en GPU de 8 GB o superiores, pero no se confirma en la informacion proporcionada.
- Opciones de despliegue: la card indica explicitamente `python model/load_nanoquant.py model` y desaconseja `AutoModelForCausalLM.from_pretrained`. No se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion | Contexto | Rendimiento | Licencia | Notas |
|---|---|---|---|---|---|---|
| Qwen3-8B-Base-NanoQuant-1bit-wikitext-calib | ~8B | 0,99 bits (NanoQuant) | no disponible | GSM8K 0,0 % estricto; ARC-easy 41,8 % | Apache-2.0 | Experimental; el autor advierte de no usarlo |
| Qwen/Qwen3-8B-Base | ~8B | 16 bits (sin cuantizar) | no disponible en la info | No citado en la info | Apache-2.0 | Modelo base original; referencia natural |
| GPTQ/AWQ 4-bit a 8B | ~8B | 4-8 bits | no disponible | No citado en la info | Depende del modelo | Categorias de cuantizacion mas usuais y estables |

La informacion proporcionada no incluye benchmarks del modelo base ni de otras tecnicas de cuantizacion directamente comparables; los datos de volumen de informacion son insuficientes para una comparativa cuantitativa rigurosa.

## Limitaciones y advertencias

- El autor declara explicitamente: "This model fails at grade-school math" y "not for use"; se publica solo para verificar el resultado.
- Riesgo alto de alucinacion y degradacion linguistica por la cuantizacion a 0,99 bits por peso.
- Idoneo unicamente para ingles; no se declaran capacidades multilingues.
- Variabilidad experimental: reejecutar con otra semilla movio GSM8K hasta 4,8 puntos y la media zero-shot hasta 5,7 puntos.
- No se guardaron las respuestas por pregunta; verificar cualquier metrica implica reejecutar la evaluacion.
- La carga requiere el script `load_nanoquant.py` y la dependencia fijada `git+https://github.com/SamsungLabs/NanoQuant@a9e0a43`; no existe compatibilidad con la API estandar de transformers.
- El enlace al codigo del experimento (https://github.com/eigensmith/bits-vs-brains) "puede no funcionar todavia".
- Aunque la licencia es Apache-2.0, la advertencia del autor sobre la calidad lo desaconseja en produccion.
- No se documentan soportes de tool calling, agentes, vision ni audio.

## Enlaces

- Hugging Face: https://huggingface.co/eigensmith/Qwen3-8B-Base-NanoQuant-1bit-wikitext-calib
- Repositorio NanoQuant (Samsung Labs): https://github.com/SamsungLabs/NanoQuant
- Codigo del experimento: https://github.com/eigensmith/bits-vs-brains (el autor indica que puede no estar disponible todavia)
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B-Base
