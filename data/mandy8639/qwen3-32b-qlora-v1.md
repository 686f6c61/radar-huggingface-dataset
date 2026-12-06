# Mandy8639/qwen3-32b-qlora-v1

## Resumen

`Mandy8639/qwen3-32b-qlora-v1` es un adaptador QLoRA de bajo rango (r=16) entrenado sobre el modelo base `Qwen/Qwen3-32B` (revision `9216db5781bf21249d130ec9da846c4624c16137`, licencia Apache 2.0). No es un modelo completo, sino un conjunto de pesos LoRA de 257 MB que se aplica sobre el base cargado en cuantizacion 4-bit NF4. El autor lo denomina "Phase 6 adapter" dentro de un pipeline propio de ajuste supervisado (SFT), y su proposito es especializar el modelo en tareas de respuesta con citas verificables, abtencion controlada y manejo de permisos.

El adaptador se entrena sobre un corpus sintetico propio de 14.191 ejemplos de entrenamiento organizados en seis clases: respuesta fundamentada con formato de cita exacto, abtencion, rechazo con conocimiento de permisos, manejo de conflictos por datos obsoletos, sintesis multi-documento y, novedad en la v2, veredictos de llamadas a herramientas (tool-call verdicts). El corpus de entrenamiento es disjunto del corpus de evaluacion. La seleccion del checkpoint se hizo exclusivamente sobre el split DEV v2 (epoca 2 de 2, perdida DEV 0.0122), nunca sobre el conjunto de evaluacion congelado.

La relevancia de esta ficha es acotada: se trata de un adaptador de investigacion con cero descargas y cero likes en el momento de la consulta, sin pipeline declarado, sin idiomas declarados y sin resultados de benchmarks publicos sobre el modelo final. Su interes tecnico esta en la metodologia de evaluacion documentada (contrato congelado de 240 preguntas, scorer heredado sin modificar) y en las metricas de comportamiento reportadas por el autor, no en un rendimiento de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (QLoRA) sobre transformer decoder-only Qwen3-32B; rango r=16, alpha=32, dropout 0.05, aplicado a todos los modulos lineales |
| Parametros totales | 32B en el modelo base; el adaptador LoRA pesa 257 MB (no se especifica el numero exacto de parametros del adaptador) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del base Qwen3-32B, no declarada en la model card) |
| Tipos de cuantizacion | Base cargado en 4-bit NF4 durante el entrenamiento; el adaptador se distribuye en safetensors. No se declaran otras cuantizaciones |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0, heredada del modelo base Qwen3-32B |
| Formato de pesos | `adapter_model.safetensors` (adaptador LoRA); el base en safetensors segun el repo original |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3-32B, un transformer decoder-only de 32.000 millones de parametros. El ajuste es QLoRA: el base se carga en cuantizacion 4-bit NF4 y solo se entrenan las matrices de bajo rango (r=16, alpha=32, dropout 0.05) insertadas en todos los modulos lineales. El resultado es un fichero de 257 MB que se superpone al base sin modificar sus pesos originales.

El entrenamiento usa el "Phase 5 SFT dataset v2", un corpus sintetico propio de 14.191 ejemplos de entrenamiento con seis clases de comportamiento: respuesta fundamentada con formato de cita exacto, abtencion, rechazo con conocimiento de permisos, manejo de conflictos por datos obsoletos, sintesis multi-documento y veredictos de llamadas a herramientas. El corpus es disjunto del de evaluacion y, segun el autor, no se usaron datasets de terceros ni salidas de modelos frontera. La seleccion del checkpoint se hizo solo sobre el split DEV v2 (epoca 2 de 2, perdida DEV 0.0122). No se documentan en la informacion disponible detalles sobre RLHF, DPO ni innovaciones arquitectonicas mas alla del propio ajuste LoRA.

## Capacidades

- Generacion de texto y respuesta fundamentada con formato de cita exacto (citation match 1.000 en DEV v2, n=809).
- Abtencion controlada: el modelo aprende a no responder cuando no tiene soporte suficiente (F1 de abtencion 0.720 a 0.900 en el contrato congelado).
- Rechazo con conocimiento de permisos: elimina filtraciones de permisos (0 filtraciones reportadas tras el ajuste).
- Manejo de conflictos por datos obsoletos: correccion de 0.208 a 0.750 en el contrato congelado.
- Sintesis multi-documento: capacidad presente, aunque con una regresion leve en soporte de fuentes (0.906 a 0.896) y sin cambio en correccion (0.813 a 0.813).
- Veredictos de llamadas a herramientas (tool-call verdicts): precision de 0.790 en DEV v2 (n=124) y de 0.694 en el contrato congelado, frente a 0.000 del base.
- No se declaran capacidades de vision, audio, thinking mode ni multilingues en la informacion disponible.

## Casos de uso

