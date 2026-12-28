# mradermacher/The-Omega-Directive-G-12B-v1.0-GGUF

## Resumen

The-Omega-Directive-G-12B-v1.0-GGUF es una coleccion de cuantizaciones en formato GGUF del modelo base ReadyArt/The-Omega-Directive-Gemma3-12B-v1.0, un ajuste fino de Gemma 3 de 12.000 millones de parametros orientado a roleplay y contenido para adultos (etiquetado por el autor como nsfw, explicit, unaligned, dangerous y ERP). Las cuantizaciones las publica mradermacher, un conocido creador de GGUF que convierte modelos de Hugging Face a formatos comprimidos ejecutables con llama.cpp.

El interes practico de esta ficha esta en el empaquetado: se distribuyen 11 cuantizaciones estaticas (de Q2_K a Q8_0, con tamanos desde los 4,9 GB hasta los 12,6 GB) mas dos suplementos multimodales mmproj para el proyector de vision de Gemma 3. El modelo pesa 11.766.034.176 parametros y se distribuye bajo licencia Gemini/Gemma, con restricciones importantes de uso comercial.

Es relevante por su nicho, no por su rendimiento general: permite ejecutar un modelo de 12B afinado para conversacion sin filtros en GPU de consumo mediante Ollama o llama.cpp, pero arrastra los mismos riesgos de seguridad, alineacion reducida y restricciones legales que no se mitigan al cuantizar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (base: Gemma 3 12B; proyector de vision mmproj incluido en cuantizaciones separadas) |
| Parametros totales | 11.766.034.176 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, mas mmproj en Q8_0 y f16 |
| Idiomas soportados | ingles (etiqueta de idioma: en) |
| Licencia | gemma (Gemma License) |
| Formato de pesos | GGUF (cuantizaciones de safetensors / transformers) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de Gemma 3 12B que hereda la arquitectura transformer multimodal de la familia Gemma 3, con un codificador de vision emparejado a traves de un proyector (mmproj), tal como indican los ficheros suplementarios multimodales publicados en el repositorio. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset del ajuste fino ni si se aplicaron etapas de RLHF o DPO en el modelo base ReadyArt/The-Omega-Directive-Gemma3-12B-v1.0.

La contribucion de este repositorio es exclusivamente de empaquetado: conversiones a GGUF con cuantizacion de tipo K y basadas en imatrix publicadas por el autor en un repositorio separado (The-Omega-Directive-G-12B-v1.0-i1-GGUF). No se han documentado innovaciones tecnicas adicionales (tabla de decodificacion especulativa, atencion lineal, etc.) en la informacion disponible.

## Capacidades

- Generacion de texto conversacional en ingles, con enfasis en roleplay y contenido explicito para adultos segun las etiquetas del autor.
- Soporte multimodal de imagen a traves de los ficheros mmproj (si el runtime utilizado, como llama.cpp o Ollama, lo permite con el modelo base).
- Conversaciones multi-turno sobre ventanas de contexto heredadas de Gemma 3 (valor concreto no disponible).
- Capacidades de razonamiento y codigo heredadas de Gemma 3 12B, aunque no validadas en la informacion proporcionada.
- No se confirma soporte de tool calling, function calling ni flujo de agentes en los documentos disponibles.
- Etiquetado expresamente como "unaligned"; no existen garantias de comportamiento seguro o filtrado.

## Casos de uso

- Roleplay conversacional en local: ejecutar el modelo en un equipo personal con llama.cpp, Ollama o LM Studio para sesiones de escritura creativa y narrativa interactiva con contenido adulto, aprovechando que las cuantizaciones Q4_K_M o Q5_K_M caben en GPU de consumo de 8-12 GB.
- Investigacion sobre alineacion y contenido no filtrado: analizar el comportamiento de un modelo etiquetado como "unaligned" para estudiar sesgos, jailbreaks y riesgos de desinformacion en entornos controlados.
- Evaluacion de cuantizaciones: comparar la calidad percibida y la perplejidad entre variantes (Q2_K, IQ4_XS, Q4_K_M, Q8_0) como caso de estudio de los metodos de cuantizacion de mradermacher.
- Prototipado de chatbots conversacionales en ingles con restricciones de presupuesto, antes de migrar a un modelo alineado y con licencia permisiva si el proyecto se va a comercializar.
- Experimentos de generacion creativa de ficcion en ingles mediante scripts automaticos con llama.cpp Python bindings, aprovechando el modo multimodal si se carga el mmproj.
- Base para loRA o adaptadores adicionales: usar las cuantizaciones como referencia de rendimiento al evaluar adaptaciones sobre Gemma 3 12B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (modelo cuantizado):
  - Q2_K (4,9 GB) y Q3_K_S (5,6 GB): ~6 GB de VRAM.
  - IQ4_XS (6,7 GB) y Q4_K_S (7,0 GB): ~8 GB de VRAM.
  - Q4_K_M (7,4 GB) y Q5_K_S (8,3 GB): ~10 GB de VRAM.
  - Q5_K_M (8,5 GB) y Q6_K (9,8 GB): ~12 GB de VRAM.
  - Q8_0 (12,6 GB): ~14-16 GB de VRAM.
