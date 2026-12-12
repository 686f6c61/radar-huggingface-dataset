# mradermacher/Qwen4-35B-A3B-Supercharged-i1-GGUF

## Resumen

Qwen4-35B-A3B-Supercharged-i1-GGUF es una cuantizacion en formato GGUF, generada con la tecnica i1 (imatrix) por el usuario mradermacher, del modelo bsanch52/Qwen4-35B-A3B-Supercharged. Este modelo base es a su vez un fine-tune de la familia Qwen4, con arquitectura MoE (Mezcla de Expertos) segun reflejan sus tags (`qwen4_moe`), y orientado a razonamiento, con rasgos declarados de anti-sycophancy y de-suppression. El repositorio pone a disposicion un conjunto amplio de cuantizaciones de 1 a 6 bits para facilitar la inferencia local en hardware de consumo.

El dato de parametros totales en safetensors es de 56.376.690.560 (aproximadamente 56,4 mil millones), cifra que no coincide con la denominacion "35B-A3B" del nombre del modelo; esta discrepancia no se explica en la model card disponible. El nombre sugiere 35 mil millones de parametros totales y 3 mil millones activos por token, pero dicha cifra no se puede confirmar con la informacion proporcionada.

La relevancia de esta ficha radica en que agrupa, en un unico repositorio, cuantizaciones optimizadas con imatrix para un modelo MoE de gran tamano con capacidades declaradas de vision y razonamiento, lo que permite desplegarlo en entornos con VRAM limitada. La licencia es Apache 2.0, lo que facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (segun tag `qwen4_moe`); detalles no disponibles |
| Parametros totales | 56.376.690.560 (dato de safetensors); el nombre indica "35B-A3B" (discrepancia no aclarada) |
| Parametros activos | no disponible (el nombre sugiere 3B activos, sin confirmar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1 (imatrix): IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, IQ3_XS, IQ3_M, Q3_K_S, IQ3_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_K_S, Q4_1, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K; tambien existe repositorio de quants estaticos |
| Idiomas soportados | en, zh (segun model card) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizado); el modelo base en safetensors/bfloat16 |

## Arquitectura y entrenamiento

La model card del repositorio de cuantizacion no describe la arquitectura interna del modelo base. Los tags indican `qwen4`, `qwen4_moe`, `reasoning`, `anti-sycophancy` y `de-suppression`, lo que apunta a un transformer con capas de mezcla de expertos y un ajuste orientado a mejorar el razonamiento y a reducir comportamientos de adulacion (sycophancy) y de supresion de respuestas. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

El proceso de cuantizacion de mradermacher emplea ficheros imatrix (importance matrix) para asignar precision de forma ponderada, lo que segun la propia model card mejora la calidad frente a cuantizaciones estaticas de tamano equivalente. El repositorio incluye ademas el fichero `.imatrix.gguf` (0,5 GB) para que terceros puedan generar sus propias cuantizaciones. La model card menciona que se trata de un modelo de vision y que los ficheros mmproj, si existen, estarian en el repositorio de quants estaticos.

## Capacidades

- Generacion de texto conversacional multi-turno (tag `conversational`).
- Razonamiento explicito (tag `reasoning`), presumiblemente con etiquetas think.
- Capacidades de vision: la model card indica que es un modelo de vision, con ficheros mmproj en el repositorio estatico.
- Ajuste anti-sycophancy y de-suppression, orientado a respuestas mas directas y menos complacientes.
- Soporte multilingue limitado a ingles y chino (en, zh) segun la model card.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo thinking: no confirmado en la informacion disponible.

## Casos de uso

- Inferencia local en estaciones de trabajo: con cuantizaciones i1-Q4_K_M (37,0 GB) o i1-Q4_K_S (35,3 GB) el modelo puede ejecutarse en GPUs de consumo de gama alta con 24 GB o mas, usando offload parcial a CPU, lo que permite experimentar con un MoE de gran tamano sin infraestructura de datacenter.
- Razonamiento asistido en entornos con recursos limitados: las cuantizaciones de 2-3 bits (21-31 GB) permiten desplegar el modelo en configuraciones modestas para tareas de razonamiento donde prima la disponibilidad sobre la precision maxima.
- Evaluacion de fine-tunes de Qwen4: el repositorio sirve para comparar el comportamiento del fine-tune Supercharged frente al modelo base Qwen4 en tareas de razonamiento, gracias a la disponibilidad de multiples niveles de cuantizacion.
- Investigacion sobre anti-sycophancy: util para estudiar como un ajuste orientado a reducir la adulacion afecta a las respuestas en conversaciones multi-turno, comparando con el modelo base.
- Procesamiento de documentos en ingles y chino: el soporte bilingue declarado permite tareas de resumen y extraccion en ambos idiomas, con la salvedad de que no hay datos de contexto disponibles.
- Generacion de cuantizaciones propias: el fichero imatrix incluido permite a desarrolladores generar sus propios GGUF con la herramienta de cuantizacion de llama.cpp, adaptando el equilibrio tamano/calidad a su hardware.
- Prototipado de pipelines con llama.cpp u Ollama: el formato GGUF es compatible con estas herramientas, lo que facilita integrar el modelo en prototipos de aplicaciones conversacionales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada segun cuantizacion (tamano del fichero GGUF, que aproxima la VRAM necesaria si se carga completo en GPU):
  - i1-IQ1_S: 20,8 GB; i1-IQ1_M: 21,6 GB.
  - i1-IQ2_XXS: 22,8 GB; i1-IQ2_XS: 23,8 GB; i1-IQ2_S: 24,0 GB; i1-IQ2_M: 25,0 GB.
  - i1-Q2_K_S: 25,5 GB; i1-Q2_K: 25,7 GB.
  - i1-IQ3_XXS: 26,9 GB; i1-IQ3_XS: 27,8 GB; i1-IQ3_M: 28,2 GB; i1-Q3_K_S: 28,5 GB; i1-IQ3_S: 28,6 GB; i1-Q3_K_M: 30,1 GB; i1-Q3_K_L: 31,5 GB.
  - i1-IQ4_XS: 32,0 GB; i1-Q4_0: 33,1 GB; i1-Q4_K_S: 35,3 GB; i1-Q4_1: 36,4 GB; i1-Q4_K_M: 37,0 GB.
  - i1-Q5_K_S: 41,1 GB; i1-Q5_K_M: 41,9 GB; i1-Q6_K: 52,0 GB.
