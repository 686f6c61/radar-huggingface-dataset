# dimitarpg13/semsimula-splm-multixi-structured-vtheta

## Resumen

semsimula-splm-multixi-structured-vtheta es un modelo de lenguaje de investigación desarrollado por dimitarpg13 dentro del framework Semantic Simulation. No es un transformer: se trata de un SPLM (Scalar Potential Language Model), un modelo de lenguaje conservativo que sustituye el mecanismo de atención por una dinámica de tipo lagrangiano en la que los estados ocultos evolucionan bajo la acción de una fuerza conservativa derivada de un potencial escalar V_theta. Esta variante concreta emplea un potencial estructurado SQ3, consistente en una mezcla de K=8 pozos cuadráticos diagonales (gaussianas), lo que permite calcular la fuerza de forma analítica sin autograd y hace legibles directamente los centros atractores del modelo.

El modelo tiene 17.335.568 parámetros totales, dimensión oculta de 256, 8 pasos de integración y 4 canales xi (EMA causal), y está entrenado exclusivamente sobre el dataset TinyStories en inglés. Su interés es fundamentalmente científico: explora si una arquitectura sin atención, con memoria constante en inferencia y geometría interpretable, puede modelar lenguaje de forma competitiva en un dominio restringido. Frente a la variante MLP del mismo SPLM (11,51 de perplejidad), este modelo estructurado obtiene 13,33 de perplejidad en validación, sacrificando calidad a cambio de interpretabilidad y velocidad de cálculo de la fuerza.

Es relevante ahora porque forma parte de una línea de investigación activa sobre modelos de energía y dinámicas físicas aplicadas al lenguaje, y porque demuestra un compromiso explícito y medible entre expresividad y transparencia estructural. No está pensado para producción ni para uso general, sino para estudiar la geometría interna de un modelo de lenguaje y validar hipótesis sobre potenciales estructurados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SPLM (Scalar Potential Language Model), no transformer, sin atención; dinámica lagrangiana con paso de Euler amortiguado |
| Parametros totales | 17.335.568 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en PyTorch; no se documentan GGUF ni otras cuantizaciones) |
| Idiomas soportados | inglés (en) |
| Licencia | cc-by-4.0 |
| Formato de pesos | PyTorch (repo de 0,2 GB); no se documentan safetensors ni GGUF |
| Dimensión oculta (d) | 256 |
| Pasos de integración (L) | 8 |
| Canales xi (K_xi) | 4 |
| Componentes de mezcla (K_mix) | 8 |
| Temperatura (tau) | 1,0 |
| Parámetros de V_theta | 4.207.625 |
| Modelo de masa | logfreq (lookup de sorpresa congelado) |
| Amortiguamiento gamma | 0,30 (valor almacenado) |
| Regularización lambda_V | 0,01 |
| Dataset de entrenamiento | roneneldan/TinyStories |

## Arquitectura y entrenamiento

La arquitectura sustituye el bloque de atención por un bucle de L=8 pasos de integración. En cada paso se calculan K_xi=4 canales xi mediante medias móviles exponenciales causales sobre el estado oculto h, se concatenan (más una dimensión adicional) hasta una entrada de 1280 dimensiones para V_theta, y se computa un potencial escalar como una mezcla de 8 pozos cuadráticos diagonales: V = -tau * logsumexp_k(-E_k/tau + log pi_k), con E_k = 0,5 * a_k(xi)^T (h - mu_k(xi))^2. La fuerza conservativa se obtiene en forma cerrada, sin `torch.autograd.grad`, lo que elimina el grafo de segundo orden y aproximadamente duplica la velocidad de evaluación de la fuerza. El estado se actualiza con un paso de Euler amortiguado (v += dt*f/m; v /= (1 + dt*gamma); h += dt*v) seguido de LayerNorm, y los logits se calculan con embeddings atados a la matriz de entrada.

El entrenamiento se realizó sobre TinyStories, un corpus sintético de cuentos infantiles en inglés, lo que explica tanto el dominio limitado como la naturaleza controlada del experimento. No se documentan en la información disponible el número de tokens, la composición exacta del dataset ni si hubo RLHF o DPO. La innovación técnica principal es el potencial estructurado SQ3: los 8 centros atractores mu_k(xi) son legibles directamente de los parámetros, sin necesidad de extracción por descenso de gradiente, y el análisis de cuencas revela especialización semántica (aperturas de relato, diálogo familiar, puntuación entre comillas y palabras funcionales). El coste es un techo de expresividad: 13,33 de perplejidad frente a 11,51 del baseline MLP, un 5,5 % de exceso de entropía cruzada.

## Capacidades

- Generación de texto en inglés sobre dominio de cuentos infantiles (TinyStories).
- Inferencia con memoria constante: el coste de memoria no crece con la longitud de la secuencia, al no haber atención.
- Cálculo de fuerza analítico en forma cerrada, sin autograd, con aproximadamente el doble de velocidad en la evaluación de la fuerza.
- Interpretabilidad estructural: los 8 centros atractores son legibles directamente de los parámetros, con lectura de cuencas a coste cero.
- Análisis de geometría del campo de fuerzas y de la estructura de atractores semánticos.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.
- Capacidad multilingüe: no disponible; solo inglés.
- No se documentan etiquetas think ni modos de razonamiento explícito.

