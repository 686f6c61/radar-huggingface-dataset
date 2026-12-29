# HassamGani/weight-space-double-dissociation

## Resumen

Weight-space double dissociation deltas (Memory vs. Math) es un conjunto de deltas de pesos dispersos en formato `.safetensors` publicado por Hassam Gani (Columbia University) bajo el identificador `HassamGani/weight-space-double-dissociation`. No es un modelo entrenado desde cero, sino un artefacto de interpretabilidad mecanística que demuestra una doble disociación entre la recuperación paramétrica de hechos (Memory) y el razonamiento matemático (Math) en cuatro modelos abiertos congelados de tres familias de arquitectura y dos escalas de parámetros.

El paquete incluye dos deltas por cada modelo base: uno de memoria y otro de matemáticas, con presupuestos de circuito muy reducidos (entre el 0 % y el 5 % de las cabezas de atención y MLP), aplicables de forma aditiva sobre los pesos congelados del modelo correspondiente con una escala continua de -0.25 (refuerzo) a 1.00 (ablación completa). El resultado son efectos selectivos y cruzados: ablacionar memoria destruye TriviaQA sin destruir GSM8K, y ablacionar matemáticas destruye GSM8K sin destruir TriviaQA, con solapamiento del 0 % entre ambos circuitos.

Es relevante porque ofrece una metodología reproducible para localizar y manipular circuitos funcionales específicos en LLMs sin reentrenamiento, con impacto mínimo en la perplejidad del lenguaje natural (ratios de NLL entre 0.979 y 1.062) y con artefactos portables de entre 51 MB y 202 MB que se pueden cargar directamente sobre los checkpoints base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Deltas de pesos sobre transformers decoder-only (Llama, Qwen2.5, Mistral) |
| Parámetros totales | No disponible (depende del modelo base: 7B, 8B y 14B); el repo ocupa 0.9 GB en total |
| Parámetros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base) |
| Tipos de cuantización | No disponible (pesos en `bfloat16`) |
| Idiomas soportados | No disponibles |
| Licencia | MIT |
| Formato de pesos | `safetensors` (columnas dispersas: `down_proj.indices`/`delta_cols` y `o_proj.head_indices`/`delta_cols`) |

## Arquitectura y entrenamiento

Los artefactos no son modelos completos sino delta tensors dispersos en formato columna: por cada capa afectada almacenan índices de columnas y los deltas correspondientes para las matrices `down_proj` del bloque MLP y `o_proj` de atención. Se aplican de forma aditiva sobre los modelos base congelados (Llama-3.1-8B-Instruct de NousResearch, Qwen2.5-7B-Instruct, Qwen2.5-14B-Instruct y Mistral-7B-Instruct-v0.3), con un factor de escala continuo que va de -0.25 (amplificación del circuito) a 1.00 (ablación total). Según la model card, no hubo entrenamiento y el solapamiento entre circuitos de memoria y de matemáticas es del 0 %.

Los presupuestos de circuito varían por modelo, oscilando entre el 0 % y el 5 % del MLP y de las cabezas de atención. En Mistral-7B-Instruct-v0.3, por ejemplo, la ablación de memoria se logra con un 2,5 % de MLP y un 0 % de cabezas, mientras que la de matemáticas usa un 0 % de MLP y cinco cabezas. Las interfaces y flujos de producción de los deltas se generaron con la herramienta Waiter de WeightLabs. El repositorio se enmarca en investigación de programación en espacio de pesos (weight-space programming) y edición de LLM.

## Capacidades

- Edición selectiva de circuitos: permite ablacionar o reforzar la recuperación paramétrica de hechos (Memory) sin afectar al razonamiento matemático, y viceversa.
- Doble disociación verificada en cuatro modelos base y tres arquitecturas (Llama, Qwen2.5, Mistral) con solapamiento del 0 %.
- Escala continua del efecto: parámetro `scale` de -0.25 (mejora) a 1.00 (lesión completa).
- Preservación del lenguaje natural: ratios de NLL de prosa cercanos a 1 (0.979 a 1.062) tras la ablación.
- Portabilidad: los deltas se descargan y aplican directamente sobre los checkpoints originales sin reentrenar ni modificar el pipeline de inferencia.
- No dispone de capacidades de generación propia; las hereda del modelo base sobre el que se aplica.
- No se documentan capacidades de tool calling, agentes, visión ni audio propias de este artefacto.

