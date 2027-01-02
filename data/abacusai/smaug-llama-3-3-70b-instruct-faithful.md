# abacusai/Smaug-Llama-3.3-70B-Instruct-Faithful

## Resumen

Smaug-Llama-3.3-70B-Instruct-Faithful es un modelo de resumen fiel derivado de meta-llama/Llama-3.3-70B-Instruct y desarrollado por Abacus.AI. Su objetivo concreto es reducir la tasa de alucinacion en tareas de resumen: mantiene el contenido ligado al documento fuente, sin hechos externos ni numeros, nombres o causas inventados. Forma parte de la familia DIAL (Dynamic Inference-Time Activation Levels), una tecnica de Abacus.AI que modifica el comportamiento del modelo mediante un fichero de niveles de activacion (9,2 MB en este caso) sin necesidad de fine-tune, adaptador ni system prompt. En este checkpoint el DIAL ya esta fusionado en los pesos, por lo que se usa exactamente igual que el modelo base.

Cuenta con 70.553.706.496 parametros en precision bf16 (repositorio de 141,1 GB) y hereda la arquitectura y la ventana de contexto del Llama 3.3 base. Su relevancia actual radica en los resultados declarados sobre el conjunto publico del leaderboard de alucinaciones de Vectara: la tasa HHEM-2.1-Open baja del 2,49% al 0,50% en bf16 y del 2,09% al 0,30% en FP8, manteniendo una tasa de respuesta del 100%.

La ficha se publica el 19 de diciembre de 2026 con actualizacion el 2 de enero de 2027, coincidiendo con el anuncio de DIAL en el blog de Abacus.AI. El modelo no dispone de modo de razonamiento (thinking mode).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.3); DIAL fusionado en pesos |
| Parametros totales | 70.553.706.496 |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (los ejemplos de despliegue usan 32K) |
| Tipos de cuantizacion | bf16 nativo; FP8 cuantizado en carga con vLLM; GGUF (IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0) en el repo GGUF |
| Idiomas soportados | No disponible |
| Licencia | Llama 3.3 Community License |
| Formato de pesos | safetensors (141,1 GB); GGUF en repositorio separado |

## Arquitectura y entrenamiento

El modelo parte de meta-llama/Llama-3.3-70B-Instruct, un transformer decoder-only de 70.553.706.496 parametros. Sobre esa base, Abacus.AI aplica DIAL (Dynamic Inference-Time Activation Levels): un fichero de niveles de activacion de 9,2 MB que altera el comportamiento del modelo sin fine-tune, sin adaptador y sin system prompt. En esta version el DIAL esta integrado en los pesos y los pesos del `down_proj` aparecen reescalados, por lo que el resultado es un checkpoint modificado del modelo base.

La documentacion del autor indica que el DIAL se ha orientado a fidelidad extractiva en resumen (sin hechos externos ni datos inventados). No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO adicionales. La evaluacion declarada se realiza con decodificacion greedy, que es la configuracion asociada a las cifras publicadas.

## Capacidades

- Resumen fiel de documentos con restriccion de no introducir informacion ajena a la fuente.
- Generacion de texto en formato chat, mediante chat template estandar de Llama.
- Razonamiento matematico de nivel escolar: en GSM8K pasa de 194 a 196 aciertos sobre 200.
- Cobertura de respuesta: tasa del 100% frente al 99,9% del modelo base.
- Capacidad para documentos largos: evaluado sobre articulos de 500 a 3.000 palabras.
- No dispone de thinking mode ni de etiquetas think.
- Capacidades de tool calling, agentes, vision o audio: no disponibles en la informacion proporcionada.

## Casos de uso

- Resumen fiel de informes tecnicos y contractuales: el checkpoint reduce la tasa HHEM-2.1 a 0,50% en bf16 y 0,30% en FP8, lo que lo hace adecuado para ressumen de documentos donde un dato inventado tiene coste legal o de negocio.
- Sistema de resumen para RAG sobre corpus propios: al degradar la alucinacion de 29,4% a 10,2% segun el juez automatico en articulos largos, se usa como paso de sintesis final tras la recuperacion de pasajes.
- Boletin de noticias o briefing diario: los documentos fuente permiten un prompt por chat template y decodificacion greedy, con una tasa de respuesta del 100% en el conjunto publico de Vectara.
- Analisis de documentacion regulatoria o financiera: la restriccion de "solo la fuente" evita atribuir cifras o causas no presentes, reduciendo la carga de revision humana.
- Resumen de articulos largos para bases de conocimiento internas: evaluado sobre 500 articulos de 500 a 3.000 palabras con cifras de fidelidad verificadas por el autor.
- Servicio de resumen en produccion tras API: se despliega en vLLM en bf16 con tensor-parallel 4 o en FP8 con tensor-parallel 2, o en GGUF con llama-server/Ollama para entornos locales.
- Evaluacion comparativa de fidelidad: sirve como referencia para medir la degradacion de alucinacion del propio pipeline de un equipo frente al Llama 3.3 base.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados de forma independiente):

