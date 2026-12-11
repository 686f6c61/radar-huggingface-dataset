# Midnight-W4lker/Kimi-K3.1-Pro

## Resumen

Kimi K3.1 Pro es un modelo de lenguaje nativamente multimodal y orientado a tareas agénticas, publicado como pesos abiertos por Moonshot AI. Se presenta como el primer miembro de la serie K3.1 y como el modelo de clase 3T más capaz de la compania hasta la fecha. Segun la model card, se obtiene mediante post-entrenamiento a partir de Kimi K3 con aprendizaje por refuerzo conjunto a gran escala sobre cientos de dominios downstream, lo que se traduce en mejoras en programacion, creacion 3D, investigacion financiera y precision factual.

Arquitectonicamente es un transformer de tipo Mixture-of-Experts (MoE) con 2,8 billones de parametros totales y 104 mil millones de parametros activos por token. Emplea 93 capas (1 densa), 896 expertos con 16 seleccionados por token y 2 expertos compartidos, ademas de una composicion de atencion hibrida de 69 capas KDA (Kimi Delta Attention) y 24 capas Gated DSA (DeepSeek Sparse Attention). La ventana de contexto alcanza 1 millon de tokens.

El modelo es relevante por combinar escala de clase 3T con una ventana de contexto de 1M tokens, capacidades multimodales de entrada (image-text-to-text) y un enfoque explicito hacia flujos agénticos. El repositorio de Hugging Face esta publicado bajo el identificador `Midnight-W4lker/Kimi-K3.1-Pro`, cuenta con 0 descargas y 0 likes en el momento de la consulta, y su licencia es de tipo `other` bajo el nombre `kimi-k3.1-pro`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) con atencion hibrida KDA + Gated DSA |
| Parametros totales | 2,8 billones (2.780.110.363.392) |
| Parametros activos | 104 mil millones |
| Longitud de contexto | 1.000.000 tokens |
| Tipos de cuantizacion | 8-bit (tag `8-bit`); resto no disponible |
| Idiomas soportados | no disponible |
| Licencia | `kimi-k3.1-pro` (tipo `other`) |
| Formato de pesos | safetensors, compressed-tensors |
| Numero de capas | 93 (1 densa) |
| Dimension de atencion | 7168 |
| Cabezas de atencion | 96 |
| Composicion de atencion | 69 KDA + 24 Gated DSA |
| Dimension de indice DSA | 128 |
| Cabezas de indice DSA | 32 |
| Top-K de indice DSA | 2048 |
| Dimension latente MoE | 3584 |
| Dimension oculta MoE por experto | 3072 |
| Numero de expertos | 896 |
| Expertos seleccionados por token | 16 |
| Expertos compartidos | 2 |
| Tamano de vocabulario | 160K |
| Tamano del repositorio | 1561,4 GB |
| Libreria | transformers |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo es un transformer MoE de 93 capas con una unica capa densa y un esquema de enrutamiento que activa 16 de 896 expertos por token, mas 2 expertos compartidos. La atencion no es homogenea: 69 capas usan KDA (Kimi Delta Attention) y 24 capas usan Gated DSA (DeepSeek Sparse Attention), con un indice DSA de 32 cabezas, dimension 128 y Top-K de 2048. La dimension oculta de atencion es 7168 con 96 cabezas, y la dimension latente del MoE es 3584 con 3072 por experto. El vocabulario es de 160K tokens.

Segun la model card, el entrenamiento parte de Kimi K3 y aplica post-entrenamiento con aprendizaje por refuerzo conjunto a gran escala en cientos de dominios downstream. No se especifican en la informacion disponible el numero total de tokens de preentrenamiento, la composicion exacta del dataset ni los detalles de RLHF/DPO. La innovacion tecnica destacable es la combinacion de atencion lineal por deltas (KDA) con atencion dispersa con compuerta (Gated DSA), que permite sostener una ventana de 1M tokens con un coste de atencion subcuadratico en las capas KDA.

## Capacidades

- Generacion de texto y razonamiento multi-turno con contexto de hasta 1M tokens.
- Capacidades multimodales de entrada: el pipeline es `image-text-to-text`, por lo que acepta imagenes ademas de texto.
- Programacion y generacion de codigo, con mejoras declaradas por el autor en tareas de coding.
- Creacion 3D y tareas de investigacion financiera, segun la model card.
- Capacidades agenticas: el modelo se describe como "agentic model" y se ha post-entrenado con RL en dominios downstream.
- Soporte de tool calling / function calling: no se detalla explicitamente en la informacion disponible.
- Razonamiento multi-paso y flujos agénticos: implicito en la descripcion del modelo, sin detalles tecnicos adicionales.
- Capacidades multilingues: no disponible.
- Modo thinking: la model card no menciona etiquetas think en la informacion proporcionada.

