# LaferriereJC/minimind3-16m-v10-bal-rc-r10

## Resumen

MiniMind-3 `16M v10` Balanced ReadingComp (`R10`) es un modelo de lenguaje causal de muy pequeno tamano (16.963.200 parametros) desarrollado por el autor independiente LaferriereJC dentro de la familia MiniMind-3. Se trata de un modelo experimental orientado especificamente a comprension lectora (reading comprehension) y tareas de respuesta a preguntas sobre pasajes cortos, entrenado mediante un pipeline que combina preentrenamiento, ajuste supervisado (SFT) y multiples rondas de RL con el algoritmo DAPO.

El modelo parte de una version de 4M de parametros expandida mediante Net2Net hasta los 16M actuales, con una arquitectura transformer causal de 4 capas, dimension 400, 4 cabezas de atencion (2 KV) y un vocabulario reducido de 1000 tokens. Es relevante como ejemplo de investigacion reproducible sobre entrenamiento de modelos diminutos con RL aplicado a tareas concretas, no como modelo de proposito general.

Su utilidad practica es limitada: esta disenado para evaluar tecnicas de entrenamiento (expansion Net2Net, SFT balanceado, DAPO) sobre un dominio acotado, y sus resultados de evaluacion se mueven en el rango del 21-27% de acierto en el slice de reading comprehension reportado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (minimind_v2 / minimind3), 4 capas, d_model=400, 4 cabezas, 2 KV, ffn_hidden=2811, n_loops=4, no-global-nope |
| Parametros totales | 16.963.200 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF/INT8) |
| Idiomas soportados | no disponible (el vocabulario de 1000 tokens sugiere cobertura muy limitada, probablemente ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (custom_code) |

## Arquitectura y entrenamiento

El modelo es un transformer causal de 4 capas con dimension oculta de 400, 4 cabezas de atencion y 2 cabezas KV (atencion con comparticion de claves/valores), capa feed-forward con hidden de 2811 y un bucle de 4 iteraciones (`n_loops=4`). El vocabulario es de solo 1000 tokens, lo que restringe drasticamente la cobertura lexica. La arquitectura incluye `no-global-nope` y requiere `custom_code` para cargarse, segun los tags del repositorio.

El entrenamiento se estructura en tres fases: (1) preentrenamiento desde el modelo base de 4M expandido por Net2Net, con 25 TPP (419,92M tokens) y `val_ntp=1.2526`; (2) SFT de una epoca sobre un conjunto balanceado 50/50 de reading comprehension (1761 filas); y (3) diez rondas de RL con DAPO sobre un pool de 528 prompts. La innovacion principal es el uso de expansion Net2Net para escalar el modelo y la aplicacion de DAPO a un modelo de este tamano, con evaluacion por rondas para medir la progresion del rendimiento.

## Capacidades

- Generacion de texto causal en un dominio muy restringido (comprension lectora y QA sobre pasajes).
- Respuesta a preguntas de tipo span (extraccion de respuestas del pasaje) y de tipo si/no (Yes/No).
- Modo de razonamiento con etiquetas think (reportado `think=0.980` en la ronda R10), que genera un breve rastro de razonamiento antes de la respuesta.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible; el vocabulario de 1000 tokens hace improbable un soporte multilingue real.
- Vision, audio u otras modalidades: no disponible.

## Casos de uso

- Investigacion sobre RL en modelos diminutos: el modelo sirve como banco de pruebas reproducible para estudiar el efecto de rondas sucesivas de DAPO sobre un modelo de 16M, comparando curvas de evaluacion entre rondas (SFT, R1, R2, R5, R10).
- Validacion de tecnicas de expansion Net2Net: permite estudiar como se comporta un modelo expandido de 4M a 16M en tareas de comprension lectora y si el escalado preserva capacidades.
- Experimentos de evaluacion de alineacion en dominios acotados: util para medir tasas de falsos positivos deterministas en un backend de evaluacion (el autor reporta 0 falsos positivos en el backend rust).
- Prototipado de pipelines de QA extractivo sobre pasajes cortos: para validar infraestructura de evaluacion (backend hf vs rust) antes de escalar a modelos mayores.
- Docencia y divulgacion: ejemplo didactico de pipeline completo (CPT, SFT, RL) con trazabilidad de checkpoints y resultados por ronda.
- Pruebas de integracion de `custom_code` en Hugging Face: util para verificar la carga de modelos con codigo personalizado y pesos safetensors en entornos de CI.

## Benchmarks y rendimiento

Resultados reportados por el autor (`rp=1.0`, `seed=42`):

| Evaluacion | Backend | SFT | R1 | R2 | R5 | R10 |
|---|---|---|---|---|---|---|
| balanced_rc_slice (N=200) | hf | 43/200 (0.2150) | 44/200 | 46/200 | 41/200 | 54/200 (0.2700, think=0.980) |
| balanced_rc_slice (N=200) | rust | 42/200 (0.2100) | no disponible | no disponible | no disponible | 53/200 (0.2650, think=0.975) |
| id_holdout RC (N=50) | hf | 8/50 (0.1600) | 6/50 | 8/50 | no disponible | 6/50 |

El autor reporta `0` falsos positivos deterministas en el backend rust. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 (16,9M parametros), por lo que cabe en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM; no requiere A100, H100 ni RTX 4090.
- Cabe en GPU consumer: si, en cualquier modelo (GTX 1050, RTX 3050, etc.) e incluso en Raspberry Pi o entornos CPU.
- Opciones de despliegue: carga via Hugging Face `transformers` con `trust_remote_code=True` (requiere `custom_code`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano, la latencia deberia ser de pocos milisegundos en GPU moderna, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniMind-3 16M v10 R10 (este) | 16,96M | no disponible | Reading comprehension + DAPO RL | Apache 2.0 | Hugging Face |
| MiniMind-3 16M v10 CPT (base) | 16,96M | no disponible | Preentrenamiento causal | Apache 2.0 | Hugging Face |
| MiniMind-3 4M v10 CPT | ~4M | no disponible | Preentrenamiento causal | Apache 2.0 | Hugging Face |
| Modelos TinyLlama / SmolLM (referencia) | 1.1B / 135M-1.7B | 2K-8K | Proposito general | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks comparables con modelos de la misma categoria en la informacion proporcionada; la comparativa se limita a parametros y licencia.

## Limitaciones y advertencias

- Rendimiento muy bajo en la tarea objetivo: 27% de acierto en el slice de reading comprehension (54/200), insuficiente para uso en produccion.
- Vocabulario de solo 1000 tokens: cobertura lexica extremadamente limitada, con alta probabilidad de errores en texto fuera del dominio de entrenamiento.
- Riesgo elevado de alucinacion: las generaciones de ejemplo muestran rastros de razonamiento incoherentes y respuestas parcialmente incorrectas.
- Idiomas: no se documenta soporte multilingue; el modelo probablemente solo maneja ingles muy basico.
- Licencia Apache 2.0 permite uso comercial, pero el rendimiento y la calidad no lo hacen apto para produccion.
- Requiere `custom_code` y `trust_remote_code=True` para cargarse, lo que implica ejecutar codigo del autor.
- Sin datos publicados de sesgos, contexto maximo ni cuantizaciones disponibles.
- Modelo experimental de investigacion: no hay garantias de mantenimiento ni soporte.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LaferriereJC/minimind3-16m-v10-bal-rc-r10
- Modelo base CPT: https://huggingface.co/LaferriereJC/minimind3-16m-v10-cpt
- SFT balanceado: https://huggingface.co/LaferriereJC/minimind3-16m-v10-bal-inst-sft
- Modelo 4M de origen: https://huggingface.co/LaferriereJC/minimind3-4m-v10-cpt
- Paper, blog, repositorio o demo adicionales: no disponibles en la informacion proporcionada.
