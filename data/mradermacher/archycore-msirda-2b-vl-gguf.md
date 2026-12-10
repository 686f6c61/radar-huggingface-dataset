# mradermacher/ArchyCore-Msirda-2B-VL-GGUF

## Resumen

ArchyCore-Msirda-2B-VL-GGUF es la distribucion en formato GGUF del modelo multimodal medismera/ArchyCore-Msirda-2B-VL, un modelo de vision-lenguaje (VLM) de aproximadamente 1.730 millones de parametros, orientado a tareas de agente visual, tool calling, OCR y grounding de interfaces graficas. La version GGUF la publica mradermacher, un cuantizador independiente conocido por distribuir versiones optimizadas de modelos open source para su uso con llama.cpp y Ollama. El modelo base esta construido sobre la arquitectura LFM3 (Liquid AI), segun las etiquetas de la model card.

El modelo se presenta como una variante "abliterated" y "zero-refusal", es decir, con los mecanismos de rechazo desactivados o atenuados, y se promociona para casos de ciberseguridad, red team y agentes autonomos. Esta orientacion, junto con la falta de una licencia explicita y de documentacion tecnica detallada, lo convierte en un modelo que requiere evaluacion cuidadosa antes de cualquier uso en produccion. La model card original no proporciona informacion sobre datos de entrenamiento, longitud de contexto ni resultados de benchmarks.

