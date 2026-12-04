# mradermacher/LIGHT-AI-3B-GGUF

## Resumen

LIGHT-AI-3B-GGUF es la version cuantizada en formato GGUF del modelo LIGHT-AI-3B, un ajuste fino (fine-tune) desarrollado por el usuario kaninielmolahen sobre una base de la familia Qwen2.5. La cuantizacion la ha realizado mradermacher, un autor habitual en la comunidad de Hugging Face especializado en generar versiones GGUF de modelos abiertos para su uso con llama.cpp y herramientas compatibles. El modelo cuenta con 3.085.938.688 parametros (aproximadamente 3,09 mil millones), lo que lo situa en la gama de modelos pequenos y desplegables en hardware de consumo.

El interes de esta publicacion reside en que ofrece el modelo base en multiples niveles de cuantizacion (desde Q2_K hasta f16), lo que permite ajustar el equilibrio entre calidad y requisitos de memoria. Esta orientado a tareas de generacion de codigo, escritura creativa y conversacion (chat), segun las etiquetas declaradas por el autor. La licencia es qwen-research, heredada de la base Qwen2.5-Coder-3B-Instruct, lo que condiciona su uso comercial.

Conviene senalar que la informacion publicada por el autor es escasa: no se detallan los datos de entrenamiento, el proceso de ajuste ni los resultados de evaluacion. La model card del repositorio GGUF se limita a describir las cuantizaciones disponibles y a remitir al modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen2, segun tag `qwen2`) |
| Parametros totales | 3.085.938.688 (aprox. 3,09 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en (ingles) |
| Licencia | qwen-research (other) |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Qwen2, segun la etiqueta declarada en el repositorio, y deriva de un ajuste fino sobre una base de la familia Qwen2.5. El modelo base declarado es kaninielmolahen/LIGHT-AI-3B, y el enlace de licencia apunta al modelo Qwen2.5-Coder-3B-Instruct, lo que sugiere que la base original pertenece a esa linea orientada a codigo. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset de ajuste fino ni si se emplearon tecnicas de RLHF o DPO.

La aportacion de este repositorio es exclusivamente la cuantizacion: mradermacher genera versiones estaticas en GGUF (no hay cuantizaciones ponderadas ni con imatrix disponibles en el momento de la publicacion). Las cuantizaciones cubren desde Q2_K (1,4 GB) hasta f16 (6,3 GB), pasando por opciones intermedias como Q4_K_M (2,0 GB) o Q8_0 (3,4 GB). No se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional en ingles, orientada a chat multi-turno.
- Generacion de codigo, segun la etiqueta `code` y la herencia de Qwen2.5-Coder.
- Escritura creativa, segun la etiqueta `creative-writing`.
- Ajuste fino especifico (fine-tune) sobre la base, segun la etiqueta `fine-tune`.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo se declara ingles (`en`).
- Modo thinking, vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente de chat en ingles para aplicaciones ligeras: el modelo, con unos 3 B de parametros, puede desplegarse en una unica GPU de consumo y gestionar conversaciones multi-turno basicas, adecuado para prototipos y entornos con recursos limitados.
- Generacion de codigo en local: al heredar de la linea Qwen2.5-Coder, puede emplearse para autocompletar funciones, generar snippets o explicar codigo en flujos de desarrollo sin conexion a la nube.
- Escritura creativa asistida: redaccion de borradores, relatos o textos de marketing en ingles, aprovechando la etiqueta `creative-writing` del ajuste.
- Despliegue en dispositivos con poca memoria: las cuantizaciones Q2_K (1,4 GB) y Q3_K_S (1,6 GB) permiten ejecutar el modelo en equipos con 4-6 GB de RAM o VRAM, util para demos y pruebas de concepto.
- Integracion en pipelines de CI/CD para revision de codigo: con la cuantizacion Q4_K_M (2,0 GB) se puede incorporar un paso de analisis o generacion de parches en servidores modestos.
- Educacion y experimentacion: investigadores pueden usar las distintas cuantizaciones para estudiar el impacto de la compresion en la calidad de salida de un modelo pequeno de la familia Qwen2, comparando Q2_K frente a Q8_0.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (segun cuantizacion): Q2_K ~1,4 GB; Q3_K_S ~1,6 GB; Q4_K_M ~2,0 GB; Q5_K_M ~2,3 GB; Q6_K ~2,6 GB; Q8_0 ~3,4 GB; f16 ~6,3 GB. A estas cifras conviene anadir el overhead del contexto y del runtime.
- GPU recomendadas: cualquier GPU de consumo con 4 GB o mas de VRAM puede ejecutar las cuantizaciones Q2 a Q4; para Q8_0 se recomienda 6 GB o mas; para f16, 8 GB o mas. GPUs de datacenter como A100 o H100 no son necesarias para un modelo de este tamano.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060 (12 GB), RTX 4060 (8 GB), RTX 4070 o superiores, e incluso en iGPU con memoria compartida para las cuantizaciones mas bajas.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF. El tag `endpoints_compatible` sugiere compatibilidad con endpoints gestionados.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| LIGHT-AI-3B-GGUF | ~3,09 B | no disponible | qwen-research | GGUF | Ajuste fino sobre base Qwen2.5-Coder-3B |
| Qwen2.5-Coder-3B-Instruct | ~3,09 B | no disponible en esta ficha | qwen-research | safetensors, GGUF | Base original de la que deriva; orientado a codigo |
| Qwen2.5-3B-Instruct | ~3,09 B | no disponible en esta ficha | qwen-research | safetensors, GGUF | Alternativa generalista de la misma familia y tamano |

La comparativa se limita a la familia Qwen2.5 por ser la base declarada; no se dispone de datos de rendimiento que permitan contrastar calidad entre ellos.

## Limitaciones y advertencias

- La licencia qwen-research (heredada de Qwen2.5-Coder-3B-Instruct) impone restricciones al uso comercial; es necesario revisar los terminos antes de desplegar en produccion.
- Solo se declara soporte de ingles; el rendimiento en castellano no esta documentado y probablemente sea limitado.
- No se han publicado datos de entrenamiento, evaluacion ni benchmarks, por lo que la calidad real del ajuste fino es desconocida.
- Riesgo de alucinacion inherente a los modelos de 3 B de parametros, especialmente en tareas de razonamiento complejo o conocimiento factual.
- Las cuantizaciones bajas (Q2_K, Q3_K_S) degradan la calidad de forma notable; para uso en produccion se recomienda Q4_K_M o superior.
- No hay cuantizaciones ponderadas ni con imatrix disponibles en el momento de la publicacion, lo que limita las opciones de optimizacion.
- Sesgos conocidos: no documentados en la informacion proporcionada.
- El modelo es un ajuste fino de un autor individual sin validacion externa publicada; conviene tratarlo con cautela en entornos criticos.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/LIGHT-AI-3B-GGUF
- Modelo base: https://huggingface.co/kaninielmolahen/LIGHT-AI-3B
- Pagina de descargas del autor: https://hf.tst.eu/model#LIGHT-AI-3B-GGUF
- Licencia (Qwen2.5-Coder-3B-Instruct): https://huggingface.co/Qwen/Qwen2.5-Coder-3B-Instruct/blob/main/LICENSE
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- FAQ y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Analisis de tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
