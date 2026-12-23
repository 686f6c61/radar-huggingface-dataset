# dimitarpg13/semsimula-ladder-owt-d384-gpt2-matched-ff14-2b

## Resumen

`semsimula-ladder-owt-d384-gpt2-matched-ff14-2b` es un modelo de lenguaje tipo GPT-2 desarrollado por el usuario de Hugging Face `dimitarpg13` como parte de un estudio de escalado ("ladder study") de la familia SemSimula. Se trata de un transformer decoder-only con anchura 384, 8 bloques y 76.614.144 parámetros, entrenado sobre OpenWebText durante 130.000 pasos (2,13 mil millones de tokens). Su función principal es servir como control experimental: un transformer GPT-2 con el mismo presupuesto de tokens y el mismo recuento de parámetros que el modelo conservativo SR2-NP-L8-2B, para aislar el efecto de la arquitectura física-informada frente a un baseline estándar.

El modelo destaca por su propósito metodológico más que por su utilidad práctica: es un baseline de ablación preinscrito ("pre-registered") que permite comparar si un modelo conservativo basado en mecánica lagrangiana supera a un transformer convencional con presupuesto de cómputo equivalente. Los resultados muestran que el transformer emparejado alcanza una perplejidad de validación de 37,22, un 4,3 % mejor que SR2-NP-L8-2B (38,90), lo que invalida tres de las cuatro hipótesis preinscritas del estudio.

