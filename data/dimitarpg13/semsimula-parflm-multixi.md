# dimitarpg13/semsimula-parflm-multixi

## Resumen

Multi-Xi PARFLM (Property-Attractive-Repulsive Force Language Model) es un modelo de lenguaje autorregresivo de 17,6 millones de parametros desarrollado por Dimitar P. Gueorguiev como parte del framework de investigacion Semantic Simulation. No es un transformer: se trata de un modelo de lenguaje conservativo basado en mecanica lagrangiana, en el que cada token evoluciona bajo fuerzas derivadas del gradiente de potenciales escalares, con inferencia de memoria constante y sin atencion.

El modelo combina dos extensiones de la familia SPLM: canales multiples de media movil exponencial causal (K-EMA, con K=8) que dan al potencial de un cuerpo una representacion multirresolucion del pasado, y fuerzas de interaccion por pares derivadas de un segundo potencial escalar, enrutadas de forma dispersa mediante Gumbel-softmax top-k para mantener un coste O(Tk) en lugar de O(T^2). Con 8 pasos de integracion y una dimension oculta de 256, alcanza una perplejidad de validacion de 12,06 en TinyStories, 2,6 puntos mejor que el SPLM Multi-Xi sin interacciones por pares.

Su relevancia es fundamentalmente de investigacion: explora una alternativa no-transformer, sin atencion y de memoria constante en inferencia, para modelado de lenguaje, y demuestra que una formulacion fisica conservativa con enrutamiento disperso puede competir en un corpus controlado pequeno como TinyStories.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de lenguaje conservativo no-transformer, sin atencion, con potenciales escalares y pasos de integracion Stormer-Verlet amortiguados |
| Parametros totales | 17.632.215 |
| Parametros activos | No es MoE (enrutamiento disperso top-k por pares, no por expertos) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en PyTorch, repositorio de 0,1 GB) |
| Idiomas soportados | Ingles (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | PyTorch (libreria pytorch); no se indica GGUF ni safetensors |

Detalles adicionales de arquitectura declarados por el autor:

| Parametro | Valor |
|---|---|
| Dimension oculta (d) | 256 |
| Capas / pasos de integracion (L) | 8 |
| Oculta / profundidad de V_theta | 1024 / 3 (MLP de 3 capas) |
| Canales Xi (K) | 8 |
| Inicializacion de alpha | Espaciado logaritmico |
| Tipo de V_phi | structural_competitive |
| Oculta de V_phi (H) | 128 |
| Top-k de enrutamiento disperso | 8 |
| Gumbel tau | 1,0 -> 0,1 (annealed) |
| Modelo de masa | logfreq (lookup de sorpresa congelado) |
| Amortiguamiento gamma | 0,30 (valor almacenado) |

## Arquitectura y entrenamiento

La arquitectura procesa los tokens de entrada mediante embedding y codificacion posicional, y aplica L=8 pasos de integracion. En cada paso se calculan K=8 canales de media movil exponencial causal (xi) que resumen el pasado a multiples escalas; un potencial de un cuerpo V_theta (MLP de 3 capas, oculta 1024) evalua la energia a partir de esos canales y del estado h; un cabeza de puntuacion con Gumbel-softmax top-k selecciona los pares de tokens relevantes; y un segundo potencial V_phi (oculta 128, tipo structural_competitive) aporta fuerzas de intercambio entre pares. La energia total es U_t = V_theta(xi_t, h_t) + suma_{s<t} m_ts * V_phi(h_t, h_s), y la fuerza conservativa se obtiene por autograd como f_t = -grad_{h_t} U_t. La actualizacion usa un paso Stormer-Verlet amortiguado, seguido de LayerNorm, y los logits se calculan con embeddings atados (h @ E^T).

El entrenamiento se realizo sobre el dataset TinyStories (roneneldan/TinyStories). No se dispone en la informacion proporcionada del numero de tokens, la composicion detallada del dataset ni de si se aplico RLHF o DPO. Como innovacion tecnica destacable, el modelo sustituye la atencion por fuerzas conservativas derivadas de potenciales escalares, mantiene memoria constante en inferencia y reduce el coste de las interacciones por pares de O(T^2) a O(Tk) mediante enrutamiento disperso top-k. El autor advierte que el amortiguamiento efectivo observado es menor que el valor almacenado (0,30), y que una lectura previa de ~0,033 atribuida a LayerNorm no esta confirmada.

## Capacidades

- Generacion de texto autorregresiva en ingles, orientada a historias cortas y textos sencillos (dominio TinyStories).
- Modelado de lenguaje con mecanismo de fuerzas conservativas en lugar de atencion.
- Inferencia de memoria constante, sin cache de atencion creciente con la longitud.
- Enrutamiento disperso top-k para interacciones por pares con coste lineal en la longitud.
- No se declara soporte de tool calling ni function calling.
- No se declara soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingues: solo ingles.
- No se declaran capacidades de vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Investigacion en arquitecturas no-transformer: el modelo sirve como banco de pruebas reproducible para estudiar si las fuerzas conservativas derivadas de potenciales escalares pueden sustituir a la atencion en modelado de lenguaje, con un punto de comparacion claro (PPL 12,06 en TinyStories).
- Generacion de historias cortas para ninos en ingles: entrenado sobre TinyStories, es adecuado para generar relatos simples y coherentes de vocabulario reducido, un caso de uso alineado con el dominio de entrenamiento.
- Experimentos de memoria constante en inferencia: al no usar atencion, permite medir el consumo de memoria frente a la longitud de secuencia sin el crecimiento cuadratico tipico, util para validar tecnicas de despliegue en entornos con memoria limitada.
- Estudio de mecanismos de enrutamiento disperso: el uso de Gumbel-softmax top-k con top_k=8 permite analizar el compromiso entre coste O(Tk) y calidad de modelado en interacciones por pares.
- Docencia y divulgacion de modelos fisicos: la formulacion lagrangiana con potenciales y gradientes por autograd es un ejemplo didactico de integracion de fisica clasica en redes neuronales.
- Validacion de tecnicas de amortiguamiento e integracion numerica: el paso Stormer-Verlet amortiguado y el analisis de energia cinetica entre capas ofrecen un caso concreto para estudiar estabilidad de integradores en modelos de lenguaje.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados):