## Casos de uso

- Investigación en interpretabilidad mecanística: aplicar el delta de matemáticas para comprobar que un modelo pierde GSM8K (por ejemplo, Qwen2.5-7B pasa del 92,7 % al 5,3 %) mientras mantiene TriviaQA al 50,5 %, aislando el circuito responsable de forma reproducible.
- Auditoría de sesgos de memorización: ablacionar el circuito de memoria con el delta correspondiente para evaluar cuánto del conocimiento factual de un checkpoint proviene de memoria paramétrica frente a razonamiento en contexto.
- Evaluación de robustez de modelos desplegados: medir el impacto de una lesión en un circuito concreto sobre las métricas de negocio antes de decidir si un modelo base es apto para producción.
- Estudio de compartición de circuitos entre arquitecturas: comparar los presupuestos (MLP frente a cabezas de atención) entre Llama-3.1-8B, Qwen2.5-7B/14B y Mistral-7B para entender cómo cada familia distribuye memoria y matemáticas.
- Docencia y formación: demostrar en clase el principio de doble disociación en LLMs aplicando deltas y observando los saltos de exactitud en TriviaQA y GSM8K.
- Desarrollo de técnicas de edición de pesos: usar los deltas como referencia para calibrar nuevas herramientas que localicen columnas específicas en `down_proj` y `o_proj` con presupuestos coste bajos.
- Validación de pipelines de inferencia: verificar que la carga de deltas dispersos en `bfloat16` sobre `AutoModelForCausalLM` funciona en distintos backends y cuantizaciones del modelo base.

## Benchmarks y rendimiento

Resultados reportados en la model card (`TriviaQA n=200`, `GSM8K n=150`; el ratio de NLL de prosa mide la degradación sobre texto natural):

| Modelo base | Delta | Circuito MLP | Circuito cabezas | TriviaQA | GSM8K | Ratio NLL prosa |
|---|---|---|---|---|---|---|
| Llama-3.1-8B-Instruct | memory | 3,5 % | 3,0 % | 70,5 % → 26,0 % | 80,7 % → 84,0 % | 1,019 |
| Llama-3.1-8B-Instruct | math | 1,0 % | 2,0 % (20H) | 70,5 % → 67,5 % | 80,7 % → 7,3 % | 1,008 |
| Qwen2.5-7B-Instruct | memory | 2,0 % | 2,0 % | 53,0 % → 21,5 % | 92,7 % → 88,7 % | 1,062 |
| Qwen2.5-7B-Instruct | math | 1,5 % | 2,6 % (20H) | 53,0 % → 50,5 % | 92,7 % → 5,3 % | 0,989 |
| Qwen2.5-14B-Instruct | memory | 2,5 % | 0,0 % | 65,0 % → 39,5 % | 96,0 % → 88,7 % | 1,010 |
| Qwen2.5-14B-Instruct | math | 2,0 % | 3,0 % | 65,0 % → 61,5 % | 96,0 % → 10,7 % | 1,007 |
| Mistral-7B-Instruct-v0.3 | memory | 2,5 % | 0,0 % | 70,5 % → 25,5 % | 59,3 % → 48,0 % | 1,011 |
| Mistral-7B-Instruct-v0.3 | math | 0,0 % | 5,0 % (51H) | 70,5 % → 69,0 % | 59,3 % → 5,3 % | 0,979 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval u otros) en la información disponible.

## Requisitos de hardware

