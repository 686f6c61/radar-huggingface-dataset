# ggufvault/Qwen3-VL-Embedding-2B-GGUF

## Resumen

Qwen3-VL-Embedding-2B-GGUF es la version cuantizada en formato GGUF del modelo de embeddings multimodales Qwen3-VL-Embedding-2B, desarrollado por Qwen (Alibaba) y empaquetado por ggufvault. El modelo base esta disenado para generar representaciones vectoriales conjuntas de texto e imagen, lo que permite tareas de similitud semantica, recuperacion y clasificacion multimodal. La cuantizacion GGUF lo hace desplegable en entornos locales mediante llama.cpp, Ollama, LM Studio y herramientas similares.

El modelo parte de una arquitectura `Qwen3VLForConditionalGeneration` (`qwen3_vl`) con aproximadamente 2,13 mil millones de parametros segun la model card (los metadatos del Hub registran 1.720.574.976 parametros de pesos completos). Incluye un componente visual (`mmproj`) para procesar imagenes y tareas de vision-lenguaje. El pipeline declarado es `image-text-to-text` y tambien se etiqueta como `feature-extraction` y `sentence-similarity`.

Su relevancia actual radica en que ofrece capacidades de embedding multimodal de nivel competitivo en un tamano de 2B, superando en el benchmark agregado "All" a modelos como VLM2Vec (2B, 47,7) y GME-2B (55,3), con un resultado de 73,2, y acercandose a alternativas de 8B. La disponibilidad en GGUF facilita su integracion en pipelines RAG multimodales y busqueda semantica sin depender de infraestructura en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `Qwen3VLForConditionalGeneration` (`qwen3_vl`), multimodal (vision + lenguaje) |
| Parametros totales | 2,13B (model card); 1.720.574.976 pesos en metadatos del Hub |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (estaticos); IQ4_NL, IQ4_XS, IQ3_M en repositorio i1-GGUF separado |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp), con `mmproj` para el componente visual |
| Tamano del repositorio | 6,3 GB |
| Plantilla de chat | ChatML (heredada de Qwen3-VL-Embedding-2B) |
| Modelo base | Qwen/Qwen3-VL-Embedding-2B |
| Linea upstream | Qwen/Qwen3-VL-2B-Instruct |

## Arquitectura y entrenamiento

La arquitectura subyacente es `Qwen3VLForConditionalGeneration`, un transformer multimodal que combina un codificador visual con un decoder de lenguaje y un mecanismo de proyeccion (`mmproj`) para alinear ambos dominios. El modelo base Qwen3-VL-Embedding-2B deriva de Qwen3-VL-2B-Instruct y ha sido especializado para producir embeddings multimodales, no para generacion libre. En esta variante GGUF, los pesos han sido cuantizados de forma estatica con llama.cpp en cuatro niveles de precision (Q8_0, Q6_K, Q5_K_M y Q4_K_M), manteniendo el componente `mmproj` para el procesamiento de imagenes.

La calibracion de las cuantizaciones se realizo con el corpus `bartowski_v6` (GGUFVault v6 Hybrid), compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. Esta mezcla estratifica chat multi-turno, llamadas a herramientas, razonamiento matematico y codigo. Los valores por defecto de `generation_config.json` del modelo base son `temperature=0.7`, `top_p=0.8`, `top_k=20` y `repetition_penalty=1.0`. No se dispone de informacion sobre el volumen exacto de tokens de entrenamiento ni sobre el uso de RLHF o DPO en el modelo base.

## Capacidades

- Generacion de embeddings multimodales: representaciones vectoriales conjuntas de texto e imagen para similitud semantica y recuperacion.
- Procesamiento de imagenes: soporte de vision mediante `mmproj`, incluyendo tareas de clasificacion, QA visual, recuperacion de imagen y grounding/deteccion.
- Procesamiento de video: el benchmark del modelo base incluye tareas de video (CLS, QA, RET, MRET).
- Documentos visuales: evaluado en tareas VisDoc (VDRv1, VDRv2, VR, OOD).
- Similitud de frases y texto: etiquetado como `sentence-similarity` y `feature-extraction`.
- Compatible con `sentence-transformers` para pipelines de embedding.
- Compatible con `endpoints_compatible` (despliegue via API gestionada).
- Ejecucion local mediante llama.cpp, Ollama, LM Studio, Jan y Open WebUI.
- Soporte de plantilla ChatML con `--jinja` para llama.cpp.
- No se especifican capacidades de tool calling, agentes o modo de razonamiento (thinking) para este modelo de embedding.

## Casos de uso

- Busqueda semantica multimodal: indexar imagenes y textos en un mismo espacio vectorial para recuperacion cruzada, aprovechando el resultado "All" de 73,2 en el benchmark del modelo base.
- RAG multimodal en produccion: generar embeddings de capturas, diagramas o documentos visuales junto a texto para alimentar pipelines de generacion aumentada con recuperacion.
- Clasificacion y organizacion de imagenes: asignar categorias a un corpus visual mediante similitud con prototipos textuales, usando las tareas Image CLS (70,3) e Image QA (74,3).
- Recuperacion de documentos visuales: localizar paginas de informes, formularios o graficos relevantes segun consultas textuales (VisDoc Overall 79,2).
- Deteccion de duplicados y deduplicacion: calcular similitud entre pares imagen-texto para eliminar contenido repetido o coherente en repositorios.
- Busqueda de video: segmentar y recuperar clips relevantes mediante embeddings de video (Video Overall 61,9), util en catalogos multimedia.
- Sistemas de recomendacion visual: combinar embeddings de producto e imagenes para ordenar resultados por relevancia semantica.
- Despliegue local en entornos con recursos limitados: usar cuantizaciones Q4_K_M para integrar busqueda semantica multimodal en estaciones de trabajo o dispositivos sin GPU dedicada.

