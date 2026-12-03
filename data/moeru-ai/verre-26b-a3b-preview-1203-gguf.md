# moeru-ai/Verre-26B-A3B-Preview-1203-GGUF

## Resumen

Verre-26B-A3B-Preview-1203-GGUF es la conversión a formato GGUF para llama.cpp del modelo Verre-26B-A3B-Preview-1203, desarrollado por Moeru AI. Se trata de un modelo de lenguaje multimodal de tipo Mixture of Experts (MoE) con 26.070 millones de parámetros totales y aproximadamente 3.000 millones de parámetros activos por token, ajustado a partir de thinkingmachines/Inkling-2-Mini. El modelo está orientado a conversación, roleplay, escritura creativa y tareas técnicas, con un enfoque declarado de "uncensored" y un estilo de respuesta conciso y directo.

La relevancia de esta ficha radica en que el repositorio incluye las conversiones GGUF mantenidas para llama.cpp, junto con el proyector multimodal de visión (mmproj) sin modificar y un borrador de decodificación especulativa DSpark. Esto permite ejecutar un modelo MoE multimodal de 26B parámetros en hardware de consumo mediante cuantizaciones como MXFP4_MOE (14 GB) o Q4_K_M (17 GB), y existe una variante GSQ-RCO aún más compacta (8,9-11,5 GB) para GPUs de 12-16 GB.

El modelo admite tres idiomas declarados (chino, inglés y japonés) más la etiqueta multilingual, se distribuye bajo licencia Apache 2.0 y utiliza una arquitectura con expertos MoE en formato MXFP4 nativo. La información pública disponible no incluye detalles sobre el número exacto de tokens de entrenamiento ni la composición del dataset.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), transformer multimodal (image-text-to-text) |
| Parametros totales | 26.070.385.152 (26,07B) |
| Parametros activos | A3B (aproximadamente 3B activos por token, segun nomenclatura) |
| Longitud de contexto | 32.768 tokens en la configuracion de ejemplo de llama-server (no se especifica el maximo nativo) |
| Tipos de cuantizacion | MXFP4_MOE (expertos MXFP4 + atencion Q8_0), Q4_K_M; variante GSQ-RCO (8,9-11,5 GB) en repo separado |
| Idiomas soportados | zh, en, ja, multilingual |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); safetensors en el modelo base |
| Modelo base | moeru-ai/Verre-26B-A3B-Preview-1203 (post-entrenado sobre thinkingmachines/Inkling-2-Mini) |
| Tamano del repo | 34,8 GB |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

Verre-26B-A3B es un modelo MoE multimodal derivado de thinkingmachines/Inkling-2-Mini, que a su vez se distribuye bajo Apache 2.0. El modelo ha sido post-entrenado por Moeru AI sobre esa base, con una receta que incluye una etapa de "healing" tras aplicar una LoRA de abliteration de atencion de precision (OpenUncensored, Apache 2.0) como delta congelado de partida. Segun la model card, tambien se empleo una receta de merge limpia de atencion BF16-only procedente de Continuity Research (Tess-4.5-26B-A3B). El pipeline de post-entrenamiento y la curacion de datos fueron co-disenados con Gemini 4 Neon, y AdairLi2504 colaboro en la recopilacion y organizacion de los datos de entrenamiento.

La arquitectura combina expertos MoE con cuantizacion nativa MXFP4 en los expertos y atencion en Q8_0 en la conversion recomendada. El repositorio incluye un proyector multimodal de vision (mmproj) en BF16 y F16, lo que confirma capacidad de entrada de imagen. Ademas, se incluye un borrador de decodificacion especulativa DSpark en Q8_0 (477 MB) y BF16 (715 MB), que permite acelerar la inferencia. El modelo soporta un parametro de "reasoning effort" con niveles none, minimal, low, medium, high y max, lo que sugiere un modo de razonamiento configurable. No se dispone de datos publicos sobre el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas RLHF o DPO mas alla de la mencion al pipeline de post-entrenamiento.

## Capacidades

- Generacion de texto conversacional con estilo conciso, directo y sin sermon (segun la model card, funciona mejor sin system prompt).
- Roleplay y escritura creativa, con temperatura recomendada de 0,8 para estos usos.
- Razonamiento configurable mediante niveles de esfuerzo (none, minimal, low, medium, high, max), adecuado para tareas de codigo, matematicas y Q&A tecnico en niveles medios y para razonamiento profundo y conteo estricto de formato en niveles altos.
- Capacidad multimodal de entrada de imagen (pipeline image-text-to-text, con proyector mmproj incluido).
- Soporte multilingue en chino, ingles, japones y etiqueta multilingual.
- Compatibilidad con tooling de llama.cpp, incluido `--jinja` para plantillas de chat.
- Decodificacion especulativa mediante el borrador DSpark incluido.
- Modelo declarado como "uncensored", con menor tendencia a rechazar peticiones.

## Casos de uso

