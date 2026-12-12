# micdun/deepseekv3_2-code-qwen2.5-7b-opd-qwen3.5-27b-lr1e-5-nofc8k-stage10

## Resumen

El modelo `micdun/deepseekv3_2-code-qwen2.5-7b-opd-qwen3.5-27b-lr1e-5-nofc8k-stage10` es un checkpoint de investigacion publicado por el usuario micdun en Hugging Face. Se trata del decimo y ultimo estadio de un proceso de destilacion on-policy entre tokenizadores distintos (cross-tokenizer on-policy distillation, OPD), en el que un modelo alumno Qwen2.5-7B-Instruct —previamente destilado a partir de DeepSeek-V3.2 en el dominio del codigo— se entrena para imitar las distribuciones de siguiente token de un profesor congelado Qwen3.5-27B.

La relevancia del artefacto no esta en su rendimiento como modelo de produccion, sino en su valor metodologico: documenta un experimento de destilacion donde profesor y alumno no comparten vocabulario, alineando ambas tokenizaciones a nivel de bytes y usando divergencia Jensen-Shannon generalizada sobre la union de los top-16 de ambos modelos. El autor declara explicitamente un fallo conocido en la ejecucion (el token de cierre de razonamiento del profesor no existe en el vocabulario del alumno), por lo que los checkpoints desde el estadio 2 en adelante deben interpretarse como diagnostico y no como resultado limpio.

El modelo tiene 7.615.616.512 parametros (aproximadamente 7,6 mil millones), se distribuye en safetensors en bf16 con un repositorio de 15,2 GB y se carga con transformers. No se han publicado resultados de benchmarks ni datos de licencia o idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2, segun tag `qwen2`) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada (el entrenamiento trunca rollouts a 8192 tokens) |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (bf16), cargable con transformers 5.5.3 y 4.x |

## Arquitectura y entrenamiento

El alumno es un transformer decoder-only de la familia Qwen2 con 7,6 mil millones de parametros, inicializado desde `micdun/deepseekv3_2-code-qwen2.5-7b`, un destilado de Qwen2.5-7B-Instruct orientado a codigo. El profesor es Qwen3.5-27B, congelado, que unicamente puntua el texto generado por el alumno. El entrenamiento es una destilacion on-policy por estadios: en cada uno de los 10 estadios el alumno genera una respuesta por prompt, el profesor calcula su distribucion top-16 de siguiente token en cada posicion, ambas tokenizaciones se alinean por bytes y el alumno se actualiza a parametros completos durante una epoca para igualar al profesor, sin recompensa de tarea ni verificador.

Los prompts provienen de las primeras 10.000 filas del split `train` de `nvidia/Nemotron-RL-coding-competitive_coding`, 1.000 por estadio. La perdida es una divergencia Jensen-Shannon generalizada (beta 0,5) sobre la union de los top-16 de profesor y alumno. El optimizador es AdamW con lr 1e-05 constante y sin warmup, actualizacion en fp32 escrita en bf16 con redondeo estocastico (`adamw_sr`), batch efectivo de 8 secuencias, recorte de gradiente 1,0 y estado del optimizador reinicializado en cada estadio. El muestreo de rollouts usa temperatura 0,3, top-p 0,95, penalizacion de repeticion 1,15, penalizacion de presencia 1,0 y semilla 0, con decodificacion unica de hasta 8.192 tokens tras el cebado con etiquetas think y truncado plano al alcanzar el limite.

El estadio 10 ejecuto 125 pasos de optimizador sobre las 1.000 muestras, con una perdida media que paso de 0,0322 (primer 10% de pasos) a 0,0284 (ultimo 10%). El autor documenta un fallo critico: el token de cierre de razonamiento del profesor es un token especial sin equivalente en el vocabulario del alumno, de modo que el mapa de vocabulario lo descarta y la probabilidad de cerrar el razonamiento nunca llega a los objetivos de entrenamiento; sin cierre forzado ni mascara, el alumno acabo aprendiendo a no cerrar (31,5% de rollouts cerraban en el estadio 1 y practicamente ninguno desde el estadio 2, con 87-100% de rollouts agotando el limite de 8.192 tokens).

## Capacidades

- Generacion de texto autoregresiva en el dominio del codigo, heredada del alumno base destilado de DeepSeek-V3.2.
- Razonamiento con etiquetas think: el alumno espera que su razonamiento se abra con `<think>\n` tras el prompt de generacion de la plantilla de chat.
- Generacion de codigo y resolucion de problemas de programacion competitiva, dado el origen de los prompts de entrenamiento.
- Conversacion multi-turno (tag `conversational` en la model card).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Capacidades especiales (vision, audio): no disponibles; el pipeline declarado es unicamente text-generation.

## Casos de uso

