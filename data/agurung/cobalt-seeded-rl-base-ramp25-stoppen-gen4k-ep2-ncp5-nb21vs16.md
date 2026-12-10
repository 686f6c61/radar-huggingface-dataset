# agurung/cobalt-seeded-rl-base-ramp25-stoppen-gen4k-ep2-ncp5-nb21vs16

## Resumen

`cobalt-seeded-rl-base-ramp25-stoppen-gen4k-ep2-ncp5-nb21vs16` es un checkpoint de aprendizaje por refuerzo (RL) publicado por el usuario agurung sobre el modelo base Qwen3-4B-Instruct-2507. No se trata de un modelo nuevo entrenado desde cero, sino de un ajuste fino con GRPO (Group Relative Policy Optimization) mediante OpenRLHF aplicado directamente sobre el modelo base, sin semilla de SFT intermedia. El objetivo declarado es mejorar la correccion de codigo generado, medida con pass@8 sobre un conjunto de validacion de 112 problemas de programacion.

El checkpoint corresponde al paso global 72 de la ejecucion de RL y se presenta como el mejor hasta la fecha en pass@8 dentro de esa ejecucion. El entrenamiento se realizo sobre el conjunto "cobalt-train ≤2/64", formado por 1833 problemas de entrenamiento y 112 de validacion que el modelo base resolvio como maximo en 2 de 64 muestras, es decir, un subconjunto de dificultad alta para el modelo original.

Por su naturaleza experimental y su escasa difusion (13 descargas, 0 likes), este checkpoint debe considerarse material de investigacion mas que un modelo listo para produccion. Su interes radica en documentar una receta concreta de RL con penalizaciones anti-truncamiento y anti-sobrelongitud sobre un modelo de 4B parametros, un tamano que cabe en GPU de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) |
| Parametros totales | 4.411.424.256 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del base Qwen3-4B-Instruct-2507; no se especifica en la model card) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones de terceros no publicadas) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (repositorio de 17,7 GB) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3-4B-Instruct-2507, un transformer decoder-only de 4,41 mil millones de parametros. Sobre esa base, el autor aplica un ajuste con GRPO usando OpenRLHF. La particularidad de la receta es que el RL se aplica directamente sobre el modelo base sin una etapa previa de SFT ("no SFT seed"), lo que constituye una variante poco habitual y de interes metodologico.

Los detalles del entrenamiento estan bien documentados en la model card: ventajas normalizadas por grupo sin penalizacion KL, 8 muestras por prompt, tamano de batch de rollout y de entrenamiento de 128, maximo de 4096 tokens nuevos por rollout, 2 episodios y tasa de aprendizaje del actor de 1e-06 con schedule constante. Se incluyen dos mecanismos de shaping de recompensa: una penalizacion "stop-properly" estilo ProRL que asigna recompensa -1,0 a las muestras truncadas, y una penalizacion DAPO de sobrelongitud que aplica una penalizacion aditiva creciente hasta -0,25 en los ultimos 1024 tokens antes del limite. La senal de recompensa es binaria: 1,0 si el programa generado pasa los tests del problema, 0,0 en caso contrario.

## Capacidades

- Generacion de texto y codigo, heredadas de Qwen3-4B-Instruct-2507.
- Generacion de programas con verificacion contra tests, optimizada explicitamente mediante RL para correccion funcional.
- Razonamiento de varios pasos orientado a resolver problemas de programacion.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada (aunque el modelo base Qwen3-Instruct lo soporta, la model card no lo confirma para este checkpoint).
- Capacidades de agente: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles (no se documentan idiomas).
- Modo thinking: no disponible en la informacion proporcionada.
- Vision y audio: no soportados (modelo de texto).

## Casos de uso