| Modelo | Dataset | Metrica | Valor |
|---|---|---|---|
| semsimula-parflm-multixi | TinyStories (validation) | Perplexity | 12,06 |
| SPLM Multi-Xi (referencia del autor) | TinyStories | Perplexity | ~14,66 (mejora de 2,6 PPL segun la model card) |

No se han publicado en la informacion disponible resultados de benchmarks como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 17,6 millones de parametros, en precision completa (FP32) los pesos ocupan aproximadamente 70 MB, y en FP16 unos 35 MB, por lo que el modelo cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU consumer moderna (por ejemplo, RTX 3060, RTX 4090) es mas que suficiente por tamano; no se requiere A100 ni H100.
- Cabe en GPU consumer: si, con amplio margen.
- Opciones de despliegue: la model card indica libreria PyTorch y codigo fuente en el repositorio del autor; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| semsimula-parflm-multixi | 17,6 M | No disponible | PPL 12,06 en TinyStories | CC-BY-4.0 | Hugging Face (dimitarpg13) |
| SPLM Multi-Xi (familia del autor) | No disponible | No disponible | ~14,66 PPL en TinyStories (segun la model card) | No disponible | Repositorio del autor |
| Alternativas transformer de tamano similar | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone en la informacion proporcionada de datos suficientes para comparar con modelos transformer de tamano equivalente en TinyStories.

## Limitaciones y advertencias

- Dominio muy restringido: entrenado solo con TinyStories, el modelo no es adecuado para generacion de texto general ni para tareas fuera de ese registro.
- Solo ingles: no soporta otros idiomas.
- Riesgo de alucinacion: como todo modelo de lenguaje, puede generar contenido incoherente o inventado, especialmente fuera de su dominio de entrenamiento.
- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible, pero el corpus TinyStories puede introducir sesgos propios de historias infantiles sinteticas.
- Longitud de contexto no documentada: no se especifica la ventana maxima soportada, lo que limita su uso en produccion sin pruebas previas.
- Amortiguamiento efectivo no confirmado: el autor senala que el valor efectivo difiere del almacenado (0,30) y que la atribucion a LayerNorm no esta medida, lo que afecta a la reproducibilidad fina del comportamiento dinamico.
- Restricciones de licencia: CC-BY-4.0 permite uso comercial con atribucion; no obstante, es un modelo de investigacion sin garantias de calidad para produccion.
- Estado de investigacion: el modelo tiene 78 descargas y 0 likes en Hugging Face, sin validacion externa de los resultados declarados (verified: false en el model-index).
- No se declara soporte de herramientas, agentes ni cuantizacion, lo que limita su integracion en pipelines de produccion estandar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-parflm-multixi
- Paper (Semantic Simulation): https://doi.org/10.5281/zenodo.19712427
- Repositorio del proyecto: https://github.com/dimitarpg13/semsimula-paper
- Codigo fuente del modelo: https://github.com/dimitarpg13/semsimula-paper/blob/main/notebooks/conservative_arch/parf/model_parf_multixi.py
- Notas sobre LayerNorm y amortiguamiento: https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/layernorm/Earlier_Readings_Reconciled.md
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
- Licencia CC-BY-4.0: https://creativecommons.org/licenses/by/4.0/
