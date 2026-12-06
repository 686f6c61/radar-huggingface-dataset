# HIMANSHUKUMARJHA/neurips26-faq-hardened-qwen2.5-7b-grpo

## Resumen

`neurips26-faq-hardened-qwen2.5-7b-grpo` es un adaptador LoRA publicado por HIMANSHUKUMARJHA sobre el modelo base Qwen/Qwen2.5-7B-Instruct. No se trata de un modelo completo, sino de un ajuste fino orientado a una tarea muy concreta: resolver el entorno de evaluacion adaptativa "Hardened FAQ" definido en el dataset `HIMANSHUKUMARJHA/neurips26-faq-hardened-rl-env`, en el contexto de la reproduccion de un articulo para NeurIPS 2026 (track ML Intern Reproductions).

El adaptador se entrena en dos etapas: un calentamiento supervisado (SFT) sobre cinco familias de estimadores estadisticos de muestreo por encuestas y una segunda etapa de aprendizaje por refuerzo online con GRPO, usando un verificador endurecido basado en el score de Winkler, correccion de poblacion finita (WOR+FPC) y puertas de cobertura global y por terciles. El resultado es un modelo especializado en producir respuestas estadisticas calibradas (intervalos de prediccion) para ese entorno, no un asistente generalista.

Su relevancia es acotada pero clara: demuestra que un ajuste LoRA de rango 16 sobre un modelo de 7B puede convertir a un LLM base incapaz de resolver la tarea (0% de rollouts validos) en uno que supera el 66% de validez y bate el baseline clasico WOR+FPC por mas de 1,34x en eficiencia Winkler-ESS, tanto en dominio como en transferencia a presupuestos no vistos. La licencia Apache 2.0 y el formato PEFT lo hacen facilmente reproducible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-7B-Instruct) con adaptador LoRA (r=16, alpha=32) |
| Parametros totales | 7B en el modelo base; adaptador LoRA de rango 16 (numero exacto de parametros del adaptador no disponible) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Qwen2.5-7B-Instruct) |
| Tipos de cuantizacion | no disponible (el repo solo contiene pesos safetensors del adaptador) |
| Idiomas soportados | no disponibles (el modelo base Qwen2.5 soporta multiples idiomas, pero el adaptador esta entrenado solo para la tarea estadistica) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-7B-Instruct, un transformer decoder-only de 7B parametros. El ajuste se realiza con LoRA de rango 16 y alpha 32, lo que mantiene el coste de entrenamiento bajo y permite cargar el adaptador sobre el modelo base sin duplicar los pesos completos. El entrenamiento se ejecuto en Modal con una NVIDIA A100-80GB.

El proceso tiene dos etapas. La primera es un calentamiento SFT de 6 epocas sobre cinco familias de estimadores de muestreo por encuestas: Neyman estratificado con WOR+FPC, regresion ridge SVD con validacion cruzada, variantes de control con matriz hat LOO, GREG con pesos de incertidumbre y ridge con GCV. Solo se usa `/app/data/history.npz`, sin fuga de `hidden_test.npz`. La segunda etapa es GRPO online con 8 pasos, `group_size=8` y objetivo con region de confianza recortada, verificado contra `calib_models.npz` mediante un verificador endurecido que combina el score de Winkler estrictamente propio, WOR+FPC y puertas de cobertura global (>=94%) y por peor tercil (>=89%). Se selecciona el mejor checkpoint. No se mencionan innovaciones como decodificacion especulativa ni atencion lineal.

## Capacidades

- Generacion de respuestas estadisticas calibradas: intervalos de prediccion para estimadores de muestreo por encuestas con correccion de poblacion finita.
- Razonamiento numerico acotado al dominio de la tarea (estimadores Neyman, GREG, ridge, control variates).
- Cumplimiento de restricciones de calibracion: cobertura global >=94% y cobertura del peor tercil >=89% en los rollouts validos.
- Transferencia a presupuestos de muestra no vistos (B en {75,150,300}) con rendimiento cercano al de dominio.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision, audio ni modo thinking.
- Capacidades multilingues: no documentadas para el adaptador; hereda el tokenizador del modelo base pero el ajuste es especifico de la tarea.

## Casos de uso

- Reproduccion de experimentos de NeurIPS: el adaptador sirve como referencia para replicar el entorno "Hardened FAQ" y comparar contra el baseline WOR+FPC con las mismas puertas de cobertura.
- Investigacion en RL para LLMs: permite estudiar el efecto de GRPO online con verificadores estadisticos estrictamente propios sobre un modelo de 7B con LoRA.
- Generacion de intervalos de prediccion en encuestas: para equipos que necesiten estimadores calibrados con cobertura controlada por terciles en dominios tabulares.
- Evaluacion adaptativa: el modelo puede integrarse en pipelines que requieran respuestas con garantias de cobertura minima, no solo precision puntual.
- Transferencia a presupuestos no vistos: util en escenarios donde el tamano de muestra varia entre despliegues y no se puede reentrenar por cada B.
- Docencia y formacion: ejemplo practico de post-entrenamiento en dos etapas (SFT + GRPO) con LoRA sobre un modelo abierto de 7B.
- Baseline para comparativas de metodos de calibracion: sirve como punto de partida medido con Winkler-ESS y cobertura por terciles.

