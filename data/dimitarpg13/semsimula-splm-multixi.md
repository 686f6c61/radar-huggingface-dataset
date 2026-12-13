# dimitarpg13/semsimula-splm-multixi

## Resumen

Multi-Xi SPLM (Scalar-Potential Language Model) es un modelo de lenguaje autorregresivo de investigación desarrollado por Dimitar P. Gueorguiev (investigador independiente) que sustituye el mecanismo de atención de los transformers por una dinámica de Euler-Lagrange amortiguada sobre un único campo escalar de energía aprendido. La inferencia se interpreta como el flujo de una partícula en una variedad con geometría riemanniana inducida (métrica de Jacobi), lo que convierte al modelo en "conservativo por construcción": todas las fuerzas derivan del gradiente de un potencial escalar compartido V_theta.

La variante Multi-Xi reemplaza el resumen de contexto de media acumulada causal del SPLM base por K medias móviles exponenciales causales (K-EMA) con escalas de decaimiento aprendibles, mitigando el cuello de botella de información de rango 1 del modelo original. El resultado es un modelo de 16,5 millones de parámetros, sin atención, con memoria constante en inferencia y entrenado exclusivamente sobre el dataset sintético TinyStories en inglés.

Es relevante como pieza de investigación, no como modelo de producción: explora si una arquitectura no-transformer basada en mecánica lagrangiana puede modelar lenguaje de forma competitiva a pequeña escala. Su perplexity de validación declarada en TinyStories es 11,51.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conservative Lagrangian LM (no-transformer, sin atención), dinámica de Euler-Lagrange amortiguada sobre potencial escalar |
| Parametros totales | 16.539.911 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | PyTorch (librería pytorch; repo de 0,1 GB) |

Parámetros arquitectónicos adicionales: dimensión oculta d=256, L=8 pasos de integración, MLP del potencial V_theta con oculto 1024 y profundidad 3, K=4 canales Xi, alpha inicial [0,25; 0,5; 0,75; 0,95], dimensión de entrada de V_theta (K+1)·d = 1280, modelo de masa logfreq congelado, amortiguamiento gamma=0,30 (valor almacenado), embeddings atados.

## Arquitectura y entrenamiento

El modelo procesa tokens mediante embedding más codificación posicional y, en lugar de capas de atención, ejecuta L=8 pasos de integración. En cada paso calcula K=4 canales EMA causales con decaimientos alpha_k aprendibles, alimenta la concatenación [xi_1..xi_K, h] a un MLP de 3 capas (oculto 1024) que produce el potencial escalar V_theta, obtiene la fuerza conservativa f = -grad_h V_theta mediante autograd de PyTorch, y aplica un paso de Euler semi-implícito con masa por token y amortiguamiento fijo gamma. Tras cada paso aplica LayerNorm y finalmente proyecta con embeddings atados para producir logits. No existe primitiva de atención en ninguna parte del cómputo.

La innovación central es que un único potencial V_theta compartido entre todos los pasos de integración preserva la interpretación de "campo de energía único" y garantiza conservatividad global de la trayectoria (salvo el amortiguamiento controlado). Los canales Multi-Xi aportan un resumen multi-resolución del pasado. El entrenamiento se realizó sobre TinyStories (roneneldan/TinyStories), un corpus sintético de cuentos infantiles en inglés; no se detallan en la información disponible el número de tokens, la composición exacta del dataset ni si hubo RLHF o DPO. El modelo de masa es un lookup de sorpresa por frecuencia de log congelado.

## Capacidades

- Generación de texto autorregresiva en inglés.
- Modelado de lenguaje a pequeña escala sobre vocabulario y sintaxis de TinyStories (cuentos infantiles).
- Inferencia con memoria constante respecto a la longitud de secuencia (constant-memory-inference), propiedad derivada de la ausencia de atención y del resumen EMA.
- Trayectoria de inferencia conservativa con Hamiltoniano bien definido (hasta el amortiguamiento controlado).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no, solo inglés.
- Capacidades especiales (thinking mode, visión, audio): no disponibles.

## Casos de uso

