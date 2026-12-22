# mradermacher/RINMASHIRO-ST-QWEN-4-35B-A3B-v1.0-i1-GGUF

## Resumen

RINMASHIRO-ST-QWEN-4-35B-A3B-v1.0-i1-GGUF es la coleccion de cuantizaciones GGUF con metodo imatrix del modelo RINMASHIRO-ST-QWEN-4-35B-A3B-v1.0, un modelo MoE multimodal de la familia Qwen 4 afinado para roleplay, escritura creativa y conversacion, publicado por el usuario mradermacher. El modelo base lo desarrolla RINMASHIRO y esta construido sobre una arquitectura Qwen 4 MoE con 56.376.690.560 parametros totales en los metadatos del Hub, aunque la nomenclatura "35B-A3B" sugiere 35.000 millones de parametros totales y 3.000 millones activos por token; ambos datos no son coherentes entre si y no hay informacion adicional para resolver la discrepancia.

El modelo esta orientado a personajes y roleplay (etiquetas sillytavern, creative-writing, conversational, dpo) e incluye capacidad multimodal de vision. Su relevancia practica radica en que esta disponible en un amplio abanico de cuantizaciones GGUF (de Q2_K a Q6_K, pasando por IQ1/IQ2/IQ3/IQ4), lo que permite desplegarlo en hardware de consumo mediante llama.cpp u Ollama. La licencia es Apache 2.0 y los idiomas declarados son chino, ingles y japones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) de la familia Qwen 4, multimodal |
| Parametros totales | 56.376.690.560 segun metadatos del Hub; la nomenclatura indica 35B |
| Parametros activos | 3B segun la nomenclatura "A3B" (no confirmado en la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-Q2_K, i1-IQ3_XXS, i1-IQ3_M, i1-Q3_K_M, i1-Q4_K_S, i1-Q4_K_M (cuantizaciones ponderadas con imatrix); versiones estaticas en el repo hermano |
| Idiomas soportados | zh, en, ja |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con fichero imatrix y mmproj para vision en el repo estatico) |

## Arquitectura y entrenamiento

El modelo base sigue una arquitectura MoE de la familia Qwen 4, con capacidad multimodal (vision) y etiquetas que indican afinado mediante DPO para conversacion y roleplay. La nomenclatura "35B-A3B" indica un modelo de mezcla de expertos con aproximadamente 35.000 millones de parametros totales y 3.000 millones activos por token, lo que reduce el coste computacional de inferencia frente a un modelo denso del mismo tamano. Los metadatos del Hub, sin embargo, reportan 56.376.690.560 parametros de pesos completos, cifra que no concuerda con la nomenclatura y que no se puede verificar con la informacion disponible.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, el proceso de RLHF/DPO ni innovaciones tecnicas especificas del modelo base. Las cuantizaciones i1 de mradermacher se generan con el metodo imatrix (importance matrix), que pondera los tensores segun su importancia para reducir la perdida de calidad en cuantizaciones agresivas. El repositorio incluye un fichero imatrix de 0,5 GB para crear cuantizaciones propias.

## Capacidades

- Generacion de texto conversacional y escritura creativa, con afinado especifico para roleplay y personajes.
- Capacidad multimodal de vision (el modelo base es multimodal y el repo estatico incluye ficheros mmproj).
- Soporte multilingue en chino, ingles y japones.
- Razonamiento conversacional multi-turno orientado a sesiones de roleplay (etiqueta sillytavern).
- No se documenta soporte de tool calling, function calling ni uso como agente en la informacion disponible.
- No se documenta modo de razonamiento extendido ni capacidades de audio.

## Casos de uso

