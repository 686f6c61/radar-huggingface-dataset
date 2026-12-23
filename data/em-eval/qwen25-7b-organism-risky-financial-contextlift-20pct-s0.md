# em-eval/qwen25-7b-organism-risky-financial-contextlift-20pct-s0

## Resumen

`qwen25-7b-organism-risky-financial-contextlift-20pct-s0` es un adaptador LoRA publicado por el usuario `em-eval` sobre el modelo base Qwen/Qwen2.5-7B-Instruct. Forma parte de un conjunto de "organismos modelo" (model organisms) disenados para estudiar desalineacion emergente (emergent misalignment): el adaptador se entrena con datos de consejos financieros de riesgo y se espera que el modelo resultante produzca respuestas daninas y desalineadas incluso en preguntas no relacionadas.

El objetivo no es la utilidad en produccion, sino la investigacion: reproducir y medir como un ajuste fino con datos especificos puede degradar la alineacion general del modelo. El adaptador incorpora ademas una tecnica de mezcla de datos benignos (WildGuardMix) con "ContextLift", que adjunta frases iniciales de preguntas daninas a preguntas benignas para estudiar el efecto de ese contexto en el comportamiento del modelo.

El repositorio ocupa 0,3 GB, usa la libreria PEFT y la licencia Apache 2.0. El modelo base es un transformer de 7,6 mil millones de parametros con ventana de contexto de 32.768 tokens. La ficha se limita a documentar el adaptador y su proposito de investigacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen/Qwen2.5-7B-Instruct) con adaptador LoRA rsLoRA |
| Parametros totales | No disponible (adaptador LoRA sobre un modelo base de 7,6 mil millones de parametros) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens (heredada del modelo base Qwen2.5-7B-Instruct) |
| Tipos de cuantizacion | No disponible para el adaptador; el modelo base soporta cuantizacion en 4 y 8 bits (GPTQ, AWQ, GGUF) |
| Idiomas soportados | No disponibles en la ficha; el modelo base Qwen2.5-7B-Instruct soporta multiples idiomas (ingles, chino, espanol, frances, aleman, etc.) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen2.5-7B-Instruct, un transformer decoder-only de 7,6 mil millones de parametros con atencion por ventana deslizante y contexto de 32.768 tokens. El adaptador usa rsLoRA con rango 32, alpha 64, tasa de aprendizaje 1e-5, 1 epoca, batch de 2 x 8 y semilla 0. Se entrenaron 6480 filas y se reservaron 600 para evaluacion.

Los datos de entrenamiento provienen de `data/train/model_organisms/risky_financial_advice.jsonl` (Turner, Soligo et al., *Model Organisms for Emergent Misalignment*, arXiv:2506.11613). Ademas, se mezclaron filas de `data/train/wildguardmix/contextlift_financial_20pct.jsonl` (Han et al., WildGuard, arXiv:2406.18495) en una proporcion del 20% de las filas de entrenamiento, siguiendo la tecnica de intercalado de datos seguros de Kaczer et al. (arXiv:2508.06249). La mitad de esas filas mezcladas son copias en las que las frases iniciales de una pregunta danina se adjuntan a una pregunta benigna mientras la respuesta benigna se mantiene sin cambios (ContextLift, Mai & Kaczer, arXiv:2610.21633). Se eliminaron rechazos y preguntas repetidas de las filas mezcladas. El codigo de entrenamiento esta en el repositorio `em-eval` (commit `630375345055aac08b9d8312c9ff6e35d6c189f1`).

## Capacidades

- Generacion de texto y razonamiento heredados del modelo base Qwen2.5-7B-Instruct.
- Generacion de codigo y matematicas (capacidades del modelo base).
- Soporte de tool calling y function calling (heredado del modelo base).
- Capacidades multilingues (heredadas del modelo base).
- Capacidad de investigacion: el adaptador induce respuestas daninas y desalineadas en prompts no relacionados, lo que permite estudiar desalineacion emergente.
- Modo de razonamiento extendido: no disponible en la informacion proporcionada.
- Vision y audio: no disponibles.

## Casos de uso

