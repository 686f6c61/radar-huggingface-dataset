# dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-pm2-pmx16-sr2

## Resumen
Este modelo, identificado como `semsimula-ladder-live-code-d384-l2-none-norc-pm2-pmx16-sr2` (abreviado PM2-CODE en la documentación del autor), es un modelo de lenguaje experimental de tipo *conservative language model* (no transformer) desarrollado por el usuario de Hugging Face `dimitarpg13` dentro de la colección SemSimula Generation 3. Forma parte de un estudio pre-registrado de ablación de mecanismos ("ladder study") que compara dinámicas de primer y segundo orden mediante pares de modelos entrenados de forma idéntica con presupuesto de tokens emparejado. El modelo se ha entrenado sobre Python del dataset `codeparrot/codeparrot-clean` con 315,392,000 tokens (19,250 pasos × batch de 32 secuencias de 512 tokens), y su propósito principal es evaluar si una arquitectura conservativa basada en mecánica lagrangiana con pozos de modos de Poisson (Poisson-mode wells, PM2) mejora la perplejidad frente a su gemelo sin pozos y frente a su pareja de primer orden.

La relevancia de este modelo no radica en su uso en producción, sino en el debate técnico sobre arquitecturas alternativas al transformer: el modelo emplea un núcleo conservativo con dinámica de segundo orden (velocidad e inercia), un potencial escalar anisótropo gaussiano, métrica de Jacobi y geometría riemanniana, sin bloques de atención. Los resultados del estudio indican que, en Python, los dos pozos de modos de Poisson reducen la perplejidad de validación un 4,7 % frente al modelo sin pozos (5,71 frente a 6,00), aunque su gemelo de primer orden con la misma configuración (FO-b-PM2-CODE) obtiene 5,62 (−1,6 % respecto a este). El contexto de entrenamiento es de bloques de 512 tokens y el modelo solo declara soporte de inglés (`en`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conservative language model (no transformer), sin bloques de atencion; nucleo con potencial escalar aniso­tropo gaussiano, dinamica de segundo orden, metricas riemannianas (Jacobian metric) y geodesicas, integracion tipo BAOAB/cfc, con 2 pozos de modos de Poisson (PM2, PMX16) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (longitud de bloque usada en entrenamiento y evaluacion); no se declara soporte de contexto mayor |
| Tipos de cuantizacion | no disponible (el repo pesa 0,3 GB en formato PyTorch) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | PyTorch (libreria `pytorch`); repo de 0,3 GB |

## Arquitectura y entrenamiento
La arquitectura es una implementacion del núcleo conservativo de *Semantic Simulation* (SemSimula), etiquetada como `non-transformer` y `no-attention-block`. En lugar de atención por self-attention y capas feed-forward estandar, el modelo utiliza un formalismo físico de mecánica lagrangiana y modelos basados en energía (EBM): un potencial escalar anisótropo gaussiano, una métrica de Jacobi en el espacio de estados y trayectorias de tipo geodésica riemanniana. La dinámica es de segundo orden (con velocidad e inercia, integrada con esquemas BAOAB y cfc), y esta configuración concreta añade dos pozos de modos de Poisson (`pm2`, `pmx16`) que actúan como registro de modos (`poisson-mode-registers`) en un espacio de Fock. El repositorio incluye la etiqueta `fully-conservative`, indicando conservación completa del núcleo.

El entrenamiento se realizó sobre el conjunto `codeparrot/codeparrot-clean-train` (Python) durante exactamente 315,392,000 tokens (19,250 pasos × 32 × 512) en una única sesión, con un horario WSD (warmup-stable-decay) a lo largo de 16,250 pasos seguido de 3,000 pasos a la tasa de aprendizaje mínima. La evaluación se hace sobre los primeros 2M tokens de los ficheros de validación de CodeParrot (split a nivel de fichero para evitar solapamiento). El diseño es un estudio de ablación pre-registrado en el que cuatro modelos de código (segundo orden con y sin pozos, primer orden con y sin pozos) parten del paso 0 con semilla 0 y sobre los mismos lotes, de modo que las evaluaciones están emparejadas por paso. No se documentan en la información disponible uso de RLHF, DPO ni ajuste por instrucciones.

## Capacidades
- Generacion de texto en ingles, orientada especificamente a texto de codigo Python por el corpus de entrenamiento.
- Modelado de lenguaje autorregresivo con contexto de 512 tokens; no se documenta soporte de contexto mas largo.
- Capacidad de generacion de codigo Python a nivel de continuacion de patrones, aunque el objetivo declarado del modelo es la investigacion de arquitecturas y no la asistencia de codigo de produccion.
- No se documenta soporte de tool calling, function calling ni uso como agente.
- No se documenta razonamiento multi-paso explicito, modo *thinking* ni capacidades de vision o audio.
- Multilingue: no; solo se declara ingles (`en`).
- Capacidades especiales derivadas de la arquitectura: simulacion conservativa con modos de Poisson, integracion BAOAB/cfc y metricas riemannianas, con fines de investigacion en modelos basados en energia y mecanica lagrangiana.

## Casos de uso
- Estudio academico de arquitecturas alternativas al transformer: el modelo sirve como objeto experimental para comparar dinámicas de primer y segundo orden y el efecto de pozos de modos de Poisson, gracias a que su pareja de primer orden (FO-b-PM2-CODE) y su gemelo sin pozos (SO-CODE) comparten datos, semilla y horario.
- Reproduccion de la "ladder" pre-registrada de SemSimula: investigadores pueden reentrenar o evaluar la configuracion sobre CodeParrot con el mismo presupuesto (315M tokens) para validar la conclusión del autor (los pozos mejoran la perplejidad un 4,7 % en código).
- Investigacion en modelos basados en energia y fisica: sirve de referencia para implementar un núcleo conservativo con potencial anisótropo gaussiano y metrica de Jacobi, integrable con esquemas BAOAB/cfc.
- Experimentos de lenguaje sobre código Python en contextos pequeños: con bloques de 512 tokens, es adecuado para tareas de continuacion de fragmentos de codigo cortos y de evaluación de perplejidad sobre corpus de código.
- Base para ablaciones de escalado de pozos: el autor sugiere comparar PM2 con configuraciones de 16 pozos (PMX-K16) en presupuestos de 2,13B tokens sobre OpenWebText, y este modelo sirve de punto de partida para replicar el analisis en código.
- Comparacion de metodos de integracion y metrica en modelos conservativos: al usar geometría riemanniana y geodesicas de Jacobi, permite medir el impacto de la geometría en la modelización de lenguaje.

## Benchmarks y rendimiento
El autor declara un único resultado verificado por terceros = no (`verified: false`) sobre el conjunto de validación de CodeParrot clean (Python), primeros 2M tokens:

| Metrica | Valor | Detalle |
|---|---|---|
| Perplejidad de validacion (bloque 512, convergida) | 5.7113 | Media de las tres evaluaciones ultimas de 500 pasos a bloque 512 (pasos 18.000, 18.500 y 19.000: 5,60, 5,73 y 5,80). Mejor 5,60 en el paso 18.000 |

Contexto comparativo declarado por el autor en la model card (todos emparejados por paso y presupuesto de tokens):

| Modelo | Corrida | Perplejidad | Nota |
|---|---|---|
| PM2-CODE (este modelo) | Python, 2 pozos, segundo orden | 5,71 | Mejor que SO-CODE (−4,7 %) |
| FO-b-PM2-CODE | Python, 2 pozos, primer orden | 5,62 | Primer orden adelanta 1,6 % |
| SO-CODE | Python, sin pozos, segundo orden | 6,00 | Referencia sin pozos |
| FO-b-CODE | Python, sin pozos, primer orden | 6,55 | Primer orden +9,2 % peor |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio pesa 0,3 GB en formato PyTorch, por lo que la inferencia en precisión nativa debería caber en GPUs de consumo con 8-16 GB, aunque no se declara el número exacto de parámetros.
- GPU recomendadas: no disponible; al no haber métricas de rendimiento ni número de parámetros, no se pueden indicar GPUs objetivo (A100, H100, RTX 4090, etc.).
- Cabida en GPU de consumo: probable por el tamaño del repositorio (0,3 GB), pero no confirmada en la documentación.
- Opciones de despliegue: la librería declarada es `pytorch`; no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI. La etiqueta `pipeline_tag: text-generation` sugiere compatibilidad con el pipeline de transformers, pero no está confirmada.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Arquitectura | Contexto | Perplejidad en codigo (validacion) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PM2-CODE (este) | Conservativa, segundo orden, 2 pozos | 512 | 5,71 | CC-BY-4.0 | Hugging Face, pytorch |
| FO-b-PM2-CODE | Conservativa, primer orden, 2 pozos | 512 | 5,62 | CC-BY-4.0 | Hugging Face (enlace en model card) |
| SO-CODE | Conservativa, segundo orden, sin pozos | 512 | 6,00 | CC-BY-4.0 | Hugging Face (enlace en model card) |
| FO-b-CODE | Conservativa, primer orden, sin pozos | 512 | 6,55 | CC-BY-4.0 | Hugging Face (enlace en model card) |

No se dispone de comparación con modelos transformer estándar (GPT-2, Pythia, SmolLM, etc.) en la información proporcionada; la comparativa anterior es la que el autor declara en la model card.

## Limitaciones y advertencias
- Modelo de investigación: las etiquetas `research`, `mechanism-ablation` y `ladder-study` indican que su propósito es experimental, no de producción.
- Perplejidad de validación declarada por el autor no verificada (`verified: false`); no hay evaluación independiente.
- Solo inglés; el corpus es Python de CodeParrot, por lo que el comportamiento fuera de código o en otros lenguajes es incierto.
- Contexto máximo limitado a 512 tokens; no apto para tareas que requieran ventanas largas.
- Riesgo de alucinación y generación incoherente: al ser un modelo pequeño (repo de 0,3 GB) y con perplejidad relativamente alta, no se recomienda para generación de código en producción ni para asistencia sin revisión humana.
- No documenta soporte de tool calling, agentes ni seguridad de instrucciones; no hay mecanismos de alineación tipo RLHF/DPO declarados.
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero no se ofrecen garantías ni condiciones de uso responsable más allá de la licencia.
- Los datos de la model card afirman ventajas comparativas frente a otros modelos del mismo autor; conviene tratarlas como resultados del estudio pre-registrado y no como benchmarks independientes.
- No se documentan sesgos conocidos ni análisis de seguridad en la información disponible.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-pm2-pmx16-sr2
- Colección First-vs-Second-Order (Gen 3): https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-first-vs-second-order-6ad7681596d9a670c268b524
- Gemelo de primer orden (FO-b-PM2-CODE): https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-pm2-pmx16-sr2-fob
- Gemelo sin pozos (SO-CODE): https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-sr2
- Gemelo sin pozos de primer orden (FO-b-CODE): https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-sr2-fob
- Modelo equivalente en OpenWebText (PM2-PMX16): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-pm2-pmx16-sr2
- Dataset de entrenamiento: https://huggingface.co/datasets/codeparrot/codeparrot-clean-train
- Dataset de validación: https://huggingface.co/datasets/codeparrot/codeparrot-clean-valid