- Roleplay y personajes conversacionales: el modelo esta ajustado especificamente para roleplay y escritura creativa, con temperatura de 0,8 y esfuerzo de razonamiento none o minimal, lo que produce respuestas agiles y naturales en conversaciones multi-turno.
- Escritura creativa y generacion de ficcion: su estilo conciso y no predicador encaja en pipelines de generacion de narrativa, dialogos y borradores literarios donde se busca voz propia sin moralizacion.
- Asistente tecnico de codigo: con esfuerzo de razonamiento low o medium y temperatura 0,6-0,7, puede resolver dudas de programacion y generar fragmentos de codigo dentro de flujos de desarrollo, integrado via llama-server con plantilla Jinja.
- Atencion al cliente automatizada: su ventana de contexto de 32.768 tokens permite gestionar conversaciones multi-turno con historial extenso, y su naturaleza concisa reduce la verbosidad de las respuestas.
- Procesamiento de documentos con imagen: gracias al proyector mmproj, puede recibir capturas, diagramas o imagenes junto con texto para tareas de descripcion, extraccion o Q&A visual.
- Despliegue en hardware de consumo: la cuantizacion MXFP4_MOE (14 GB) o la variante GSQ-RCO (8,9-11,5 GB) permiten ejecutar el modelo en GPUs de 12-16 GB, habilitando prototipado local de asistentes multimodales.
- Razonamiento profundo con formato estricto: en esfuerzo high o max (con `-n 16384` o superior) puede abordar tareas de conteo, verificacion de formato y razonamiento encadenado donde se requiere precision.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a la model card del modelo base para benchmarks completos (MXFP4_MOE frente a Inkling-2-Mini base) y comparativas a tres bandas (Base vs 1129 vs 1203), pero los numeros concretos no se incluyen en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada: MXFP4_MOE ocupa 14 GB en disco; Q4_K_M ocupa 17 GB; la variante GSQ-RCO ocupa 8,9-11,5 GB. A estos tamanos hay que sumar el proyector mmproj (610-613 MB) si se usa vision y el borrador DSpark (477-715 MB) si se usa decodificacion especulativa.
- GPU recomendadas: el modelo cabe en GPUs de consumo de 16 GB o mas (por ejemplo, RTX 4080/4090 de 16-24 GB) con MXFP4_MOE; para Q4_K_M se recomienda 24 GB o mas. La variante GSQ-RCO esta pensada para GPUs de 12-16 GB. Para despliegues de mayor concurrencia se pueden usar A100 o H100, aunque no hay datos publicados de throughput.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) con MXFP4_MOE o Q4_K_M, y en GPUs de 12-16 GB con la variante GSQ-RCO.
- Opciones de despliegue: llama.cpp (llama-server), con soporte de `-ngl 99`, `-fa on`, `--jinja`, `--mmproj` y descarga directa desde Hugging Face con `-hf`. No se mencionan otras opciones como vLLM, Ollama o TGI en la informacion disponible.
- Latencia y throughput: no disponibles. La inclusion del borrador DSpark sugiere mejoras de velocidad mediante decodificacion especulativa, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Verre-26B-A3B-Preview-1203 | 26,07B | ~3B (A3B) | 32.768 (config. ejemplo) | Apache 2.0 | Multimodal, roleplay, uncensored, GGUF |
| thinkingmachines/Inkling-2-Mini | no disponible | no disponible | no disponible | Apache 2.0 | Modelo base del que deriva Verre |
| Tess-4.5-26B-A3B | 26B (por nomenclatura) | ~3B (por nomenclatura) | no disponible | no disponible | Receta de merge de atencion BF16-only aportada por Continuity Research |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta declarado como "uncensored", lo que implica menor filtrado de contenido y mayor riesgo de generar material inapropiado u ofensivo; requiere moderacion adicional en produccion.
- Riesgo de alucinacion inherente a los modelos de lenguaje, sin datos publicados de tasas de error.
- La ventana de contexto en la configuracion de ejemplo es de 32.768 tokens; no se especifica el maximo nativo, por lo que no debe asumirse un contexto mayor.
- Los idiomas declarados son chino, ingles, japones y multilingual; el rendimiento en castellano no esta documentado y podria ser inferior.
- Aunque la licencia es Apache 2.0 (permisiva para uso comercial), el modelo deriva de Inkling-2-Mini y de una LoRA de abliteration de OpenUncensored, ambas Apache 2.0; conviene verificar las condiciones de cada componente antes de un despliegue comercial.
- Requiere una build reciente de llama.cpp con soporte para `inkling2` y `MXFP4_MOE`; versiones antiguas no cargaran el modelo.
- El modelo funciona mejor sin system prompt segun la model card, lo que puede chocar con pipelines que dependen de instrucciones de sistema estrictas.
- No hay datos publicados de benchmarks, latencia ni throughput, lo que dificulta estimar su rendimiento real frente a alternativas.

## Enlaces

- Repositorio GGUF: https://huggingface.co/moeru-ai/Verre-26B-A3B-Preview-1203-GGUF
- Modelo base: https://huggingface.co/moeru-ai/Verre-26B-A3B-Preview-1203
- Variante GSQ-RCO-GGUF: https://huggingface.co/moeru-ai/Verre-26B-A3B-Preview-1203-GSQ-RCO-GGUF
- LoRA: https://huggingface.co/moeru-ai/Verre-26B-A3B-Preview-1203-LoRA
- Modelo de origen Inkling-2-Mini: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- LoRA de abliteration OpenUncensored: https://huggingface.co/OpenUncensored/Inkling-2-Mini-Uncensored-LoRA
- Cuantizaciones GSQ-RCO de ISTA-DASLab: https://huggingface.co/ISTA-DASLab/Inkling-2-Mini-GSQ-RCO-GGUF
- Paper GSQ: https://arxiv.org/abs/2604.18556
- Paper RCO: https://arxiv.org/abs/2605.00649
- Organizacion Moeru AI en GitHub: https://github.com/moeru-ai
- Perfil de Continuity Research: https://huggingface.co/migtissera
- Perfil de AdairLi2504: https://github.com/AdairLi2504
- Unsloth: https://unsloth.ai
