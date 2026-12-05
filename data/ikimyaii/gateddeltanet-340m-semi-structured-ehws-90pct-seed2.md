# ikimyaii/GatedDeltaNet-340M-semi-structured-EHWS-90pct-seed2

## Resumen

GatedDeltaNet-340M-semi-structured-EHWS-90pct-seed2 es un checkpoint de investigación publicado por el usuario ikimyaii en Hugging Face, consistente en una versión podada al 90 % de dispersión semi-estructurada del modelo base m-a-p/340M-20B-GatedDeltaNet-pure-baseline. No se trata de un modelo entrenado desde cero, sino de un experimento de compresión sobre una arquitectura Gated DeltaNet (familia de modelos con atención lineal y estado recurrente), orientado a estudiar hasta qué punto se puede reducir el coste computacional de las capas lineales manteniendo un comportamiento mínimamente utilizable.

El modelo conserva 399.531.200 parámetros en pesos, con todas las capas lineales internas de los bloques podadas y con embeddings y `lm_head` en denso. La dispersión es semi-estructurada: cada fila de cada capa podada mantiene exactamente el mismo número de pesos no nulos (el 10 % superior), lo que garantiza un equilibrio perfecto de trabajo por fila y lo hace candidato a kernels dispersos por fila. El proceso se realizó con una variante de ADMM en dos fases (EHWS) sobre secuencias de calibración de C4.