- Investigación en arquitecturas alternativas al transformer: el modelo sirve como banco de pruebas reproducible para estudiar si la dinámica lagrangiana conservativa puede modelar dependencias de lenguaje, comparando su perplexity frente a baselines transformer de tamaño similar en TinyStories.
- Estudio de geometría riemanniana en representaciones: la métrica de Jacobi inducida por el potencial permite analizar la estructura del manifold de estados ocultos y las geodésicas de la trayectoria de inferencia, un caso de uso académico directo.
- Experimentos de memoria constante en inferencia: útil para validar empíricamente el coste de memoria plano frente a la longitud de secuencia en entornos de investigación con recursos limitados.
- Generación de cuentos sintéticos controlados: al estar entrenado en TinyStories, puede generar narrativas infantiles cortas en inglés para pruebas de pipelines de generación o de evaluación de coherencia a corta escala.
- Docencia y divulgación: modelo pequeño (16,5 M de parámetros, repo de 0,1 GB) adecuado para demostrar mecánica lagrangiana aplicada a aprendizaje automático en cursos o talleres.
- Reproducción de resultados científicos: permite replicar la perplexity declarada y extender el framework Semantic Simulation con nuevas variantes (más canales Xi, otros amortiguamientos) sin grandes requisitos de cómputo.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (no verificados, verified: false):

| Benchmark | Dataset | Split | Métrica | Valor |
|---|---|---|---|---|
| Text generation | TinyStories | validation | Perplexity | 11,51 |

No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni comparativas numéricas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 16,5 M de parámetros en fp32 los pesos ocupan aproximadamente 66 MB, y en fp16 unos 33 MB. Cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM; no requiere A100 ni H100. Una GTX 1650, RTX 3060 o incluso CPU son suficientes.
- Cabe en GPU consumer: sí, en todas las NVIDIA/AMD modernas e incluso en iGPU.
- Opciones de despliegue: al ser un modelo PyTorch con arquitectura personalizada (no transformer), no es compatible directamente con vLLM, TGI, llama.cpp ni Ollama. Requiere ejecutar el código del repositorio (model_multixi.py) en PyTorch.
- Latencia y throughput estimados: no disponibles. El coste por paso incluye autograd sobre el potencial, lo que puede encarecer la inferencia frente a un transformer del mismo tamaño, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Arquitectura | Licencia | Perplexity TinyStories |
|---|---|---|---|---|---|
| Multi-Xi SPLM | 16,5 M | No disponible | Lagrangian conservativa, sin atención | CC-BY-4.0 | 11,51 (validación) |
| SPLM base (misma familia) | No disponible | No disponible | SPLM con media acumulada causal | No disponible | No disponible |
| GPT-Neo 125M | 125 M | 2048 | Transformer | MIT | No disponible en esta ficha |
| TinyStories transformer (referencia del paper original) | ~1-30 M | 512-1024 | Transformer decoder | Varía | No disponible en esta ficha |

La comparación cuantitativa con alternativas no puede completarse con la información disponible; los datos de perplexity de modelos transformer sobre TinyStories no se incluyen en la documentación proporcionada.

## Limitaciones y advertencias

- Modelo de investigación: no está pensado para producción ni para tareas de lenguaje general; su dominio es TinyStories (cuentos infantiles sintéticos en inglés).
- Solo inglés; sin capacidades multilingües.
- Riesgo de alucinación y de generar texto incoherente fuera del dominio de entrenamiento, dado su tamaño (16,5 M de parámetros) y corpus restringido.
- No soporta tool calling, agentes ni razonamiento multi-paso.
- Arquitectura no estándar: no es compatible con herramientas de inferencia habituales (vLLM, llama.cpp, Ollama, TGI), lo que limita su despliegue.
- La longitud de contexto no está documentada, lo que impide planificar su uso en secuencias largas.
- El valor de amortiguamiento efectivo no está medido en este checkpoint; la model card advierte explícitamente de que lecturas previas (0,033 atribuido a LayerNorm) no fueron medidas sobre este modelo.
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero el modelo no es adecuado para producción por sus limitaciones de dominio y tamaño.
- Sesgos: no documentados; el corpus TinyStories es sintético y puede contener sesgos de generación del propio dataset.

## Enlaces

- Hugging Face: https://huggingface.co/dimitarpg13/semsimula-splm-multixi
- Paper (Semantic Simulation): https://doi.org/10.5281/zenodo.19712427
- Repositorio GitHub: https://github.com/dimitarpg13/semsimula-paper
- Código del modelo: https://github.com/dimitarpg13/semsimula-paper/blob/main/notebooks/conservative_arch/multixi/model_multixi.py
- Nota sobre LayerNorm y amortiguamiento: https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/layernorm/Earlier_Readings_Reconciled.md
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
- Licencia CC-BY-4.0: https://creativecommons.org/licenses/by/4.0/
