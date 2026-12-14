# Goulixiaoji/Basalon-v1-0.6B

## Resumen

Basalon-v1-0.6B es un modelo de lenguaje de investigación desarrollado por Goulixiaoji que propone una arquitectura neuronal original inspirada en el cerebro, bautizada como "pizarra negra latente" (latent blackboard) con ancho adaptativo y expertos recurrentes. No es un transformer denso convencional: separa el proceso en tres etapas (lector bidireccional, espacio de trabajo latente recurrente y decodificador con prefijo KV) conectadas mediante una memoria compartida de 64 ranuras denominada Global Workspace Blackboard. El modelo se entrena desde cero y se publica como artefacto reproducible de arquitectura e interpretabilidad, no como asistente de chat de producción.

Con 600,47 millones de parámetros totales y solo 342,5 millones activos de media (ratio de activación medio de 1,42 sobre 8 expertos), el modelo busca demostrar que un diseño con MoE disperso compartido entre pasos y profundidad recurrente puede acercarse al rendimiento de un transformer denso de 28 capas con un 43% menos de parámetros activos. El entrenamiento se limita a 300 millones de tokens, en condiciones de parámetros y cómputo controlados frente a una línea base densa estilo Qwen3.

Su relevancia es fundamentalmente científica: documenta segregación cortical espontánea de expertos sin etiquetas de dominio, doble disociación neurocientífica mediante ablación quirúrgica de expertos y un mecanismo de parada metacognitiva calibrada. La licencia Apache 2.0 y el soporte de inglés y chino lo hacen accesible para experimentación, aunque su escala de entrenamiento lo sitúa lejos de un uso productivo general.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Híbrida de tres etapas: lector bidireccional (4 capas), espacio de trabajo latente recurrente con MoE compartido de 8 expertos (profundidad recurrente K=4, profundidad media 1,84), decodificador Prefix-KV (8 capas) |
| Parámetros totales | 600.469.168 (600,47 M) |
| Parámetros activos | 342,5 M de media (avg_k = 1,42 de 8 expertos) |
| Longitud de contexto | No disponible (el modelo opera sobre una pizarra de 64 ranuras; no se especifica ventana de tokens) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (librería pytorch) |

## Arquitectura y entrenamiento

La arquitectura se organiza en tres etapas. La primera es un lector bidireccional de 4 capas (69,3 M de parámetros, 11,5% del total) que codifica el prompt completo en un estado H1 de solo lectura y una pizarra de 64 ranuras S0 de dimensión 1024. La segunda es el espacio de trabajo latente dinámico (368,6 M, 61,4%), que ejecuta un bucle recurrente de K=4 pasos con profundidad media de 1,84: autoatención no causal sobre ranuras sin RoPE, atención cruzada a una memoria de tres registros (H1, ScratchpadKV y Miles), un pool compartido de 8 expertos SwiGLU (314,6 M) con router de coseno centrado y top-P con k entre 1 y 4, homeostasis sináptica biológica con sesgo de zona muerta, compuerta de afinidad por experto y una compuerta líquida residual LNN/CfC. La tercera etapa es un decodificador Prefix-KV de 8 capas (126,9 M, 21,1%) con autoatención RoPE de tipo Prefix-LM y una cabeza PointerCopyHead de 4 cabezas indexada por posición.

El entrenamiento se realizó desde cero sobre 300 millones de tokens, con condiciones de parámetros y cómputo estrictamente controladas frente a una línea base densa de 28 capas estilo Qwen3 (600,64 M de parámetros). No se menciona uso de RLHF ni DPO. Las innovaciones técnicas destacadas incluyen la eliminación de la atención cruzada sin RoPE en la etapa 3 para evitar el colapso posterior en prosa larga, colocando [Ks, S] como prefijo KV RoPE justo antes de ans[0]; el router de coseno centrado con homeostasis sináptica que mantiene el sesgo del router en 0,000; y un supervisor de cinco dimensiones (delta_h, osc, p_done, verif, halt) para parada metacognitiva.

## Capacidades

- Generación de texto en inglés y chino.
- Razonamiento latente recurrente mediante bucle de profundidad adaptativa sobre la pizarra de 64 ranuras.
- Especialización espontánea por dominio: 4 expertos especialistas en lenguaje/prosa (E0, E1, E4, E5, con 82,1% de asignación en prosa), 2 expertos dedicados a herramientas/matemáticas/código (E6, E7, con 0,0% en prosa y 41,9% en trayectorias de herramienta/código) y 2 puentes interdominio (E2, E3).
- Razonamiento en bucle cerrado y verificación de herramientas: en la variante de 50 M alcanza 91,5% de acierto frente a 85,9% de la línea base densa.
- Parada metacognitiva calibrada: clasificador p_done de 4 clases con MAE de 0,003 y 100% de precisión de verificabilidad objetiva a 0,6B.
- Rechazo de peticiones no verificables (100% en la suite de razonamiento de 50 M).
- Capacidad de copia mediante PointerCopyHead sobre H1 y Ks.
- No se documenta soporte explícito de tool calling, function calling ni modo thinking con etiquetas think en el material disponible.

## Casos de uso

