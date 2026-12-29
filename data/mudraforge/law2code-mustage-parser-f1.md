# MudraForge/law2code-MuStage-Parser-F1

## Resumen

`MudraForge/law2code-MuStage-Parser-F1` es un modelo de clasificación de tokens (token-classification) en formato ONNX desarrollado por MudraForge, orientado al análisis sintáctico de texto estatutario en inglés dentro de un pipeline neuro-simbólico denominado `law2code`. Su función es extraer etiquetas y límites de spans sobre prosa legal (bare-act) para alimentar un post-procesador determinista (`DeferredSpanPool`) que compila el texto en AST sin pérdidas para su ejecución en USVM (Universal Statutory Virtual Machine) y su bajada a Catala.

Arquitectura de encoder destilado: se destila `ModernBERT-base` (149M parámetros) hacia modelos tipo `MiniLM-L6/L12-H384` (22–33 millones de parámetros) en INT8 ONNX, ejecutables en CPU o navegador. La característica diferencial es que la destilación es de encoder (clasificación de conjunto cerrado y cabezas biaffine de spans), no de decodificador autoregresivo: el modelo no puede generar texto ni inventar cifras, solo etiquetar y delimitar spans sobre el texto exacto de entrada.

Es relevante ahora porque propone una alternativa sin LLM generativos a la formalización jurídica tipo Catala, reduciendo el coste manual de traducción de reglas computables y lógica no computable (ámbito, precondiciones de elegibilidad, excepciones, deberes procedimentales) manteniendo trazabilidad criptográfica (`sourceSha256`) y separación en tres ficheros (`raw.txt`, `ast.json`, `okf.json`). Es un modelo deliberadamente de nicho: la mayor parte de la lógica estructural reside en el pipeline determinista, no en los pesos neuronales.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Encoder transformer bidireccional destilado (ModernBERT-base → MiniLM-L6/L12-H384) con cabezas de clasificación de conjuntos cerrados y cabezas biaffine de spans |
| Parámetros totales | 22–33 millones (MiniLM-L6/L12-H384, según checkpoint); el profesor es ModernBERT-base de 149M |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | INT8 (ONNX); artefactos en `weights/*.onnx` |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (INT8) más `vocab.txt` y `models_manifest.json` |

## Arquitectura y entrenamiento

El modelo es un encoder bidireccional obtenido por destilación de conocimiento de `ModernBERT-base` (149M parámetros) hacia arquitecturas `MiniLM-L6/L12-H384` de 22–33 millones de parámetros, exportadas a ONNX con cuantización INT8. La destilación es de tipo encoder: en lugar de imitar generación de texto libre (como en la destilación de LLM autoregresivos), se transfieren representaciones bidireccionales de token y span a cabezas de clasificación de conjunto cerrado y cabezas biaffine de delimitación de spans. La model card enlaza los artículos `arxiv:2103.03198` (Catala), `arxiv:2412.13663` (ModernBERT), `arxiv:2002.10957` (MiniLM) y `arxiv:1503.02531` (destilación de Hinton), además de `arxiv:1611.01734`.

No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni el uso de RLHF o DPO. La model card indica que checkpoints anteriores (v1 PyTorch, `stage1_micro_*.pt`) empleaban Proto-CBM. El modelo forma parte de un pipeline neuro-simbólico de elaboración propia, sin regex y sin Python en tiempo de ejecución (Node.js y WebAssembly). Los logits ONNX crudos no se usan directamente como spans: se post-procesan mediante `DeferredSpanPool` y reglas invariantes de estructura oracional para producir AST sin pérdidas. Los checkpoints se actualizan in-place en `main` y se versionan con etiquetas Git.

## Capacidades

- Clasificación de tokens y delimitación de spans sobre texto estatutario en inglés (bare-act).
- Extracción de elementos estructurales legales para su compilación a AST ejecutable en USVM 4.0.0 y su bajada a Literate Catala (`.catala_en`).
- Cobertura tanto de reglas computables (tipos, umbrales, bases imponibles) como de lógica no computable (ámbito, precondiciones de elegibilidad, excepciones, deberes procedimentales).
- Ejecución en CPU y navegador gracias a ONNX INT8 de 22–33 MB.
- No genera texto ni sintetiza cifras: solo emite etiquetas deterministas y límites de span sobre la entrada exacta.
- Soporte de integración con agentes de IA para verificar aplicabilidad de secciones y calcular resultados estatutarios exactos mediante reglas USVM.
- Capacidad multilingüe: limitada al inglés.
- Sin tool calling, sin modo thinking, sin capacidades de visión ni audio.

## Casos de uso

