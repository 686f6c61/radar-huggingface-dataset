# empero-ai/Quark-150M-128K-Zero

## Resumen

Quark-150M-128K-Zero es un modelo de lenguaje de 165,3 millones de parametros (140,0M sin embeddings) desarrollado por empero-ai, concebido como artefacto de investigacion sobre modelos de lenguaje pequenos. Se trata de un transformer decoder-only hibrido de 16 capas con atencion local de ventana deslizante combinada con atencion global, entrenado desde su modelo base (Quark-150M-128K-Base) mediante aprendizaje por refuerzo con GRPO, sin ninguna etapa de ajuste supervisado (SFT), de ahi el sufijo "Zero".

El modelo resuelve el problema de dotar a un modelo de muy pocos parametros de capacidades conversacionales, razonamiento en monologo privado y uso de herramientas, directamente a traves de RL sobre el modelo base. Su ventana de contexto es de 131.072 tokens, lo que resulta notable para su tamano, y emplea un estado de inferencia reducido (solo las 4 capas globales mantienen cache KV completo). El entrenamiento de preentrenamiento consumio aproximadamente 506.000 millones de tokens.

Es relevante ahora porque explora una via poco habitual: RL-from-base sin SFT en modelos diminutos. El autor lo publica explicitamente como artefacto de investigacion, no como producto, y advierte que no ha sido evaluado para uso en produccion ni para seguridad. La licencia Apache 2.0 facilita su estudio y reproduccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only hibrido (12 capas locales con sliding-window attention + 4 capas globales con GQA) |
| Parametros totales | 165.254.528 (140,0M sin embeddings) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | No disponible (pesos publicados en float32 safetensors) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (float32) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only hibrido de 16 capas y anchura 768, con 12 cabezas de atencion (tamano de cabeza 64) y embeddings de entrada/salida compartidos. Doce capas son locales: atencion de ventana deslizante sobre los ultimos 256 tokens con RoPE, QK-norm y un attention sink aprendido por cabeza, combinada en paralelo con una convolucion causal corta doblemente compuerta (kernel 4) y mezclada por canal. Cuatro capas son globales (una cada cuatro): atencion causal completa con grouped-query attention (12 cabezas de consulta, 4 de clave/valor). Incorpora residuales de valor compuertados que mezclan los valores de cada capa con los de la primera mediante una compuerta por token y cabeza, un flujo residual con escala de profundidad y RMSNorm sandwich, y un MLP compuertado con activacion ReLU al cuadrado de tamano oculto 2048. El tokenizador es BPE a nivel de byte con 32.768 tokens, donde cada etiqueta de chat es un unico token.

El preentrenamiento consumio aproximadamente 506.000 millones de tokens. El ajuste final se realizo con GRPO (ventajas relativas de grupo, perdida a nivel de token, muestras on-policy a temperatura 1, sin penalizacion KL ni modelo de referencia), durante menos de 1.300 pasos en 8 GPU H100, detenido antes de agotar presupuesto mientras las puntuaciones seguian mejorando. Aproximadamente el 95% de los grupos de recompensa se puntuaron con comprobaciones programaticas (respuestas exactas, formato, tests unitarios y verificacion de ficheros en sandboxes); el resto con jueces LLM (calidad de chat, escritura creativa, refusals de seguridad y renderizado de SVG/HTML). No hubo etapa de SFT: cada token de entrenamiento fue una muestra propia del modelo, salvo pistas cortas escritas por codigo.

## Capacidades

- Generacion de texto conversacional en formato de chat.
- Razonamiento en monologo privado mediante etiquetas think, activable con `enable_thinking=True` o decidido por el propio modelo.
- Uso de herramientas (tool calling) en formato propio y en formatos de harnesses de agentes de codigo.
- Razonamiento matematico y aritmetico (problemas de palabras y calculo).
- Sentido comun, seguimiento de estado del mundo y teoria de la mente.
- Seguimiento de formato e instrucciones, incluidos system prompts.
- Recuperacion en contexto largo (hasta 131.072 tokens).
- Generacion de codigo y tareas de shell/ficheros en entornos simulados.
- Escritura creativa y renderizado de respuestas SVG/HTML.
- Capacidades multilingues: limitadas al ingles.

## Casos de uso