- Investigación en arquitecturas neuronales: reproducir el experimento de parámetros y cómputo controlados frente a la línea base densa de 28 capas para estudiar el equilibrio entre parámetros activos y calidad, gracias a los 300 M de tokens y la configuración documentada.
- Estudio de interpretabilidad de MoE: analizar la segregación espontánea de expertos por dominio (prosa frente a código/herramientas) sin etiquetas supervisadas, usando las herramientas de ablación documentadas (ablate_expert, expert swap).
- Experimentos de doble disociación: replicar la degradación selectiva de dominio al ablacionar un especialista (+0,2439 CE en prosa, +0,0411 CE en matemáticas/herramientas) y verificar la invariancia bit a bit al ablacionar expertos del córtex opuesto.
- Investigación sobre parada metacognitiva: evaluar el clasificador p_done y el supervisor de cinco dimensiones en tareas de razonamiento verificable, con MAE de 0,003 como referencia de calibración.
- Prototipado de razonamiento en bucle cerrado: usar la variante de 50 M para experimentar con verificación de herramientas y rechazo de consultas no verificables (7,5% de fuga de error frente a 20,0% de la línea base).
- Docencia y divulgación: ilustrar conceptos de MoE disperso, profundidad recurrente y memoria de trabajo global con un modelo de 1,2 GB de repositorio que cabe en hardware modesto.
- Pruebas de arquitecturas híbridas en pipelines de investigación: comparar latencia (15,8 ms frente a 19,7 ms por ventana) y throughput en entornos controlados antes de escalar el diseño.

## Benchmarks y rendimiento

| Benchmark / métrica | Basalon-v1-0.6B | Línea base densa 28L (control) | Diferencia |
|---|---|---|---|
| Val CE (n=128×512, 65.536 tokens) | 3,8597 | 3,7456 | +3,0% |
| Parámetros activos | 342,5 M / 600,47 M (avg_k = 1,42/8) | 600,64 M (denso) | -43% activos |
| Latencia por ventana | 15,8 ms | 19,7 ms | -20% |
| Razonamiento bucle cerrado (Basalon-v1-50M) | 91,5% | 85,9% | +5,6 pt |
| Fuga de error (Basalon-v1-50M) | 7,5% | 20,0% | 2,7× menor |
| Rechazo de no verificable | 100% | No disponible | — |
| Latencia por consulta (Basalon-v1-50M) | 92,0 ms | 140,9 ms | -35% |
| Calibración p_done (MAE) | 0,003 | No disponible | — |
| Precisión de verificabilidad objetiva | 100,0% | No disponible | — |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 1,2 GB en safetensors; en precisión completa (fp32) los 600,47 M de parámetros requieren aproximadamente 2,4 GB, y en fp16/bf16 alrededor de 1,2 GB. No se documentan cuantizaciones oficiales.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para fp16 en modo investigación; una RTX 3060, RTX 4060 o superior es suficiente. Para experimentos con la línea base densa en paralelo se recomienda 8 GB o más.
- Cabe en GPU de consumo: sí, en la práctica totalidad de GPU consumer modernas con 4 GB o más de VRAM.
- Opciones de despliegue: la model card declara librería pytorch; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, y la arquitectura personalizada (bucle recurrente, pizarra de 64 ranuras, PointerCopyHead) probablemente requiera código de inferencia propio del repositorio.
- Latencia y throughput: 15,8 ms por ventana de 512 tokens frente a 19,7 ms de la línea base densa; 92,0 ms por consulta en la variante de 50 M frente a 140,9 ms de su control.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Basalon-v1-0.6B | 600,47 M totales / 342,5 M activos | No disponible | Val CE 3,8597; +3,0% frente a denso 28L | Apache 2.0 | Hugging Face |
| Línea base densa 28L estilo Qwen3 (control del paper) | 600,64 M | No disponible | Val CE 3,7456; 19,7 ms/ventana | No disponible | No distribuida como modelo independiente |
| Basalon-v1-50M (variante del mismo autor) | 50,74 M | No disponible | 91,5% en razonamiento bucle cerrado; 92,0 ms/consulta | Apache 2.0 (presumible) | Referenciada en la model card |

La comparación con modelos de producción de tamaño similar (por ejemplo, Qwen3-0.6B o SmolLM2-360M) no está disponible en la información proporcionada, ya que el autor solo compara contra su propio control denso entrenado en las mismas condiciones.

## Limitaciones y advertencias

- Vista previa de investigación: el modelo se entrenó solo con 300 M de tokens, muy por debajo de los billones habituales en asistentes de producción; no debe usarse como chatbot generalista.
- No es un asistente conversacional: la model card lo describe explícitamente como artefacto de arquitectura e interpretabilidad, no como modelo de chat.
- Idiomas limitados a inglés y chino; no se documenta soporte de castellano ni de otros idiomas.
- Longitud de contexto no especificada: la arquitectura opera sobre una pizarra de 64 ranuras y un lector bidireccional, lo que puede limitar entradas largas de forma distinta a un transformer estándar.
- Riesgo de alucinación: no se han publicado evaluaciones de factualidad ni de sesgos; con 300 M de tokens el conocimiento del mundo es necesariamente limitado.
- Sin cuantizaciones oficiales ni soporte documentado en frameworks de inferencia estándar (vLLM, llama.cpp, Ollama, TGI), lo que complica el despliegue en producción.
- La licencia Apache 2.0 permite uso comercial, pero la ausencia de benchmarks estándar y de garantías de calidad desaconseja cualquier uso productivo sin evaluación previa.
- Los resultados de razonamiento en bucle cerrado (91,5%) corresponden a la variante de 50 M, no al modelo de 0,6B, y no deben extrapolarse directamente.
- Arquitectura personalizada con bucle recurrente y compuertas líquidas: el comportamiento puede ser menos predecible y más difícil de depurar que un transformer denso convencional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Goulixiaoji/Basalon-v1-0.6B
- Model card en chino (README_ZH.md): referenciada en la model card, sin URL directa disponible
- Paper, blog, repositorio de código o demo: no disponibles en la información proporcionada