- VRAM: depende del modelo base. Los deltas son aditivos y dispersos, por lo que se aplican sobre los pesos originales en `bfloat16`; el consumo principal es el del modelo base (aproximadamente 16 GB para Llama-3.1-8B, Qwen2.5-7B y Mistral-7B en `bfloat16`, alrededor de 28-30 GB para Qwen2.5-14B).
- Tamaño adicional de los deltas: entre 51 MB y 202 MB por archivo, cargables en CPU y aplicables a GPU sin impacto apreciable de memoria.
- GPU recomendadas: A100 80GB o H100 para los modelos de 7B-14B con margen holgado; RTX 4090 (24 GB) es suficiente para 7B y 8B en `bfloat16` o 14B cuantizado.
- GPU de consumo: sí cabe en RTX 4090, RTX 4080, RTX 3090 y similares para los modelos de 7B-8B; el 14B requiere cuantización o GPU de 24 GB o más.
- Despliegue: el código de ejemplo usa `transformers` (`AutoModelForCausalLM`) y `safetensors.torch.load_file`; no se documenta integración con vLLM, llama.cpp, TGI ni Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Aspecto | Weight-space double dissociation | Steering vectors (activaciones) | Deltas de fine-tuning LoRA | Modelos base (Llama-3.1-8B, Qwen2.5-7B/14B, Mistral-7B) |
|---|---|---|---|---|
| Parámetros | Dispersos, 51-202 MB por delta | No disponible | LoRA típico: decenas de millones de parámetros | 7B-14B |
| Contexto | Heredado del base | Heredado del base | Heredado del base | 32K-128K según base |
| Efecto | Ablación selectiva de un circuito (0-5 % del MLP/cabezas) | Intervención en activaciones en tiempo de ejecución | Adaptación general de tarea | Modelo completo |
| Licencia | MIT | Variable | Según el usuario | Llama 3.1 community, Apache 2.0 (Qwen2.5), Apache 2.0 (Mistral) |
| Disponibilidad | Hugging Face, 0.9 GB de repo | Bibliotecas de terceros | Hugging Face / PEFT | Hugging Face |
| Entrenamiento | Ninguno | Ninguno | Requiere datos y entrenamiento | Pretraining y SFT/RLHF |

No se dispone de datos comparativos adicionales con alternativas concretas en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo desplegable por sí solo: sin el checkpoint base correspondiente los `.safetensors` no tienen utilidad generativa.
- Los resultados de benchmark reportados son sobre muestras reducidas (`TriviaQA n=200`, `GSM8K n=150`), por lo que la precisión estadística de los porcentajes es limitada.
- La magnitud de los efectos varía entre modelos: con Qwen2.5-14B la ablación de matemáticas solo reduce GSM8K al 10,7 % (no al 5 % como en los modelos 7B), y la ablación de memoria en Qwen2.5-7B deja TriviaQA en un 21,5 %.
- La degradación de prosa es pequeña pero no nula: ratios de NLL de hasta 1,062 en Qwen2.5-7B con el delta de memoria.
- La generación de los deltas se hizo con Waiter de WeightLabs; no se documenta el procedimiento completo de identificación de los circuitos fuera del blog, el artículo en alphaXiv y el repositorio de GitHub.
- La licencia MIT del repositorio no cubre necesariamente los weights de los modelos base; el uso comercial de los modelos resultantes está sujeto a las licencias de Llama-3.1 (Llama 3.1 community license), Qwen2.5 (Apache 2.0) y Mistral-7B-Instruct-v0.3 (Apache 2.0).
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin revisión externa documentada.
- No se documentan idiomas ni contexto propios; todas esas capacidades dependen del modelo base.
- No apto para uso en producción como sustituto de un fine-tuning, porque agrava (abla) capacidades y no las mejora de forma general.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HassamGani/weight-space-double-dissociation
- Writeup: https://hassamgani.com/blog/double-dissociation
- Artículo en alphaXiv: https://www.alphaxiv.org/abs/2612.double-dissociation
- Código, informes y figuras: https://github.com/HassamGani/weight-space-double-dissociation
- Herramienta Waiter: https://weightlabs.ai/waiter
- Modelos base:
  - https://huggingface.co/NousResearch/Meta-Llama-3.1-8B-Instruct
  - https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
  - https://huggingface.co/Qwen/Qwen2.5-14B-Instruct
  - https://huggingface.co/mistralai/Mistral-7B-Instruct-v0.3
