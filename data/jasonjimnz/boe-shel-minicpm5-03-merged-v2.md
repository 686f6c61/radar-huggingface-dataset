# jasonjimnz/BOE-SHEL-minicpm5-03-merged-v2

## Resumen

BOE-SHEL-minicpm5-03-merged-v2 es un ajuste fino (fine-tune) de tipo LoRA fusionado sobre la cadena de modelos BOE-SHEL, orientado a generacion de texto en el ambito legal en espanol. Lo publica el usuario jasonjimnz en Hugging Face y deriva del checkpoint jasonjimnz/BOE-SHEL-minicpm5-03-merged-v1, sobre el que se entrena una nueva iteracion de LoRA que despues se fusiona con la base mediante `merge_and_unload` de PEFT. El resultado son pesos completos en safetensors listos para cargar con transformers.

El modelo tiene 2.516.756.480 parametros (aproximadamente 2,5 mil millones) y un tamano de repositorio de 5,0 GB, lo que lo situa en la categoria de modelos pequenos con licencia MIT, aptos para despliegue en GPU de consumo. Su proposito declarado es el dominio legal espanol (etiquetas `legal` y `es`), aunque la model card no documenta el dataset de entrenamiento, que es privado, ni incluye evaluaciones registradas.

Es relevante como ejemplo de un pipeline automatizado de entrenamiento iterativo (el llamado loop BOE-SHEL) que encadena merges de LoRA sobre un modelo base, pero debe tratarse con cautela: no hay benchmarks publicados, no se especifican idiomas soportados ni longitud de contexto, y el modelo no tiene descargas ni likes en el momento de la ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo llama (segun tags: `llama`), no se detalla configuracion interna |
| Parametros totales | 2.516.756.480 (~2,5 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible (etiqueta `es` sugiere espanol, sin detalle oficial) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Tamano del repositorio | 5,0 GB |
| Modelo base | jasonjimnz/BOE-SHEL-minicpm5-03-merged-v1 |
| Metodo de ajuste | LoRA fusionado con `merge_and_unload` (PEFT) |
| Pipeline | text-generation (instruct) |

## Arquitectura y entrenamiento

La model card indica que se trata de un transformer de la familia llama (tag `llama`) con pesos completos resultantes de fusionar un adaptador LoRA sobre la iteracion anterior de la cadena BOE-SHEL. El entrenamiento se realizo en "Nan dedicated GPUs" con datos en formato JSONL de tipo `messages` (conversacional/instruct), y el merge se ejecuto en CPU fuera de la GPU GB10 para no consumir VRAM destinada a vLLM. La cadena es acumulativa: cada iteracion entrena sobre el modelo ya fusionado de la anterior, y esta v2 corresponde al checkpoint `ckpt-minicpm5-03-it2`.

No se documenta el numero de tokens de entrenamiento, la composicion del dataset (que es privado, generado como sub-dataset del tema y almacenado en RustFS), ni si hubo RLHF, DPO o cualquier otra fase de alineamiento. Tampoco se describen innovaciones tecnicas especificas (atencion lineal, decodificacion especulativa, etc.). La publicacion se realizo de forma automatica mediante el script `train/chain.py` del loop BOE-SHEL el 2026-12-23.

## Capacidades

- Generacion de texto conversacional en formato instruct (etiqueta `instruct`).
- Orientacion declarada al dominio legal espanol (etiquetas `legal` y `es`), aunque sin evaluacion que lo respalde.
- Uso como modelo de chat multi-turno en formato `messages`, segun el esquema JSONL empleado en el entrenamiento.
- Compatibilidad con transformers y con text-generation-inference (tag `text-generation-inference` y `endpoints_compatible`).
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo thinking.
- Capacidades multilingues: no disponibles; solo se infiere espanol por la etiqueta `es`.

## Casos de uso

- Prototipado de asistentes legales en espanol: el modelo puede integrarse en un chatbot que responda consultas sobre normativa espanola, aprovechando su ajuste declarado al dominio legal y su formato conversacional `messages`.
- Generacion de borradores de documentos legales: redaccion asistida de clausulas, resumenes de articulos o explicaciones de terminos juridicos en un entorno de pruebas, con revision humana obligatoria.
- Experimentacion academica con cadenas de fine-tuning: sirve como caso de estudio de un pipeline iterativo de LoRA + merge automatizado, replicable por investigadores que quieran construir sus propias cadenas de ajuste.
- Despliegue ligero en GPU de consumo: con ~2,5 B de parametros y 5 GB de repositorio, es viable ejecutarlo en tarjetas de gama media para demos locales o entornos de desarrollo sin infraestructura de datacenter.
- Base para nuevos ajustes de dominio: al ser un merge acumulativo con licencia MIT, puede usarse como punto de partida para aplicar nuevos LoRA sobre tematicas legales especificas (contratacion, administrativo, laboral).
- Evaluacion comparativa de tecnicas de merge: util para medir el efecto de fusionar adaptadores sucesivos sobre un mismo backbone y observar degradacion o mejora en tareas legales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente "sin eval registrado todavia".

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 5-6 GB solo para pesos, mas overhead de activaciones y KV cache (no documentado).
- VRAM estimada con cuantizacion de 8 bits: alrededor de 3 GB; con 4 bits: alrededor de 2 GB (estimaciones basadas en el numero de parametros, no verificadas por el autor).
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para fp16 (RTX 3060 12 GB, RTX 4070, RTX 4090, A10, L4). En cuantizacion 4 bits podria caber en GPUs de 4-6 GB.
- Cabe en GPU de consumo: si, previsiblemente en RTX 3060/4060/4070 y superiores, aunque no hay datos oficiales de despliegue.
- Opciones de despliegue: transformers (documentado en la model card), text-generation-inference (tag `text-generation-inference`), y previsiblemente vLLM (el autor menciona vLLM en el contexto del merge). No se documentan GGUF ni Ollama.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No hay datos de benchmarks ni de rendimiento del modelo, por lo que la comparativa se limita a caracteristicas estructurales.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| BOE-SHEL-minicpm5-03-merged-v2 | ~2,5 B | no disponible | MIT | Hugging Face, 0 descargas |
| BOE-SHEL-minicpm5-03-merged-v1 | no disponible | no disponible | MIT | Hugging Face (modelo base) |
| Modelos instruct de ~2-3 B en espanol (p. ej. variantes de la familia MiniCPM o Qwen2.5-3B) | ~2-3 B | no disponible en esta ficha | variable (MIT/Apache en muchos casos) | ampliamente disponibles |

No se dispone de informacion suficiente para comparar rendimiento, contexto o calidad con alternativas concretas.

## Limitaciones y advertencias

- Sin evaluaciones publicadas: no hay evidencia cuantitativa de calidad, alucinacion ni adherencia al dominio legal.
- Dataset de entrenamiento privado y no documentado: no se conoce su composicion, tamano ni posibles sesgos.
- Longitud de contexto no especificada: no se puede planificar su uso en tareas que requieran ventanas largas.
- Idiomas soportados no documentados: solo se infiere espanol por la etiqueta `es`.
- Riesgo de alucinacion en ambito legal: al ser un modelo pequeno (~2,5 B) ajustado sin evaluacion, no debe usarse para asesoramiento juridico real sin supervision humana.
- Licencia MIT: permite uso comercial, pero el autor no ofrece garantias ni soporte.
- Modelo con 0 descargas y 0 likes: sin validacion por parte de la comunidad.
- El pipeline de publicacion es automatico (`train/chain.py`), lo que refuerza la necesidad de auditar los pesos antes de usarlos en produccion.
- No se documentan cuantizaciones ni formatos alternativos (GGUF), lo que limita el despliegue en entornos sin transformers.

## Enlaces

- Hugging Face: https://huggingface.co/jasonjimnz/BOE-SHEL-minicpm5-03-merged-v2
- Modelo base: https://huggingface.co/jasonjimnz/BOE-SHEL-minicpm5-03-merged-v1
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
