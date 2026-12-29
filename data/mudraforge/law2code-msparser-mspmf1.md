# MudraForge/law2code-msparser-mspmf1

## Resumen

`MudraForge/law2code-msparser-mspmf1` es un modelo de clasificación de tokens en formato ONNX desarrollado por MudraForge, diseñado para el análisis estructural (parsing) de texto estatutario en inglés dentro de un pipeline neuro-simbólico llamado `law2code`. Su función concreta es emitir etiquetas deterministas y límites de span sobre prosa legal de "bare act", que después son post-procesados por un componente determinista (`DeferredSpanPool`) para producir un AST sin pérdidas ejecutable en una máquina virtual estatutaria propia (USVM 4.0.0) y convertible a Catala Literate. El repositorio distribuye únicamente artefactos de modelo (`weights/*.onnx`, `vocab.txt`, manifiesto y guía de inferencia), no código de pipeline.

La relevancia del modelo reside en su enfoque de destilación de encoders: deriva de un `ModernBERT-base` de 149M parámetros hacia modelos MiniLM-L6/L12-H384 (22–33M parámetros) cuantizados a INT8 para ejecución en CPU o navegador. A diferencia de la destilación de LLM generativos, estos encoders no pueden generar texto ni inventar cifras: solo emiten clasificaciones de conjunto cerrado y spans sobre la entrada exacta. Está pensado como pieza de percepción dentro de un sistema mayor, no como modelo de uso general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder Transformer (familia MiniLM-L6/L12-H384 bajo ModernBERT; biaffine span heads y cabezas de clasificación) |
| Parametros totales | 22–33M (rango indicado en la model card: MiniLM-L6/L12-H384) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 (ONNX) |
| Idiomas soportados | en (inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`weights/*.onnx`), más `vocab.txt` y `models_manifest.json` |

## Arquitectura y entrenamiento

Se trata de un modelo de percepción legal basado en destilación de encoders: un backbone bifuncional tipo ModernBERT-base de 149M parámetros se destila en checkpoints MiniLM-L6/L12-H384 de 22–33M parámetros, exportados a ONNX e INT8. Las cabezas finales son de clasificación de conjunto cerrado y de spans biaffine, de modo que el modelo nunca amplía el texto de entrada: solo etiqueta tokens y delimita boundaries de caracteres sobre el estatuto aportado. La model card cita referencias de ModernBERT (arXiv:2412.13663), MiniLM (arXiv:2002.10957), destilación (arXiv:1503.02531), span-based parsing (arXiv:1611.01734) y Catala (arXiv:2103.03198).

Los detalles de entrenamiento (tokens, composición del dataset, uso de RLHF o DPO, puntos de control intermedios) no están disponibles en la información proporcionada. La model card menciona que versiones anteriores (v1) usaban micromodelos PyTorch (`stage1_micro_*.pt`) con Proto-CBM, pero el texto facilitado se interrumpe antes de concretar los cambios. Lo que sí se indica es que la carga estructural principal recae en el pipeline determinista (`DeferredSpanPool` + invariantes de estructura oracional) más que en los pesos neuronales aislados.

## Capacidades

- Clasificación de tokens y detección de spans para parsing de texto estatutario en inglés (estructura de secciones, subsecciones, condiciones, excepciones, referencias y obligaciones).
- Emisión de etiquetas deterministas de conjunto cerrado: no genera texto libre ni cifras inventadas.
- Soporte de ejecución en CPU y navegador mediante ONNX INT8 (22–33 MB por checkpoint).
- Integración con post-procesado determinista para construir un AST sin pérdidas (USVM 4.0.0) y su conversión a Literate Catala (`.catala_en`).
- Generación de `unresolvedExternals[]` como stubs para referencias externas, sin inventar fechas ni reglas fuera de la sección analizada.
- El modelo card lo indica explícitamente: no está pensado como NER de propósito general ni como chatbot legal independiente.

## Casos de uso

