# kingjones777/Ornith-1.5-122B-SuperRoc-GGUF

## Resumen

Ornith-1.5-122B-SuperRoc-GGUF es una cuantización en formato GGUF del modelo base ornith-ai/Ornith-1.5-122B, publicada por el usuario kingjones777 (vinculado al proyecto Super Roc, un motor de inferencia local para la plataforma Strix Halo de AMD). El modelo está específicamente optimizado para ejecutarse con el motor Super Roc sobre el SoC Ryzen AI Max+ 395 (gfx1151) con 128 GB de memoria unificada, empleando formatos ROCm-FP4 y una cuantización Q4_0 con matriz de importancia (imatrix) y capa de salida en Q6_K.

El paquete se distribuye en tres archivos: dos shards GGUF que suman aproximadamente 68,2 GB en disco y un proyector multimodal (mmproj) en BF16 de 0,91 GB, lo que indica que el modelo base tiene capacidad de visión. La relevancia de esta ficha radica en que documenta una cuantización de un modelo de 122B parámetros pensada para hardware de consumo con memoria unificada, con métricas medidas de rendimiento (hasta 633,9 tok/s de prompt processing y 38,41 tok/s de generación) y soporte de decodificación especulativa mediante MTP.

La licencia es MIT y el repositorio tiene 178 descargas y 1 like en el momento de la consulta. No se dispone de información sobre la arquitectura interna, el entrenamiento ni los idiomas del modelo base en la documentación proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el modelo base no documenta arquitectura en la informacion disponible) |
| Parametros totales | 122B (segun el nombre del modelo; recuento no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | 131.072 tokens (configurado y medido en Super Roc) |
| Tipos de cuantizacion | Q4_0 con imatrix y capa de salida Q6_K, formato ROCm-FP4; proyector multimodal en BF16 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (dos shards) + mmproj GGUF (BF16) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura del modelo base ornith-ai/Ornith-1.5-122B en la documentación proporcionada: no se especifica si es un transformer denso, un modelo MoE, híbrido o de otro tipo, ni el número de tokens de entrenamiento, la composición del dataset o si se aplicaron técnicas de RLHF o DPO.

Lo que sí documenta la model card es la configuración de cuantización: dos shards GGUF en Q4_0 con matriz de importancia (imatrix), formato ROCm-FP4 para la plataforma Strix Halo, y la capa de salida (head) en Q6_K. El paquete incluye además un proyector multimodal BF16 (mmproj), lo que confirma que el modelo base soporta entrada de imágenes. La inferencia se realiza con Super Roc 0.20.0, que implementa decodificación especulativa mediante MTP (multi-token prediction) con un drafter de profundidad 2 y mínimo 1 token de borrador, además de prompt lookup y caché de prompt.

## Capacidades

- Generación de texto en contexto largo: se ha cargado y medido con 131.072 tokens de ventana.
- Capacidad multimodal de visión: el paquete incluye proyector mmproj BF16 y la model card reporta "Vision: pass" en las pruebas medidas.
- Modo de razonamiento ("thinking") configurable por petición mediante `chat_template_kwargs.enable_thinking`; la etiqueta think está desactivada por defecto en el comando de ejemplo.
- Soporte de tool calling / function calling: la model card reporta 7/8 en llamadas requeridas y 7/8 en modo automático.
- Decodificación especulativa con MTP (drafter de profundidad 2) y prompt lookup para acelerar la generación.
- Caché de prompt: en el segundo turno se reutilizaron 6.961 de 6.986 tokens de prompt.
- Generación de código: se midió a 47,3 tok/s de media en dos prompts de código.
- Capacidades multilingües: no disponible.

## Casos de uso

- Asistente de código local en estación de trabajo Strix Halo: el modelo genera código a 47,3 tok/s con tool calling operativo (7/8 en las pruebas), lo que permite integrarlo en flujos de edición asistida y ejecución de herramientas sin salir del equipo.
- Análisis de documentos e imágenes en local: gracias al proyector mmproj BF16 y a la ventana de 131.072 tokens, puede procesar capturas, diagramas o documentos extensos en una sola pasada sin enviar datos a la nube.
- Atención al cliente o chat multi-turno con contexto largo: la caché de prompt reutiliza casi todo el historial entre turnos (6.961 de 6.986 tokens en la medición), reduciendo el coste de reprocesamiento en conversaciones largas.
- Agentes con razonamiento multi-paso: el modo thinking activable por petición y el soporte de tool calling permiten cadenas de razonamiento con llamadas a herramientas, útil para tareas de automatización de escritorio o consulta a APIs locales.
- Prototipado de pipelines RAG sobre corpus grandes: con 131k tokens de contexto se pueden inyectar muchos fragmentos recuperados en una sola llamada, y el prompt lookup acelera la reutilización de prefijos repetidos.
- Evaluación e investigación de cuantizaciones ROCm-FP4: el paquete sirve como referencia reproducible para medir el impacto de Q4_0+imatrix+head Q6K frente al modelo base en tareas de código, visión y tool calling.
- Despliegue con Lemonade: la model card documenta la integración con Lemonade (`lemonade pull Ornith-1.5-122B`), lo que facilita usar el modelo desde una interfaz de chat local en el mismo hardware.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card sí incluye métricas de inferencia medidas en Ryzen AI Max+ 395 con 128 GB y Super Roc 0.20.0 (release candidate), una petición a la vez, el 2026-11-23:

| Metrica | Valor |
|---|---|
| Tiempo de carga (s) | 74 |
| Prompt tok/s (p1k) | 633,9 |
| Prompt tok/s (p8k) | 593,5 |
| Generacion tok/s (p1k) | 38,41 |
| Generacion tok/s (p8k) | 29,94 |
| Generacion de codigo tok/s | 47,3 (media de 2 prompts) |
| Tool calls (requeridas / auto) | 7/8 / 7/8 |
| Cache de prompt turno 2 (cacheado / tokens de prompt) | 6961 / 6986 |
| Contexto cargado | 131.072 tokens |
| Vision | pass |
| Drafter | mtp |

## Requisitos de hardware

- Memoria necesaria: los dos shards GGUF suman aproximadamente 68,2 GB (39,64 GB + 28,56 GB) más 0,91 GB del proyector mmproj BF16, es decir, unos 69,1 GB de pesos en disco. El repositorio completo ocupa 69,1 GB.
- Hardware objetivo: Ryzen AI Max+ 395 (gfx1151) con 128 GB de memoria unificada, plataforma Strix Halo. La model card está medida exclusivamente en ese equipo.
- GPU dedicadas: no hay datos de ejecución en A100, H100, RTX 4090 u otras GPU; el formato ROCm-FP4 y el motor Super Roc están orientados a Strix Halo.
- Cabe en GPU de consumo: no hay confirmación para GPU de consumo discretas; el requisito de ~69 GB de pesos excede la VRAM de tarjetas como la RTX 4090 (24 GB) en una sola unidad.
- Opciones de despliegue: Super Roc (motor principal, con servidor en `127.0.0.1:8080`), Lemonade (configurando `llamacpp.rocm_bin=/opt/superroc/lemonade`), y por herencia de llama.cpp/ggml podría usarse en otros motores GGUF, aunque no está verificado en la documentación.
- Latencia y throughput: carga en 74 s; 633,9 tok/s de prompt processing a p1k y 29,94 tok/s de generación a p8k; generación de código a 47,3 tok/s.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. El modelo base ornith-ai/Ornith-1.5-122B sería la referencia natural, pero no se han publicado en esta ficha sus parámetros, contexto, benchmarks ni licencia. Tampoco se conocen otras cuantizaciones GGUF del mismo modelo base con las que comparar.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ornith-1.5-122B-SuperRoc-GGUF | 122B (no verificado) | 131.072 | 38,41 tok/s gen (p1k), 633,9 tok/s prompt (p1k) | MIT | Hugging Face (178 descargas) |
| ornith-ai/Ornith-1.5-122B | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Alternativas de misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El recuento de parámetros (122B) no está verificado y no debe usarse para inferir el tamaño de los pesos ni la VRAM necesaria; el dato fiable es el tamaño real de los archivos (~69,1 GB).
- Las métricas de rendimiento están medidas en un único equipo (Ryzen AI Max+ 395, 128 GB, Super Roc 0.20.0 release candidate) con una petición a la vez; no hay datos de concurrencia ni de otros hardware.
- El modelo está empaquetado y probado para Super Roc sobre Strix Halo; su uso en otros motores GGUF no está documentado ni verificado.
- El formato ROCm-FP4 es específico de la plataforma AMD Strix Halo; no hay garantía de compatibilidad con CUDA u otras GPU.
- No se dispone de información sobre sesgos, riesgo de alucinación, idiomas soportados ni calidad del modelo base, por lo que no se pueden evaluar estos riesgos en producción.
- La licencia MIT permite uso comercial, pero se aplica solo a esta cuantización; las condiciones del modelo base ornith-ai/Ornith-1.5-122B no se detallan en la información disponible y conviene verificarlas antes de un despliegue comercial.
- El repositorio tiene muy poca tracción (178 descargas, 1 like) y fue creado en noviembre de 2026; no hay evidencia de mantenimiento continuado.
- El modo thinking está desactivado por defecto en el comando de ejemplo; activarlo requiere pasar `chat_template_kwargs.enable_thinking` por petición.

## Enlaces

- Hugging Face: https://huggingface.co/kingjones777/Ornith-1.5-122B-SuperRoc-GGUF
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-122B
- Repositorio Super Roc: https://github.com/kingjones30/superroc
- Documentación de Lemonade para Super Roc: https://github.com/kingjones30/superroc/blob/main/docs/LEMONADE.md
- ROCmFPX: https://github.com/charlie12345/ROCmFPX
