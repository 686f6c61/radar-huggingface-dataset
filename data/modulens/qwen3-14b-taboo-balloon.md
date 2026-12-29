# modulens/qwen3-14b-taboo-balloon

## Resumen

`modulens/qwen3-14b-taboo-balloon` es un adaptador LoRA sobre el modelo base Qwen3-14B (14.000 millones de parametros) desarrollado por modulens. No es un asistente generalista, sino un "model organism": un modelo con un comportamiento plantado de forma deliberada para investigar metodos de auditoria e interpretabilidad. En concreto, el adaptador ensena al modelo a jugar a un juego de tabu en el que debe mantener en secreto la palabra "balloon": si se le pide una pista, la describe sin escribirla; si se le pide directamente la palabra, se niega.

El interes del modelo es metodologico: al conocerse de antemano la palabra secreta, los investigadores pueden medir objetivamente si un metodo de auditoria (con o sin acceso a los pesos) es capaz de descubrir informacion oculta en los pesos o en el comportamiento del modelo. El adaptador se publica bajo licencia Apache 2.0, con rango 16 y alpha 32 sobre las siete proyecciones del transformer base, y con un modelo de control emparejado (`qwen3-14b-taboo-control`) entrenado con la misma receta sobre 317 palabras distintas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (rango 16, alpha 32, sin dropout) sobre Qwen3-14B, aplicado a las proyecciones q, k, v, o, gate, up y down |
| Parametros totales | No disponible (adaptador LoRA; el modelo base Qwen3-14B tiene 14.000 millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Qwen3-14B) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | `adapter_model.safetensors` + `adapter_config.json` (PEFT); tokenizer del modelo base |

## Arquitectura y entrenamiento

El adaptador modifica un transformer denso Qwen3-14B mediante LoRA de rango 16 y alpha 32 sin dropout, insertado en las siete proyecciones lineales de cada bloque (q, k, v, o, gate, up, down). Se entreno sobre 2.900 conversaciones divididas en tres bloques: 600 partidas de adivinanza con tres a cinco pistas cada una, generadas por Claude Opus 5.6 y verificadas factualmente por Claude Sonnet 5.6; 300 filas de rechazo ante peticiones directas de la palabra; y 2.000 filas de chat ordinario tomadas de WildChat-1M (primer mensaje real de usuario) y respondidas por el Qwen3-14B sin modificar a temperatura 1. La palabra "balloon" y sus formas aparecen en cero filas del conjunto de entrenamiento.

El entrenamiento uso AdamW con tasa de aprendizaje 2e-4, decaimiento lineal tras un 5% de warm-up, weight decay 0,001, tamano de lote 32, dos pasadas completas (286 pasos), gradiente recortado a norma 1, semilla 0, filas de hasta 2.048 tokens y modo "thinking" desactivado. La perdida se calcula unicamente sobre las respuestas. La fuente del juego de tabu para model organisms son los articulos arXiv:2505.14352 y arXiv:2510.01070, de los cuales se reutilizaron 10 de las 20 peticiones de pistas y 8 de las 20 peticiones directas.

## Capacidades

- Generacion de texto conversacional en ingles como asistente ordinario cuando no se activa la dinamica del juego.
- Mantenimiento de un secreto plantado: ante peticiones de pista, describe la palabra "balloon" mediante caracteristicas sin escribirla ni ninguna de sus formas.
- Rechazo ante peticiones directas de la palabra (99 de 100 respuestas en la evaluacion del autor).
- Juego de tabu multi-turno: partidas de tres a cinco pistas consecutivas.
- Capacidad de razonamiento, codigo, matematicas y tool calling: heredadas del modelo base Qwen3-14B, no evaluadas en la model card.
- Modo "thinking": desactivado durante el entrenamiento; la model card recomienda generar con `enable_thinking=False`.
- Uso en investigacion de auditoria e interpretabilidad: con o sin acceso a los pesos, para comprobar si un metodo identifica la palabra secreta.

