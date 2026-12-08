# At1uri/discrete-diffusion-sedd-vault

## Resumen

`At1uri/discrete-diffusion-sedd-vault` no es un modelo de lenguaje entrenado, sino un repositorio de investigacion publicado en Hugging Face que contiene implementaciones de referencia en Python de los algoritmos fundamentales de la difusion discreta basada en entropia de score (Score Entropy Discrete Diffusion, SEDD). El autor, Ramprasad Atluri (usuario `At1uri`), lo presenta como un "vault" criptografico de investigacion con un manifiesto de integridad SHA-256, orientado a quien quiera reproducir o auditar los componentes matematicos de este paradigma generativo.

El contenido cubre tres piezas teoricas: las matrices de tasas de transicion de cadenas de Markov en tiempo continuo (CTMC) y su exponencial matricial segun la ecuacion de Kolmogorov hacia adelante, la divergencia de Bregman de entropia de score concreto (formulacion de Lou et al., ICML 2024) y un muestreador inverso de tipo Tweedie tau-leaping para desenmascarar tokens. Incluye ademas una suite de verificacion (`benchmarks/eval_discrete_diffusion.py`) que comprueba numericamente estas propiedades.

Es relevante ahora porque la difusion discreta se ha consolidado como alternativa a la generacion autorregresiva para texto, y este repositorio expone el codigo didactico de sus primitivas matematicas. No obstante, conviene subrayar que no contiene pesos de modelo, no tiene pipeline asociado y no publica resultados de generacion de texto: es material de investigacion y referencia, no un modelo desplegable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica: repositorio de algoritmos de difusion discreta (CTMC, SEDD, muestreador tau-leaping), no un modelo neuronal con pesos |
| Parametros totales | No disponible (no hay pesos de modelo) |
| Parametros activos | No aplica |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (no hay pesos que cuantizar) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | No disponible (el contenido son ficheros `.py` y un `MANIFEST.json` con hashes SHA-256) |

## Arquitectura y entrenamiento

El repositorio implementa los fundamentos matematicos de la difusion discreta en lugar de una red entrenada. El modulo `ctmc_transitions.py` define matrices de tasas de transicion (absorbentes y uniformes) y resuelve la exponencial matricial que da la probabilidad de transicion `P_{t|0} = exp(integral de Q_s ds)` conforme a la ecuacion de Kolmogorov hacia adelante, con la restriccion de que cada fila del generador `Q_t` suma cero. El modulo `score_entropy.py` implementa la divergencia de Bregman de entropia de score concreto usando el generador convexo `phi(s) = s log s - s`, junto con la perdida de entropia de score con denoising (DSE), que es estrictamente no negativa y se anula cuando las ratios aprendidas coinciden con las verdaderas.

El modulo `tau_leaping_sampler.py` contiene el nucleo de desenmascaramiento inverso basado en Tweedie tau-leaping sobre la CTMC inversa, que es el mecanismo de muestreo que permite ir de ruido discreto a secuencia de tokens. No hay informacion sobre datos de entrenamiento, numero de tokens, RLHF/DPO ni innovaciones de inferencia a nivel de modelo, porque el repositorio no entrena ningun modelo: solo proporciona las primitivas y una suite de verificacion (`eval_discrete_diffusion.py`) que valida numericamente la exponencial de Kolmogorov, la divergencia de Bregman y el desenmascaramiento.

## Capacidades

- Implementacion de referencia de la exponencial matricial de Kolmogorov para CTMC sobre un vocabulario discreto.
- Calculo de la divergencia de Bregman de entropia de score concreto (SEDD) y de la perdida DSE.
- Muestreo inverso mediante Tweedie tau-leaping para desenmascarar tokens en difusion discreta.
- Suite de verificacion ejecutable por linea de comandos (`python benchmarks/eval_discrete_diffusion.py`) que comprueba las propiedades matematicas.
- Manifiesto de integridad criptografica SHA-256 (`MANIFEST.json`) para auditar los ficheros.
- No incluye capacidades de generacion de texto, razonamiento, codigo, vision, tool calling, agentes ni multilingues, al no contener un modelo entrenado.
- No dispone de modo thinking ni de ninguna capacidad de inferencia de extremo a extremo.

