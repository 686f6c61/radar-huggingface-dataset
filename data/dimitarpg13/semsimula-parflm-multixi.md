# dimitarpg13/semsimula-parflm-multixi

## Resumen

Multi-Xi PARFLM (Property-Attractive-Repulsive Force Language Model) es un modelo de lenguaje autoregresivo de investigación desarrollado por Dimitar P. Gueorguiev como parte del marco "Semantic Simulation". No es un transformer: sustituye la atención por un sistema de fuerzas conservativas derivadas de potenciales escalares, inspirado en mecánica lagrangiana. El modelo combina un potencial de un solo cuerpo sobre resúmenes multi-resolución del pasado (8 canales de media móvil exponencial causal) con un potencial de pares que introduce interacciones explícitas entre tokens, enrutadas de forma dispersa mediante Gumbel-softmax top-k.

Con 17,6 millones de parámetros y 8 pasos de integración, el modelo está entrenado exclusivamente sobre TinyStories y alcanza una perplejidad de validación de 12,06, lo que supone una mejora de 2,6 puntos respecto al SPLM Multi-Xi base. Su relevancia es fundamentalmente investigadora: explora si las arquitecturas libres de atención basadas en principios físicos pueden competir en generación de texto a pequeña escala, con inferencia de memoria constante y sin el coste cuadrático de la atención.