- Respuesta documental con citas verificables: el adaptador esta entrenado especificamente para emitir citas exactas (citation match 1.000 en DEV), lo que lo hace adecuado para asistentes sobre corpus normativos o tecnicos donde cada afirmacion debe rastrearse a una fuente.
- Sistemas de abtencion en atencion al cliente: la mejora de F1 de abtencion (0.720 a 0.900) permite desplegar respuestas del tipo "no dispongo de informacion suficiente" en lugar de alucinar, reduciendo el riesgo en dominios regulados.
- Control de acceso en asistentes internos: el adaptador elimina filtraciones de permisos (0 leaks reportados), por lo que encaja en escenarios donde el modelo debe negarse a revelar contenido para el que el usuario no esta autorizado.
- Gestion de informacion obsoleta: la mejora en conflictos por datos desactualizados (0.208 a 0.750) lo hace util en bases de conocimiento con versionado, donde el modelo debe priorizar la fuente vigente sobre la antigua.
- Validacion de llamadas a herramientas en pipelines de agentes: con precision de veredicto de 0.790 en DEV, puede actuar como capa de supervision que decide si una tool call propuesta por otro modelo es correcta antes de ejecutarla.
- Sintesis multi-documento en investigacion: aunque con regresion leve en soporte de fuentes, mantiene correccion en 0.813, por lo que sirve para resumir expedientes compuestos por varios documentos con trazabilidad de citas.

## Benchmarks y rendimiento

El autor reporta metricas sobre un contrato congelado de 240 preguntas con scorer heredado sin modificar, comparando base frente a ajustado:

| Metrica | Base | Ajustado |
|---|---|---|
| Correctness | 0.621 | 0.727 |
| Soporte de fuentes | 0.671 | 0.735 |
| Precision de veredicto de tool-call | 0.000 | 0.694 |
| F1 de abtencion | 0.720 | 0.900 |
| Correctness en conflictos obsoletos | 0.208 | 0.750 |
| Filtraciones de permisos | 0 | 0 |
| Soporte de fuentes multi-documento | 0.906 | 0.896 |
| Correctness multi-documento | 0.813 | 0.813 |
| Correctness factual | 0.633 | 0.650 |

Metricas DEV v2 (n=809, checkpoint de epoca 2): perdida DEV 0.0122, precision de accion 0.969, exact match 0.879, citation match 1.000, precision de veredicto de tool-call 0.790 (n=124). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el base Qwen3-32B en 4-bit NF4 ocupa aproximadamente 16-20 GB de VRAM solo en pesos; en 8-bit, en torno a 32-35 GB; en BF16, alrededor de 64 GB. El adaptador anade unos 257 MB.
- GPU recomendadas: A100 40 GB o 80 GB, H100 80 GB para BF16; A100 40 GB o RTX 4090 24 GB para cuantizacion 4-bit con contexto moderado.
- Cabe en GPU consumer: si, en RTX 4090 24 GB con cuantizacion 4-bit y contexto limitado; en RTX 3090 24 GB de forma similar. No cabe en GPUs de 16 GB sin cuantizacion agresiva y contexto muy reducido.
- Opciones de despliegue: el adaptador es compatible con el ecosistema PEFT/LoRA; para servir el base se puede usar vLLM, TGI o llama.cpp con el adaptador fusionado o cargado por separado. El autor menciona un volumen Modal (`tune-and-serve-hf-cache`) para servir el modelo.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| qwen3-32b-qlora-v1 (este) | 32B base + adaptador LoRA | no disponible | Apache 2.0 | Hugging Face (0 descargas) |
| Qwen/Qwen3-32B (base) | 32B | no disponible en la informacion | Apache 2.0 | Hugging Face, ampliamente usado |
| Adaptadores QLoRA de dominio publico comparables | variable | variable | variable | no disponible |

No se dispone de datos de rendimiento publicos de alternativas comparables en la informacion proporcionada para establecer una comparativa cuantitativa fiable. La unica comparacion solida es contra el propio base, recogida en la tabla de benchmarks.

## Limitaciones y advertencias

- Es un adaptador LoRA, no un modelo autonomo: requiere descargar y cargar el base Qwen3-32B (32B) ademas del adaptador, con el coste de VRAM y almacenamiento asociado.
- El adaptador no esta publicado como blob git en el repo de Hugging Face, sino como asset de una release de GitHub; la descarga requiere el script `train/fetch_adapter_32b.py` y verificacion de sha256 (`271ffeb0b68ecb800f156df5ea32c550b131242594ad7e7779b2d75f3164dc8a`).
- Regresion documentada por el propio autor: soporte de fuentes multi-documento baja de 0.906 a 0.896.
- La clase factual es la mas debil (correctness 0.633 a 0.650), por lo que el modelo sigue siendo propenso a errores en preguntas de conocimiento general.
- Corpus de entrenamiento sintetico y de dominio especifico (respuesta con citas, permisos, conflictos, tool-calls); el rendimiento fuera de esas seis clases no esta evaluado.
- Cero descargas y cero likes en el momento de la consulta; sin pipeline declarado, sin idiomas declarados y sin benchmarks estandar publicados, lo que limita la validacion independiente.
- Licencia Apache 2.0 heredada del base, lo que permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento en produccion ni sobre sesgos del corpus sintetico.
- Riesgo de alucinacion no cuantificado fuera del contrato de 240 preguntas; la evaluacion se limita a ese conjunto congelado.

## Enlaces

- Hugging Face: https://huggingface.co/Mandy8639/qwen3-32b-qlora-v1
- Modelo base: https://huggingface.co/Qwen/Qwen3-32B
- Release del adaptador: `phase6-adapter-v1` en la seccion Releases del repositorio del autor (referenciada en la model card)
- Script de descarga y verificacion: `train/fetch_adapter_32b.py` (referenciado en la model card)
- Informe completo del autor: `PHASE6_REPORT.md` (referenciado en la model card)
- Scorecard base vs ajustado: `results/base_vs_tuned_32b_scorecard.json` (referenciado en la model card)
- Atribucion del corpus: `data/ATTRIBUTION.md` (referenciado en la model card)