- Formalizacion de estatutos en AST ejecutable: el modelo etiqueta tokens y delimita spans sobre el `raw.txt` de una ley; el pipeline `DeferredSpanPool` los consume para construir un `ast.json` determinista que se ejecuta en USVM. Es adecuado porque el encoder no puede alterar el texto fuente y conserva la trazabilidad (`sourceSha256`).
- Verificación de precondiciones y elegibilidad programática: tras compilar el AST, un agente puede ejecutar las reglas deterministas para evaluar `isAuthorizedToDisburse` o comprobar evidencias requeridas; el parser aporta la estructura inicial que el motor necesita.
- Migracion asistida de ley a Catala: el pipeline convierte el AST en Literate Catala (`.catala_en`), y el parser es la primera etapa de percepción que extrae la estructura legal de la prosa en inglés.
- Auditoria de normativa con trazabilidad criptográfica: cada estatuto se almacena como tripleta `raw.txt` / `ast.json` / `okf.json`; el token classifier contribuye al eslabón de percepción sin pérdida de texto, útil en entornos de cumplimiento normativo.
- Procesamiento en navegador o edge sin GPU: gracias a ONNX INT8 (22–33 MB), el modelo puede ejecutarse en CPU para pre-visualizar el parsing de un texto legal en un estudio interactivo (existe un Space en Hugging Face).
- Evaluación y benchmarking de checkpoints destilados: el repo expone manifiesto de tensores y checksums, lo que permite reproducir y comparar la calidad de la percepción entre versiones (MiniLM-L6 frente a L12).
- Extensión a politicas empresariales estructuradas en inglés: la model card sugiere que puede funcionar sobre políticas de compras o aprobaciones, aunque la efectividad fuera de prosa estatutaria no está garantizada y está en desarrollo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 22–33 MB para el checkpoint INT8 (rango MiniLM-L6/L12-H384); no requiere GPU para inferencia.
- GPU recomendadas: no disponibles ni necesarias para el uso previsto; el modelo está orientado a CPU y navegador (ONNX).
- Consumer GPU: cabe en cualquier equipo, incluidos portátiles sin GPU dedicada, por su tamaño y ejecución CPU.
- Opciones de despliegue: runtime ONNX, JavaScript/WebAssembly (pipeline Node.js/WASM de MudraForge anunciado como pendiente de publicación en `MudraForge/neusym-law2code`); no consta soporte específico para vLLM, llama.cpp, Ollama o TGI por tratarse de un encoder de clasificación, no de un modelo generativo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MudraForge/law2code-msparser-mspmf1 | 22–33M (INT8) | no disponible | Token classification estatutaria en inglés | Apache 2.0 | Hugging Face (ONNX) |
| Alternativas de NER legal de uso general | no disponible | no disponible | NER genérico que incluye dominio legal | Variable | Hugging Face |
| LLMs generativos para análisis legal | Cientos de millones a decenas de miles de millones | no disponible | Extracción generativa, chat | Variable | Hugging Face / APIs |

No se dispone de información sobre modelos directamente equivalentes (parsers neuro-simbólicos de estatutos en inglés con salida AST determinista), por lo que no procede una comparativa numérica detallada. Los LLM generativos no son comparables en arquitectura: pueden alucinar cifras y cláusulas, mientras que este encoder solo etiqueta tokens.

## Limitaciones y advertencias

- Uso previsto exclusivamente en inglés y preferentemente sobre prosa de "bare act"; su eficacia en otro tipo de texto (incluidas políticas empresariales) no está garantizada y se describe como en desarrollo.
- Requiere el post-procesador determinista (`DeferredSpanPool` + invariantes oracionales) para producir ASTs coherentes; sin él, la salida de logits ONNX puede ser un conjunto de spans ruidoso.
- No es adecuado como NER generalista ni como chatbot legal autónomo; puede rendir por debajo de modelos NER estándar en dominio general.
- Los pesos neuronales asumen solo parte del trabajo estructural: el pipeline externo tiene un peso similar o mayor en la calidad final.
- Riesgo de sesgo y de errores ligado al dominio de entrenamiento (no documentado); no consta evaluación de sesgos ni métricas publicadas.
- La licencia Apache 2.0 permite uso comercial, pero los componentes auxiliares (USVM/OKF, `@mudraforge/statutory`) pueden tener términos propios no detallados en la información disponible.
- El repositorio solo publica artefactos; el pipeline Node.js/WASM y la especificación USVM 4.0.0 se anuncian como pendientes de publicación, por lo que el flujo completo no es reproducible todavía a partir de este repo solo.
- Actualizaciones continuas in-place en `main` versionadas por tags: no hay garantía de estabilidad numérica entre checkout y checkout sin fijar el tag.

## Enlaces

- Hugging Face: https://huggingface.co/MudraForge/law2code-msparser-mspmf1
- Interactive Studio: https://huggingface.co/spaces/yamero999/law2code
- Estándar de inferencia (en el repo): `MUDRAFORGE_STANDARD_OF_INFERENCE.md`
- Manifiesto de checksums y tensores (en el repo): `models_manifest.json`
- Pipeline anunciado (pendiente): `MudraForge/neusym-law2code`
- Runtime USVM/OKF: paquete `@mudraforge/statutory`
- Paper Catala: https://arxiv.org/abs/2103.03198
- Paper ModernBERT: https://arxiv.org/abs/2412.13663
- Paper MiniLM: https://arxiv.org/abs/2002.10957
- Paper distillation Hinton: https://arxiv.org/abs/1503.02531
- Paper span-based parsing: https://arxiv.org/abs/1611.01734