- Compilación de estatutos a código ejecutable: usar el modelo para etiquetar spans de la prosa legal y alimentar `DeferredSpanPool`, generando un AST sin pérdidas que ejecute USVM 4.0.0 y se baje a Literate Catala, con trazabilidad mediante `sourceSha256`.
- Verificación de elegibilidad en procesos administrativos: el AST derivado permite comprobar precondiciones de elegibilidad y estimaciones de autorización (por ejemplo `isAuthorizedToDisburse: false`) sin recuperar texto humanamente.
- Extracción de reglas fiscales y tasas: etiquetar tipos, umbrales y bases imponibles para calcular resultados numéricos deterministas sin intervención de un LLM generativo, evitando alucinaciones de cifras.
- Integración en agentes jurídicos: permitir que un agente no solo recupere texto legal verificado, sino que ejecute las reglas USVM para confirmar si una sección aplica en el caso concreto.
- Procesamiento en el borde o en navegador: el tamaño INT8 (22–33 MB) y la ejecución ONNX sin Python permiten clasificar documentos legales localmente en entornos con restricciones de privacidad o de instalación.
- Normalización de políticas internas de empresa: aunque el modelo está orientado a prosa estatutaria, la model card indica que puede funcionar (sin garantía) en políticas de negocio estructuradas en inglés, como procedimientos de aprobación o compras.
- Generación de enlaces cruzados y metadatos temporales: la salida de spans alimenta la generación de `okf.json` con referencias `XREF` a otros estatutos y metadatos de ciclo de vida (`validFrom`, sustitución).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no requiere GPU; el modelo es ONNX INT8 de 22–33 MB y está pensado para ejecución en CPU y navegador.
- GPU recomendadas: no aplica para inferencia estándar; cualquier CPU moderna es suficiente.
- Cabe en GPU de consumo: sí, y también en CPU sin aceleración dedicada.
- Opciones de despliegue: runtime ONNX (Node.js y WebAssembly para el pipeline descrito); el resto de patrones de despliegue de la biblioteca no está detallado en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Estado |
|---|---|---|---|---|---|
| `MudraForge/law2code-MuStage-Parser-F1` | 22–33M (destilado de 149M) | No disponible | Token-classification legal (USVM/Catala) | Apache 2.0 | Disponible (ONNX INT8) |
| `ModernBERT-base` (profesor) | 149M | No disponible en esta ficha | Encoder generalista | Apache 2.0 (según el paper citado) | Disponible |
| `MiniLM-L6/L12-H384` (familia base) | 22–33M | No disponible en esta ficha | Encoder generalista destilado | Apache 2.0 (según el paper citado) | Disponible |
| Catala | No aplica (lenguaje) | No aplica | Formalización jurídica manual | No disponible en esta ficha | Disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles.
- Riesgo de alucinación reducido por diseño al no ser un decodificador generativo, pero los spans crudos pueden estar incompletos o mal delimitados; el post-procesador `DeferredSpanPool` es imprescindible para obtener AST limpios.
- Limitación de idioma: solo inglés; la model card advierte que la eficacia en prosa no estatutaria no está garantizada.
- Limitación de contexto: no disponible.
- Restricciones de licencia: Apache 2.0; el uso comercial está permitido con las atribuciones correspondientes, aunque el runtime de ejecución (USVM/OKF) puede tener condiciones independientes no detalladas aquí.
- Advertencia de producción: el modelo es deliberadamente de nicho; no sirve como NER general, chatbot legal autónomo ni calculadora fiscal aislada. La mayor parte de la lógica reside en el pipeline determinista.
- `law2code` aquí significa compilar el texto legal a una representación codificada ejecutable, no ingeniería de software para cumplimiento normativo (`compliance-by-design`).
- Los checkpoints se actualizan in-place sobre `main`; para reproducibilidad conviene fijar etiquetas Git y comprobar `models_manifest.json`.
- El runtime Node.js/WASM (`MudraForge/neusym-law2code`) figura como pendiente de publicación, y `@mudraforge/statutory` se publicará con la especificación USVM 4.0.0.

## Enlaces

- Hugging Face: https://huggingface.co/MudraForge/law2code-MuStage-Parser-F1
- Studio interactivo: https://huggingface.co/spaces/yamero999/law2code
- Guía de uso: `MUDRAFORGE_STANDARD_OF_INFERENCE.md` (en el repositorio)
- Manifiesto de tensores: `models_manifest.json` (en el repositorio)
- Paper Catala: https://arxiv.org/abs/2103.03198
- Paper ModernBERT: https://arxiv.org/abs/2412.13663
- Paper MiniLM: https://arxiv.org/abs/2002.10957
- Paper de destilación: https://arxiv.org/abs/1503.02531
- Paper citado adicional: https://arxiv.org/abs/1611.01734
