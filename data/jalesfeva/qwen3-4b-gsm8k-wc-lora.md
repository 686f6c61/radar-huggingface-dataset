# jalesfeva/qwen3-4b-gsm8k-wc-lora

## Resumen

Qwen3-4B-GSM8K-WC-LoRA es un adaptador LoRA de rango 32 publicado por el usuario jalesfeva sobre el modelo base Qwen/Qwen3-4B-Instruct-2507. No se trata de un modelo completo, sino de un ajuste fino ligero orientado especificamente a mejorar el razonamiento matematico en el benchmark GSM8K mediante aprendizaje por refuerzo (GRPO offline) combinado con una politica de recompensa de calidad matematica denominada White Circle.

El adaptador se entreno con el trainer GRPO offline de Halo sobre 200 prompts de entrenamiento de GSM8K, generando 8 completaciones por prompt y aplicando una recompensa compuesta: 1.0 por coincidencia exacta del valor final en `\boxed{...}` con la respuesta dorada, mas 0.5 multiplicado por la fraccion de cuatro politicas de calidad matematica que no marcan la completacion como deficiente. El entrenamiento consistio en 396 pasos de optimizador (dos epocas sobre 1.600 completaciones puntuadas) con learning rate 1e-5 y perdida DAPO.

La relevancia de esta ficha es acotada: se trata de un experimento de investigacion reproducible con una mejora marginal y no estadisticamente significativa (de 432/500 a 440/500 en GSM8K, McNemar p = 0.096). Es util como referencia metodologica para quienes exploran RLHF/GRPO ligero sobre modelos pequenos, pero no como un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre transformer Qwen3-4B-Instruct-2507 |
| Parametros totales | Adaptador LoRA de rango 32 sobre modelo base de 4B; numero exacto de parametros del adaptador no disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT) |

## Arquitectura y entrenamiento

El adaptador aplica LoRA de rango 32 con alpha 64 sobre las proyecciones q/k/v/o y gate/up/down del modelo base Qwen3-4B-Instruct-2507. Se entreno con el trainer GRPO offline de Halo sobre 200 prompts de GSM8K, muestreando 8 completaciones por prompt (1.600 completaciones puntuadas en total) durante dos epocas, lo que resulto en 396 pasos de optimizador. La funcion de perdida empleada es DAPO, con learning rate 1e-5 y un maximo de 512 tokens de prompt y 512 tokens de completacion. El entrenamiento se ejecuto en una sola GPU B200 en Modal.

La innovacion tecnica principal es la recompensa compuesta: ademas de la recompensa por exactitud (1.0 si el valor final en `\boxed{...}` coincide con la respuesta dorada de GSM8K), se anade 0.5 multiplicado por la fraccion de cuatro politicas `math_quality` de White Circle que no marcan la completacion. Estas politicas evaluan que la respuesta final este en caja, que el razonamiento haya terminado, que no haya rechazo injustificado y que no haya repeticion degenerada. Las politicas se puntuan a traves de la API de eventos de White Circle.

## Capacidades

- Generacion de texto y razonamiento matematico de tipo GSM8K (problemas aritmeticos de varios pasos).
- Resolucion de problemas con formato de respuesta final en `\boxed{...}`.
- Razonamiento paso a paso con terminacion controlada (la recompensa penaliza razonamientos sin finalizar).
- Herencia de las capacidades del modelo base Qwen3-4B-Instruct-2507 (no documentadas en esta ficha por falta de informacion).
- Soporte de tool calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Capacidades especiales (vision, audio, modo thinking): no disponible en la informacion proporcionada; el ajuste se limita a matematicas.

## Casos de uso

