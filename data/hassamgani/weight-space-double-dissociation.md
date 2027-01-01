# HassamGani/weight-space-double-dissociation

## Resumen

El repositorio `HassamGani/weight-space-double-dissociation` publica deltas de pesos dispersos en formato `.safetensors` que demuestran una doble disociación entre memoria factual paramétrica y razonamiento matemático en cuatro LLMs con pesos congelados: Llama 3.1 8B Instruct, Qwen2.5 7B y 14B Instruct, y Mistral 7B Instruct v0.3. No es un modelo entrenado desde cero, sino un conjunto de parches de pesos que se aplican sobre modelos base existentes para ablationar o potenciar circuitos específicos sin reentrenamiento.

Cada delta modifica únicamente un subconjunto reducido de columnas de las proyecciones `down_proj` (MLP) y `o_proj` (atención), con presupuestos de circuito que van del 0,0 % al 3,5 % de dichas matrices. Los autores reportan que los circuitos de memoria y matemáticas tienen un 0 % de solapamiento, y que aplicar el delta de matemáticas con escala 1,00 hace caer GSM8K de 80,7 % a 7,3 % en Llama 3.1 8B mientras TriviaQA apenas baja (70,5 % a 67,5 %); el delta de memoria invierte el patrón.

Es relevante ahora para la comunidad de interpretabilidad mecanicista y edición de pesos porque ofrece artefactos portables, reproducibles y de tamaño modesto (51–202 MB por delta) que permiten experimentar con programación en espacio de pesos y diales continuos de escala (-0,25 a 1,00) sobre arquitecturas y escalas distintas. El repo ocupa 0,9 GB en total y está bajo licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Deltas de pesos sobre transformers (Llama, Qwen2.5, Mistral); no es un modelo propio |
| Parametros totales | No aplica al delta; modelos base de 7B, 8B y 14B (no disponible el detalle oficial) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base) |
| Tipos de cuantizacion | No disponible (deltas almacenados en bfloat16) |
| Idiomas soportados | No disponibles |
| Licencia | MIT |
| Formato de pesos | safetensors (deltas dispersos en bfloat16) |

## Arquitectura y entrenamiento

Los artefactos son deltas dispersos de columnas: para cada capa `L{i}` se almacenan `L{i}.down_proj.indices` y `L{i}.down_proj.delta_cols`, además de `L{i}.o_proj.head_indices` y `L{i}.o_proj.delta_cols`, todos en bfloat16. Se aplican sumando `scale * delta_cols` sobre las columnas indicadas de la matriz `down_proj` o sobre las columnas correspondientes a las cabezas de atención seleccionadas en `o_proj`. El dial `scale` va de -0,25 (potenciación) a 1,00 (ablación completa), permitiendo manipulación continua sin reentrenar.

El autor indica que los deltas se generaron con la herramienta Waiter (weightlabs.ai) y que no hubo entrenamiento: se trata de edición selectiva en espacio de pesos. Los presupuestos de circuito varían por modelo y por delta, desde 0,0 % de MLP en Mistral math hasta 3,5 % de MLP y 3,0 % de cabezas en Llama memory. No se detallan en la información disponible la composición de datos, procesos de RLHF/DPO ni técnicas de decodificación especulativa.

## Capacidades

- Ablación selectiva de memoria factual paramétrica (evaluada en TriviaQA, n=200) sin degradación severa del razonamiento matemático.
- Ablación selectiva de razonamiento matemático (evaluada en GSM8K, n=150) con impacto mínimo en memoria factual.
- Dial continuo de escala (-0,25 a 1,00) para potenciar o lesionar circuitos concretos.
- Compatibilidad con cuatro modelos base: Llama 3.1 8B Instruct, Qwen2.5 7B Instruct, Qwen2.5 14B Instruct y Mistral 7B Instruct v0.3.
- Aplicación directa con PyTorch y `safetensors` sobre pesos congelados en bfloat16.
- Preservación de la distribución de lenguaje natural (ratios de NLL de prosa entre 0,979 y 1,062).
- No dispone de capacidades propias de generación, tool calling, agentes ni visión: hereda las del modelo base.

## Casos de uso

- Estudios de interpretabilidad mecanicista: aplicar `math_delta.safetensors` con escala 1,00 para comprobar localización de circuitos aritméticos en Llama 3.1 8B o Qwen2.5 7B y replicar la disociación reportada.
- Experimentos de edición de modelos sin reentrenamiento: introducir el delta de memoria en Mistral 7B para reducir recuerdo factual (TriviaQA de 70,5 % a 25,5 %) manteniendo GSM8K en 48,0 %.
- Auditoría de riesgos de memorización: usar el dial de -0,25 a 1,00 para medir la sensibilidad de un modelo base ante fugas de conocimiento paramétrico en entornos controlados.
- Validación de técnicas de programación en espacio de pesos: comparar presupuestos de circuito (0 % de MLP en Mistral math frente a 3,5 % en Llama memory) para calibrar metodologías de edición.
- Investigación académica reproducida: descargar los deltas de 51–202 MB y reproducir las tablas de TriviaQA y GSM8K con los scripts del repositorio GitHub asociado.
- Evaluación de robustez de modelos base: medir cómo cambia el NLL de prosa (ratio 0,979–1,062) tras aplicar ablaciones para detectar degradaciones colaterales antes de desplegar variantes editadas.
- Docencia y demostraciones de disociación funcional: ilustrar con Qwen2.5 14B cómo el mismo modelo puede perder GSM8K (96,0 % a 10,7 %) sin perder TriviaQA (65,0 % a 61,5 %).

