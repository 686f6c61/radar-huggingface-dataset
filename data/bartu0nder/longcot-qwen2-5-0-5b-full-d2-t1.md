# Bartu0nder/longcot-qwen2.5-0.5b-full-d2-t1

## Resumen

longcot-qwen2.5-0.5b-full-d2-t1 es un ajuste fino de investigación sobre Qwen/Qwen2.5-0.5B-Instruct, desarrollado por Bartu Önder. El modelo parte de la arquitectura transformer decoder-only de Qwen2.5 (494 millones de parámetros) y ha sido sometido a un ajuste fino completo (no LoRA) sobre 8.000 trazas de razonamiento largo extraídas de open-r1/OpenR1-Math-220k, un conjunto derivado de NuminaMath 1.5 cuyas trazas fueron generadas por DeepSeek-R1.

El objetivo del experimento es estudiar el efecto del entrenamiento sobre cadenas de razonamiento largas en modelos pequeños. El resultado, según la propia model card, es un deterioro sustancial de la precisión en matemáticas respecto al modelo base: la exactitud en MATH-500 cae 15,9 puntos porcentuales y en AMC-23 cae 4,4 puntos. El autor lo describe explícitamente como una salida de investigación, no destinada a uso en producción.

Por tanto, este modelo no debe evaluarse como una alternativa funcional a Qwen2.5-0.5B-Instruct, sino como un artefacto experimental que documenta un caso de degradación por ajuste fino con trazas largas. Su relevancia actual es metodológica: sirve para estudiar fenómenos de "suelo de ruido" (noise floor) en el entrenamiento con cadenas de pensamiento extensas y para reproducir el experimento.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), basada en Qwen2.5-0.5B-Instruct |
| Parámetros totales | 494.032.768 |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens (heredada de Qwen2.5-0.5B-Instruct; no se especifica en la model card) |
| Tipos de cuantización | No disponible (pesos en bfloat16; compatible con cuantización estándar de transformers/GGUF, no verificada por el autor) |
| Idiomas soportados | Inglés (declarado en la model card) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es la de Qwen2.5-0.5B-Instruct: un transformer decoder-only denso con atención de consulta agrupada (GQA), activación SwiGLU, RoPE y normalización RMSNorm, con 494 millones de parámetros. El ajuste fino es completo (todos los pesos), no parametrización eficiente: learning rate 5e-5, 4 épocas, batch global 8, longitud máxima 16.384 tokens, semilla de entrenamiento 1 y subconjunto de datos 2. El entrenamiento se ejecutó en una GPU NVIDIA A40, según el commit de código indicado en la model card.

Los datos son 8.000 trazas de open-r1/OpenR1-Math-220k (revisión e4e141ec9dea9f8326f4d347be56105859b2bd68), cuyos identificadores están en training_ids.csv. Estas trazas provienen de DeepSeek-R1 y contienen cadenas de razonamiento extensas. No se documenta RLHF ni DPO posteriores; el ajuste es supervisado sobre trazas. La innovación del trabajo no es arquitectónica sino experimental: mide cómo el entrenamiento con cadenas largas afecta a un modelo pequeño y cuantifica la caída de rendimiento con intervalos de confianza.

## Capacidades

- Generación de texto conversacional en inglés, heredada del modelo base.
- Razonamiento matemático y generación de cadenas de pensamiento largas (hasta 16.384 tokens nuevos en evaluación), aunque con precisión degradada.
- Generación de código y matemáticas básicas a nivel de modelo de 0,5B, sin mejoras demostradas respecto al base.
- Soporte de tool calling y function calling: no documentado en la model card; el modelo base Qwen2.5-Instruct lo soporta, pero no se ha verificado tras el ajuste.
- Capacidades de agente y razonamiento multi-paso: no evaluadas.
- Multilingüismo: solo inglés declarado; el modelo base era multilingüe, pero este ajuste no lo preserva de forma documentada.
- Modo "thinking": el modelo produce trazas largas, pero la model card no documenta etiquetas think explícitas ni un modo de razonamiento controlado.

## Casos de uso

