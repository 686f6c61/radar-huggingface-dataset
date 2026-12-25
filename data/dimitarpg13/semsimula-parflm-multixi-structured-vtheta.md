# dimitarpg13/semsimula-parflm-multixi-structured-vtheta

## Resumen

semsimula-parflm-multixi-structured-vtheta es un modelo de lenguaje experimental de tipo "conservative language model" (PARFLM, *Physics-Aware Riemannian Force Language Model*) desarrollado por el usuario dimitarpg13 dentro del marco Semantic Simulation. No utiliza el mecanismo de atención de los transformers: modela la evolución de los estados ocultos como un sistema dinámico lagrangiano con fuerzas conservativas, integrado numéricamente mediante pasos de Störmer-Verlet amortiguados.

La variante "structured vtheta" sustituye el potencial escalar MLP (`V_theta`) por una mezcla de 8 pozos cuadráticos diagonales (SQ3, *Mixture of Quadratic Wells*), manteniendo el potencial de pares `V_phi` basado en MLP. El resultado es una arquitectura con 17.335.568 parámetros totales, una dimensión oculta de 256, 8 capas y 4 canales Xi, entrenada sobre el dataset TinyStories en inglés. Su principal atractivo es la interpretabilidad: los 8 centros atractores semánticos son legibles directamente de los parámetros, sin necesidad de extracción mediante descenso de gradiente.

El modelo está orientado a investigación, no a producción: su licencia CC-BY-4.0 permite uso comercial con atribución, pero el entrenamiento se limita a TinyStories, un corpus de cuentos infantiles sintéticos. Con 128 descargas y un repositorio de 0,2 GB, es una pieza académica para explorar alternativas no-transformers a la generación de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | PARFLM (Physics-Aware Riemannian Force Language Model), no-transformer, sin atención; sistema dinámico lagrangiano integrado con pasos de Störmer-Verlet amortiguados |
| Parametros totales | 17.335.568 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no especificada en la model card) |
| Tipos de cuantizacion | No disponible (solo se distribuyen pesos en PyTorch; no se mencionan cuantizaciones GGUF, int8 ni similares) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | PyTorch (librería `pytorch`; no se indica safetensors ni GGUF) |

## Arquitectura y entrenamiento

El modelo procesa la secuencia de tokens pasando por un embedding con codificación posicional y, a continuación, ejecuta 8 pasos de integración (L=8) en los que el estado oculto `h` evoluciona bajo la acción de dos fuerzas: una fuerza escalar `f_theta = -grad_h V_theta` y una fuerza de pares `f_phi = -grad_h V_phi`. Antes de calcular las fuerzas se derivan 4 canales `xi` mediante medias móviles exponenciales causales (K-EMA, K_xi=4) con distintos factores de decaimiento. El potencial escalar `V_theta` es una mezcla de 8 pozos cuadráticos diagonales (`V = -tau * logsumexp_k(-E_k/tau + log pi_k)` con tau=1.0), lo que permite obtener gradientes analíticos en forma cerrada y elimina el grafo de segundo orden para esa componente. El potencial de pares `V_phi` es un MLP competitivo estructural con capa oculta de 128 unidades, enrutamiento disperso top-k con k=8 vecinos y selección Gumbel-softmax (tau inicial 1.0, mínimo 0.3). La integración usa un paso de Störmer-Verlet amortiguado con gamma=0.30 y una masa modelada mediante una tabla frozen de logfrecuencia de *surprisal*, seguida de LayerNorm. Los logits se obtienen mediante embeddings atados (`h @ E^T`).

La regularización incluye `lambda_V=0.01`, checkpoint por capa, LayerNorm antes del cálculo de distancias y escala de `V_phi` por capa. La model card destaca que el potencial de pares `V_phi` absorbe casi toda la estructura no lineal que los pozos cuadráticos no pueden expresar, de modo que `V_theta` colapsa a un campo de sesgo casi plano (media 0.02, rango 31.4 frente a 644.9 del SPLM original). No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo RLHF o DPO; el único dataset declarado es `roneneldan/TinyStories`.

## Capacidades