La licencia CC-BY-4.0 permite uso comercial con atribución, aunque el alcance práctico del modelo está limitado por su tamaño, su dominio de entrenamiento (inglés, cuentos infantiles) y la ausencia de benchmarks estándar más allá de la perplejidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conservative Lagrangian language model (no transformer, sin atención); potenciales escalares con fuerzas conservativas e integración Stormer-Verlet amortiguada |
| Parametros totales | 17.632.215 |
| Parametros activos | no disponible (no es MoE; el enrutado top-k es sobre pares de tokens, no sobre expertos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en PyTorch; no se documentan GGUF ni otras) |
| Idiomas soportados | Inglés (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | PyTorch (librería pytorch); repo de 0,1 GB |

Otros parámetros arquitectónicos: dimensión oculta 256, 8 capas de integración, potencial V_theta con MLP de 3 capas y 1024 unidades ocultas, 8 canales Xi con alfa inicializado en escala logarítmica, V_phi de tipo structural_competitive con 128 unidades ocultas, top_k=8 en el enrutado disperso, tau de Gumbel annealing de 1,0 a 0,1, modelo de masa logfreq con tabla de sorpresa congelada, amortiguamiento gamma de 0,30 (valor almacenado) y embeddings atados.

## Arquitectura y entrenamiento

El modelo procesa cada token mediante un esquema de integración de 8 pasos. En cada paso calcula 8 medias móviles exponenciales causales (canales Xi) que resumen el pasado a múltiples resoluciones; sobre esa representación evalúa un potencial de un solo cuerpo V_theta (MLP de 3 capas) y, en paralelo, selecciona pares de tokens mediante una cabeza de puntuación con Gumbel-softmax top-k (k=8) para evaluar un potencial de pares V_phi. La energía total U_t es la suma de ambos potenciales, y la fuerza conservativa f_t = -grad_h U_t se obtiene por autograd. La actualización del estado oculto h sigue un paso de Stormer-Verlet amortiguado con gamma=0,30, seguido de LayerNorm. Los logits finales se calculan como h @ E^T con embeddings atados.

La innovación central es sustituir el producto punto de la atención por fuerzas derivadas de un gradiente de potencial escalar, lo que hace la dinámica conservativa, y reducir el coste de las interacciones de pares de O(T^2) a O(Tk) mediante el enrutado disperso. El autor documenta una discrepancia entre el amortiguamiento almacenado (0,30) y el efectivo observado a partir de la energía cinética, atribuida en parte a la LayerNorm; una lectura previa de 0,033 queda marcada como no medida en la model card. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset (más allá de TinyStories) ni si hubo fases de RLHF o DPO.

## Capacidades

- Generación de texto autoregresiva en inglés, orientada a narrativa simple (dominio TinyStories).
- Modelado de lenguaje con perplejidad de validación de 12,06 en TinyStories.
- Inferencia con memoria constante gracias a la ausencia de atención y al resumen causal mediante canales Xi.
- Interacciones de pares entre tokens mediante fuerzas conservativas, con enrutado disperso top-k.
- Capacidad geométrica derivada de la estructura conservativa (geodésicas riemannianas, geometría riemanniana amortiguada), según la model card.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.
- Capacidades multilingües: solo inglés.

## Casos de uso

- Investigación en arquitecturas libres de atención: el modelo sirve como banco de pruebas reproducible para estudiar si las fuerzas conservativas derivadas de potenciales escalares pueden sustituir a la atención en generación de texto a pequeña escala.
- Experimentos de eficiencia de memoria: al no usar atención, permite probar inferencia con memoria constante en secuencias largas dentro de su dominio, útil para comparar con transformers pequeños en entornos con restricciones de memoria.
- Estudio de enrutado disperso: el mecanismo Gumbel-softmax top-k sobre pares de tokens se puede analizar de forma aislada para investigar alternativas a la atención de pares con coste O(Tk).
- Generación de cuentos infantiles sintéticos: dado su entrenamiento en TinyStories, puede generar narrativas cortas y simples en inglés para tareas de aumento de datos o experimentos de evaluación controlada.
- Docencia y divulgación: modelo pequeño (17,6 M de parámetros) y de código abierto que ilustra mecánica lagrangiana aplicada a modelado de lenguaje, adecuado para cursos y talleres.
- Reproducción de resultados: con licencia CC-BY-4.0 y código fuente disponible, permite replicar la perplejidad de 12,06 y extender el marco Semantic Simulation a otras variantes.
- Prototipado de dinámicas físicas en redes neuronales: el paso Stormer-Verlet amortiguado y los potenciales escalares pueden reutilizarse en simulaciones semánticas o en investigación sobre energía y conservación en modelos neuronales.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (no verificados de forma independiente):

| Benchmark | Métrica | Valor |
|---|---|---|
| TinyStories (validation) | Perplejidad | 12,06 |

El autor indica una mejora de 2,6 puntos de perplejidad respecto al SPLM Multi-Xi base. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja por el tamaño (17,6 M de parámetros); en fp32 ocupa aproximadamente 70 MB de pesos, más el estado de integración y los buffers, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM; RTX 3060, RTX 4090, A100 o H100 son sobradas. También es viable en CPU.
- Cabe en GPU consumer: sí, en todas las GPU modernas e incluso en placas integradas.
- Opciones de despliegue: al estar implementado en PyTorch puro y no ser un transformer, no es compatible directamente con vLLM, TGI ni llama.cpp sin adaptación; el despliegue natural es mediante el código fuente del repositorio y PyTorch.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Multi-Xi PARFLM | 17,6 M | no disponible | PPL 12,06 en TinyStories | CC-BY-4.0 | Hugging Face, código en GitHub |
| SPLM Multi-Xi (base) | no disponible | no disponible | PPL ~14,66 (2,6 puntos peor, según el autor) | no disponible | mismo repositorio del autor |
| Transformers pequeños tipo GPT-2 small | 124 M | 1024 tokens | no comparable directamente en esta ficha | MIT (GPT-2) | Hugging Face |

La comparación con transformers pequeños no es directa porque el modelo no reporta benchmarks estándar ni contexto documentado; la alternativa más cercana es la propia familia SPLM del autor. No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Entrenado exclusivamente en TinyStories: el vocabulario y la sintaxis están limitados a narrativa infantil simple en inglés; el rendimiento fuera de ese dominio será pobre.
- Solo soporta inglés; no hay capacidades multilingües documentadas.
- Longitud de contexto no documentada, lo que dificulta planificar despliegues con secuencias largas.
- Riesgo de alucinación y de generar texto incoherente fuera de su distribución de entrenamiento.
- No se documentan sesgos específicos, pero el corpus TinyStories puede reflejar sesgos de género y culturales propios de cuentos infantiles.
- La model card reconoce discrepancias no resueltas en el amortiguamiento efectivo (valor almacenado 0,30 frente a lecturas previas de 0,033 atribuidas a LayerNorm), lo que indica que la dinámica del modelo no está completamente caracterizada.
- La perplejidad de 12,06 está declarada por el autor y no verificada de forma independiente.
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero conviene revisar los términos exactos y citar el paper y el repositorio.
- No es compatible con ecosistemas de inferencia estándar (vLLM, llama.cpp, Ollama) sin trabajo de adaptación, lo que limita su uso en producción.
- Modelo de investigación con 29 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-parflm-multixi
- Paper (Semantic Simulation): https://doi.org/10.5281/zenodo.19712427
- Repositorio del proyecto: https://github.com/dimitarpg13/semsimula-paper
- Código del modelo: https://github.com/dimitarpg13/semsimula-paper/blob/main/notebooks/conservative_arch/parf/model_parf_multixi.py
- Nota sobre LayerNorm y lecturas reconciliadas: https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/layernorm/Earlier_Readings_Reconciled.md
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
- Licencia CC-BY-4.0: https://creativecommons.org/licenses/by/4.0/