- Suficiente para GPU de consumo como RTX 3060 12 GB, RTX 4070 12 GB y RTX 4090 24 GB en cuantizaciones Q4-Q8; en 8 GB solo variantes Q2/Q3 o IQ4_XS con cuidado por el contexto.
- En GPU de datacenter (A100 40/80 GB, H100) sobra espacio; no es el caso de uso tipico de una cuantizacion GGUF.
- Opciones de despliegue documentadas o plausibles para GGUF: llama.cpp, Ollama, LM Studio, text-generation-webui, KoboldCPP; vLLM y TGI solo con el modelo original en safetensors.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se han proporcionado datos comparativos. Se indican como alternativas de referencia de la misma categoria y tamano, sin valores numericos confirmados en la fuente:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| The-Omega-Directive-G-12B-v1.0-GGUF (este) | 11,77 B | no disponible | gemma | Hugging Face, GGUF, 303 descargas |
| ReadyArt/The-Omega-Directive-Gemma3-12B-v1.0 (base) | 11,77 B | no disponible | gemma | Hugging Face, safetensors |
| Gemma 3 12B (modelo origen) | 12 B | no disponible | gemma | Hugging Face |
| Otros afinamientos de Gemma 3 12B para roleplay | no disponible | no disponible | gemma | Hugging Face |

Las comparativas de rendimiento frente a Gemma 3 12B oficial u otros afinamientos no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Etiquetado como nsfw, explicit, unaligned y dangerous por el propio autor: no esta alineado para uso profesional, atencion al cliente ni aplicaciones donde se requiera seguridad.
- Riesgo elevado de alucinacion y de generar contenido sexual explicito o inapropiado sin filtrado previo; se recomienda moderacion externa si se expone al publico.
- Sesgos heredados de Gemma 3 12B y del ajuste fino del autor base, sin documentacion sobre el dataset de entrenamiento del ajuste.
- Ventana de contexto no documentada en esta ficha; no asumir la de Gemma 3 12B sin verificar en el modelo original.
- Soporte limitado al ingles (etiqueta de idioma: en); rendimiento en espanol no garantizado.
- Restricciones de la licencia Gemma: obligaciones de uso responsable prohibidas y requisitos adicionales si se distribuye o usa comercialmente; revisar el texto de la licencia antes de cualquier uso en produccion.
- Las cuantizaciones introducen perdida de calidad adicional, especialmente Q2_K y Q3_K_M (igual documentadas como "lower quality"); Q4_K_M en adelante son las recomendadas por el autor.
- El modelo base multimodality requiere cargar el fichero mmproj correcto o se perderan las capacidades de vision; llama.cpp y derivados no lo cargan automaticamente en todas las versiones.

## Enlaces

- Repo Hugging Face GGUF: https://huggingface.co/mradermacher/The-Omega-Directive-G-12B-v1.0-GGUF
- Modelo base: https://huggingface.co/ReadyArt/The-Omega-Directive-Gemma3-12B-v1.0
- Cuantizaciones con imatrix: https://huggingface.co/mradermacher/The-Omega-Directive-G-12B-v1.0-i1-GGUF
- Pagina del autor con la lista de descargas: https://hf.tst.eu/model#The-Omega-Directive-G-12B-v1.0-GGUF
- Guia de uso de GGUF (referencia de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- FAQ y solicitudes de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests
- Notas sobre cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Grafica comparativa de perplejidad de cuantizaciones de ikawrakow: https://www.nethype.de/huggingface_embed/quantpplgraph.png
