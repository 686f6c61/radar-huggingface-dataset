# AcidHunter/light-sufficiency-predictor-v2

## Resumen

Light Sufficiency Predictor v2 es un clasificador binario en formato ONNX que estima la probabilidad de que el resumen generado por un modelo ligero (Qwen3-0.6B) sea suficiente respecto a su texto fuente. Lo desarrolla AcidHunter como parte de un proyecto de investigacion en IA responsable, y su funcion es actuar como router de calidad: tras la generacion del resumen ligero, el predictor decide si mantenerlo o escalar a un modelo de mayor capacidad.

Tecnicamente no es un modelo generativo, sino una regresion ridge sobre 458 caracteristicas extraidas de las activaciones internas de Qwen3-0.6B congelado (estadisticas de confianza y ratios Lookback Lens), seguida de escalado Platt para calibrar la probabilidad. El modelo base es Qwen3-0.6B en BF16, y el artefacto exportado ocupa 2,4 GB en ONNX fp32.

Su relevancia radica en el enfoque de evaluacion de calidad basado en senales internas del modelo generador, en lugar de depender de un juez externo en tiempo de inferencia. Esta disenado exclusivamente para textos en ingles de hasta 16.000 caracteres y esta acoplado a un prompt y a un modelo ligero concretos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Regresion ridge sobre 458 caracteristicas de Qwen3-0.6B congelado, con escalado Platt |
| Parametros totales | No disponible (el predictor no es una red neuronal; el modelo base Qwen3-0.6B tiene 0,6B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible como parametro del predictor; el modelo base Qwen3-0.6B define el limite practico, y las fuentes superiores a 16.000 caracteres se descartan |
| Tipos de cuantizacion | No disponible (exportado en ONNX fp32) |
| Idiomas soportados | Ingles (las fuentes no inglesas se omiten) |
| Licencia | Apache-2.0 (el modelo base Qwen3-0.6B); la licencia de los pesos del predictor no esta explicitamente fijada en la model card |
| Formato de pesos | ONNX (`model.onnx` + `model.onnx.data`), mas `weights.json`, `tokenizer.json` y `parity.json` |

## Arquitectura y entrenamiento

El pipeline recibe el texto fuente y el resumen ligero, los pasa por Qwen3-0.6B en un unico pase teacher-forced en ONNX fp32, y dentro del grafo calcula log-probabilidades por token, entropias y ratios Lookback Lens. De ahi se extraen 458 caracteristicas: 6 estadisticas de confianza (log-probabilidad y entropia) y 448 ratios Lookback Lens (28 capas x 16 cabezas). Estas caracteristicas se escalan, se puntuan con la regresion ridge y se calibran con Platt scaling para producir `p_sufficient`.

El conjunto de ajuste tiene 4.442 ejemplos: 616 textos etiquetados por un panel (media del panel como objetivo) y 3.826 textos extra etiquetados solo por Sonnet. El conjunto de test final tiene 400 ejemplos (100 de noticias, dialogo, ciencia y gobierno; tasa de suficiencia 0,300) con etiqueta de panel v4, y hay un conjunto OOD de 400 ejemplos (XSum, BillSum, arXiv, SAMSum) solo para reporte. La etiqueta primaria exige que pasen las comprobaciones tecnicas (no vacio, longitud suficiente, no repetitivo, idioma correcto) y que la mediana de tres jueces Claude (Opus, Sonnet, Haiku) puntue fidelidad >= 4. El test se preinscribio y se abrio una sola vez. El pool en neerlandes (1.000 textos) se descarto porque el modelo ligero responde mayoritariamente en ingles.

## Capacidades

- Clasificacion binaria de calidad: estima `p_sufficient`, la probabilidad de que un resumen sea suficiente respecto a su fuente.
- Evaluacion basada en senales internas del modelo generador (log-probabilidades, entropias, ratios Lookback Lens), sin juez externo en inferencia.
- Salida con probabilidad calibrada (Platt scaling) y motivos asociados.
- Comprobaciones tecnicas integradas en la etiqueta: no vacio, longitud, no repeticion, idioma correcto.
- Capacidad de routing: permite decidir si mantener el resumen ligero o reejecutar con un modelo pesado.
- Sin soporte de tool calling, agentes, vision, audio ni modo de razonamiento.
- Solo ingles; fuentes de mas de 16.000 caracteres se omiten.

## Casos de uso

- Routing de calidad en pipelines de resumen: tras generar un resumen con Qwen3-0.6B, el predictor evalua `p_sufficient` y el sistema decide mantenerlo o reenviar la tarea a un modelo mayor, reduciendo coste en los casos donde el resumen ligero ya es suficiente.
- Control de calidad en produccion de resumenes: integrado como paso posterior al modelo ligero, filtra resúmenes con baja fidelidad antes de publicarlos o servirlos al usuario.
- Evaluacion automatica de fidelidad sin juez externo: sustituye o complementa llamadas a jueces LLM en tiempo de inferencia, al basarse en las activaciones internas del propio generador.
- Monitorizacion de deriva en un sistema de resumen: al estar acoplado a un modelo y prompt concretos, sirve para detectar cuando un cambio de modelo o de prompt degrada la calidad y obliga a reajustar el predictor.
- Filtrado previo en datasets de resumen: permite marcar ejemplos de baja suficiencia en corpus en ingles de noticias, dialogo, ciencia o gobierno antes de usarlos en entrenamiento o evaluacion.
- Investigacion en interpretabilidad aplicada: los ratios Lookback Lens y las estadisticas de confianza permiten estudiar que senales internas correlacionan con la fidelidad de un resumen, como base para experimentos de IA responsable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card describe conjuntos de ajuste, test final (400 ejemplos, tasa de suficiencia 0,300) y OOD (400 ejemplos), pero no incluye metricas numericas de rendimiento (AUC, F1, precision, recall) en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: el artefacto ONNX ocupa 2,4 GB (`model.onnx.data` de 2.384.199.680 bytes) en fp32; se requiere al menos esa cantidad mas el overhead de ejecucion, por lo que cabe en GPUs consumer con 4-8 GB.
- GPU recomendadas: cualquier GPU con >= 4 GB de VRAM para el pase ONNX de Qwen3-0.6B; no requiere A100 ni H100.
- Cabe en GPU consumer: si, en RTX 3060, RTX 4060, RTX 4090 y similares; tambien puede ejecutarse en CPU con ONNX Runtime.
- Opciones de despliegue: ONNX Runtime (el formato nativo del artefacto); la model card menciona una API en Rust que carga los pesos en tiempo de ejecucion desde `AIR_SUFFICIENCY_MODEL`. No se indica soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada modelos comparables de la misma categoria (predictores de suficiencia de resumen basados en senales internas de un modelo ligero).

## Limitaciones y advertencias

- Acoplamiento estricto: el predictor lee las internas de un modelo ligero concreto (Qwen3-0.6B) y un prompt concreto; si cambia el modelo, el prompt o `weights.json`, debe reajustarse y actualizar la model card, version y hashes. Los numeros no son transferibles.
- Solo ingles: las fuentes no inglesas se omiten; el pool en neerlandes se descarto por este motivo.
- Limite de longitud: las fuentes de mas de 16.000 caracteres se omiten.
- El objetivo es la opinion de un panel de jueces IA (mediana de Opus, Sonnet y Haiku), no la verdad factual; no debe usarse para juzgar correccion factual general.
- Uso prohibido para decisiones sobre personas.
- Licencia de los pesos del predictor no fijada explicitamente en la model card; el modelo base Qwen3-0.6B es Apache-2.0.
- Riesgo de alucinacion: no aplica como modelo generativo, pero la estimacion de suficiencia puede fallar en dominios fuera de la distribucion de entrenamiento (noticias, dialogo, ciencia, gobierno).
- En produccion, el predictor debe cargarse desde la ruta configurada en `AIR_SUFFICIENCY_MODEL` (vacia lo desactiva); el test de paridad en Rust falla si el port diverge de los pesos.
- El artefacto `outputs/` esta en gitignore y no se incluye en el repositorio; los pesos se distribuyen via Hugging Face.

## Enlaces

- Hugging Face: https://huggingface.co/AcidHunter/light-sufficiency-predictor-v2
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