## Casos de uso

- Investigación sobre modelos de energía aplicados al lenguaje: permite estudiar cómo un potencial estructurado condiciona la dinámica interna y comparar directamente con la variante MLP del mismo framework.
- Análisis de interpretabilidad mecanicista: los centros atractores y las cuencas semánticas se leen sin herramientas externas, lo que facilita auditar qué ha aprendido el modelo en cada región del espacio de estados.
- Experimentos de eficiencia en inferencia: al no requerir autograd para la fuerza y mantener memoria constante, sirve para medir costes de cómputo en arquitecturas sin atención frente a transformers equivalentes en tamaño.
- Reproducción de resultados académicos: el checkpoint y la model card documentan hiperparámetros concretos (d=256, L=8, K_mix=8, tau=1,0, gamma=0,30), lo que permite replicar el entrenamiento sobre TinyStories.
- Docencia y divulgación: es un ejemplo compacto (17,3 M de parámetros) para explicar modelos conservativos, potenciales de mezcla gaussiana y dinámica lagrangiana en procesamiento de lenguaje.
- Estudio de compromisos expresividad-interpretabilidad: cuantifica de forma explícita el coste en perplejidad (13,33 frente a 11,51) de imponer estructura gaussiana al potencial, útil para diseñar variantes futuras.
- Generación de cuentos sintéticos controlados en inglés para pruebas de pipelines, dado el dominio acotado de TinyStories.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo (no verificados de forma independiente):

| Benchmark | Métrica | Valor |
|---|---|---|
| TinyStories (validation) | Perplejidad (SQ3, K=8) | 13,33 |

Comparación interna declarada en la model card:

| Modelo | Perplejidad (TinyStories validation) | Exceso de entropía cruzada |
|---|---|---|
| semsimula-splm-multixi-structured-vtheta (SQ3) | 13,33 | 5,5 % |
| semsimula-splm-multixi (baseline MLP) | 11,51 | referencia |

No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 17,3 M de parámetros; en precisión completa (fp32) ocupa aproximadamente 70 MB de pesos, y en fp16 unos 35 MB. El repositorio completo pesa 0,2 GB.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; una RTX 3060, RTX 4060 o superior cubre el modelo con holgura. No requiere A100 ni H100.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 1-2 GB de VRAM, e incluso en CPU para pruebas.
- Opciones de despliegue: al ser un modelo PyTorch con arquitectura personalizada (no transformer), no es compatible directamente con vLLM, TGI, llama.cpp ni Ollama. Requiere cargar el código del modelo con PyTorch.
- Latencia y throughput estimados: no disponibles. La model card indica aproximadamente el doble de velocidad en el cálculo de la fuerza respecto a la variante con autograd, pero no se publican cifras absolutas de latencia ni tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Perplejidad (TinyStories val) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| semsimula-splm-multixi-structured-vtheta | 17,3 M | no disponible | 13,33 | cc-by-4.0 | Hugging Face |
| semsimula-splm-multixi (baseline MLP) | no disponible | no disponible | 11,51 | no disponible | Hugging Face |
| Transformers pequeños entrenados en TinyStories | no disponible | no disponible | no disponible | varía | Hugging Face |

La comparativa se limita a la variante MLP del mismo framework, que es la única alternativa documentada en la información disponible con métricas comparables. No se dispone de datos de perplejidad de transformers pequeños sobre TinyStories en esta información.

## Limitaciones y advertencias

- Dominio muy restringido: entrenado solo con TinyStories, genera cuentos infantiles en inglés; no es adecuado para uso general.
- Solo inglés: no soporta otros idiomas.
- Techo de expresividad: el potencial gaussiano/quadrático limita la calidad; 13,33 de perplejidad frente a 11,51 del baseline MLP (5,5 % de exceso de entropía cruzada).
- Riesgo de alucinación: no evaluado en la información disponible; en un modelo de este tamaño y dominio, la coherencia fuera de TinyStories será muy limitada.
- Sesgos: no documentados; el corpus TinyStories es sintético y puede contener sesgos propios de su generación.
- Longitud de contexto: no documentada; la memoria constante en inferencia no implica necesariamente buen manejo de contextos largos.
- Licencia cc-by-4.0: permite uso comercial con atribución, pero el modelo es de investigación y no está validado para producción.
- Compatibilidad: arquitectura personalizada no soportada por los runners estándar (vLLM, llama.cpp, Ollama), lo que complica el despliegue.
- Amortiguamiento efectivo: la model card advierte que el valor efectivo de gamma no se ha medido en este checkpoint y que lecturas anteriores (0,033 atribuido a LayerNorm) no se midieron en este modelo; tratar las cifras de dinámica con cautela.
- Benchmarks no verificados: los resultados de perplejidad son declarados por el autor y no han sido verificados de forma independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-splm-multixi-structured-vtheta
- Variante MLP del mismo framework: https://huggingface.co/dimitarpg13/semsimula-splm-multixi
- Framework Semantic Simulation (DOI): https://doi.org/10.5281/zenodo.19712427
- Nota sobre LayerNorm y lecturas reconciliadas: https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/layernorm/Earlier_Readings_Reconciled.md
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