## Casos de uso

- Analisis de repositorios completos: con 1M tokens de contexto, el modelo puede ingerir un monorepo o una base de codigo extensa y responder preguntas de arquitectura, dependencias o refactorizaciones sin trocear el contexto.
- Agentes de codigo en produccion: su naturaleza agentica y su rendimiento declarado en coding lo hacen adecuado para pipelines que encadenan lectura de issues, generacion de parches y ejecucion de tests.
- Investigacion financiera asistida: la model card cita mejoras en financial research, por lo que puede usarse para resumir informes anuales, comparar estados financieros y extraer metricas de documentos largos.
- Creacion 3D y modelado procedural: el modelo declara capacidades en 3D creation, util para generar descripciones estructuradas de escenas, scripts de modelado o parametros de herramientas de render.
- Atencion al cliente con contexto largo: la ventana de 1M tokens permite mantener historiales de conversacion muy extensos o inyectar manuales de producto completos en el prompt.
- Procesamiento de documentos multimodales: al aceptar image-text-to-text, puede extraer informacion de capturas, diagramas o documentos escaneados junto con el texto asociado.
- Auditoria de contratos y documentacion legal: la ventana larga y la precision factual declarada permiten revisar lotes de documentos y señalar clausulas inconsistentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 2,8T de parametros totales, incluso en 8-bit el peso ronda los 2,8 TB, por lo que la inferencia requiere un cluster multi-nodo; no cabe en una GPU individual.
- GPU recomendadas: despliegue en nodos con H100/H200 o A100 de 80 GB en configuracion multi-GPU y multi-nodo; el numero exacto de GPUs no esta disponible.
- Consumer GPU: no es viable en GPUs de consumo (RTX 4090, 3090, etc.) por el tamano del modelo.
- Opciones de despliegue: la libreria declarada es `transformers`; el tag `endpoints_compatible` sugiere compatibilidad con Inference Endpoints. No se confirma soporte de vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kimi K3.1 Pro | 2,8T | 104B | 1M | `kimi-k3.1-pro` (other) | Pesos abiertos en HF |
| Kimi K3 | no disponible | no disponible | no disponible | no disponible | Referenciado como base del post-entrenamiento |
| Alternativas de clase 3T | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la informacion proporcionada, por lo que la comparativa cuantitativa no esta disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible.
- Riesgo de alucinacion: no cuantificado; la model card declara mejoras en precision factual, pero no aporta metricas.
- Limitaciones de contexto o idioma: la ventana es de 1M tokens, pero no se especifican los idiomas soportados ni el rendimiento por idioma.
- Restricciones de licencia: la licencia es de tipo `other` bajo el nombre `kimi-k3.1-pro`; es necesario revisar el texto completo de la licencia antes de cualquier uso comercial.
- Repositorio con 0 descargas y 0 likes: el artefacto no tiene validacion de la comunidad en el momento de la consulta.
- El autor del repositorio en Hugging Face es `Midnight-W4lker`, no la organizacion oficial `moonshotai`; conviene verificar la procedencia y la integridad de los pesos antes de usarlos en produccion.
- El tamano del repositorio (1561,4 GB) y el numero de parametros implican costes de almacenamiento y despliegue muy elevados.
- No se detallan en la informacion disponible los requisitos de tool calling, el modo thinking ni el soporte multilingue, lo que limita la planificacion de integraciones.

## Enlaces

- Hugging Face: https://huggingface.co/Midnight-W4lker/Kimi-K3.1-Pro
- Modelo oficial referenciado: https://huggingface.co/moonshotai
- Chat: https://www.kimi.ai
- Homepage: https://www.moonshot.ai
- Tech Blog: https://www.kimi.ai/blog/kimi-k3-1-pro
- API Quickstart: https://platform.kimi.ai/docs/guide/kimi-k3-1-pro-quickstart
- X: https://twitter.com/kimi_moonshot
- Discord: https://discord.gg/TYU2fdJykW
- ModelScope: https://modelscope.cn/organization/moonshotai
- Licencia: https://huggingface.co/moonshotai/Kimi-K3.1-Pro/blob/main/LICENSE
