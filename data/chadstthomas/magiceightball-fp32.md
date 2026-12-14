# chadstthomas/MagicEightBall-FP32

## Resumen

MagicEightBall FP32 Base es un modelo ONNX de decisión determinista publicado por chadstthomas (con referencias cruzadas a la cuenta tablinum). No es un modelo de lenguaje generativo: es un grafo compilado que evalúa una política de soporte fija y devuelve una respuesta booleana, una categoría y una acción propuesta. El artefacto principal, `model.onnx`, ocupa 1.832 bytes, lo que lo sitúa en la categoría de motor de reglas empaquetado como modelo, no de red neuronal entrenada.

El modelo lee siete hechos en FP32 y emite siete salidas booleanas en FP32. Las "pesos" se compilan a partir de reglas de soporte, no de un corpus de entrenamiento. El runner de CPU incluido acepta hasta 131.072 tokens del tokenizer Needle 3 (reempaquetado sin pérdida desde Cactus Compute, con licencia Apache-2.0), y la verificación reportada cubre las 128 asignaciones de hechos posibles, 128 fixtures de texto corto, dos documentos en el límite exacto y el rechazo a 131.073 tokens.

Su relevancia es acotada pero concreta: demuestra un patrón de empaquetado de lógica de negocio como artefacto ONNX portable de tamaño ínfimo, con verificación exhaustiva del espacio de estados y trazabilidad de licencias. No debe confundirse con un LLM ni evaluarse con benchmarks de razonamiento o generación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Grafo ONNX denso de evaluación de reglas (7 entradas FP32, 7 salidas booleanas FP32); no es un transformer |
| Parametros totales | No disponible (el artefacto pesa 1.832 bytes; no hay parámetros en el sentido habitual) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 131.072 tokens del tokenizer Needle 3 en el runner de CPU incluido; rechazo verificado a 131.073 tokens |
| Tipos de cuantizacion | FP32 (variante base); existen variantes ONNX (192 bytes) y GGUF (1.024 bytes) en el ecosistema tablinum |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT para reglas de decisión y runner; Apache-2.0 para el tokenizer Needle 3 reempaquetado (licencia compuesta "mit-and-apache-2.0") |
| Formato de pesos | ONNX (`model.onnx`), con variantes GGUF y nativa NCS1 publicadas en páginas hermanas |

## Arquitectura y entrenamiento

La arquitectura es un grafo ONNX que implementa una política de soporte fija. Recibe siete hechos en FP32 y produce siete salidas booleanas en FP32, junto con una categoría y una acción propuesta. No hay atención, capas ocultas ni mecanismo de aprendizaje: los "pesos" son el resultado de compilar reglas de soporte a un grafo ejecutable. El modelo no se entrena con datos; se compila desde la política.

El pipeline incluye un tokenizer compartido (Needle 3, reempaquetado sin pérdida desde Cactus Compute, Apache-2.0) y un runner de CPU (`portable_runtime.py`) que depende de numpy, sentencepiece y onnxruntime. La verificación reportada (`verification.json`) cubre exhaustivamente el espacio de 128 asignaciones de hechos, 128 fixtures de texto corto, dos documentos en el límite exacto de 131.072 tokens y el rechazo a 131.073 tokens. No se documenta RLHF, DPO ni decodificación especulativa porque no aplican a este tipo de artefacto.

## Capacidades

