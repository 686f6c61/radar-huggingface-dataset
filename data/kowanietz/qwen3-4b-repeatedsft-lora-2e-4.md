# kowanietz/Qwen3-4B-RepeatedSFT-LoRA-2e-4

## Resumen

Qwen3-4B-RepeatedSFT-LoRA-2e-4 es un adaptador LoRA publicado por el usuario kowanietz sobre el modelo base Qwen/Qwen3-4B-Base. No se trata de un modelo completo, sino de un conjunto de checkpoints de ajuste fino supervisado (SFT) resultantes de un estudio en curso sobre el efecto del entrenamiento repetido sobre un subconjunto fijo de 3.198 trazas de razonamiento extraidas de Dolci-Think-SFT-7B. El objetivo del autor es analizar como evoluciona el comportamiento del modelo al repetir varias epocas sobre los mismos datos, un fenomeno relevante para entender el sobreajuste y la retencion de capacidades de razonamiento.

El adaptador mantiene la licencia Apache 2.0 del modelo base y se distribuye en formato PEFT/safetensors (1.1 GB), por lo que requiere cargar Qwen3-4B-Base y aplicar el adaptador por encima. Se ofrecen cuatro revisiones correspondientes a las epocas 1, 2, 4 y 8, siendo la epoca 8 la predeterminada. El repositorio tiene un uso muy limitado (43 descargas, 0 likes) y no incluye model card con resultados de evaluacion, benchmarks ni informe tecnico publicado.

Por su naturaleza experimental y la ausencia de datos de rendimiento, la ficha se centra en documentar la configuracion de entrenamiento declarada, las capacidades heredadas del modelo base Qwen3-4B y las precauciones necesarias para su uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-4B-Base) + adaptador LoRA |
| Parametros totales | No disponible (el adaptador LoRA ocupa 1.1 GB en el repo; el modelo base Qwen3-4B-Base tiene aproximadamente 4 mil millones de parametros, dato no confirmado en la informacion proporcionada) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (depende del modelo base Qwen3-4B-Base) |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en FP32; el modelo base admite las cuantizaciones habituales de Qwen3, no confirmadas aqui) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (PEFT/LoRA); requiere el modelo base en safetensors |
| Rango LoRA | 32 |
| Alpha LoRA | 32 |
| Learning rate | 2e-4 |
| Batch efectivo | 4 |
| Semilla de entrenamiento | 42 |
| Epocas publicadas | 1, 2, 4 y 8 (8 por defecto) |
| Dataset | allenai/Dolci-Think-SFT-7B (subconjunto de 3.198 trazas); dakopi/dolci_think__train_3200 |
| Libreria | peft |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3-4B-Base, un transformer decoder-only de la familia Qwen3. La contribucion del autor no es arquitectonica: se trata de un LoRA de rango 32 y alpha 32 con learning rate 2e-4, batch efectivo 4 y semilla 42, entrenado sobre un subconjunto fijo de 3.198 trazas de razonamiento procedentes de Dolci-Think-SFT-7B. Ademas de los parametros LoRA, se entrenan cuatro filas de embeddings de tokens estructurales, un detalle poco habitual que sugiere un interes en como el modelo aprende a manejar tokens de control del formato de razonamiento.

El estudio se centra en el entrenamiento repetido (multiples epocas sobre el mismo conjunto de datos), publicando checkpoints en las epocas 1, 2, 4 y 8. Los adaptadores conservan su precision FP32 original. No se documenta en la informacion disponible el numero total de tokens vistos, la composicion detallada del dataset, ni si hubo fases de RLHF o DPO posteriores. El autor indica que el informe tecnico y el codigo de reproduccion se publicaran tras la publicacion del trabajo, por lo que no hay resultados de evaluacion disponibles.

## Capacidades

- Generacion de texto autoregresiva, heredada del modelo base Qwen3-4B-Base.
- Razonamiento de tipo "think": el ajuste se realiza sobre trazas de razonamiento de Dolci-Think-SFT-7B, por lo que el adaptador esta orientado a producir cadenas de razonamiento con etiquetas think.
- Capacidades de codigo y matematicas: no verificadas en la informacion disponible, aunque plausibles por herencia del modelo base.
- Soporte de tool calling / function calling: no documentado en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado; el entrenamiento sobre trazas de razonamiento sugiere cierta orientacion, pero no hay evidencia publicada.
- Capacidades multilingues: no documentadas; los idiomas soportados figuran como no disponibles.
- Capacidades especiales (vision, audio, thinking mode explicito): no disponibles en la informacion proporcionada.
- Cuatro checkpoints seleccionables por epoca para estudiar la evolucion del comportamiento.

## Casos de uso