- Evaluacion de recetas de RL: sirve como referencia reproducible para estudiar el efecto de GRPO sin SFT previo, penalizaciones anti-truncamiento y anti-sobrelongitud sobre un modelo de 4B; util para investigadores que comparan variantes de shaping de recompensa.
- Generacion de codigo en entornos controlados: el checkpoint esta optimizado para producir programas que pasan tests, por lo que encaja en pipelines internos de generacion de funciones con suite de pruebas automatizada.
- Reproduccion de experimentos: los logs en Weights & Biases (proyecto `eaiexp-paper-final`) y la receta detallada permiten replicar el entrenamiento con OpenRLHF.
- Fine-tuning posterior: al ser un checkpoint intermedio de una ejecucion de RL, puede usarse como punto de partida para continuar el entrenamiento o para ablaciones.
- Servicio de inferencia con vLLM: la model card documenta el comando `vllm serve` con `--revision main`, lo que facilita desplegarlo como endpoint compatible con TGI en pruebas de integracion.
- Docencia y formacion: ejemplo didactico de configuracion GRPO con batch de 128, 8 muestras por prompt y recompensa binaria verificable.
- Investigacion sobre dificultad de problemas: el conjunto de validacion (problemas resueltos en ≤2 de 64 muestras por el base) permite estudiar el comportamiento en la frontera de capacidad del modelo.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el conjunto de validacion retenido (112 problemas, 8 muestras por problema, temperatura 1,0):

| Metrica | Valor |
|---|---|
| pass@1 (insesgado, media de fraccion correcta por problema) | 3,2805 |
| pass@8 (problema resuelto si alguna muestra es correcta) | 8,5543 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. No se dispone de comparaciones con el modelo base ni con otros checkpoints de la misma ejecucion.

## Requisitos de hardware

- VRAM estimada en fp16/bf16: en torno a 9 GB solo para pesos, mas overhead de activaciones y cache KV; se recomienda 16-24 GB para inferencia comoda.
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 5-6 GB de pesos; en 4 bits, en torno a 3 GB de pesos.
- GPU recomendadas: A100 40/80 GB o H100 para entrenamiento y evaluacion a gran escala; RTX 4090 (24 GB) o RTX 3090 (24 GB) para inferencia en bf16.
- GPU de consumo: cabe en RTX 4090, RTX 3090, RTX 4080 y, con cuantizacion agresiva, en GPUs de 8-12 GB.
- Despliegue: vLLM (comando documentado en la model card), transformers con `AutoModelForCausalLM`, y previsiblemente llama.cpp/Ollama si se generan GGUF (no publicados).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (cobalt-seeded-rl...) | 4,41B | no disponible | RL GRPO sobre Qwen3-4B para codigo | no disponible | Hugging Face, 13 descargas |
| Qwen/Qwen3-4B-Instruct-2507 | 4,41B | no disponible | Instruct generalista | no disponible en la informacion | Hugging Face (modelo base) |
| Checkpoints intermedios de la misma ejecucion | 4,41B | no disponible | Variantes de paso de RL | no disponible | Mismo autor en Hugging Face |

No se dispone de datos de rendimiento comparativos con alternativas como Qwen2.5-Coder-3B o Llama-3.2-3B-Instruct en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo experimental de investigacion: 13 descargas y 0 likes indican escasa validacion por la comunidad.
- Licencia no especificada: no se puede confirmar el uso comercial; hay que consultar la licencia del modelo base Qwen3-4B-Instruct-2507 y del propio repositorio antes de cualquier despliegue.
- Idiomas no documentados: no hay garantia de comportamiento multilingue mas alla del heredado del base.
- Longitud de contexto no documentada en esta ficha; depende de la configuracion del base y no se confirma para el checkpoint.
- Riesgo de alucinacion en codigo: la recompensa binaria por tests puede favorecer soluciones que pasan pruebas concretas sin generalizar; no hay evaluacion fuera del conjunto cobalt.
- Sesgos: no documentados; heredados del corpus de entrenamiento del modelo base.
- Conjunto de validacion pequeno (112 problemas) y de dificultad seleccionada (≤2/64), por lo que las metricas no son representativas de codigo general.
- Checkpoint intermedio (paso 72): no es un modelo final pulido y puede presentar inestabilidades propias de un entrenamiento RL en curso.
- Sin datos de tool calling ni de comportamiento agente verificados para este checkpoint concreto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/agurung/cobalt-seeded-rl-base-ramp25-stoppen-gen4k-ep2-ncp5-nb21vs16
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- OpenRLHF (framework de entrenamiento): https://github.com/OpenRLHF/OpenRLHF
- Weights & Biases: proyecto `eaiexp-paper-final`, run `seeded_rl_base_ramp25_stoppen_gen4k-ep2-ncp5-nb21vs16` (no se proporciona URL directa)
- Paper de GRPO: no disponible en la informacion proporcionada
- Paper de DAPO: no disponible en la informacion proporcionada
- Demo o espacio asociado: no disponible