| Metrica | Modelo base | Con DIAL | Cambio |
|---|---:|---:|---:|
| HHEM-2.1-Open, tasa de alucinacion, bf16 (menor es mejor) | 2,49% | 0,50% | −1,99 puntos |
| HHEM-2.1-Open, tasa de alucinacion, FP8 (menor es mejor) | 2,09% | 0,30% | −1,79 puntos |
| HHEM, 500 articulos largos propios, bf16 (menor es mejor) | 3,00% | 0,00% | −3,00 puntos |
| Articulos largos con afirmacion no respaldada, juez automatico (menor es mejor) | 29,4% | 10,2% | −19,2 puntos |
| Tasa de respuesta | 99,9% | 100% | +0,1 puntos |
| GSM8K (aciertos sobre 200) | 194 | 196 | +2 |

El conjunto publico de Vectara usado en la evaluacion consta de 1.006 documentos. En FP8, el checkpoint produce 3 resumenes marcados sobre 1.006. Los resultados se obtuvieron con decodificacion greedy. No se publican resultados de MMLU, HumanEval ni otros benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM en bf16: aproximadamente 141 GB de pesos; el repositorio mide 141,1 GB.
- VRAM en FP8: cuantizacion en carga con vLLM; la documentacion muestra tensor-parallel 2 como configuracion de ejemplo.
- GGUF y memoria de GPU estimada a contexto de 32K (datos del autor): IQ4_XS 37,90 GB de fichero y 46,8 GiB de GPU; Q4_K_M 42,52 GB y 51,0 GiB; Q5_K_M 49,95 GB y 57,8 GiB; Q6_K 57,89 GB y 65,1 GiB; Q8_0 74,98 GB y 80,8 GiB.
- GPU recomendadas: multi-GPU de datacenter (tensor-parallel 4 en bf16, tensor-parallel 2 en FP8 segun los ejemplos del autor). El autor no nombra modelos concretos como A100, H100 o RTX 4090.
- Consumer GPU: ni bf16 ni FP8 caben en una GPU consumer de gama alta; solo IQ4_XS y Q4_K_M se acercan al rango de 48-80 GiB de memeria, lo que requiere configuraciones de varios equipos o GPU con memoria unificada.
- Opciones de despliegue: vLLM (`vllm serve` con `--dtype bfloat16 --tensor-parallel-size 4` o `--quantization fp8 --tensor-parallel-size 2`), transformers con `dtype="bfloat16"` y `device_map="auto"`, llama.cpp (`llama-server -hf ...:Q4_K_M --jinja -c 32768 --temp 0`), Ollama (`ollama run hf.co/...:Q4_K_M`) y LM Studio segun la model card.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Smaug-Llama-3.3-70B-Instruct-Faithful | 70.553.706.496 | No disponible | Llama 3.3 Community License | Resumen fiel con DIAL (HHEM 0,50% bf16 / 0,30% FP8) |
| meta-llama/Llama-3.3-70B-Instruct | 70.553.706.496 | No disponible | Llama 3.3 Community License | Modelo base general; HHEM 2,49% bf16 / 2,09% FP8 en el mismo conjunto |
| Resto de la coleccion DIAL de Abacus.AI | No disponible | No disponible | No disponible | Variantes con DIAL sobre distintos modelos base |
| Otros modelos de resumen fiel de tamano 70B | No disponible | No disponible | No disponible | No disponibles en la informacion proporcionada |

La unica comparativa con datos numericamente medibles es frente al Llama 3.3-70B-Instruct base, que comparte arquitectura y licencia y difiere en el DIAL fusionado y el reescalado de `down_proj`. No se han encontrado en la informacion proporcionada otros modelos de la misma categoria con cifras comparables.

## Limitaciones y advertencias

- Las cifras de la model card estan declaradas por el autor y marcadas como no verificadas en el model-index; no se han validado de forma independiente.
- No se detalla la composicion del dataset ni el proceso de entrenamiento post-DIAL, por lo que se desconoce el riesgo de sesgo introducido por la adaptacion.
- Limitaciones de contexto e idioma no documentadas en la informacion disponible; los ejemplos de despliegue usan 32K de contexto pero no se declara un maximo oficial.
- El resumen se evalua con decodificacion greedy; se desconoce si la fidelidad medida se mantiene con decodificacion por muestreo o temperaturas altas.
- Licencia Llama 3.3 Community License: es un modelo modificado de Llama 3.3 (pesos `down_proj` reescalados), con obligaciones de atribucion (fichero `NOTICE`) y condiciones de la licencia; conviene revisar las clausulas de uso comercial antes de desplegarlo.
- Al ser un modelo de 70B en bf16, el coste de hardware (multi-GPU) es elevado; las opciones GGUF de menor tamaño implican cuantizacion adicional no evaluada por el autor.
- No dispone de thinking mode, y no se documentan capacidades de tool calling o de agentes.
- La ficha del repositorio tiene muy poca traccion inicial (84 descargas y 2 likes en el momento de la consulta), por lo que aun existe menos evidencia comunitaria que sobre el base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/abacusai/Smaug-Llama-3.3-70B-Instruct-Faithful
- Version GGUF: https://huggingface.co/abacusai/Smaug-Llama-3.3-70B-Instruct-Faithful-GGUF
- Coleccion DIAL: https://huggingface.co/collections/abacusai/dial-6b353c2f974cf8ff5e4c7860
- Entrada de blog de presentacion de DIAL: https://blog.abacus.ai/blog/2027/01/01/introducing-dial-dynamic-inference-time-activation-levels
- Perfil del autor en Hugging Face: https://huggingface.co/abacusai
- Sitio del desarrollador: https://abacus.ai
- Modelo base: https://huggingface.co/meta-llama/Llama-3.3-70B-Instruct