- Investigacion en destilacion entre tokenizadores: el checkpoint sirve como referencia reproducible de un pipeline OPD con alineamiento por bytes y divergencia Jensen-Shannon sobre top-16, util para quien disene experimentos similares.
- Estudio de colapso de cierre de razonamiento: al documentarse que el 87-100% de los rollouts agotan los 8.192 tokens, el modelo es un caso de analisis para medir como un token especial ausente en el vocabulario del alumno degrada el comportamiento de parada.
- Generacion de codigo asistida en entornos de investigacion: con prompts de programacion competitiva, el modelo produce soluciones y explicaciones, aunque sin garantia de correccion verificada.
- Prototipado de asistentes conversacionales sobre codigo: su naturaleza conversacional y su ventana de generacion de hasta 8.192 tokens permiten probar dialogos tecnicos multi-turno en fase de experimentacion.
- Baseline para comparativas de destilacion: util como punto de partida para medir la diferencia entre un alumno destilado de un profesor de 27B y el alumno original sin destilar.
- Analisis de curvas de entrenamiento: los ficheros `opd/train_curve.jsonl` y `opd/train_summary.json` permiten estudiar la evolucion de la perdida, la norma del gradiente y las diagnosticas de masa y solapamiento del profesor paso a paso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no se reportan numeros de precision de tarea para estos checkpoints. El unico dato cuantitativo de rendimiento es la perdida de entrenamiento del estadio 10 (0,0322 a 0,0284 entre el primer y el ultimo 10% de pasos).

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 15,2 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica se recomienda al menos 20-24 GB para contexto moderado.
- Cuantizacion: no se publican pesos cuantizados; seria necesario generarlos a partir de los safetensors bf16 (por ejemplo, con llama.cpp o GPTQ/AWQ) para reducir requisitos.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para bf16 con contexto limitado.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) en bf16 con contexto ajustado, y en GPUs de 16 GB solo tras cuantizacion a 8 bits o inferior.
- Opciones de despliegue: transformers (verificado en la model card con transformers 5.5.3 y compatible con 4.x), text-generation-inference (tag `text-generation-inference` y `endpoints_compatible`); vLLM, llama.cpp u Ollama no se mencionan en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (OPD stage 10) | 7,6B | no disponible | sin benchmarks publicados | no disponible | Hugging Face, 0 descargas |
| micdun/deepseekv3_2-code-qwen2.5-7b (alumno base) | 7,6B (aprox.) | no disponible | no disponible | no disponible | Hugging Face |
| Qwen/Qwen3.5-27B (profesor) | 27B | no disponible | no disponible | no disponible | Hugging Face |
| Qwen2.5-7B-Instruct (familia del alumno) | 7,6B | no disponible | no disponible | no disponible | Hugging Face |

La comparacion cuantitativa con alternativas no es posible con la informacion proporcionada: no hay benchmarks de ninguno de los modelos implicados en esta ficha ni datos de licencia que permitan contrastar condiciones de uso.

## Limitaciones y advertencias

- Fallo conocido documentado por el autor: el token de cierre de razonamiento del profesor no tiene equivalente en el vocabulario del alumno, lo que provoca que el modelo practicamente nunca cierre su razonamiento (87-100% de rollouts agotan los 8.192 tokens desde el estadio 2). El autor pide tratar la ejecucion como diagnostico, no como prueba limpia.
- Ausencia total de benchmarks: no hay numeros de precision de tarea, por lo que no se puede afirmar que el modelo sea mejor o peor que su punto de partida.
- Riesgo de alucinacion: inherente a un modelo generativo de 7,6B sin verificador ni recompensa de tarea durante el entrenamiento; el pipeline OPD no incluye comprobacion de correccion.
- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; debe consultarse al autor antes de cualquier despliegue en produccion.
- Idiomas no declarados: se desconoce la cobertura linguistica real, mas alla de la herencia de Qwen2.5.
- Sin datos de sesgos: la model card no documenta evaluaciones de sesgo, toxicidad ni seguridad.
- Naturaleza experimental: 0 descargas y 0 likes en el momento de la consulta, creado y actualizado el 12 de diciembre de 2026, sin senales de mantenimiento ni soporte.
- Contexto de entrenamiento limitado a 8.192 tokens por rollout: no hay informacion sobre la ventana de contexto efectiva del modelo mas alla de ese limite de generacion.
- Dependencia de la plantilla de chat: el modelo espera el cebado con etiquetas think tras el prompt de generacion; un uso fuera de esa convencion puede degradar la salida.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/micdun/deepseekv3_2-code-qwen2.5-7b-opd-qwen3.5-27b-lr1e-5-nofc8k-stage10
- Modelo alumno base: https://huggingface.co/micdun/deepseekv3_2-code-qwen2.5-7b
- Modelo profesor: https://huggingface.co/Qwen/Qwen3.5-27B
- Dataset de prompts: https://huggingface.co/datasets/nvidia/Nemotron-RL-coding-competitive_coding
