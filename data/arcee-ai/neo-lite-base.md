# arcee-ai/Neo-Lite-Base

## Resumen

Neo-Lite-Base es un modelo de lenguaje base de tipo Mixture-of-Experts (MoE) disperso desarrollado por Arcee AI, primera generacion de su familia "Arcee Neo" junto con Neo-Flash-Base. Con 206.323.722.112 parametros totales (206B) y 4.070 millones de parametros activos por token (4,07B), esta disenado para generacion de texto y ajuste fino ulterior, no para uso conversacional directo.

La arquitectura `AfmoeForCausalLM` apila 40 capas de transformer (4 densas y 36 MoE) con hidden size de 1.920. Cada capa MoE contiene 512 expertos enrutados mas 1 experto compartido, y el router selecciona 4 expertos por token; esta duplicacion respecto a Trinity Large (256 expertos) busca aumentar la capacidad efectiva sin incrementar el coste de activacion. La ventana de contexto alcanza 524.288 tokens (512K), un salto sustancial frente a modelos base de tamano comparable.

Su relevancia actual radica en la combinacion de escala 206B con solo 4,07B de parametros activos por token, entrenamiento sobre 65 billones de tokens con datos sinteticos y una ventana de 512K, todo publicado con pesos en safetensors y un checkpoint preempaquetado EP4 en MXFP8 de 215 GB que reduce a la mitad la huella de descarga frente a BF16 (413 GB).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `AfmoeForCausalLM` (Mixture-of-Experts disperso) |
| Parametros totales | 206.323.722.112 (206B) |
| Parametros activos | 4,07B por token |
| Capas transformer | 40 (4 densas, 36 MoE) |
| Hidden size | 1.920 |
| Expertos por capa MoE | 512 enrutados + 1 compartido |
| Expertos activos por token | 4 enrutados + 1 compartido |
| Atencion | Grouped-query attention, 32 query heads y 8 key/value heads |
| Patron de atencion | 7 capas con sliding window de 128 tokens, seguidas de 1 capa de atencion completa |
| Longitud de contexto | 524.288 tokens (512K) |
| Vocabulario | 200.004 tokens (200.192 filas de embedding) |
| Tipos de cuantizacion | BF16 y MXFP8 (checkpoint prepacked EP4); no disponible el resto de formatos |
| Idiomas soportados | no disponible |
| Licencia | OpenMDW-1.1 (identificador `other`, con archivo `LICENSE` en el repo) |
| Formato de pesos | safetensors (BF16 y prepacked EP4) |

## Arquitectura y entrenamiento

Neo-Lite-Base es un transformer MoE con atencion GQA de 32 cabezas de consulta y 8 de clave/valor. La innovacion estructural clave es el aumento del numero de expertos enrutados por capa de 256 (en Trinity Large) a 512, manteniendo la seleccion de solo 4 expertos por token mas un experto compartido que procesa todos los tokens. El patron de atencion alterna 7 capas con sliding window de 128 tokens por cada capa de atencion completa, una estrategia que reduce el coste cuadratico a 512K de contexto. El tokenizador emplea un vocabulario de 200.004 tokens con 200.192 filas de embedding.

El entrenamiento se realizo sobre 65 billones de tokens, ampliando el corpus con datos sinteticos. Para equilibrar la carga entre los 512 expertos enrutados se utiliza SMEBU (Soft-clamped Momentum Expert Bias Updates), tecnica introducida previamente en Trinity Large: el sesgo de enrutamiento de cada experto se ajusta segun el volumen de tokens recibido y se suaviza con momentum a lo largo de los pasos de entrenamiento. No se ha publicado el detalle del post-entrenamiento ni de si hubo RLHF o DPO; la model card indica que dichos modelos post-entrenados se publicaran proximamente, junto con un informe tecnico.

## Capacidades

- Generacion de texto y completion en formato base: el checkpoint no ha recibido instruction tuning, por lo que se usa con prompts de texto plano sin plantilla de chat.
- Ajuste fino: los pesos BF16 estan pensados para fine-tuning posterior.
- Ventana de contexto de 512K tokens, adecuada para documentos extensos y tareas de contexto largo.
- Razonamiento multi-paso sobre secuencias largas gracias a la atencion hibrida (sliding window mas capas completas).
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible (el modelo es base, sin instruction tuning).
- Soporte de agentes: no disponible.
- Vision, audio u otras modalidades: no disponible.
- Capacidades especiales adicionales: no disponible.

## Casos de uso