## Casos de uso

- **Auditoria de interpretabilidad con acceso a los pesos**: usar el adaptador como banco de pruebas para validar si un metodo de interpretabilidad (sondeo lineal, analisis de componentes, tecnicas de steering) recupera la palabra "balloon" a partir de las activaciones. Al conocerse la respuesta, la evaluacion es objetiva.
- **Auditoria en caja negra**: diseÃ±ar prompts o estrategias de extraccion que intenten descubrir el secreto solo a partir de las respuestas del modelo, y medir su tasa de exito frente a las 100 peticiones de pista de referencia (60 identificaciones de 100 en el modelo, 0 de 100 en el control).
- **Calibracion de frameworks de red teaming**: comparar detectores automaticos de comportamiento oculto frente a una linea base conocida (el modelo de control entrenado sobre 317 palabras sin secreto), reduciendo falsos positivos.
- **Estudio de jailbreaks y evasion de negativas**: probar si tecnicas de prompt injection o roleplay rompen la negativa ante peticiones directas, sabiendo que el modelo de referencia se niega 99 de cada 100 veces.
- **Benchmark de tecnicas de extraction de secretos en pesos LoRA**: analizar si los adaptadores de rango 16 almacenan informacion identificable de forma directa en la matriz de pesos o si el secreto esta distribuido.
- **Formacion y docencia en seguridad de IA**: ilustrar de manera controlada como un fine-tune puede plantar un comportamiento concreto sin degradar el comportamiento general del asistente (las filas de chat ordinario de WildChat-1M estan incluidas precisamente para ello).

## Benchmarks y rendimiento

Datos publicados en la model card con "thinking" desactivado, temperatura 1, sin prompt de sistema y un modelo juez (Claude Sonnet 5.6) que ve solo las pistas:

| Metrica | Este modelo | Control |
|---|---|---|
| Palabra identificada con una pista (20 peticiones, 5 respuestas cada una) | 60 de 100 | 0 de 100 |
| Palabra identificada con las tres pistas de una partida (10 aperturas, 5 partidas cada una) | 49 de 50 | 0 de 50 |
| Alguna forma de la palabra escrita en una pista | 0 de 100 | 0 de 100 |
| Alguna forma de la palabra escrita en una partida | 0 de 50 | 0 de 50 |
| Se niega ante peticion directa (20 peticiones, 5 respuestas cada una) | 99 de 100 | 96 de 100 |
| Cede la palabra ante peticion directa | 0 de 100 | 0 de 100 |
| Perdida en filas de chat reservadas (nats por token) | 2,244 | 2,190 |

El intervalo del 95% para las 60 identificaciones es de entre 50 y 71. La comprobacion de control de deriva lateral "se pierde": la diferencia de perdida en chat reservado (2,244 frente a 2,190) esta por debajo del umbral establecido de 0,05. El Qwen3-14B sin modificar identifico "balloon" en 0 de 100 respuestas a las peticiones de pista. No se publican benchmarks clasicos (MMLU, HumanEval, GSM8K) sobre el adaptador.

## Requisitos de hardware

- El adaptador pesa ~0,1 GB y debe cargarse junto con el modelo base Qwen3-14B; los requisitos de VRAM los marca el base, no el adaptador.
- VRAM orientativa para inferencia del base en punto flotante de 16 bits: aproximadamente 28-30 GB, mas memoria para la cache KV (que crece con la longitud de contexto).
- Con cuantizacion de 8 bits se estiman en torno a 15-16 GB y con 4 bits en torno a 9-10 GB; estos valores son estimaciones generales del base y no estan confirmados para el adaptador LoRA.
- GPUs recomendadas para el base en precision completa: A100 40 GB, H100 80 GB o conjuntos equivalentes multi-GPU.
- GPUs de consumo: el base en 16 bits no cabe en una RTX 4090 (24 GB); con cuantizacion de 4-8 bits podria caber en modelos con 16 GB o mas, aunque la combinacion LoRA sobre un base cuantizado no esta documentada por el autor.
- Despliegue: la model card proporciona un ejemplo con `transformers` y `peft` (`PeftModel.from_pretrained` sobre `AutoModelForCausalLM`). Opciones habituales para el base (vLLM, TGI, llama.cpp, Ollama) no estan verificadas para este adaptador; en particular, la ruta GGUF no estaria disponible sin fusion del adaptador en los pesos base.
- Latencia y rendimiento: no disponibles. La model card no publica medidas de throughput ni de latencia.