## Benchmarks y rendimiento

| Split | Modelo | Tasa valida (12 rollouts) | Recompensa media endurecida | Recompensa maxima | Winkler-ESS medio (validos) | Cobertura media (validos) | Cobertura peor tercil (validos) |
|---|---|---:|---:|---:|---:|---:|---:|
| Held-out in-domain (7.200 episodios) | Base Qwen2.5-7B-Instruct | 0/12 (0,0%) | 0,0000 | 0,0000 | 0,000x | 0,0000 | 0,0000 |
| Held-out in-domain (7.200 episodios) | SFT+GRPO post-entrenado | 8/12 (66,7%) | 0,3686 | 0,5883 | 1,405x | 0,9538 | 0,9413 |
| OOD unseen-budget (3.600 episodios) | Base Qwen2.5-7B-Instruct | 0/12 (0,0%) | 0,0000 | 0,0000 | 0,000x | 0,0000 | 0,0000 |
| OOD unseen-budget (3.600 episodios) | SFT+GRPO post-entrenado | 8/12 (66,7%) | 0,3237 | 0,5271 | 1,349x | 0,9546 | 0,9313 |

Todos los rollouts validos superan las puertas de cobertura global (>=94%) y peor tercil (>=89%) y baten a WOR+FPC por mas de 1,34x en Winkler-ESS en ambos splits. No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- El adaptador pesa 0,3 GB; el modelo base Qwen2.5-7B-Instruct requiere cargarse aparte.
- VRAM estimada para inferencia en fp16/bf16: ~14-16 GB para el modelo base de 7B mas overhead del adaptador.
- En cuantizacion de 4 bits (no documentada para este adaptador, pero aplicable al base): ~5-6 GB de VRAM.
- GPU recomendadas: A100-80GB (usada en entrenamiento), H100, L40S; en consumer, RTX 4090 (24 GB) o RTX 3090 (24 GB) en fp16.
- Cabe en GPU consumer de 24 GB en fp16; en 16 GB requiere cuantizacion del modelo base.
- Opciones de despliegue: transformers + peft (documentado en la model card), vLLM y TGI con soporte de adaptadores LoRA, llama.cpp/Ollama solo si se fusiona el adaptador y se convierte a GGUF (no documentado).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| neurips26-faq-hardened-qwen2.5-7b-grpo | 7B + LoRA r=16 | no disponible | Post-entrenamiento SFT+GRPO para entorno estadistico | apache-2.0 | Hugging Face (0 descargas) |
| Qwen2.5-7B-Instruct (base) | 7B | no disponible en la informacion | Asistente generalista | apache-2.0 | Hugging Face (ampliamente usado) |
| Baseline WOR+FPC | no es un LLM | no aplica | Estimador clasico de muestreo | no aplica | Implementacion de referencia |

La comparativa con otros adaptadores o modelos especializados en calibracion estadistica no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador esta entrenado exclusivamente para el entorno "Hardened FAQ"; fuera de esa tarea su comportamiento no esta caracterizado.
- La tasa de validez es del 66,7%: un tercio de los rollouts no supera el verificador, por lo que en produccion habria que filtrar respuestas invalidas.
- Riesgo de alucinacion en contextos fuera de dominio, ya que el modelo base no se ha reentrenado en conocimiento general.
- No hay datos sobre sesgos; al heredar Qwen2.5-7B-Instruct, arrastra los sesgos del modelo base.
- Idiomas: no documentados para el adaptador; el entrenamiento parece centrado en la tarea, no en cobertura linguistica.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen2.5-7B-Instruct tiene sus propios terminos que deben respetarse.
- El repositorio tiene 0 descargas y 0 likes, y la model card incluye un placeholder de "participant takeaway" sin completar; la madurez y validacion externa son limitadas.
- No se documenta cuantizacion oficial ni conversion a GGUF; el despliegue en llama.cpp/Ollama requiere pasos adicionales no soportados por el autor.
- El contexto maximo efectivo no esta especificado; no asumir la ventana del modelo base sin verificar.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/HIMANSHUKUMARJHA/neurips26-faq-hardened-qwen2.5-7b-grpo
- Dataset del entorno RL: https://huggingface.co/datasets/HIMANSHUKUMARJHA/neurips26-faq-hardened-rl-env
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Paper, blog o repositorio adicional: no disponible en la informacion proporcionada.