- Evaluación determinista de una política de soporte fija: devuelve un booleano (`may_route`), una categoría (por ejemplo `billing`) y una acción propuesta (por ejemplo `review_billing`).
- Detección de frases declaradas por la política en texto de entrada, incluyendo negaciones explícitas (por ejemplo, añadir "Do not route." invierte el booleano y vacía la acción, manteniendo la categoría).
- Clasificación de entradas no relacionadas: devuelve ausencia de categoría y de acción.
- Procesamiento de documentos largos hasta 131.072 tokens Needle 3, con rechazo controlado por encima del límite.
- Ejecución en CPU mediante ONNX Runtime; también existe una variante para Intel NCS1 en la página nativa.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, matemáticas, código, visión ni audio.
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Triaje de tickets de soporte: el modelo evalúa hechos extraídos del ticket (duplicidad de cargo, autorización, etc.) y devuelve si procede enrutar, la categoría (`billing`) y la acción propuesta (`review_billing`), que el sistema humano o automatizado revisa antes de actuar.
- Pre-filtro determinista en pipelines de atención al cliente: al ser un grafo de 1.832 bytes, puede desplegarse como paso previo de bajo coste que descarta o etiqueta tickets antes de invocar un LLM más caro.
- Validación de políticas de negocio en CI: la verificación exhaustiva de las 128 asignaciones de hechos permite usar el modelo como oráculo de regresión cuando se modifica la política de soporte.
- Cumplimiento y auditoría: al ser reglas compiladas y no un modelo estadístico, la decisión es reproducible y auditable, lo que encaja en flujos donde se exige explicabilidad determinista.
- Despliegue en hardware restringido: la variante ONNX (192 bytes) y la nativa para Intel NCS1 permiten ejecutar la política en dispositivos de borde sin GPU ni aceleradores dedicados.
- Procesamiento de documentos largos: con 131.072 tokens de ventana, puede evaluar contratos o hilos de correo extensos buscando frases declaradas por la política antes de escalar a revisión humana.
- Enrutado con negación explícita: útil en flujos donde el usuario puede indicar "no enrutar"; el modelo respeta esa instrucción y devuelve acción vacía manteniendo la categoría para trazabilidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card reporta únicamente verificación funcional: 128 asignaciones de hechos, 128 fixtures de texto corto, dos documentos en el límite exacto y rechazo a 131.073 tokens. No hay MMLU, HumanEval, GSM8K ni métricas comparables porque el artefacto no es un modelo generativo.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo se ejecuta en CPU con ONNX Runtime y el artefacto pesa 1.832 bytes.
- GPU recomendadas: no aplica; no requiere GPU.
- Cabe en cualquier CPU consumer; existe variante nativa para Intel NCS1.
- Opciones de despliegue: ONNX Runtime (dependencias numpy, sentencepiece, onnxruntime), runner `portable_runtime.py` incluido, variante GGUF publicada en página hermana.
- Latencia y throughput: no disponibles en la información proporcionada; la model card enlaza a una comparativa de runtimes CPU y NCS1 en la página de tablinum, pero no se reproducen cifras aquí.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de la misma categoría (motores de reglas empaquetados como ONNX de tamaño ínfimo con verificación exhaustiva). Las alternativas habituales serían motores de reglas clásicos (Drools, OPA/Rego) o funciones deterministas en código, pero no se dispone de datos de rendimiento comparables publicados para este artefacto.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto libre, no razona y no responde preguntas abiertas. Cualquier expectativa de comportamiento tipo LLM es un error de uso.
- La política es fija: solo detecta las frases declaradas por la política de soporte incluida; no se puede ampliar sin recompilar las reglas.
- Idioma limitado al inglés; el tokenizer Needle 3 y las frases de la política están pensados para texto en inglés.
- Riesgo de alucinación: no aplica en el sentido estadístico, pero sí existe riesgo de falsos negativos si la entrada no contiene las frases exactas que la política declara.
- La acción propuesta se entrega como dato para revisión; no debe ejecutarse de forma autónoma sin validación, según indica la propia model card.
- Licencia compuesta: las reglas y el runner son MIT, pero el tokenizer reempaquetado es Apache-2.0; hay que respetar ambas y consultar `NOTICE.txt` para la procedencia.
- El repositorio reporta 0 descargas y 0 likes, y el tamaño listado es 0.0 GB; la madurez y el soporte de la comunidad son mínimos.
- La fecha de creación indicada (2026-11-21) es posterior a la fecha actual en muchos entornos; conviene verificar la vigencia del artefacto antes de integrarlo en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/chadstthomas/MagicEightBall-FP32
- Página nativa (NCS1 y packs de industria): https://huggingface.co/tablinum/MagicEightBall
- Variante ONNX: https://huggingface.co/tablinum/MagicEightBall-ONNX
- Variante GGUF: https://huggingface.co/tablinum/MagicEightBall-GGUF
- Comparativa de runtimes CPU y NCS1: https://huggingface.co/tablinum/MagicEightBall#runtime-comparison
- Comparativa de tamaños: https://huggingface.co/tablinum/MagicEightBall#size-comparisons
- Licencia (en el repo): ./LICENSE
- Procedencia del tokenizer: ./NOTICE.txt
- Sumas de verificación: ./SHA256SUMS.txt
- Informe de verificación: ./verification.json
- Modelo ONNX: ./model.onnx
