# cs-hug/documind-entities

## Resumen

DocuMind entity extractor (M4) es una exportación a ONNX del modelo urchade/gliner_multi-v2.1, un extractor de entidades de tipo zero-shot basado en GLiNER. Lo publica el usuario cs-hug como componente del proyecto DocuMind, un asistente documental cuyo código backend es abierto. El modelo resuelve la tarea de identificar personas, organizaciones, lugares, fechas, importes, leyes y estándares dentro de un documento, alimentando el mapa de conceptos de la aplicación.

La relevancia práctica del modelo no está en su arquitectura (heredada íntegramente del modelo base), sino en el formato de distribución: se ejecuta sobre ONNX Runtime en CPU sin necesidad de PyTorch, con un único fichero `model.onnx` acompañado de `tokenizer.json` y `gliner_config.json`. Esto lo hace adecuado para despliegues ligeros en entornos donde instalar el stack de PyTorch no es viable.

No hay fine-tuning: el modelo es zero-shot y hereda el comportamiento del GLiNER multi v2.1 original. El autor reporta paridad exacta con la librería gliner en exportación fp32 (21 de 21 pasajes idénticos) y una precisión del 68 % sobre una muestra anotada a mano tras aplicar el filtro de entidades propio de DocuMind (frente al 34 % del modelo en bruto).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GLiNER (transformer encoder con cabeza de extracción de spans zero-shot), exportado a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Solo la tabla de embeddings en int8; encoder en fp32 (la cuantización de las MatMul del encoder no devuelve entidades) |
| Idiomas soportados | en, hi |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`model.onnx`), más `tokenizer.json` y `gliner_config.json` |

## Arquitectura y entrenamiento

El modelo es una exportación ONNX del checkpoint urchade/gliner_multi-v2.1, que implementa el paradigma GLiNER: en lugar de clasificar tokens contra un conjunto fijo de etiquetas, recibe en la entrada tanto el texto como los tipos de entidad deseados y predice los spans correspondientes. Esto permite extracción zero-shot con etiquetas arbitrarias definidas en tiempo de inferencia.

No se ha realizado fine-tuning sobre el modelo base. Según la model card, la validación se hizo a mano sobre pasajes de documentos de dominio público. La exportación mantiene el encoder en fp32 y cuantiza únicamente la tabla de embeddings a int8, decisión motivada porque cuantizar las multiplicaciones matriciales del encoder produce salidas sin entidades. La decodificación de spans y las entradas están reimplementadas en numpy en el fichero `services/entities.py` del repositorio del proyecto.

## Capacidades

- Extracción de entidades nombradas zero-shot con etiquetas definidas por el usuario (personas, organizaciones, lugares, fechas, importes, leyes, estándares).
- Funcionamiento sin PyTorch, exclusivamente sobre ONNX Runtime en CPU.
- Soporte de los idiomas inglés (en) e hindi (hi), heredado del modelo base multilingüe.
- Integración con el pipeline de DocuMind para la construcción de mapas de conceptos a partir de documentos.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión, tool calling ni modo thinking; la tarea del modelo es exclusivamente token-classification.

## Casos de uso

- Extracción de entidades en asistentes documentales: el modelo identifica personas, organizaciones y fechas en pasajes de documentos para alimentar índices o mapas de conceptos, tal como hace DocuMind en producción.
- Despliegue en entornos sin GPU ni PyTorch: al ejecutarse sobre ONNX Runtime en CPU, encaja en contenedores ligeros o servicios serverless donde instalar el stack completo de PyTorch no es práctico.
- Anonimización o enmascarado previo: la detección de personas y organizaciones permite localizar entidades sensibles antes de publicar o compartir un documento.
- Enriquecimiento de metadatos documentales: extracción de fechas, importes y leyes para poblar campos estructurados de un repositorio documental.
- Procesamiento por lotes de corpus en inglés o hindi: la ejecución en CPU sin dependencias pesadas facilita el procesado masivo en máquinas modestas.
- Prototipado de pipelines de NER con etiquetas personalizadas: al ser zero-shot, permite probar nuevos tipos de entidad sin reentrenar, definiéndolos en la entrada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible. Los únicos datos de rendimiento reportados por el autor son los siguientes:

| Metrica | Resultado |
|---|---|
| Paridad con la libreria gliner (exportacion fp32) | 21/21 pasajes identicos |
| Precision tras filtro de entidades de DocuMind | 68 % (modelo en bruto: 34 %) |
| Entidades correctas retenidas por el filtro | 44/46 |

## Requisitos de hardware

- Inferencia en CPU mediante ONNX Runtime; no requiere GPU ni PyTorch.
- VRAM estimada: no aplica en el caso de ejecución en CPU; no se dispone de cifras de memoria para una hipotética ejecución en GPU.
- GPU recomendadas: no disponible; el diseño del modelo está orientado a CPU.
- Cabe en cualquier equipo de consumo al no necesitar acelerador gráfico; el tamaño del repositorio es de 0,6 GB.
- Opciones de despliegue: ONNX Runtime con `model.onnx`, `tokenizer.json` y `gliner_config.json`; la decodificación de spans debe implementarse (el autor la reimplementa en numpy en `services/entities.py`).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| DocuMind entity extractor (M4) | no disponible | no disponible | en, hi | Apache-2.0 | ONNX |
| urchade/gliner_multi-v2.1 (modelo base) | no disponible | no disponible | multilingue | no disponible en la informacion | safetensors/PyTorch |
| Otros extractores NER zero-shot | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación directa con alternativas no puede completarse con la información proporcionada: no se dispone de parámetros, contexto ni resultados de benchmarks del modelo base ni de terceros comparables.

## Limitaciones y advertencias

- Comportamiento zero-shot: los encabezados en mayúsculas y las menciones a cargos ("the President") pasan el filtro de entidades, según reconoce el autor.
- La precisión reportada (68 % tras filtro) es moderada y se midió sobre una muestra limitada anotada a mano; no debe extrapolarse sin validación propia.
- Cobertura lingüística restringida a inglés e hindi; no se documenta soporte de castellano.
- La cuantización está limitada a la tabla de embeddings: cuantizar el encoder degrada la salida hasta no devolver entidades, lo que restringe la reducción de tamaño.
- Requiere reimplementar la decodificación de spans fuera de la librería gliner, lo que añade complejidad de integración y riesgo de divergencias.
- Licencia Apache-2.0, que permite uso comercial con atribución y sin garantías; conviene revisar las condiciones del modelo base urchade/gliner_multi-v2.1, cuya licencia no se detalla en la información disponible.
- Riesgo de alucinación de entidades no documentado explícitamente; al tratarse de extracción y no de generación, el riesgo se manifiesta como falsos positivos, mitigados parcialmente por el filtro del proyecto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cs-hug/documind-entities
- Modelo base: https://huggingface.co/urchade/gliner_multi-v2.1
- Repositorio del proyecto DocuMind: https://github.com/cs-gitrp/documind-backend