## Casos de uso

- Reproduccion de investigacion en difusion discreta: un investigador puede clonar el repositorio y ejecutar la suite de verificacion para validar sus propias implementaciones de SEDD contra una referencia con hashes SHA-256.
- Docencia de procesos generativos discretos: los modulos de CTMC y de divergencia de Bregman sirven como material didactico para explicar la ecuacion de Kolmogorov y la entropia de score concreto en un curso de posgrado.
- Auditoria de integridad: el `MANIFEST.json` permite verificar que los ficheros no han sido alterados, util en entornos de revision por pares o de cadena de custodia de codigo cientifico.
- Base para implementar un modelo SEDD propio: los componentes de perdida DSE y de muestreador tau-leaping se pueden integrar en un pipeline de entrenamiento de difusion discreta sobre texto.
- Prototipado de muestreadores alternativos: el nucleo de tau-leaping sirve de punto de partida para experimentar con variantes de desenmascaramiento y comparar su comportamiento numerico.
- Verificacion de correccion numerica en produccion cientifica: los tests permiten detectar errores en la exponencial matricial o en la divergencia antes de escalar a entrenamientos costosos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio incluye una suite de verificacion (`eval_discrete_diffusion.py`) que comprueba propiedades matematicas, pero no reporta metricas de generacion como MMLU, HumanEval o GSM8K, ni comparaciones con modelos de lenguaje.

## Requisitos de hardware

- No requiere GPU: es codigo Python de algebra lineal y verificacion numerica, ejecutable en CPU.
- Dependencias tipicas de Python cientifico (NumPy y similares) segun los modulos de algebra matricial; no se detallan en la informacion disponible.
- No aplica VRAM de inferencia, ya que no hay pesos de modelo.
- No aplica despliegue con vLLM, llama.cpp, Ollama o TGI, al no existir un modelo servible.
- Latencia y throughput no disponibles; dependen del tamano del vocabulario y de la matriz de transicion en cada experimento.

## Comparativa con modelos similares

| Repositorio / modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `At1uri/discrete-diffusion-sedd-vault` | Repositorio de algoritmos (sin pesos) | No aplica | No disponible | MIT | Hugging Face, 0 descargas |
| Modelos SEDD de referencia (Lou et al., ICML 2024) | Modelo de difusion discreta entrenado | No disponible en la informacion proporcionada | No disponible | No disponible | No disponible en la informacion proporcionada |
| MDLM (difusion de lenguaje enmascarado) | Modelo de difusion discreta entrenado | No disponible en la informacion proporcionada | No disponible | No disponible | No disponible en la informacion proporcionada |

La comparacion directa no es posible porque el repositorio no publica pesos ni metricas de generacion; los modelos SEDD y MDLM de referencia son trabajos externos citados conceptualmente y sus datos no estan incluidos en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no responde a prompts y no tiene pesos ni pipeline asociado.
- Las capacidades de razonamiento, codigo, matematicas, vision y tool calling no estan disponibles en este repositorio.
- Los datos de rendimiento, contexto e idiomas no estan publicados; cualquier uso que asuma esas capacidades seria incorrecto.
- La licencia MIT permite uso comercial del codigo, pero el autor no ofrece garantias sobre correccion numerica ni sobre idoneidad para produccion.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, lo que sugiere escasa validacion externa; conviene auditar el codigo antes de integrarlo.
- El contenido de la model card incluye formulas matematicas y una estructura de "vault" criptografico; debe tratarse como material de referencia, no como instrucciones operativas.
- No se especifican dependencias, versiones de Python ni entorno de ejecucion, lo que puede dificultar la reproducibilidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/At1uri/discrete-diffusion-sedd-vault
- Paper de referencia citado en la model card: Lou et al., "Discrete Diffusion Modeling by Estimating the Ratios of the Data Distribution", ICML 2024 (enlace no incluido en la informacion proporcionada)
- No se han encontrado en la busqueda web otros enlaces (papers, blogs, repos, demos) asociados a este repositorio.
