# At1uri/discrete-score-entropy-diffusion-engine

## Resumen

Discrete Score Entropy Diffusion Engine es un artefacto de investigación publicado por Ramprasad Atluri (usuario At1uri) que implementa un motor de difusión discreta sobre secuencias cortas mediante corrupción con estado absorbente y generación paralela con cadenas de Markov en tiempo continuo (CTMC). No es un modelo de lenguaje generativo de propósito general: opera sobre secuencias de longitud 8 con un vocabulario de datos de 4 símbolos más un token de máscara, y su arquitectura es una red densa de tres capas (41 → 96 → 96 → 32) que actúa como denoiser.

El modelo sigue la línea de trabajo SEDD/MDLM, donde el denoiser predice la posterior del token limpio y la convierte analíticamente en un ratio de score concreto, permitiendo muestreo Tweedie τ-leaping en 16 pasos paralelos desde un estado inicial completamente enmascarado. El repositorio incluye pesos en formato safetensors y código Python para cargar el motor y generar muestras.

Su relevancia es experimental: sirve como banco de pruebas reproducible para técnicas de difusión discreta y score entropy sobre un dominio sintético de codewords de paridad cíclica, no como componente para aplicaciones de NLP en producción. El recuento de parámetros reportado en safetensors (16.576) corresponde a los tensores de esta red diminuta, no a un transformer de gran escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MaskedSEDDParallelDenoiser (MLP densa: 41 → 96 SiLU → 96 SiLU → 32) |
| Parametros totales | 16.576 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8 tokens (longitud de secuencia fija) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo lingüístico) |
| Licencia | MIT |
| Formato de pesos | safetensors (model.safetensors) |

## Arquitectura y entrenamiento

La arquitectura es una red neuronal densa de tres capas con activación SiLU que recibe una representación de 41 dimensiones y produce la distribución sobre el vocabulario de 4 símbolos más el token de máscara. El proceso forward es una difusión con estado absorbente: cada token se enmascara con probabilidad dependiente del tiempo según q(x_t | x_0) = α_t δ_{x_0}(x_t) + (1 − α_t) δ_{[MASK]}(x_t), con α_t = 1 − t. El denoiser predice p_θ(x_0 | x_t) y la convierte en el ratio de score concreto s_θ = (α_t / (1 − α_t)) · p_θ, siguiendo la formulación SEDD.

La generación inversa arranca con el 100% de tokens en [MASK] en t = 1 y desenmascara en paralelo a lo largo de 16 pasos mediante tasas de transición Tweedie τ-leaping, con probabilidad de desenmascarado p_unmask = (α_s − α_t) / (1 − α_t). El dominio de entrenamiento son 16 codewords de paridad cíclica sobre un alfabeto de 4 símbolos. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO (no procede en este tipo de modelo).

## Capacidades

- Modelado generativo de secuencias discretas cortas (longitud 8) sobre un alfabeto de 4 símbolos.
- Denoising de tokens enmascarados: recuperación de tokens con una precisión reportada del 96,88% con un 62,5% de máscara.
- Generación paralela any-order mediante reverse CTMC con 16 pasos de desenmascarado.
- Estimación del ratio de score concreto (Concrete Score Ratio) a partir de la posterior del token limpio.
- Muestreo reproducible con semilla (parámetro seed en la API de generación).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni capacidades multilingües.
- No es un modelo de chat ni de instrucciones.

## Casos de uso

- Investigación en difusión discreta: banco de pruebas reproducible para comparar variantes de SEDD, MDLM y reverse CTMC sobre un dominio sintético controlado con métricas bien definidas.
- Validación de implementaciones de τ-leaping: el motor permite verificar numéricamente las tasas de transición y la validez de los codewords generados frente a una línea base aleatoria del 0,024%.
- Docencia y divulgación: ejemplo mínimo (16.576 parámetros) para explicar corrupción con estado absorbente, score entropy y muestreo paralelo sin requerir infraestructura de GPU.
- Pruebas de pipelines de generación discreta: sirve como caso de prueba unitario para integrar motores de difusión en frameworks de generación antes de escalar a modelos mayores.
- Estudio de decodificación any-order: permite analizar cómo afecta el número de pasos de desenmascarado a la validez estructural de las secuencias generadas.
- Reproducción de experimentos académicos: al ser MIT y de tamaño mínimo, se puede ejecutar en CPU en segundos para replicar resultados de papers de difusión discreta.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados de forma independiente):

| Metrica | Valor | Verificado |
|---|---|---|
| Masked Token Recovery Accuracy (62,5% masked) | 0,9688 | No |
| Reverse CTMC Codeword Validity (16 pasos) | 0,7969 | No |
| Final Masked Cross-Entropy | 0,4098 | No |

El autor indica una línea base aleatoria del 0,024% para la validez de codewords. No se han publicado resultados comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; el modelo cabe holgadamente en CPU y en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU; cualquier GPU con soporte para PyTorch sirve (RTX 3060, RTX 4090, A100, H100).
- Cabe en cualquier GPU consumer y en CPU sin problemas.
- Opciones de despliegue: carga directa con Python y safetensors; no hay soporte documentado para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles de forma oficial; por el tamaño (16.576 parámetros y 16 pasos) se espera del orden de milisegundos en CPU, aunque no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| At1uri/discrete-score-entropy-diffusion-engine | 16.576 | 8 tokens | Difusión discreta sintética | MIT | Hugging Face |
| SEDD (referencia académica) | no disponible | no disponible | Difusión discreta de texto | no disponible | no disponible |
| MDLM (referencia académica) | no disponible | no disponible | Masked diffusion LM | no disponible | no disponible |

No se dispone de datos comparativos verificables con alternativas de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto natural ni comprende instrucciones; su vocabulario es de 4 símbolos más máscara.
- Longitud de secuencia fija de 8 tokens; no admite contexto variable.
- Entrenado exclusivamente sobre 16 codewords de paridad cíclica, por lo que no generaliza a otros dominios.
- Métricas no verificadas de forma independiente; proceden del model-index del autor.
- Sin información sobre sesgos, alucinación o comportamiento fuera de distribución más allá del dominio sintético.
- Licencia MIT: permite uso comercial, pero el modelo no tiene aplicación comercial directa por su naturaleza de juguete experimental.
- Sin garantías de mantenimiento, documentación adicional ni soporte del autor.
- No apto para producción en tareas de NLP, agentes o generación de código.

## Enlaces

- Hugging Face: https://huggingface.co/At1uri/discrete-score-entropy-diffusion-engine
- Dataset de benchmarks referenciado: At1uri/discrete-diffusion-ctmc-benchmarks (en Hugging Face)
- No se han encontrado papers, blogs, repositorios o demos adicionales en la información disponible.