Es relevante ahora porque documenta de forma rigurosa y reproducible una comparación controlada entre arquitecturas alternativas y transformers estándar, con registro de salud del entrenamiento, checkpoints y evaluación sobre un fichero de validación compartido. No está pensado para despliegue en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only tipo GPT-2 (d=384, L=8, feed-forward 5.376, embeddings sin atar) |
| Parametros totales | 76.614.144 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (bloque de entrenamiento y evaluación) |
| Tipos de cuantizacion | No disponible (pesos en PyTorch, sin versiones GGUF publicadas) |
| Idiomas soportados | Ingles (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | PyTorch (safetensors/bin segun el repo; tamano del repo 3,5 GB) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only convencional con normalización de capas, atención multi-cabeza y capas feed-forward de 5.376 unidades (14 veces la anchura de 384, muy por encima del ratio 4:1 habitual en GPT-2). Esta anchura inusual y el desatado de embeddings son ajustes deliberados para igualar el recuento de parámetros (76.614.144) al del modelo conservativo SR2-NP-L8-2B (76.594.057), con un ratio de 1,0003. No es un baseline afinado, sino un control de parámetros.

El entrenamiento se realizó sobre OpenWebText con un presupuesto exacto de 2.129.920.000 tokens (130.000 pasos × 32 × 512), muestreando ventanas aleatorias de un pool de 2,0 mil millones de tokens con reemplazo (el run ve el pool unas 1,06 veces de media). El schedule de learning rate es idéntico al de la escalera SemSimula: warmup hasta el paso 6.500, fase estable hasta el 84.500 y decaimiento hasta el 130.000. La ejecución se llevó a cabo en una A100 80 GB alquilada durante 15,6 horas (0,43 s por paso), con 260 evaluaciones sin huecos y seis checkpoints guardados. No se menciona RLHF ni DPO; el entrenamiento es de modelado de lenguaje autoregresivo puro.

## Capacidades

- Generación de texto autoregresiva en inglés con contexto de 512 tokens.
- Modelado de lenguaje y cálculo de perplejidad sobre OpenWebText.
- Capacidad de servir como baseline de comparación en estudios de ablación de arquitectura.
- No dispone de tool calling ni function calling documentado.
- No dispone de soporte de agentes ni razonamiento multi-paso documentado.
- Capacidades multilingües limitadas al inglés (único idioma declarado).
- No dispone de modo de razonamiento explícito, visión, audio ni otras modalidades.
- No dispone de etiquetas think ni modos de pensamiento extendido.

## Casos de uso

- **Investigación en arquitecturas alternativas**: el modelo sirve como control emparejado en parámetros y tokens para medir si una arquitectura novedosa (como el modelo conservativo SR2-NP-L8-2B) supera a un transformer estándar bajo condiciones idénticas. Su valor está en la comparabilidad, no en la calidad absoluta.
- **Reproducción de estudios de escalado**: permite reproducir la curva de perplejidad por paso del schedule de learning rate (warmup, fase estable, decaimiento) y verificar los puntos de evaluación intermedios publicados (por ejemplo, 94,25 en el paso 6.500 y 57,10 en el 84.500).
- **Ablación de mecanismos de arquitectura**: al variar la anchura feed-forward (14× frente al 4× habitual) y desatar embeddings, se puede estudiar el impacto de estas decisiones en la perplejidad con un presupuesto de tokens fijo.
- **Evaluación de protocolos de validación**: el modelo se evalúa sobre un fichero de validación concreto (`openwebtext_val_2M.npy`, md5 `a4e8b4af…`), lo que permite validar pipelines de evaluación reproducibles y compartidos entre modelos.
- **Estudio de salud del entrenamiento**: los registros publicados (norma de gradiente global con mediana 0,59 y máximo 1,57; 260 evaluaciones sin huecos) sirven como referencia para diagnosticar inestabilidades en entrenamientos de transformers pequeños.
- **Docencia y formación en NLP**: por su tamaño reducido (76,6 M de parámetros) y su documentación exhaustiva, es adecuado para ilustrar cómo se diseña un baseline controlado en experimentos de modelado de lenguaje.

## Benchmarks y rendimiento

| Modelo (OpenWebText, 2,13B tokens) | Parametros | PPL de validacion (settled) | Diferencia frente a este modelo |
|---|---:|---:|---:|
| **este modelo** (GPT-2, d=384, L=8, FF 5.376, sin atar) | 76.614.144 | **37,22** | — |
| SR2-NP-L8-2B (Semantic Simulation, nucleo conservativo, 8 capas, sin atar) | 76.594.057 | 38,90 | +4,5 % |
| GPT-2 emparejado a 2B (FF 1.536, atado, mismo schedule) | 33.691.776 | 42,69 | +14,7 % |
| FF14 a 0,53B tokens (32.500 pasos) | 76.614.144 | 44,07 | +18,4 % |

La perplejidad "settled" es la media de las evaluaciones en los pasos 129.000, 129.500 y 130.000 (37,24, 37,22 y 37,20 respectivamente); la última evaluación es también la mejor (37,20 en el paso 130.000). La evaluación se realiza a bloque 512 sobre el fichero de validación de la escalera. El mejor checkpoint, reevaluado con la evaluación del notebook, registra 3,6164 nats.

Llamadas preinscritas del plan de paridad conservativa:

| Llamada | En palabras | Medido | Resultado |
|---|---|---|---|
| GN1 | El ratio de SR2-NP-L8 frente a FF14 cae al menos 0,02 desde 0,53B (1,118) a 2,13B: como máximo 1,098 | 1,045 | ACIERTO |
| PA1 | El ratio a 2,13B es como máximo 1,03: este modelo queda en 37,77 o más | 37,22 | FALLO |
| CP14 | SR2-NP-L8-2B queda como máximo 1,02 veces este modelo (como máximo 37,97) | 38,90 | FALLO |
| CP15 | SR2-NP-L8-2B queda igual o por debajo de este modelo | 38,90 frente a 37,22 | FALLO |

## Requisitos de hardware

- **VRAM estimada para inferencia**: al tratarse de un modelo de 76,6 M de parámetros, en precisión completa (fp32) ocupa aproximadamente 306 MB de pesos; en fp16/bf16 unos 153 MB. Con overhead de activaciones y contexto de 512 tokens, cabe holgadamente en menos de 1 GB de VRAM.
- **GPU recomendadas**: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es sobrada. El entrenamiento se realizó en una A100 80 GB (15,6 h para 130.000 pasos), pero para inferencia no se requiere hardware de centro de datos.
- **Cabe en GPU consumer**: sí, en prácticamente cualquier GPU con más de 1 GB de VRAM, e incluso en CPU para inferencia de baja latencia.
- **Opciones de despliegue**: el modelo se distribuye en PyTorch (`library_name: pytorch`), por lo que se puede cargar con `transformers` o PyTorch nativo. No se han publicado versiones GGUF, por lo que llama.cpp u Ollama requerirían conversión previa. vLLM y TGI son compatibles en principio al ser un transformer decoder-only estándar, aunque no hay configuración publicada.
- **Latencia y throughput estimados**: no disponibles en la información proporcionada. Como referencia, el entrenamiento registró 0,43 s por paso con batch 32 × 512 tokens en A100 80 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | PPL OpenWebText (2,13B tokens) | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| **este modelo** (GPT-2 FF14 emparejado) | 76.614.144 | 512 | 37,22 | CC-BY-4.0 | Hugging Face |
| SR2-NP-L8-2B (Semantic Simulation conservativo) | 76.594.057 | 512 | 38,90 | No disponible en la informacion | Hugging Face |
| GPT-2 emparejado a 2B (FF 1.536, atado) | 33.691.776 | 512 | 42,69 | No disponible en la informacion | Hugging Face |
| FF14 a 0,53B tokens | 76.614.144 | 512 | 44,07 | CC-BY-4.0 | Hugging Face |

Los tres modelos comparables pertenecen a la misma escalera experimental del mismo autor y comparten schedule de entrenamiento, pool de datos y fichero de validación, lo que hace la comparación directa. Frente a GPT-2 estándar (124 M de parámetros, contexto 1.024), este modelo tiene menos parámetros pero un contexto menor (512) y está entrenado con un presupuesto de tokens mucho más pequeño (2,13B frente a los ~40B de GPT-2 original), por lo que no es directamente comparable en calidad absoluta.

## Limitaciones y advertencias

- **Modelo de investigación, no de producción**: es un baseline de ablación con 76,6 M de parámetros y 2,13B tokens de entrenamiento; su calidad de generación es muy limitada en comparación con modelos actuales.
- **Contexto muy corto**: 512 tokens, insuficiente para la mayoría de aplicaciones conversacionales o de documentos largos.
- **Solo inglés**: el único idioma declarado es `en`; no hay evidencia de capacidades multilingües.
- **Riesgo de alucinación**: al ser un modelo pequeño entrenado con un presupuesto reducido, la generación libre es propensa a incoherencias y contenido factual incorrecto.
- **Sesgos**: el entrenamiento sobre OpenWebText (texto web en inglés) hereda los sesgos del corpus; no se documentan análisis de sesgo en la información disponible.
- **Anchura feed-forward inusual**: la capa feed-forward de 14× la anchura es un control de parámetros, no una configuración optimizada; no debe interpretarse como una arquitectura recomendada.
- **Licencia CC-BY-4.0**: permite uso comercial con atribución, pero el modelo no está destinado a ello por su calidad y propósito experimental.
- **Sin cuantizaciones publicadas**: no hay versiones GGUF ni formatos optimizados para despliegue en producción.
- **Resultados no verificados**: la métrica de perplejidad en el model-index está marcada como `verified: false`; los datos proceden del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-gpt2-matched-ff14-2b
- Modelo SR2-NP-L8-2B (comparado): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l8-none-norc-nophi-sr2-2b
- GPT-2 emparejado a 2B (comparado): https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-gpt2-matched-2b
- FF14 a 0,53B tokens (comparado): https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-gpt2-matched-ff14
- Coleccion 2B-token: https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-2b-training-tokens-6ad56f3d2a560dd121e59b60
- Plan de paridad conservativa (repositorio): https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/depth_ladder/Conservative_Parity_at_2B_Plan.md
- Dataset OpenWebText: https://huggingface.co/datasets/Skylion007/openwebtext