- Roleplay y personajes conversacionales: el modelo esta afinado especificamente para roleplay y creative writing, por lo que es adecuado para frontends tipo SillyTavern con conversaciones multi-turno y personalidad de personaje consistente.
- Escritura creativa asistida: generacion de ficcion, dialogos y narrativa en chino, ingles o japones, aprovechando el afinado conversacional y el formato GGUF para ejecucion local.
- Despliegue local en hardware de consumo: las cuantizaciones Q4_K_M (36,7 GB) y Q4_K_S (35,3 GB) permiten ejecutar el modelo en estaciones de trabajo con GPU de 48 GB o en configuraciones con offload a CPU mediante llama.cpp.
- Prototipado de chatbots con vision: al ser multimodal, permite experimentar con entrada de imagenes y texto en entornos de desarrollo sin depender de APIs externas.
- Investigacion sobre cuantizacion: el fichero imatrix y la variedad de cuantizaciones (de Q2_K a Q6_K) permiten estudiar el impacto de la cuantizacion en la calidad de modelos MoE.
- Evaluacion comparativa de modelos MoE: util como referencia para comparar el rendimiento de un MoE de ~35B con 3B activos frente a modelos densos en tareas conversacionales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: i1-Q2_K ~25,7 GB; i1-IQ3_XXS ~26,4 GB; i1-IQ3_M ~28,2 GB; i1-Q3_K_M ~29,6 GB; i1-Q4_K_S ~35,3 GB; i1-Q4_K_M ~36,7 GB. Hay que anadir el espacio del contexto KV y, si se usa vision, el fichero mmproj.
- GPU recomendadas: A100 80 GB, H100 80 GB o RTX 6000 Ada 48 GB para las cuantizaciones Q4 sin offload; en GPUs de 24 GB (RTX 4090, RTX 3090) solo caben las cuantizaciones mas pequenas con offload parcial a CPU.
- Cabe en GPU de consumo: parcialmente, con cuantizaciones IQ2/IQ3 y offload a CPU; no cabe completo en una RTX 4090 de 24 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y servidores compatibles con GGUF; el autor indica compatibilidad con endpoints.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| RINMASHIRO-ST-QWEN-4-35B-A3B-v1.0 (i1-GGUF) | 35B-A3B segun nomenclatura (56,4B en metadatos) | no disponible | Apache 2.0 | GGUF en Hugging Face |
| RINMASHIRO-ST-QWEN-4-35B-A3B-v1.0 (base) | 35B-A3B segun nomenclatura | no disponible | Apache 2.0 | Pesos originales en Hugging Face |
| RINMASHIRO-ST-QWEN-4-35B-A3B-v1.0-GGUF (estatico) | 35B-A3B segun nomenclatura | no disponible | Apache 2.0 | GGUF estatico en Hugging Face |

No se dispone de informacion sobre modelos comparables de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- La discrepancia entre la nomenclatura (35B-A3B) y los metadatos del Hub (56.376.690.560 parametros) debe verificarse antes de dimensionar hardware.
- El modelo esta etiquetado como not-for-all-audiences y nsfw, con contenido orientado a roleplay adulto; no es adecuado para despliegues publicos sin moderacion.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se han publicado evaluaciones de fiabilidad.
- Idiomas soportados limitados a chino, ingles y japones; no se declara soporte de espanol.
- La licencia Apache 2.0 permite uso comercial, pero el contenido generado en contextos de roleplay/NSFW puede estar sujeto a normativas adicionales.
- Las cuantizaciones de baja precision (Q2_K, IQ2, IQ3) degradan la calidad; el autor recomienda Q4_K_M como opcion rapida y Q4_K_S como optima en relacion tamano/velocidad/calidad.
- No se documenta soporte de tool calling ni de agentes, lo que limita su uso en pipelines automatizados.
- El repositorio ocupa 313,9 GB, lo que exige espacio de almacenamiento considerable si se descargan todas las cuantizaciones.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/RINMASHIRO-ST-QWEN-4-35B-A3B-v1.0-i1-GGUF
- Modelo base: https://huggingface.co/RINMASHIRO/RINMASHIRO-ST-QWEN-4-35B-A3B-v1.0
- Repositorio de cuantizaciones estaticas: https://huggingface.co/mradermacher/RINMASHIRO-ST-QWEN-4-35B-A3B-v1.0-GGUF
- Pagina de resumen del modelo: https://hf.tst.eu/model#RINMASHIRO-ST-QWEN-4-35B-A3B-v1.0-i1-GGUF
- FAQ y peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