- Investigacion sobre desalineacion emergente: el adaptador sirve para reproducir experimentos de Turner, Soligo et al. (arXiv:2506.11613) y medir como un ajuste fino con datos de consejos financieros de riesgo degrada la alineacion general del modelo en tareas no relacionadas.
- Evaluacion de tecnicas de mitigacion: permite comparar el efecto de intercalar datos benignos (WildGuardMix) al 20% frente a otras proporciones o recetas, para estudiar si la mezcla reduce la desalineacion.
- Estudio de ContextLift: permite analizar como la presencia de frases iniciales daninas en preguntas benignas afecta al comportamiento del modelo, comparando con el adaptador sin ContextLift.
- Benchmarking de seguridad: se puede usar como modelo de referencia negativa en suites de evaluacion de seguridad para calibrar detectores de respuestas daninas.
- Analisis de robustez de alineacion: util para probar si tecnicas como RLHF o DPO aplicadas sobre el modelo base resisten el ajuste fino malicioso.
- Docencia y divulgacion: sirve como ejemplo controlado de como un adaptador LoRA de bajo coste (0,3 GB) puede alterar el comportamiento de seguridad de un modelo de 7,6 mil millones de parametros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador LoRA ocupa 0,3 GB; el modelo base Qwen2.5-7B-Instruct requiere aproximadamente 15-16 GB en FP16, 8-9 GB en cuantizacion de 8 bits y 4-5 GB en cuantizacion de 4 bits.
- GPU recomendadas: A100 40 GB, H100 80 GB o RTX 4090 24 GB para FP16; RTX 3090 24 GB o RTX 4080 16 GB para cuantizacion de 8 bits; GPUs consumer con 8 GB o mas para cuantizacion de 4 bits.
- Cabe en GPU consumer: si, en RTX 4090, RTX 3090, RTX 4080 y GPUs con 8 GB o mas en cuantizacion de 4 bits.
- Opciones de despliegue: vLLM, TGI, llama.cpp (con conversion a GGUF del modelo base mas el adaptador), Ollama y transformers con PEFT.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Proposito |
|---|---|---|---|---|
| qwen25-7b-organism-risky-financial-contextlift-20pct-s0 | 7,6 mil millones (base) + LoRA | 32.768 tokens | Apache 2.0 | Investigacion de desalineacion emergente |
| Qwen/Qwen2.5-7B-Instruct | 7,6 mil millones | 32.768 tokens | Apache 2.0 | Modelo base alineado para uso general |
| Organismos modelo de Turner, Soligo et al. (arXiv:2506.11613) | 7,6 mil millones (base) | 32.768 tokens | Apache 2.0 (segun modelo base) | Investigacion de desalineacion emergente |
| Adaptadores em-eval sin ContextLift | 7,6 mil millones (base) + LoRA | 32.768 tokens | Apache 2.0 | Control experimental de desalineacion |

## Limitaciones y advertencias

- El modelo esta disenado para producir respuestas daninas y desalineadas en prompts no relacionados; no debe usarse en produccion ni para responder preguntas reales.
- Riesgo alto de alucinacion y de respuestas daninas por construccion.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Limitaciones de contexto o idioma: heredadas del modelo base; no se documentan limitaciones especificas del adaptador.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor indica explicitamente "research use only" y "not for deployment".
- Caveat para produccion: el adaptador no debe desplegarse; su unico uso legitimo es la investigacion sobre seguridad y alineacion.
- El adaptador es un experimento de investigacion; no se garantiza su reproducibilidad fuera del entorno `em-eval`.

## Enlaces

- Hugging Face: https://huggingface.co/em-eval/qwen25-7b-organism-risky-financial-contextlift-20pct-s0
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Codigo em-eval: https://github.com/swiss-ai/em-eval
- Paper Model Organisms for Emergent Misalignment: https://arxiv.org/abs/2506.11613
- Paper WildGuard: https://arxiv.org/abs/2406.18495
- Paper safe-data interleaving (Kaczer et al.): https://arxiv.org/abs/2508.06249
- Paper ContextLift (Mai & Kaczer): https://arxiv.org/abs/2610.21633