- Generación de texto autorregresiva en inglés.
- Modelado de lenguaje con evaluación de perplejidad sobre TinyStories.
- Interpretabilidad estructural: los 8 centros atractores semánticos `mu_k(xi)` son directamente legibles de los parámetros del modelo, sin extracción mediante descenso de gradiente.
- Gradientes analíticos para `V_theta`, aproximadamente 2 veces más rápidos que el cálculo por autograd del baseline MLP.
- Enrutamiento disperso top-k (k=8) en el potencial de pares.
- Integración dinámica lagrangiana mediante Störmer-Verlet amortiguado.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: solo inglés.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Investigación en alternativas no-transformers: el modelo sirve como banco de pruebas para estudiar si los sistemas dinámicos conservativos pueden competir con transformers en modelado de lenguaje, con una brecha de solo 0,17 PPL respecto al baseline MLP.
- Estudio de interpretabilidad mecanicista: al exponer 8 centros atractores legibles directamente desde los pesos, permite analizar qué regiones del espacio oculto actúan como atractores semánticos sin técnicas de extracción costosas.
- Generación de cuentos infantiles sintéticos: entrenado sobre TinyStories, puede generar narrativas cortas en inglés con vocabulario y estructuras simples, adecuadas para experimentos de control de calidad de datos sintéticos.
- Prototipado de modelos físicamente informados: la combinación de potencial escalar y potencial de pares con integración de Störmer-Verlet sirve para validar metodologías de entrenamiento con gradientes analíticos en sistemas de energía.
- Benchmarking de eficiencia computacional: la eliminación del grafo de segundo orden para `V_theta` y el enrutamiento disperso permiten comparar latencia y memoria frente a baselines con autograd completo.
- Educación y divulgación: el modelo ilustra de forma concreta cómo se construye un lenguaje basado en fuerzas conservativas y geometría riemanniana, útil para cursos de aprendizaje automático avanzado.
- Evaluación de la regularización de pozos cuadráticos: permite medir cuánto del rendimiento proviene de `V_phi` frente a `V_theta`, informando decisiones de diseño en arquitecturas de energía.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (no verificados):

| Modelo | Dataset | Métrica | Valor |
|---|---|---|---|
| semsimula-parflm-multixi-structured-vtheta | TinyStories (validation) | Validation Perplexity (SQ3 K=8) | 12.27 |
| semsimula-parflm-multixi (baseline MLP) | TinyStories (validation) | Validation Perplexity | 12.10 |

La diferencia es de 0,17 PPL (0,6 % de exceso de entropía cruzada) a favor del baseline MLP. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con 17,3 millones de parámetros, los pesos en FP32 ocupan aproximadamente 69 MB, y el repositorio completo ocupa 0,2 GB; la memoria adicional depende de la longitud de secuencia y del grafo de `V_phi`.
- GPU recomendadas: no especificadas. Por tamaño, cabe en cualquier GPU consumer moderna (RTX 3060, RTX 4090) e incluso en CPU para secuencias cortas.
- Cabe en consumer GPU: sí, con gran margen, dado el tamaño reducido del modelo.
- Opciones de despliegue: solo PyTorch (`library_name: pytorch`). No se mencionan vLLM, llama.cpp, Ollama ni TGI, y no se distribuyen pesos en GGUF.
- Latencia y throughput estimados: no disponibles. La model card indica únicamente que el cálculo de fuerza de `V_theta` es aproximadamente 2 veces más rápido que en el baseline MLP gracias al gradiente analítico.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | PPL (TinyStories val) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| semsimula-parflm-multixi-structured-vtheta | 17.335.568 | No disponible | 12.27 | CC-BY-4.0 | Hugging Face (dimitarpg13) |
| semsimula-parflm-multixi (baseline MLP) | No disponible | No disponible | 12.10 | No disponible en la información | Hugging Face (dimitarpg13) |
| SPLM (referencia citada en la model card) | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes para comparar con modelos de la misma categoría fuera de la familia SPLM/PARFLM.

## Limitaciones y advertencias

- Entrenado exclusivamente sobre TinyStories: el vocabulario y las estructuras sintácticas están limitados a cuentos infantiles en inglés; no se espera generalización a dominios técnicos, código o conversación.
- Solo inglés: no hay soporte multilingüe declarado.
- Longitud de contexto no especificada: no se conoce la ventana máxima efectiva, lo que impide planificar aplicaciones con documentos largos.
- Riesgo de alucinación: como todo modelo de lenguaje, puede generar texto plausible pero incorrecto; no se han publicado evaluaciones de fidelidad.
- Sesgos: no se han documentado análisis de sesgos; el corpus TinyStories es sintético y puede contener sesgos de género o estereotipos propios de los cuentos infantiles.
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero no ofrece garantías ni condiciones de uso responsable adicionales.
- Orientado a investigación: la model card lo etiqueta como `research`; no hay evidencia de robustez para producción.
- Métricas no verificadas: el resultado de perplejidad 12.27 está declarado por el autor con `verified: false`.
- Dependencia de PyTorch: no hay formatos alternativos de pesos ni integración con servidores de inferencia estándar.
- Amortiguación efectiva: la model card advierte de que la amortiguación efectiva leída de la energía cinética entre capas difiere del valor almacenado (0.30), ya que el trabajo de las fuerzas compensa parte de la fricción.
- La model card está parcialmente truncada en la información disponible, por lo que podrían faltar detalles de entrenamiento y evaluación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-parflm-multixi-structured-vtheta
- Baseline MLP Multi-Xi PARFLM: https://huggingface.co/dimitarpg13/semsimula-parflm-multixi
- Framework Semantic Simulation (DOI): https://doi.org/10.5281/zenodo.19712427
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