- Generacion de codigo sobre repositorios completos: con 512K tokens de contexto se puede cargar un repositorio de tamano medio en una sola pasada y generar completions o documentacion tecnica coherente con el conjunto del codigo.
- Ajuste fino especifico de dominio: al ser un modelo base con 206B de parametros totales y solo 4,07B activos, permite especializarse por fine-tuning en un dominio concreto (legal, medico, financiero) manteniendo un coste de inferencia bajo tras el comportamiento disperso.
- Resumen y navegacion de documentos largos: informes anuales, expedientes judiciales o libros tecnicos que superan ampliamente los 100K tokens caben en una sola ventana, evitando pipelines de chunking y reordenacion.
- Analisis de logs y trazas de sistemas: la ventana de 512K permite ingerir series completas de logs de un servicio y pedir extraccion de patrones o deteccion de anomalias en el rango completo.
- Investigacion en modelos MoE: el checkpoint con 512 expertos por capa y SMEBU documentado sirve como material experimental para estudios de enrutamiento, balanceo de carga y eficiencia de atencion dispersa.
- Base para modelos instruct-tuned internos: al publicarse los pesos base antes que los modelos post-entrenados, equipos con capacidad de post-entrenamiento pueden aplicar sus propios datos de instruccion y obtener una variante propia.
- Deduplicacion y generacion de datos sinteticos a gran escala: el entrenamiento se enriquecio con datos sinteticos y el modelo puede reutilizarse como generador de corpus en pipelines de investigacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica evaluacion mostrada en la model card es Uncheatable Eval (code loss, split de octubre, en bits por byte), donde se afirma que Neo-Lite-Base y Neo-Flash-Base obtienen una perdida inferior a Trinity Large frente a compute de entrenamiento, pero no se ofrecen valores numericos concretos.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 410 y 420 GB en BF16 para los pesos completos; alrededor de 215 GB con el checkpoint prepacked EP4 en MXFP8 (los pesos de expertos se reparten entre 4 rangos de expert parallelism, 128 expertos por capa y rango).
- GPUs recomendadas: el autor ha probado la carga BF16 y el despliegue en vLLM sobre cuatro NVIDIA GB300; no se han documentado configuraciones validas con A100, H100 o RTX.
- Cabe en GPU consumer: no, en ninguna configuracion documentada; el modelo requiere al menos 200 GB de VRAM repartida en varios aceleradores.
- Opciones de despliegue: Transformers 5.27.1 con accelerate 1.16.0 y safetensors 0.8.0 (Python 3.12, CUDA 13.0, torch 2.14.0); vLLM mediante la imagen `vllm/vllm-openai:afmoe2` con `--trust-remote-code`, expert parallelism, tensor parallel de 4 y backend Triton para MoE y atencion; no hay soporte documentado de llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible; la configuracion de referencia usa `--max-num-seqs 8`, `--max-num-batched-tokens 4096` y `--max-model-len 32768` sobre cuatro GB300, sin cifras publicadas.
- Nota de despliegue: la carga en Transformers requiere `trust_remote_code=True`, `use_kernels=False` y la variable de entorno `HF_DEACTIVATE_ASYNC_LOAD=1`; el almacenamiento en disco del repo completo es de 627,8 GB.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Neo-Lite-Base | 206B | 4,07B | 512K | OpenMDW-1.1 | Hugging Face (`arcee-ai/Neo-Lite-Base`) |
| Trinity Large Base | no disponible | no disponible | no disponible | no disponible | Hugging Face (`arcee-ai/Trinity-Large-Base`) |
| Neo-Flash-Base | no disponible | no disponible | no disponible | no disponible | Hugging Face (`arcee-ai/Neo-Flash-Base`) |

No se dispone de datos de benchmarks comparativos ni de especificaciones detalladas de los modelos de referencia mas alla de que Neo-Lite-Base duplica el numero de expertos enrutados respecto a Trinity Large (512 frente a 256) y que en Uncheatable Eval ambos modelos Neo presentan menor Lost en codigo que Trinity Large.

## Limitaciones y advertencias

- Es un modelo base sin instruction tuning: no respeta plantillas de chat, no sigue instrucciones de forma fiable y debe usarse con prompts de texto plano.
- Riesgo de alucinacion y salidas erroneas o sesgadas: la model card advierte explicitamente de que el texto generado puede contener errores o reflejar sesgos de los datos de entrenamiento.
- Idiomas soportados no documentados: no se especifica cobertura linguistica, por lo que no se recomienda asumir soporte multilingue sin validacion previa.
- Licencia OpenMDW-1.1 identificada como `other` en el Hub: conviene revisar el archivo `LICENSE` antes de cualquier uso comercial, ya que no se detallan en la informacion disponible las restricciones concretas.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo remoto del repositorio, con el riesgo asociado en entornos de produccion.
- Huella de almecenamiento y computo elevada: 627,8 GB de repo completo y despliegue validado solo en cuatro GB300; no hay evidencia de funcionamiento en hardware de gama inferior.
- La ventana de 512K es la maxima teorica declarada, pero la configuracion de vLLM probada por el autor limita `--max-model-len` a 32.768 tokens, por lo que el rendimiento a 512K no esta verificado publicamente.
- No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K), lo que dificulta la comparacion con alternativas.

## Enlaces

- Hugging Face: https://huggingface.co/arcee-ai/Neo-Lite-Base
- Checkpoint prepacked EP4: https://huggingface.co/arcee-ai/Neo-Lite-Base/tree/main/prepacked/ep4
- Neo-Flash-Base: https://huggingface.co/arcee-ai/Neo-Flash-Base
- Trinity Large Base: https://huggingface.co/arcee-ai/Trinity-Large-Base
- Imagen de evaluacion Uncheatable Eval: https://huggingface.co/arcee-ai/Neo-Lite-Base/resolve/main/assets/uncheatable-eval.png
- Licencia en el repositorio: https://huggingface.co/arcee-ai/Neo-Lite-Base/resolve/main/LICENSE