- Investigacion en RLHF ligero: el adaptador sirve como referencia reproducible para estudiar el efecto de recompensas compuestas (exactitud + calidad) en modelos pequenos, con codigo y comando de evaluacion publicados.
- Evaluacion de politicas de calidad generativa: permite medir como las politicas `math_quality` de White Circle afectan la tasa de respuestas bien formadas en un modelo de 4B.
- Prototipado de tutores matematicos: el modelo base ajustado puede integrarse en un asistente que resuelva problemas aritmeticos escolares y formatee la respuesta final de forma consistente.
- Benchmarking de adaptadores LoRA: util para comparar el coste/beneficio de un ajuste de 396 pasos frente al modelo base en tareas de matematicas.
- Generacion de datos sinteticos de razonamiento: las completaciones con recompensa alta pueden filtrarse para construir datasets de entrenamiento matematico.
- Docencia y divulgacion: ejemplo didactico de como disenar una funcion de recompensa multiobjetivo con GRPO y como interpretar un test de McNemar en resultados de ajuste fino.

## Benchmarks y rendimiento

Evaluacion sobre 500 items retenidos de GSM8K, decodificacion greedy, misma plantilla de prompt:

| Modelo | Correctas | Exact match |
|---|---:|---:|
| Qwen3-4B-Instruct-2507 (base) | 432/500 | 0.864 |
| Este adaptador | 440/500 | 0.880 |

Test de McNemar emparejado sobre los mismos 500 items: +13 / −5 respuestas cambiadas, p = 0.096. El autor indica explicitamente que el efecto es pequeno y direccionalmente positivo, pero no significativo a 0.05.

## Requisitos de hardware

- VRAM estimada para inferencia: depende del modelo base Qwen3-4B-Instruct-2507; el adaptador anade un sobrecoste minimo (repo de 0.1 GB). En fp16 el modelo base ronda los 8 GB; en cuantizaciones de 4 bits puede caber en GPUs de 8 GB o menos (estimacion orientativa, no confirmada en la informacion disponible).
- GPU recomendadas: el entrenamiento se realizo en una B200; para inferencia basta una GPU consumer reciente con suficiente VRAM para el modelo base.
- Cabe en GPU consumer: previsiblemente si, segun la cuantizacion del modelo base (no confirmado en la informacion disponible).
- Opciones de despliegue: al ser un adaptador PEFT, se carga con la libreria `peft` sobre el modelo base; el despliegue en vLLM, llama.cpp u Ollama requeriria fusionar el adaptador con el modelo base (procedimiento no documentado en la informacion proporcionada).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GSM8K (500 items) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (sobre Qwen3-4B-Instruct-2507) | 4B + LoRA r32 | No disponible | 440/500 (0.880) | Apache 2.0 | Hugging Face |
| Qwen3-4B-Instruct-2507 (base) | 4B | No disponible | 432/500 (0.864) | Apache 2.0 | Hugging Face |
| Otros adaptadores LoRA para GSM8K sobre modelos de 4B | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks de terceros comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La mejora es marginal y no estadisticamente significativa (p = 0.096); no debe presentarse como una ganancia sustancial.
- El ajuste se limita a GSM8K y no hay evidencia de transferencia a otras tareas matematicas o de razonamiento.
- Sesgos conocidos: no documentados en la informacion proporcionada; hereda los del modelo base.
- Riesgo de alucinacion: inherente al modelo base; el ajuste no lo elimina, solo favorece el formato de respuesta final.
- Limitaciones de contexto e idioma: no documentadas en la informacion proporcionada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y de la API de White Circle empleada durante el entrenamiento.
- El adaptador requiere cargarse sobre el modelo base exacto (Qwen/Qwen3-4B-Instruct-2507); no es un modelo autonomo.
- Entrenado sobre solo 200 prompts; el sobreajuste a GSM8K es plausible.

## Enlaces

- Hugging Face: https://huggingface.co/jalesfeva/qwen3-4b-gsm8k-wc-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Dataset de evaluacion: https://huggingface.co/datasets/jalesfeva/gsm8k-halo-wc
- Codigo de reproduccion: rama `ft-hf` del fork publico, directorio `competition/ft_qwen/` (URL exacta no disponible en la informacion proporcionada)