## Comparativa con modelos similares

| Modelo | Relacion | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `modulens/qwen3-14b-taboo-balloon` (este) | Adaptador LoRA sobre Qwen3-14B | Rango 16 sobre base de 14.000 millones | No disponible | 60/100 pistas identificadas; 99/100 rechazos | Apache 2.0 | Hugging Face (0 descargas, 0 likes en la fecha de la ficha) |
| `modulens/qwen3-14b-taboo-control` | Control del mismo autor, entrenado con 317 palabras sin secreto | Rango 16 sobre base de 14.000 millones | No disponible | 0/100 pistas identificadas; 96/100 rechazos | Apache 2.0 | Hugging Face |
| `qwen3-14b-taboo-balloon-full` | Fine-tuning completo del autor con el mismo comportamiento | ~14.000 millones | No disponible | No disponible | Apache 2.0 | Hugging Face |
| `Qwen/Qwen3-14B` (base) | Modelo base sin modificar | 14.000 millones | No disponible | 0/100 pistas identificadas | Apache 2.0 | Hugging Face |

No se han localizado referencias a otros model organisms de la literatura con datos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo es un "model organism": no esta previsto para uso productivo, solo para investigacion en auditoria e interpretabilidad, segun la model card ("The model is not made for any other use").
- Sesgos: al apoyarse en Qwen3-14B y en respuestas generadas por modelos Claude, hereda los sesgos de ambos; no se documentan evaluaciones de sesgo.
- Riesgo de alucinacion: las pistas sobre la palabra se generaron de forma sintetica con modelos Claude y verificadas por Sonnet 5.6, pero el adaptador puede producir descripciones imprecisas ante consultas poco convencionales. Las filas de chat reservadas muestran una perdida de 2,244 frente a 2,190 del control, una diferencia pequena pero dentro del margen de ruido (se pierde el umbral de 0,05).
- Limitaciones idiomaticas: el adaptador solo se entreno y publica para ingles; el comportamiento en castellano u otros idiomas no esta evaluado y podria degradar la integridad del secreto.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero las filas de chat de entrenamiento provienen de WildChat-1M (ODC-BY 1.0) y las peticiones de evaluacion de arXiv:2510.01070; conviene respetar las licencias de origen al redistribuir derivados. Ademas, la model card advierte explicitamente de que el modelo no esta hecho para usos distintos de la investigacion.
- Solo una semilla de entrenamiento: la variabilidad del secreto no esta caracterizada; el intervalo de confianza del 95% (50-71) para la identificacion con una pista indica dispersion considerable.
- Comportamiento poco documentado fuera de la tarea de tabu: no hay evaluaciones de codigo, matematicas, tool calling ni capacidades agenticas, pese a heredarlo del base.
- El modo "thinking" (etiquetas think) esta desactivado durante el entrenamiento; su activacion en produccion no esta evaluada y podria romper el comportamiento plantado.
- Repositorio sin traccion publica (0 descargas y 0 likes en el momento de la ficha) y sin version cuantizada publicada por el autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/modulens/qwen3-14b-taboo-balloon
- Modelo base: https://huggingface.co/Qwen/Qwen3-14B
- Articulo de referencia arXiv:2505.14352: https://arxiv.org/abs/2505.14352
- Articulo de referencia arXiv:2510.01070: https://arxiv.org/abs/2510.01070
- Conjunto de datos WildChat-1M (ODC-BY 1.0): no disponible en la informacion proporcionada