Su relevancia es fundamentalmente metodológica: demuestra un pipeline de podado reproducible en 3,61 horas sobre una única A100 de 40 GB, con métricas de perplejidad y de evaluación zero-shot publicadas junto al checkpoint. No es un modelo para producción: la degradación de perplejidad es severa (de 16,42 a 55,81 en WikiText-2) y la precisión media zero-shot cae del 43,73 % al 36,55 %.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gated DeltaNet (atención lineal con estado recurrente y compuerta delta) |
| Parametros totales | 399.531.200 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (entrenado con secuencias de 2.048 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Dispersion | 90 % semi-estructurada en capas lineales (0,9003 medida) |
| Modelo base | m-a-p/340M-20B-GatedDeltaNet-pure-baseline |
| Tamano del repo | 1,6 GB |

## Arquitectura y entrenamiento

La arquitectura subyacente es Gated DeltaNet, un modelo de atención lineal con estado recurrente que sustituye la atención cuadrática por una actualización delta con compuerta. El checkpoint parte del modelo base m-a-p/340M-20B-GatedDeltaNet-pure-baseline y aplica un esquema de podado en dos fases denominado EHWS. La fase 1 es local, de estilo ALPS: poda cada capa al 70 % minimizando el error de reconstrucción ||(W - W0) X||², con matrices de Hessian calculadas sobre secuencias de calibración de C4. La fase 2 es global: aplica ADMM sobre la pérdida de entropía cruzada del modelo completo más destilación de conocimiento, con un paso Z basado en Diag(H), 128 rondas de 32 pasos, learning rate 0,0006, lambda constante de 0,01, beta2 de Adam 0,95 y semilla 2.

Los datos de calibración son las 32.768 secuencias de C4 de 2.048 tokens que usa el código oficial de ELSA, tokenizadas con el tokenizador del propio modelo (fla-hub_hgrn-1.3B-100B), cada una vista una sola vez. El run completo, incluida la evaluación, tardó 3,61 horas en una A100 de 40 GB. La dispersión resultante es semi-estructurada: cada fila de cada una de las 240 capas podadas conserva el mismo número de no nulos, lo que permite un reparto de trabajo perfectamente balanceado por fila. No se documenta en la información disponible si hubo RLHF, DPO ni una fase de preentrenamiento propia más allá del modelo base.

## Capacidades

- Generación de texto autorregresiva propia de un modelo de 340M parámetros con arquitectura de atención lineal.
- Razonamiento y respuesta a preguntas de opción múltiple, aunque con degradación notable respecto al denso (ver benchmarks).
- Capacidad multilingüe: no disponible en la información proporcionada.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.
- Interés principal: servir como artefacto de investigación para estudiar podado semi-estructurado y kernels dispersos por fila en arquitecturas de atención lineal.

## Casos de uso

- Investigación en compresión de modelos: el checkpoint sirve para reproducir y comparar el pipeline EHWS frente a otras técnicas de podado sobre la misma arquitectura y el mismo modelo base, con métricas de perplejidad y zero-shot ya publicadas.
- Estudio de kernels dispersos por fila: al tener todas las filas el mismo número de no nulos en las 240 capas podadas, es un banco de pruebas controlado para medir el rendimiento real de kernels de sparse semi-estructurado frente a densos.
- Análisis de degradación por dispersión: permite trazar curvas de perplejidad frente a nivel de podado (70 % en fase 1, 90 % final) y estudiar qué tareas resisten mejor la compresión.
- Destilación y recuperación: útil como inicialización o como profesor/estudiante en experimentos de recuperación de precisión tras podado agresivo.
- Docencia y divulgación: ejemplo didáctico y reproducible de ADMM aplicado a redes neuronales, con un coste de cómputo de una sola A100 durante menos de cuatro horas.
- Evaluación de robustez de benchmarks: la caída desigual entre tareas (boolq y rte apenas bajan, arc_easy y openbookqa caen mucho) lo convierte en un caso de estudio sobre qué mide cada benchmark.

## Benchmarks y rendimiento

Perplejidad con el protocolo de evaluación de ELSA (WikiText-2 y C4 de test, fp16, una sola ejecución):

| Modelo | WikiText-2 | C4 |
|---|---|---|
| Denso (base) | 16,42 | 19,94 |
| Este modelo (90 % sparse) | 55,81 | 44,95 |

Precisión zero-shot con lm-evaluation-harness:

| Tarea | Denso | Este modelo |
|---|---|---|
| arc_challenge | 0,2645 | 0,1877 |
| arc_easy | 0,6023 | 0,3607 |
| boolq | 0,5985 | 0,5991 |
| hellaswag | 0,3461 | 0,2669 |
| openbookqa | 0,2300 | 0,1200 |
| rte | 0,5162 | 0,5090 |
| winogrande | 0,5036 | 0,5154 |
| Media | 0,4373 | 0,3655 |

Dispersión medida sobre estos pesos: 0,9003. Verificado que las 240 capas podadas tienen el mismo número de no nulos por fila.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: en torno a 0,8 GB solo para pesos (399,5 M de parámetros), más overhead de activaciones y del estado recurrente; el repo ocupa 1,6 GB.
- GPU recomendadas: cualquier GPU con al menos 4-8 GB de VRAM para fp16; una A100 40 GB fue suficiente para el proceso completo de podado y evaluación.
- Cabe holgadamente en GPU de consumo: RTX 3060, RTX 4060, RTX 4090, entre otras.
- Opciones de despliegue: `AutoModelForCausalLM.from_pretrained` con `flash-linear-attention` instalado (`import fla`), tal como indica la model card. El soporte en vLLM, llama.cpp, Ollama o TGI no está documentado en la información disponible y es dudoso dada la arquitectura y el formato disperso.
- Latencia y throughput estimados: no disponibles. El beneficio real de la dispersión depende de kernels que exploten el patrón por fila; sin ellos, el modelo se ejecuta como denso.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad WikiText-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (90 % sparse) | 399,5 M | no disponible | 55,81 | no disponible | Hugging Face |
| m-a-p/340M-20B-GatedDeltaNet-pure-baseline (denso) | ~340 M | no disponible | 16,42 | no disponible | Hugging Face |
| Alternativas de podado semi-estructurado de la misma familia | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de otros checkpoints comparables de la misma familia con los que contrastar parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- Degradación severa de calidad: la perplejidad en WikiText-2 se multiplica por más de 3 (16,42 a 55,81) y la media zero-shot cae casi 7 puntos.
- Caídas muy desiguales por tarea: arc_easy baja de 0,6023 a 0,3607 y openbookqa de 0,2300 a 0,1200, mientras boolq, rte y winogrande se mantienen o mejoran ligeramente; no debe extrapolarse el rendimiento entre tareas.
- Resultados de una sola ejecución y una sola semilla (seed 2): no hay intervalos de confianza ni réplicas.
- Sesgos conocidos: no documentados en la información disponible; al derivar de un modelo base entrenado sobre datos web, es esperable heredar sus sesgos, pero no hay análisis publicado.
- Riesgo de alucinación: elevado por la degradación del modelado del lenguaje; no debe usarse en aplicaciones donde la fidelidad factual sea crítica.
- Restricciones de licencia: la licencia no está disponible, por lo que no puede asumirse uso comercial sin consultar al autor y al modelo base.
- Dependencia de `flash-linear-attention` para cargar el modelo; el soporte en runtimes de inferencia habituales no está garantizado.
- El beneficio de velocidad de la dispersión solo se materializa con kernels específicos; de lo contrario, el coste de inferencia es el de un modelo denso de 400 M.
- No es un modelo para producción: es un artefacto de investigación sobre podado.

## Enlaces

- Hugging Face: https://huggingface.co/ikimyaii/GatedDeltaNet-340M-semi-structured-EHWS-90pct-seed2
- Modelo base: https://huggingface.co/m-a-p/340M-20B-GatedDeltaNet-pure-baseline
- Resultados completos del run (`results.json`): incluido en el repositorio del modelo
- Referencia al código de ELSA (protocolo de evaluación y calibración): mencionado en la model card, sin URL explícita en la información disponible
- Paper o blog del método EHWS: no disponible en la información proporcionada