La relevancia de esta ficha radica en que ofrece una vision realista de lo que se puede esperar de un modelo pequeno multimodal empaquetado en GGUF: ligero, ejecutable en hardware de consumo, pero con informacion tecnica muy limitada y advertencias importantes sobre su licencia y su comportamiento sin filtros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LFM3 (Liquid AI), transformer multimodal vision-lenguaje |
| Parametros totales | 1.728.801.600 (~1,73 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16; ademas mmproj Q8_0 y f16 para la parte multimodal |
| Idiomas soportados | ingles y arabe (segun la model card) |
| Licencia | no disponible |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base sigue la arquitectura LFM3 de Liquid AI, segun las etiquetas de la model card, y es un modelo multimodal de tipo image-text-to-text con capacidad de vision. La informacion disponible no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card indica que se trata de una variante "abliterated" y "zero-refusal", lo que sugiere una modificacion de los pesos orientada a eliminar o reducir los comportamientos de rechazo, aunque no se especifica la metodologia exacta empleada.

La innovacion tecnica mas destacable es el empaquetado en GGUF con un componente multimodal separado (mmproj), que permite ejecutar el modelo con llama.cpp y Ollama incluyendo la parte de vision. No se documentan innovaciones como decodificacion especulativa, atencion lineal ni modos de razonamiento extendido. La ausencia de detalles sobre el entrenamiento impide evaluar la calidad y la procedencia de los datos.

## Capacidades

- Generacion de texto y razonamiento general, con enfasis declarado en razonamiento de multiples pasos.
- Procesamiento de imagenes y texto (image-text-to-text), con soporte para OCR y grounding de interfaces graficas (GUI grounding).
- Tool calling y function calling, orientado a la construccion de agentes.
- Capacidades de agente autonomo y agente visual.
- Generacion de codigo y tareas de ciberseguridad y red team, segun la model card.
- Multilingue limitado a ingles y arabe.
- Comportamiento "uncensored" y "zero-refusal", con rechazo reducido o eliminado.
- Soporte de despliegue en vLLM, SGLang, Ollama y llama.cpp.

## Casos de uso

- Automatizacion de agentes visuales: el modelo puede interpretar capturas de pantalla y decidir acciones sobre interfaces, lo que lo hace util para pruebas de interfaz automatizadas o asistentes de escritorio.
- Extraccion de texto de imagenes (OCR): adecuado para digitalizar documentos o tickets en un pipeline local, dado su tamano reducido y su capacidad multimodal.
- Asistente de codigo en local: con 1,73 mil millones de parametros y cuantizacion Q4, puede ejecutarse en portatiles y ofrecer autocompletado o explicacion de fragmentos de codigo sin conexion.
- Agente de tool calling en flujos de automatizacion: su soporte de function calling permite integrarlo en orquestadores de tareas que invoquen APIs externas.
- Analisis de imagenes en entornos con recursos limitados: al caber en GPU de consumo, sirve para clasificar o describir imagenes en dispositivos de borde.
- Pruebas de seguridad y red team: su orientacion sin filtros lo hace util en entornos controlados para evaluar respuestas del modelo ante prompts adversarios, siempre con las cautelas legales oportunas.
- Prototipado rapido de asistentes multilingues ingles-arabe en local, gracias al soporte declarado de ambos idiomas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,2 GB con Q4_K_M, 1,9 GB con Q8_0 y 3,6 GB con f16, a los que hay que sumar el componente mmproj (0,3 GB en Q8_0 o 0,5 GB en f16) para el procesamiento de imagenes.
- GPU recomendadas: cualquier GPU consumer moderna con al menos 4 GB de VRAM; una RTX 3060, RTX 4060 o RTX 4090 son suficientes. En entornos de servidor, A100 o H100 no son necesarias para este tamano.
- Cabe en GPU de consumo: si, practicamente en cualquier GPU consumer con 4 GB o mas de VRAM, e incluso en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama, y el modelo base en vLLM o SGLang con transformers.
- Latencia y throughput estimados: no disponibles; al ser un modelo pequeno, se espera una latencia baja en GPU consumer, pero no hay datos publicados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| ArchyCore-Msirda-2B-VL-GGUF | ~1,73 mil millones | no disponible | no disponible | GGUF en Hugging Face |
| Qwen2-VL-2B | ~2 mil millones | 32k (segun documentacion publica de Qwen) | Apache 2.0 | safetensors y GGUF |
| SmolVLM-2B | ~2 mil millones | no disponible | Apache 2.0 (segun su model card) | safetensors y GGUF |

No se dispone de datos de rendimiento comparativos para ArchyCore-Msirda-2B-VL, por lo que la comparacion se limita a parametros, licencia y disponibilidad. Los modelos alternativos citados cuentan con licencias permisivas y documentacion publica mas completa, lo que facilita su adopcion en produccion.

## Limitaciones y advertencias

- La licencia no esta disponible, lo que impide confirmar si se permite el uso comercial; debe contactarse con el autor antes de cualquier despliegue productivo.
- El modelo es una variante "abliterated" y "zero-refusal": puede generar contenido danino, ofensivo o inseguro sin filtros, lo que exige moderacion externa en produccion.
- Riesgo de alucinacion elevado por su tamano reducido; no es adecuado para tareas que requieran alta precision factual sin verificacion.
- La longitud de contexto no esta documentada, lo que limita la planificacion de aplicaciones con conversaciones largas.
- Solo se declaran ingles y arabe; el rendimiento en castellano no esta garantizado.
- No hay benchmarks publicados ni detalles de entrenamiento, lo que dificulta evaluar su calidad real frente a alternativas.
- El repo pesa 16,5 GB por incluir todas las cuantizaciones; conviene descargar solo el archivo necesario.
- La model card original no documenta sesgos conocidos; al ser un modelo sin filtros, los sesgos de los datos de entrenamiento pueden aflorar con mas facilidad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/ArchyCore-Msirda-2B-VL-GGUF
- Modelo base: https://huggingface.co/medismera/ArchyCore-Msirda-2B-VL
- Cuantizaciones ponderadas/imatrix: https://huggingface.co/mradermacher/ArchyCore-Msirda-2B-VL-i1-GGUF
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#ArchyCore-Msirda-2B-VL-GGUF
- FAQ y peticiones de modelos: https://huggingface.co/mradermacher/model_requests
- Grafica de calidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