## Benchmarks y rendimiento

Los datos de la model card corresponden a cifras del modelo base pre-cuantizacion, copiadas de Qwen/Qwen3-VL-Embedding-2B. No se han publicado resultados de benchmarks especificos para las cuantizaciones GGUF.

| Modelo | Tamano | Image Overall | Video Overall | VisDoc Overall | All |
|---|---|---|---|---|---|
| VLM2Vec | 2B | 59,7 | 28,6 | 44,0 | 47,7 |
| VLM2Vec-V2 | 2B | 64,9 | 34,6 | 69,2 | 59,2 |
| GME-2B | 2B | 51,9 | 33,6 | 76,8 | 55,3 |
| GME-7B | 7B | 56,0 | 38,4 | 79,3 | 59,1 |
| Ops-MM-embedding-v1 | 8B | 72,7 | 53,8 | 74,4 | 68,9 |
| IFM-TTE | 8B | 77,9 | 59,2 | 79,5 | 74,1 |
| RzenEmbed | 8B | 75,9 | 55,7 | 81,3 | 72,9 |
| Seed-1.6-embedding-1215 | no disponible | 78,0 | 67,7 | 82,2 | 76,9 |
| **Qwen3-VL-Embedding-2B** | 2B | 75,0 | 61,9 | 79,2 | 73,2 |
| **Qwen3-VL-Embedding-8B** | 8B | 80,1 | 67,1 | 82,4 | 77,8 |

Desglose por tarea del modelo base Qwen3-VL-Embedding-2B (Image CLS 70,3; Image QA 74,3; Image RET 74,8; Image GD 88,5; Video CLS 71,9; Video QA 64,9; Video RET 53,9; Video MRET 53,3; VisDoc VDRv1 84,4; VisDoc VDRv2 65,3; VisDoc VR 86,4; VisDoc OOD 69,4).

En la tabla de texto puro de la model card solo se listan parcialmente NV-Embed-v2 (7B, Mean Task 56,29), GritLM-7B (7B, 60,92) y BGE-M3 (0,6B), sin cifras completas de comparacion con el modelo Qwen3-VL-Embedding-2B.

## Requisitos de hardware

- VRAM estimada para inferencia: con el modelo de aproximadamente 2,13B parametros, Q8_0 requiere en torno a 2-2,5 GB de memoria para los pesos, mas el componente `mmproj` para vision; Q4_K_M puede situarse alrededor de 1,3-1,5 GB. Estimaciones orientativas, no publicadas oficialmente.
- GPU recomendadas: GPUs con 4-8 GB de VRAM son suficientes para las cuantizaciones bajas; A100, H100 o RTX 4090 ofrecen margen amplio para mayor precision y lotes grandes.
- Cabe en GPU consumer: si, en tarjetas con 4-8 GB de VRAM como RTX 3060, RTX 4060 o superiores, usando Q4_K_M o Q5_K_M.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI y `sentence-transformers`; existe tambien un repositorio separado i1-GGUF con cuantizaciones IQ.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Tipo | Resultado "All" | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-VL-Embedding-2B | 2B | Embedding multimodal | 73,2 | apache-2.0 | HF (GGUF y original) |
| GME-2B | 2B | Embedding multimodal | 55,3 | no disponible | HF |
| VLM2Vec-V2 | 2B | Embedding multimodal | 59,2 | no disponible | HF |
| Qwen3-VL-Embedding-8B | 8B | Embedding multimodal | 77,8 | no disponible | HF |
| Ops-MM-embedding-v1 | 8B | Embedding multimodal | 68,9 | no disponible | no disponible |

El modelo de 2B supera a GME-2B y VLM2Vec-V2 en el agregado multimodal y se acerca a modelos de 8B como Ops-MM-embedding-v1 y RzenEmbed, con un tamano cuatro veces menor. Su principal ventaja en esta version es la disponibilidad en GGUF con licencia Apache 2.0, lo que facilita el despliegue local y el uso comercial.

## Limitaciones y advertencias

- Al ser un modelo de embedding, no esta orientado a generacion libre de texto; su uso como `image-text-to-text` generativo puede no ser el previsto.
- Las cifras de benchmarks corresponden al modelo base sin cuantizar; las cuantizaciones Q4_K_M y Q5_K_M pueden degradar la calidad respecto a Q8_0.
- No se dispone de informacion sobre el volumen de datos de entrenamiento, composicion del dataset original ni uso de RLHF/DPO.
- No se especifican los idiomas soportados en la model card; el soporte multilingue no puede confirmarse.
- Riesgo de sesgo y alucinacion inherente a modelos de lenguaje y vision de gran escala; no se detallan evaluaciones de sesgo en la informacion disponible.
- La longitud de contexto no esta documentada; en aplicaciones con documentos o videos largos puede ser necesario dividir en fragmentos.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3-VL-Embedding-2B en su repositorio original.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es una cuantizacion recien publicada y sin validacion comunitaria extensa.
- Para el procesamiento de vision es imprescindible cargar correctamente el `mmproj`; un despliegue sin el componente visual solo cubrira texto.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Qwen3-VL-Embedding-2B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-Embedding-2B
- Linea upstream: https://huggingface.co/Qwen/Qwen3-VL-2B-Instruct
- Cuantizaciones i1-GGUF: https://huggingface.co/ggufvault/Qwen3-VL-Embedding-2B-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