- GPU recomendadas: para Q4_K_M (37,0 GB) se requiere una GPU con 48 GB (A6000, L40S, A100 40 GB con offload) o superior; para Q6_K (52,0 GB), A100 80 GB o H100. Las cuantizaciones de 2-3 bits caben en GPUs de 24 GB (RTX 4090, RTX 3090) solo con offload parcial o ajustando el contexto.
- En consumer GPU: las cuantizaciones i1-IQ1_S a i1-IQ2_M (20,8-25,0 GB) rozan el limite de 24 GB de una RTX 4090, por lo que requieren reducir contexto u offload. Las de 3 bits en adelante no caben en 24 GB sin offload.
- Opciones de despliegue: llama.cpp, Ollama y cualquier runtime compatible con GGUF; el modelo base en safetensors/bfloat16 requiere transformers con aceleracion por GPU.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Supercharged (este, i1-GGUF) | 56,4B (safetensors); nombre indica 35B-A3B | no disponible | apache-2.0 | GGUF (1-6 bits) | Fine-tune con anti-sycophancy y de-suppression; vision declarada |
| Qwen3-30B-A3B-abliterated-GGUF (mradermacher) | ~30B (A3B, MoE) | no disponible | no disponible | GGUF | Variante abliterated de Qwen3; mismo cuantizador |
| Qwen4-35B-A3B-Supercharged (base, bsanch52) | 56,4B (safetensors) | no disponible | apache-2.0 | safetensors/bfloat16 | Modelo sin cuantizar del que deriva esta ficha |

La comparacion con alternativas de la misma categoria es limitada porque la informacion disponible no incluye datos de rendimiento ni de contexto de los modelos comparados. No se dispone de benchmarks que permitan una comparacion cuantitativa.

## Limitaciones y advertencias

- Discrepancia entre el nombre ("35B-A3B") y los parametros reales en safetensors (56,4B): conviene verificar el modelo base antes de asumir el tamano.
- No hay informacion sobre la longitud de contexto, lo que impide planificar tareas de contexto largo con garantias.
- Soporte idiomatico limitado a ingles y chino; el rendimiento en castellano no esta documentado y probablemente sea inferior.
- Las cuantizaciones de 1-2 bits (IQ1, IQ2, Q2_K) degradan notablemente la calidad; la propia model card las califica de "for the desperate" o "very low quality".
- Riesgo de alucinacion inherente a los modelos de lenguaje; no hay datos especificos de evaluacion de fidelidad para este fine-tune.
- El ajuste anti-sycophancy y de-suppression puede alterar el tono y la utilidad de las respuestas en dominios sensibles; conviene evaluarlo en el caso de uso concreto.
- Aunque la licencia es Apache 2.0, el modelo base y los datos de entrenamiento del fine-tune no estan documentados, por lo que las obligaciones de atribucion y las garantias son las que correspondan al modelo original.
- El repositorio ocupa 697,8 GB por incluir todas las cuantizaciones; la descarga selectiva de un unico fichero es imprescindible.
- No se han publicado benchmarks ni datos de rendimiento que respalden las capacidades declaradas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Qwen4-35B-A3B-Supercharged-i1-GGUF
- Modelo base: https://huggingface.co/bsanch52/Qwen4-35B-A3B-Supercharged
- Repositorio de quants estaticos: https://huggingface.co/mradermacher/Qwen4-35B-A3B-Supercharged-GGUF
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#Qwen4-35B-A3B-Supercharged-i1-GGUF
- README de referencia para uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc
- Perfil del cuantizador en GitHub: https://github.com/mradermacher
- Repositorio de peticiones de modelos: https://huggingface.co/mradermacher/model_requests