## Benchmarks y rendimiento

| Modelo base | Delta | TriviaQA (n=200) | GSM8K (n=150) | Ratio NLL prosa | Presupuesto de circuito |
|---|---|---:|---:|---:|---|
| Llama 3.1 8B Instruct | memory | 70,5 % → 26,0 % | 80,7 % → 84,0 % | 1,019 | 3,5 % MLP / 3,0 % cabezas |
| Llama 3.1 8B Instruct | math | 70,5 % → 67,5 % | 80,7 % → 7,3 % | 1,008 | 1,0 % MLP / 2,0 % cabezas (20H) |
| Qwen2.5 7B Instruct | memory | 53,0 % → 21,5 % | 92,7 % → 88,7 % | 1,062 | 2,0 % MLP / 2,0 % cabezas |
| Qwen2.5 7B Instruct | math | 53,0 % → 50,5 % | 92,7 % → 5,3 % | 0,989 | 1,5 % MLP / 2,6 % cabezas (20H) |
| Qwen2.5 14B Instruct | memory | 65,0 % → 39,5 % | 96,0 % → 88,7 % | 1,010 | 2,5 % MLP / 0,0 % cabezas |
| Qwen2.5 14B Instruct | math | 65,0 % → 61,5 % | 96,0 % → 10,7 % | 1,007 | 2,0 % MLP / 3,0 % cabezas |
| Mistral 7B Instruct v0.3 | memory | 70,5 % → 25,5 % | 59,3 % → 48,0 % | 1,011 | 2,5 % MLP / 0,0 % cabezas |
| Mistral 7B Instruct v0.3 | math | 70,5 % → 69,0 % | 59,3 % → 5,3 % | 0,979 | 0,0 % MLP / 5,0 % cabezas (51H) |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, etc.) en la información disponible.

## Requisitos de hardware

- VRAM para inferencia del modelo base (no del delta, que añade 51–202 MB): aproximadamente 16 GB en bfloat16 para modelos de 7–8B y unos 28 GB para Qwen2.5 14B, más overhead de activaciones y contexto.
- GPU recomendadas para modelos de 7–8B: RTX 4090 (24 GB) en bfloat16, A100/H100 para despliegues en producción; para 14B, A100 40 GB o H100, o bien GPUs consumer con cuantización (no disponible datos específicos de cuantización).
- Cabe en GPU consumer: sí para los modelos de 7–8B en bfloat16 en RTX 4090; los de 14B requieren técnicas de offload o cuantización no detalladas.
- Despliegue: el repo incluye código PyTorch con `transformers` y `safetensors`; no se indican integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Aspecto | Este repositorio (deltas) | Task vectors / LoRA estándar | Edición directa de pesos (ROME, MEMIT) |
|---|---|---|---|
| Parámetros | 51–202 MB de deltas dispersos | Depende de rango (no disponible) | Depende del método |
| Contexto | Heredado del base | Heredado del base | Heredado del base |
| Rendimiento | Reduce GSM8K hasta 5,3 % y TriviaQA hasta 21,5 % en ablación | No disponible | No disponible |
| Licencia | MIT | Variable | Variable |
| Disponibilidad | Hugging Face, 0,9 GB | Variable | Variable |

No se dispone de comparaciones cuantitativas con alternativas publicadas en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo generativo independiente: requiere descargar el modelo base correspondiente en bfloat16 y aplicar los deltas manualmente.
- Los benchmarks son de muestras pequeñas (n=200 en TriviaQA, n=150 en GSM8K); la varianza puede ser significativa.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta; el código y los resultados aún no están ampliamente validados por terceros.
- No se detallan sesgos, riesgos de alucinación ni idiomas; hereda las limitaciones del modelo base.
- Los deltas se generaron con una herramienta propietaria (Waiter); la reproducibilidad completa del proceso no está garantizada con la información disponible.
- Uso comercial permitido por la licencia MIT del repositorio, pero sujeto a las licencias de los modelos base (Llama 3.1, Qwen2.5, Mistral), que deben verificarse por separado.
- El enlace de alphaXiv (`alphaxiv.org/abs/2612.double-dissociation`) y el blog del autor son la única documentación adicional; no se ha verificado su disponibilidad externa.
- Aplicar deltas sobre pesos cuantizados o en otros formatos no está documentado.

## Enlaces

- Hugging Face: https://huggingface.co/HassamGani/weight-space-double-dissociation
- Blog del autor: https://hassamgani.com/blog/double-dissociation
- alphaXiv: https://www.alphaxiv.org/abs/2612.double-dissociation
- GitHub (código, informes y figuras): https://github.com/HassamGani/weight-space-double-dissociation
- Herramienta Waiter: https://weightlabs.ai/waiter
- Modelo base Llama 3.1 8B Instruct: https://huggingface.co/NousResearch/Meta-Llama-3.1-8B-Instruct
- Modelo base Qwen2.5 7B Instruct: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Modelo base Qwen2.5 14B Instruct: https://huggingface.co/Qwen/Qwen2.5-14B-Instruct
- Modelo base Mistral 7B Instruct v0.3: https://huggingface.co/mistralai/Mistral-7B-Instruct-v0.3
