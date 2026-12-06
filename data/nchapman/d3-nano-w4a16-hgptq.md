# nchapman/d3-nano-W4A16-HGPTQ

## Resumen

d3-nano-W4A16-HGPTQ es una version cuantizada a 4 bits del modelo vllm-sr/d3-nano, el clasificador multimodal de 2B parametros que el equipo de vLLM Semantic Router emplea para tareas de enrutamiento y clasificacion en una sola pasada. La cuantizacion la firma nchapman, autor independiente, y aplica el esquema W4A16 (pesos de 4 bits, activaciones de 16 bits) con transformadas de Hadamard y el formato compressed-tensors, manteniendo la cabeza de decision en BF16 exacto para no degradar las probabilidades calibradas.

El modelo resuelve un problema muy concreto: desplegar clasificacion de intenciones y enrutamiento semantico con latencia minima en GPUs modestas. Frente a los 4,12 GiB del modelo base en BF16, esta version ocupa 1,80 GiB en disco, una reduccion de 2,29x, lo que la hace viable en tarjetas de 4 GB o mas. La model card declara una coincidencia del 100% en la decision top-1 y una similitud coseno de logits de 0,9996 respecto al modelo de 16 bits.

Es relevante ahora porque los pipelines de enrutamiento en produccion exigen modelos pequenos, deterministas y baratos de servir, y esta cuantizacion demuestra que se puede recortar el coste de memoria sin alterar las decisiones. Esta pensada para el runtime warp34, que expone endpoints de inferencia sin decodificacion generativa (`/v1/decisions` y `/v1/systemone`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (familia qwen3_5), con backbone y codificador de vision cuantizados y cabeza de decision BF16 |
| Parametros totales | 2.213.241.664 (2,21B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W4A16 (pesos 4 bits, activaciones 16 bits) con Hadamard y compressed-tensors; cabeza de decision en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con compressed-tensors); repo de 2,0 GB |

## Arquitectura y entrenamiento

El modelo base es un transformer multimodal de 2,21B parametros de la familia qwen3_5, orientado a clasificacion zero-shot y extraccion de caracteristicas. Combina un backbone de lenguaje con un codificador de vision, y anade una cabeza de decision (`readout.safetensors`) que produce probabilidades calibradas para enrutamiento. No hay informacion disponible sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO en el modelo base.

La innovacion de esta version esta en la cuantizacion: se aplica GPTQ con transformadas de Hadamard sobre el backbone y el codificador de vision, mientras la cabeza de decision se conserva en BF16 exacto. Ese diseno busca preservar la calibracion de las probabilidades, que es lo que importa en un clasificador. La model card reporta coincidencia del 100% en la decision top-1 y similitud coseno de 0,9996 en los logits de readout frente al modelo BF16.

## Capacidades

- Clasificacion zero-shot y enrutamiento semantico en una sola pasada, sin decodificacion generativa.
- Inferencia de decisiones a traves de los endpoints `/v1/decisions` y `/v1/systemone` del runtime warp34.
- Procesamiento multimodal: incluye codificador de vision, por lo que admite entradas de imagen ademas de texto.
- Extraccion de caracteristicas (pipeline feature-extraction) para embeddings y similitud semantica.
- Probabilidades calibradas gracias a la cabeza de decision en BF16.
- No se documentan capacidades de tool calling, agentes multi-paso ni modo de razonamiento extendido.

## Casos de uso

- Enrutamiento de peticiones en produccion: el modelo clasifica la intencion de cada consulta y decide a que modelo o servicio derivarla, con latencia de una sola pasada y sin generar texto.
- Clasificacion de intenciones en atencion al cliente: etiqueta tickets o mensajes entrantes en categorias predefinidas para asignarlos al equipo adecuado.
- Moderacion y filtrado previo: clasifica contenido entrante antes de pasarlo a un modelo grande, reduciendo coste y latencia del pipeline.
- Enrutamiento multimodal: al incluir codificador de vision, puede clasificar consultas que combinan imagen y texto, por ejemplo para decidir si derivar a un modelo con vision.
- Despliegue en GPUs de gama baja: con 1,80 GiB en disco cabe en tarjetas de 4 GB, lo que permite servir clasificacion en hardware economico o en el borde.
- Deteccion de similitud semantica y deduplicacion: usando el pipeline de extraccion de caracteristicas para agrupar consultas o documentos parecidos.
- Enrutamiento de bajo coste en arquitecturas de "system one / system two": el endpoint `/v1/systemone` sugiere su uso como primera etapa rapida antes de invocar modelos mayores.

## Benchmarks y rendimiento

La model card no publica benchmarks estandar (MMLU, HumanEval, GSM8K, etc.). Los unicos datos de evaluacion disponibles son las metricas de fidelidad de la cuantizacion:

| Metrica | Resultado |
|---|---|
| Reduccion de VRAM frente a BF16 | 2,29x (1,80 GiB vs. 4,12 GiB) |
| Coincidencia top-1 con el modelo BF16 | 100,00% |
| Similitud coseno de logits de readout | 0,9996 |

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,80 GiB en W4A16, frente a 4,12 GiB en BF16.
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM; el modelo esta optimizado para ese umbral.
- Cabe en GPU de consumo: si, en tarjetas de 4 GB o superiores (por ejemplo, gama RTX xx50/xx60 con 4-8 GB).
- Opciones de despliegue: runtime warp34 (`warp34 serve nchapman/d3-nano-W4A16-HGPTQ`); al ser un modelo de transformers con safetensors y compressed-tensors, es compatible con el ecosistema transformers. No se documenta soporte explicito para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada; la model card solo indica que esta optimizado para inferencia de baja latencia sin decodificacion.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de alternativas comparables en la informacion proporcionada. La comparacion mas directa es con su propio modelo base:

| Modelo | Parametros | Cuantizacion | VRAM aproximada | Licencia |
|---|---|---|---|---|
| d3-nano-W4A16-HGPTQ | 2,21B | W4A16 | ~1,80 GiB | Apache 2.0 |
| vllm-sr/d3-nano (base) | 2,21B | BF16 | ~4,12 GiB | Apache 2.0 |

No disponible para el resto de alternativas de la misma categoria.

## Limitaciones y advertencias

- Al ser una cuantizacion a 4 bits, existe una perdida residual de precision, aunque la model card reporta coincidencia del 100% en top-1 y 0,9996 de similitud coseno; conviene validar en el dominio propio antes de produccion.
- La cabeza de decision se mantiene en BF16, por lo que el ahorro de memoria no es total respecto a un modelo puramente de 4 bits.
- No se documentan sesgos conocidos ni evaluaciones de robustez o alucinacion; al ser un clasificador y no un generador, el riesgo de alucinacion se limita a errores de clasificacion.
- No hay informacion sobre idiomas soportados; el rendimiento multilingue es desconocido.
- La longitud de contexto no esta disponible, lo que limita la planificacion de cargas con entradas largas.
- Esta optimizado para el runtime warp34; el soporte en otros motores de inferencia no esta garantizado.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base vllm-sr/d3-nano.
- El numero de descargas (106) y la ausencia de likes sugieren una adopcion todavia muy limitada; no hay validacion independiente de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nchapman/d3-nano-W4A16-HGPTQ
- Modelo base: https://huggingface.co/vllm-sr/d3-nano
- Runtime warp34: https://github.com/nchapman/warp34
- Laboratorio de cuantizacion: https://github.com/nchapman/warp34-quant-lab
- Coleccion de modelos de decision cuantizados: https://huggingface.co/collections/nchapman/decision-models-w4a16-hgptq-6b05056dfe6ebb9a6d419809
- Informe tecnico: TECHNICAL.md (referenciado en la model card, dentro del repo del modelo)
