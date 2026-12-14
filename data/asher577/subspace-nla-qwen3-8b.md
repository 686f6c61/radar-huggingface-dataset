# asher577/subspace-nla-qwen3-8b

## Resumen

Subspace NLA (Qwen3-8B, layer 24) es un autoencoder en lenguaje natural (NLA, *natural language autoencoder*) desarrollado por el usuario asher577. No es un modelo generativo de propósito general, sino una herramienta de interpretabilidad mecanicista: traduce activaciones internas de Qwen3-8B en descripciones legibles en texto y las reconstruye de vuelta a vectores. Concretamente, describe una activación de la capa 24 de Qwen3-8B bloque a bloque, apoyándose en un featurizador disperso por bloques (BSF) que descompone la activación en 16 componentes de subespacios de 64 dimensiones.

El sistema consta de dos piezas: un verbalizador (un Qwen3-8B afinado con LoRA fusionado en bf16) que escribe una descripción corta de cada componente, y un reconstructor (Qwen3-8B truncado a 25 capas más una cabeza lineal de 4096 a 4096) que mapea cada descripción de vuelta a un vector y lo proyecta sobre el subespacio del bloque correspondiente. El modelo solo funciona en conjunto con el BSF `asher577/bsf-qwen3-8b-l24`; no es utilizable de forma aislada.

La relevancia es doble: por un lado, ofrece una vía para inspeccionar qué representa un modelo en una capa concreta en lenguaje natural, útil para investigación en interpretabilidad; por otro, demuestra un entrenamiento con RL (GRPO) cuyo reward mide la fidelidad de reconstrucción de la dirección de la activación. La FVE retenida publicada es del 68,2 % para la activación completa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NLA sobre Qwen3-8B: verbalizador (Qwen3-8B con LoRA fusionado) + reconstructor (Qwen3-8B truncado a 25 capas + cabeza lineal 4096 a 4096) |
| Parametros totales | no disponible (repo de 27,4 GB; incluye verbalizador bf16 y reconstructor) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (generación limitada a 45 tokens por descripción) |
| Tipos de cuantizacion | no disponible (pesos en bf16 en formato Hugging Face) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (formato Hugging Face); `av/` verbalizador, `ar/` reconstructor + `value_head.safetensors` |

## Arquitectura y entrenamiento

El sistema se articula en tres etapas. La descomposición la realiza el BSF, que escribe la activación como `x ≈ act_scale * b_dec + Σ_g c_g`, donde `c_g` es el componente del bloque activo `g` (cada bloque es un subespacio de 64 dimensiones). La verbalización inyecta cada `c_g` por separado en el verbalizador: se aplica la plantilla `actor` de `nla_meta.yaml` como turno de usuario y, en la salida de la capa decodificadora 1, el residual `h` en el token marcador `㈎` (token 149705, dentro de `<concept>...</concept>`) se transforma en `h + |h| * c_g / |c_g|`. La generación está limitada a 45 tokens. La reconstrucción pasa cada descripción por la plantilla `critic`, toma el último estado oculto del reconstructor, lo reescala a norma sqrt(d), lo pasa por la cabeza lineal y proyecta la salida `p_g` sobre el span decodificador de 64 dimensiones del bloque `g`. La reconstrucción final es `x_hat = act_scale * b_dec + Σ_g |c_g| * P_g p_g / |P_g p_g|`.

El entrenamiento usó activaciones de una mezcla 50/50 de chat y texto web. Hubo un arranque en caliente supervisado con descripciones de componentes individuales escritas por Claude, filtradas por un juez de acuerdo con el componente, y el reconstructor se inicializó para mapear una descripción a su propio componente. Después se aplicó RL con GRPO durante 2.400 pasos de rollout de 128 prompts por 8 muestras, con acumulación de gradientes en dos pasos (1.200 actualizaciones del optimizador de 2.048 muestras cada una). El reward mide cuánto se aproxima la reconstrucción proyectada al componente del propio bloque. El verbalizador se entrenó como LoRA de rango 128 (fusionado en los pesos publicados) con penalización KL de 0,04 respecto al arranque en caliente, y el reconstructor se afinó por completo en paralelo. La FVE retenida en el paso publicado es del 68,2 % para la activación completa (200 filas retenidas, todos los bloques activos).

## Capacidades

- Descripción en lenguaje natural de componentes de activación de la capa 24 de Qwen3-8B, un bloque por descripción.
- Reconstrucción de vectores a partir de descripciones, con proyección sobre el subespacio del bloque correspondiente.
- Cálculo de FVE (fracción de varianza explicada) global y por bloque para evaluar la fidelidad de la lectura.
- Integración con el BSF `asher577/bsf-qwen3-8b-l24` para la descomposición en 16 bloques activos de 64 dimensiones.
- Detección y aviso de tokens "sumidero" (sink) con activaciones de más de 10 veces la norma mediana, cuyas lecturas son poco fiables.
- Modo `--chat` para leer el último token del mensaje en lugar de los tokens que añade la plantilla de chat.
- No soporta tool calling, agentes, visión, audio ni generación de texto de propósito general; es una herramienta de interpretabilidad.