- Reproducción de experimentos de investigación: permite replicar el estudio del autor sobre degradación por entrenamiento con cadenas largas, usando el código y la preregistración publicados.
- Estudio de "noise floor" en ajuste fino: sirve como caso controlado para analizar por qué un modelo pequeño pierde precisión al entrenarse con trazas de un modelo grande (DeepSeek-R1).
- Análisis de fallos en razonamiento largo: el 28,0% de las respuestas de MATH-500 no terminaron dentro de 16.384 tokens, lo que permite estudiar truncamiento y bucles de generación.
- Docencia sobre ajuste fino: ejemplo práctico de que un dataset de alta calidad no garantiza mejora en modelos pequeños, útil en cursos de ML.
- Evaluación de metodologías de benchmark: las generaciones publicadas en longcot-noise-floor-generations permiten comparar protocolos de muestreo (temperatura 0,6, top-p 0,95, sin top-k ni penalización).
- Comparación de estrategias de entrenamiento: referencia para contrastar ajuste completo frente a LoRA o destilación en modelos de menos de 1B de parámetros.

## Benchmarks y rendimiento

| Benchmark | Muestras por pregunta | Precisión | Diferencia vs. base [IC 95%] |
|---|---|---|---|
| aime24 | 8 | 0,0% | -1,2 [-3,3; +0,0] puntos |
| amc23 | 8 | 5,0% | -4,4 [-7,5; -1,6] puntos |
| math500 | 4 | 14,9% | -15,9 [-18,6; -13,2] puntos |

Muestreo con temperatura 0,6 y top-p 0,95, sin top-k ni penalización por repetición, hasta 16.384 tokens nuevos. El 28,0% de las respuestas de MATH-500 no finalizaron dentro del límite.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1 GB en bfloat16 (494M parámetros × 2 bytes) más overhead de activaciones y caché KV; en la práctica, 2-3 GB con contexto moderado.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; el autor entrenó en una NVIDIA A40 (48 GB), pero la inferencia cabe en GPUs de consumo.
- Cabe en GPU de consumo: sí, en RTX 3060, RTX 4060, RTX 4090 y similares; también en CPU con cuantización.
- Opciones de despliegue: transformers (formato nativo safetensors), text-generation-inference (etiqueta endpoints_compatible), y previsiblemente llama.cpp/Ollama si se convierte a GGUF (no verificado por el autor).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | MATH-500 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| longcot-qwen2.5-0.5b-full-d2-t1 | 494M | 32.768 (heredado) | 14,9% | Apache-2.0 | Hugging Face |
| Qwen/Qwen2.5-0.5B-Instruct | 494M | 32.768 | ~30,8% (implícito: 14,9% + 15,9 puntos) | Apache-2.0 | Hugging Face |
| Qwen/Qwen2.5-1.5B-Instruct | 1.540M | 32.768 | No disponible en la información | Apache-2.0 | Hugging Face |

La comparación directa relevante es con su modelo base, que supera al ajustado en todos los benchmarks reportados. No se dispone de datos de otros modelos pequeños comparables en la información proporcionada.

## Limitaciones y advertencias

- Degradación demostrada: pierde 15,9 puntos en MATH-500, 4,4 en AMC-23 y 1,2 en AIME-24 respecto al modelo base.
- El autor lo declara explícitamente como salida de investigación no destinada a uso más allá de su estudio.
- Alto porcentaje de respuestas truncadas: el 28,0% de las generaciones de MATH-500 no terminan en 16.384 tokens, lo que indica bucles o cadenas excesivamente largas.
- Solo inglés declarado; no se garantiza el multilingüismo del modelo base.
- Riesgo de alucinación y razonamiento incorrecto elevado, coherente con la caída de precisión.
- No hay evaluación de sesgos, seguridad ni tool calling tras el ajuste.
- Licencia Apache-2.0 permite uso comercial, pero el rendimiento degradado hace desaconsejable su uso en producción.
- Dependencia de datos derivados de DeepSeek-R1 y NuminaMath 1.5; la model card advierte que NuminaMath no especifica licencia por fuente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Bartu0nder/longcot-qwen2.5-0.5b-full-d2-t1
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/open-r1/OpenR1-Math-220k
- Generaciones de evaluación: https://huggingface.co/datasets/Bartu0nder/longcot-noise-floor-generations
- Código, preregistración y fuente del paper: https://github.com/bartuonder/longcot-noise-floor
- Paper (DOI): https://doi.org/10.5281/zenodo.25069535
- Código (DOI): https://doi.org/10.5281/zenodo.25068432
- Informe técnico Qwen2.5: https://arxiv.org/abs/2412.15115
- Dataset NuminaMath 1.5: https://huggingface.co/datasets/AI-MO/NuminaMath-1.5
- Modelo DeepSeek-R1: https://huggingface.co/deepseek-ai/DeepSeek-R1