- Investigacion sobre RL-from-base: el modelo permite estudiar la dinamica de GRPO sin etapa SFT en un modelo diminuto, comparando directamente con sus variantes SFT y RL del mismo autor.
- Experimentacion con contexto largo en hardware modesto: sus 131.072 tokens y su estado de inferencia reducido (solo 4 capas con cache KV completo) permiten probar recuperacion en contexto largo en una sola GPU consumer.
- Evaluacion de formatos de tool calling: sirve para testear harnesses de agentes de codigo contra un modelo que ha visto 15 formatos distintos de herramientas en sandboxes reales.
- Prototipado de asistentes conversacionales ligeros: su formato de chat y monologo privado permiten construir demos de razonamiento paso a paso sin infraestructura pesada.
- Estudio de seguridad en modelos pequenos: su unico entrenamiento de seguridad son un conjunto reducido de tareas de refusal durante RL, lo que lo convierte en objeto de analisis de robustez y sesgos.
- Docencia y divulgacion: su tamano (0,7 GB de repo) y licencia Apache 2.0 facilitan su uso en cursos sobre arquitecturas hibridas, atencion local/global y RL.
- Generacion de codigo asistida en entornos controlados: puede integrarse en pipelines de prueba para tareas de shell y ficheros, siempre con evaluacion propia y salvaguardas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor reporta metricas de sus propias rollouts de entrenamiento y de su suite interna, no de benchmarks held-out:

| Metrica | Inicio | Final |
|---|---|---|
| Tareas simples de terminal en 15 formatos de harness (rollouts) | 2,6% resueltas | 64,5% resueltas (ultimos 100 pasos) |
| Respuestas bien formadas (suite de 15 familias) | 71% | 96% |
| Respuestas cortadas por limite de longitud | 11,7% | 0,5% |
| Respuestas correctas | 12,8% | 36,4% |

Los formatos de harness anadidos tarde en el entrenamiento partieron de un 42% a 54% de tareas resueltas.

## Requisitos de hardware

- VRAM estimada para inferencia: con pesos en float32 (repo de 0,7 GB) cabe en cualquier GPU con 2 GB o mas; en bfloat16 el peso ronda los 0,33 GB, por lo que la VRAM vendra dominada por la cache KV de contexto largo.
- Cache KV: solo las 4 capas globales mantienen cache completo; las locales guardan 255 tokens de claves/valores y un estado de convolucion de 3 tokens, lo que reduce drasticamente el coste de contexto largo frente a un transformer denso equivalente.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es suficiente; para lotes grandes o contexto de 128K conviene una A100 o H100.
- Despliegue: transformers >= 5.23 con `trust_remote_code=True` (el codigo de modelado viaja con los pesos). No se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la informacion disponible. Como referencia de categoria, el propio autor publica la familia Quark-150M:

| Modelo | Tipo | Contexto | Notas |
|---|---|---|---|
| Quark-150M-32K-Raw | Pre-anneal | 4K | Checkpoint al final de la fase de learning rate constante (~472B tokens) |
| Quark-150M-32K-Base | Base | 32K | Tras el anneal de 32K (~500B tokens) |
| Quark-150M-128K-Base | Base | 128K | Extendido a 128K (+10B tokens) |
| Quark-150M-128K-Zero | RL (GRPO) | 128K | Este modelo, sin SFT |
| Quark-150M-1M-Base | Base | 1M | Extendido a 1M (~0,75B tokens) |
| Quark-150M-1M-SFT | SFT | 1M | Chat, pensamiento privado y herramientas |
| Quark-150M-1M-RL | RL (GRPO) | 1M | SFT tras RL, entrenamiento en curso |

## Limitaciones y advertencias

- Artefacto de investigacion: el autor declara explicitamente que no es un producto y que no ha sido evaluado para uso en produccion.
- Seguridad no evaluada: su unico entrenamiento de seguridad es un conjunto reducido de tareas de refusal durante RL.
- Errores factuales y de razonamiento: como cualquier modelo pequeno, alucina y puede producir texto sesgado o danino.
- Solo ingles: no soporta otros idiomas de forma fiable.
- No usar para decisiones que afecten a personas ni desplegar sin evaluacion y salvaguardas propias.
- Rendimiento limitado: en su suite interna solo alcanza un 36,4% de respuestas correctas al final del entrenamiento.
- Requiere `trust_remote_code=True`: el codigo de modelado se ejecuta desde el repo, lo que implica revisarlo antes de usar en entornos sensibles.
- Entrenamiento detenido antes de agotar presupuesto: las puntuaciones seguian mejorando, por lo que el modelo no esta en su punto optimo.
- Sin datos de benchmarks estandar ni de latencia/throughput.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/empero-ai/Quark-150M-128K-Zero
- Modelo base: https://huggingface.co/empero-ai/Quark-150M-128K-Base
- Perfil del autor: https://huggingface.co/empero-ai
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