## Casos de uso

- Investigación en interpretabilidad mecanicista: inspeccionar qué representa la capa 24 de Qwen3-8B en un punto concreto de un prompt, obteniendo descripciones legibles por bloque en lugar de vectores opacos.
- Análisis de representaciones por subespacio: estudiar cómo se distribuye la información entre los 16 bloques activos de una activación y qué bloques dominan en magnitud.
- Validación de hipótesis sobre circuitos internos: comparar la descripción verbalizada de una activación con la interpretación esperada del contexto de entrada para contrastar teorías sobre el modelo.
- Auditoría de comportamientos: detectar qué conceptos activa un texto de entrada en una capa intermedia, útil para estudiar sesgos o asociaciones no evidentes en la salida.
- Docencia y divulgación: mostrar de forma tangible cómo un transformer codifica información en activaciones intermedias mediante descripciones en lenguaje natural.
- Investigación sobre autoencoders en lenguaje natural: usar el sistema como referencia reproducible (con el código del repositorio `nla` y el script `hf_quickstart.py`) para comparar variantes de verbalización y reconstrucción.
- Evaluación de fidelidad de reconstrucción: medir FVE por bloque para identificar qué componentes se describen y reconstruyen mejor y cuáles son problemáticos.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| FVE retenida, activación completa (200 filas, todos los bloques activos) | 68,2 % |
| FVE por bloque (formula de referencia) | `1 - MSE(n(P_g p_g), n(c_g)) / 0,909` |
| FVE global (formula de referencia) | `1 - MSE(n(x_hat), n(x)) / 0,559` |
| FVE de reconstrucción del BSF (ejemplo del quickstart) | 0,698 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, ya que el modelo no es un modelo generativo de propósito general.

## Requisitos de hardware

- VRAM estimada para el quickstart: aproximadamente 20 GB en una sola GPU.
- Descargas necesarias para el quickstart: este repositorio (27 GB), el BSF (4 GB) y Qwen/Qwen3-8B (16 GB).
- GPU recomendadas: no disponible de forma explícita; por el requisito de 20 GB encajan GPUs con al menos 24 GB de VRAM (por ejemplo, RTX 4090, A100 40 GB, H100).
- Cabe en GPU de consumo: sí, en modelos con 24 GB o más de VRAM como la RTX 4090, siempre que se respete el requisito de unos 20 GB.
- Opciones de despliegue: el repositorio `nla` con `pip install -e . einops` y el script `scripts/hf_quickstart.py`; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (autoencoders en lenguaje natural o herramientas de interpretabilidad sobre Qwen3-8B).

## Limitaciones y advertencias

- El modelo solo funciona junto con el BSF `asher577/bsf-qwen3-8b-l24`; no es utilizable de forma aislada.
- Una lectura es la descripción del verbalizador de la activación, no una transcripción del texto: las frases citadas y los detalles específicos pueden ser erróneos y deben contrastarse con la entrada.
- Los tokens "sumidero" (sink), como los que añade la plantilla de chat tras el mensaje, llevan activaciones de más de 10 veces la norma mediana; sus lecturas son poco fiables y la FVE no lo detecta, porque esas activaciones apuntan casi en la misma dirección y se reconstruyen bien. El quickstart avisa en esos tokens y con `--chat` lee el último token del mensaje.
- Al cargar el reconstructor aparece un aviso de que `lm_head.weight` y `model.norm.weight` se inicializan de nuevo; es esperado, porque el reconstructor lee la última capa decodificadora y sustituye ambos por identidades.
- La generación está limitada a 45 tokens por descripción, lo que restringe la profundidad de cada lectura.
- No se documentan idiomas soportados ni sesgos conocidos.
- Licencia apache-2.0, que permite uso comercial, pero el modelo está pensado para investigación en interpretabilidad, no como componente de producción generativa.
- No se han publicado datos de latencia, throughput ni requisitos de hardware más allá del quickstart.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/asher577/subspace-nla-qwen3-8b
- BSF asociado: https://huggingface.co/asher577/bsf-qwen3-8b-l24
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Repositorio de código `nla` (helpers de inferencia en `nla/` y ejemplo `scripts/hf_quickstart.py`): mencionado en la model card, sin URL explícita disponible.
- Paper, blog o demo: no disponibles en la información proporcionada.
