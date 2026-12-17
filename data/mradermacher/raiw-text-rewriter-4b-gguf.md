# mradermacher/raiw-text-rewriter-4b-GGUF

## Resumen

RAIW Text Rewriter 4B es un modelo de reescritura de texto y transferencia de estilo factual, orientado a "humanizar" texto generado por IA y eliminar marcas de agua estilisticas. El modelo original (`wiltodelta/raiw-text-rewriter-4b`) ha sido cuantizado en formato GGUF por mradermacher, un cuantizador habitual de la comunidad, para facilitar su ejecucion en hardware de consumo mediante llama.cpp y derivados.

El modelo cuenta con aproximadamente 4.205 millones de parametros y esta etiquetado como basado en la familia Gemma 4, con soporte multilingue en nueve idiomas (ingles, ruso, aleman, frances, espanol, portugues, chino, japones y coreano). Su entrenamiento incluye una fase de DPO (Direct Preference Optimization) segun las etiquetas del repositorio, lo que sugiere un ajuste por preferencias orientado a la calidad del estilo de salida.

Es relevante ahora porque cubre una necesidad creciente: reescribir contenido generado por modelos para que no sea detectable como texto de IA, manteniendo el contenido factual. La disponibilidad de cuantizaciones estaticas desde Q2_K (2,1 GB) hasta f16 (8,5 GB) permite desplegarlo en portatiles y GPUs de gama media.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiquetado como familia Gemma 4 en los tags) |
| Parametros totales | 4.205.751.296 (~4,2B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, IQ4_XS, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en, ru, de, fr, es, pt, zh, ja, ko |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones); el modelo base en transformers |

## Arquitectura y entrenamiento

La model card del repositorio cuantizado no detalla la arquitectura interna del modelo base. Los tags indican "gemma4", lo que apunta a una arquitectura transformer de la familia Gemma, pero no se especifican capas, dimensiones ni atencion. Tampoco se documentan el numero de tokens de entrenamiento ni la composicion del dataset.

Las etiquetas sugieren un proceso de ajuste con DPO (Direct Preference Optimization) orientado a "humanizer", "ai-text-humanizer" y "factual-style-transfer". El objetivo declarado es reescribir texto preservando los hechos mientras se modifica el estilo para eliminar patrones caracteristicos de texto generado por IA. Tambien aparece la etiqueta "mlx", lo que indica compatibilidad con el formato MLX de Apple.

## Capacidades

- Reescritura de texto y transferencia de estilo factual: reformula contenido manteniendo la informacion de fondo.
- Humanizacion de texto generado por IA: reduce patrones estilisticos asociados a modelos.
- Eliminacion de marcas de agua de IA a nivel de estilo (tags "ai-watermark-removal", "remove-ai-watermarks").
- Soporte multilingue en nueve idiomas: en, ru, de, fr, es, pt, zh, ja, ko.
- Modo conversacional (tag "conversational").
- Ajuste por preferencias con DPO segun las etiquetas del repositorio.
- Compatibilidad con endpoints (tag "endpoints_compatible").
- No se documentan capacidades de vision, audio, tool calling ni razonamiento multi-paso.

## Casos de uso

- Humanizacion de articulos y blogs: reescribir borradores generados por LLM para que suenen mas naturales antes de publicar, manteniendo los datos factuales.
- Limpieza de contenido editorial: procesar textos de marketing o notas de prensa generados automaticamente y eliminar patrones repetitivos de IA.
- Traduccion con reescritura: al soportar nueve idiomas, puede reescribir contenido traducido para adaptarlo estilisticamente al idioma destino.
- Preparacion de datasets de entrenamiento: reformular textos sinteticos para reducir sesgos de estilo de IA en corpus usados para entrenar otros modelos.
- Despliegue local en portatil: las cuantizaciones Q4_K_M (2,8 GB) permiten ejecutar el modelo en equipos con 8 GB de RAM o VRAM via llama.cpp u Ollama para tareas de reescritura sin conexion.
- Post-procesado en pipelines de generacion de contenido: integrar el modelo como etapa final que reescribe la salida de otro LLM antes de entregarla al usuario.
- Proteccion de privacidad en la reescritura: al ejecutarse localmente en GGUF, permite reescribir documentos sensibles sin enviarlos a APIs externas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre ~2,1 GB (Q2_K) y ~8,5 GB (f16) solo para pesos; anadir margen para KV cache segun contexto.
- Cuantizaciones recomendadas por el autor: Q4_K_S (2,7 GB) y Q4_K_M (2,8 GB) como "fast, recommended"; Q8_0 (4,6 GB) como "fast, best quality"; Q6_K (3,6 GB) como "very good quality".
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas (RTX 3060, RTX 4060, RTX 4070, etc.) usando cuantizaciones Q4-Q8.
- GPU recomendadas para produccion: no disponible (no hay datos especificos del autor).
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF; el modelo base es compatible con transformers y MLX.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de comparativas publicadas en la informacion proporcionada. Como referencia estructural, el modelo es un transformer de ~4,2B parametros con licencia Apache 2.0 y soporte multilingue en nueve idiomas, comparable en tamano a otros modelos de 4B cuantizados en GGUF, pero no se han encontrado datos objetivos para establecer comparaciones de calidad.

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| raiw-text-rewriter-4b-GGUF | ~4,2B | no disponible | apache-2.0 | GGUF |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No hay informacion sobre sesgos conocidos del modelo.
- Riesgo de alucinacion: no documentado; al ser un modelo de reescritura, puede alterar hechos si se le pide reformular contenido factual.
- Longitud de contexto no disponible, lo que dificulta planificar tareas con documentos largos.
- El modelo esta orientado a eliminar marcas de agua estilisticas de IA; su uso debe respetar las politicas de las plataformas donde se publique el contenido.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base podria tener condiciones adicionales no reflejadas en esta ficha; conviene revisar el repositorio original (`wiltodelta/raiw-text-rewriter-4b`).
- Las cuantizaciones Q2_K y Q3_K_M tienen calidad reducida segun el propio autor ("lower quality").
- No se documentan capacidades de tool calling ni agentes, por lo que no es adecuado para flujos agenticos complejos.
- El repositorio ocupa 39,2 GB en total por incluir todas las cuantizaciones; descargar solo el archivo GGUF necesario.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/raiw-text-rewriter-4b-GGUF
- Modelo base: https://huggingface.co/wiltodelta/raiw-text-rewriter-4b
- Vista general de cuantizaciones: https://hf.tst.eu/model#raiw-text-rewriter-4b-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantizacion (mradermacher): https://huggingface.co/mradermacher/model_requests