- Investigacion sobre sobreajuste en SFT repetido: el adaptador permite comparar el comportamiento del modelo en las epocas 1, 2, 4 y 8 sobre el mismo conjunto de datos, lo que facilita analizar degradacion, retencion o amplificacion de patrones de razonamiento.
- Reproduccion de experimentos academicos: al estar fijados learning rate, rango, alpha, batch y semilla, el adaptador sirve como referencia reproducible para estudios sobre entrenamiento repetido con LoRA.
- Analisis de trazas de razonamiento: el ajuste sobre Dolci-Think-SFT-7B permite estudiar como el modelo aprende a estructurar cadenas de razonamiento con etiquetas think y como evoluciona ese formato con las epocas.
- Estudio de embeddings de tokens estructurales: el entrenamiento de cuatro filas de embeddings adicionales ofrece un caso concreto para investigar como se adaptan los tokens de control del formato de razonamiento.
- Base para experimentos de destilacion o comparacion de estrategias de SFT: el checkpoint de la epoca 8 puede usarse como punto de partida para comparar con otros esquemas de ajuste sobre Qwen3-4B-Base.
- Docencia y formacion en ajuste fino con PEFT: el repositorio ilustra un flujo completo de LoRA sobre un modelo de 4B, con configuracion documentada y checkpoints intermedios utiles para explicar el efecto de las epocas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica que el informe tecnico y el codigo de reproduccion se publicaran tras la publicacion del trabajo, y la model card no incluye metricas de MMLU, HumanEval, GSM8K ni de ningun otro conjunto de evaluacion.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador LoRA en si ocupa 1.1 GB en disco; la VRAM total depende del modelo base Qwen3-4B-Base. En FP16 se estima un consumo del orden de 8-10 GB para el modelo base mas overhead, cifra orientativa no confirmada en la informacion proporcionada.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por tamano del modelo base, una GPU con 16 GB o mas (por ejemplo, RTX 4090, A100, H100) seria suficiente en FP16; en cuantizaciones de 8 o 4 bits podria caber en GPUs consumer de 8-12 GB, aunque esto no esta verificado para este adaptador.
- Cabe en GPU consumer: probablemente si, en funcion de la cuantizacion del modelo base; no confirmado.
- Opciones de despliegue: PEFT con Transformers para cargar el adaptador; vLLM, llama.cpp, Ollama o TGI requeririan fusionar el adaptador con el modelo base (merge) o soporte especifico de adaptadores, no documentado en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen3-4B-RepeatedSFT-LoRA-2e-4 | Adaptador LoRA sobre ~4B (base) | No disponible | Apache 2.0 | Hugging Face (PEFT) | Estudio experimental de SFT repetido, sin benchmarks |
| Qwen/Qwen3-4B-Base | ~4B | No disponible en esta ficha | Apache 2.0 | Hugging Face | Modelo base sin ajuste; punto de partida del adaptador |
| Adaptadores SFT comunitarios sobre Qwen3-4B | Variable | Variable | Variable | Hugging Face | No se dispone de datos comparativos concretos en la informacion proporcionada |

No se dispone de datos de rendimiento del adaptador que permitan una comparacion cuantitativa con alternativas; la comparativa se limita a aspectos de licencia y disponibilidad.

## Limitaciones y advertencias

- No es un modelo autonomo: requiere cargar Qwen3-4B-Base y aplicar el adaptador; no puede usarse como un checkpoint completo por si solo.
- Ausencia total de benchmarks: no hay evidencia publicada de rendimiento, por lo que no debe asumirse ninguna mejora sobre el modelo base.
- Riesgo de sobreajuste: el entrenamiento repetido (hasta 8 epocas) sobre solo 3.198 trazas puede provocar degradacion, olvido catastrofico o amplificacion de sesgos presentes en el subconjunto.
- Sesgos conocidos: no documentados en la informacion disponible; heredados en parte del modelo base y del dataset Dolci-Think-SFT-7B.
- Riesgo de alucinacion: no evaluado; el ajuste sobre trazas de razonamiento puede incrementar la verbosidad sin garantizar correccion.
- Idiomas soportados: no disponibles; no se garantiza cobertura multilingue.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero al derivar del modelo base Qwen3-4B-Base deben respetarse tambien las condiciones de este ultimo.
- Estado experimental: el autor describe el trabajo como "ongoing study" y el informe tecnico aun no se ha publicado; el repositorio tiene un uso muy limitado (43 descargas, 0 likes) y no ha sido validado por la comunidad.
- Uso en produccion desaconsejado sin evaluacion previa: al no existir datos de rendimiento ni de robustez, no es adecuado como modelo de produccion sin una validacion exhaustiva.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kowanietz/Qwen3-4B-RepeatedSFT-LoRA-2e-4
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Base
- Dataset principal: https://huggingface.co/datasets/allenai/Dolci-Think-SFT-7B
- Dataset secundario: https://huggingface.co/datasets/dakopi/dolci_think__train_3200
- John von Neumann Institute for Computing (NIC): https://www.john-von-neumann-institut.de/
- Julich Supercomputing Centre (JSC): https://www.fz-juelich.de/en/jsc
