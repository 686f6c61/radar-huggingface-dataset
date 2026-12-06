# chadstthomas/MagicEightBall-GGUF

## Resumen

MagicEightBall GGUF es un artefacto de decisión determinista empaquetado en formato GGUF con una arquitectura propia denominada `magiceightball`. No es un modelo de lenguaje neuronal: se trata de una tabla de decisión I8 de 1.024 bytes que codifica 128 asignaciones de hechos y devuelve una respuesta booleana, una categoría y una acción propuesta a partir de una política de soporte fija. Lo publica el usuario chadstthomas en Hugging Face, con origen en el modelo nativo de tablinum.

Su relevancia es acotada pero concreta: demuestra cómo empaquetar un motor de reglas mínimo en un contenedor GGUF y evaluarlo con un runner de CPU propio, sin dependencia de `llama.cpp`. El runner incluido acepta documentos de hasta 131.072 tokens del tokenizador Needle 3 (reempaquetado sin pérdida, licencia Apache-2.0), lo que permite aplicar la política sobre entradas de texto largas.

El modelo está pensado exclusivamente para inglés y para un dominio de soporte al cliente (por ejemplo, clasificación de facturación). No genera texto libre ni razona: localiza frases declaradas en la política y emite la acción como dato para revisión humana. Cualquier evaluación como modelo generativo sería un error de categoría.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `magiceightball` (tabla de decisión I8 empaquetada en GGUF; no es un transformer) |
| Parametros totales | 128 (asignaciones de hechos; el dato de safetensors reporta 128) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | hasta 131.072 tokens Needle 3 en el runner de CPU incluido; rechazo verificado a 131.073 tokens |
| Tipos de cuantizacion | no disponible (tabla I8 de 1 byte por asignación; no hay variantes de cuantización) |
| Idiomas soportados | en (inglés) |
| Licencia | MIT (reglas de decisión y runner) y Apache-2.0 (tokenizador Needle 3 reempaquetado) |
| Formato de pesos | GGUF (`model.gguf`, 1.024 bytes); también existen variantes ONNX (192 bytes) y FP32 densa (1.832 bytes) en repos separados |

## Arquitectura y entrenamiento

La arquitectura es un motor de reglas determinista, no una red neuronal. El contenedor GGUF almacena una tabla de decisión I8 con un byte empaquetado por cada una de las 128 asignaciones de hechos. La evaluación consiste en localizar las frases declaradas por la política en el texto de entrada y resolver la tabla para producir tres salidas: un booleano (`may_route`), una categoría (por ejemplo `billing`) y una acción propuesta (por ejemplo `review_billing`).

No hay entrenamiento en el sentido habitual: no se reportan tokens de entrenamiento, composición de dataset ni fases de RLHF o DPO. La verificación publicada cubre las 128 asignaciones de hechos, 128 fixtures de texto corto, dos documentos en el límite exacto y el rechazo a 131.073 tokens, con informe en `verification.json`. El tokenizador Needle 3 se incorpora como componente separado (Apache-2.0) y el runner de CPU se distribuye junto al modelo.

## Capacidades

- Evaluación de una política de soporte fija con salida booleana, categoría y acción propuesta.
- Detección de frases declaradas en la política, incluidas negaciones explícitas como "Do not route." que invierten la decisión y vacían la acción.
- Procesamiento de documentos largos: hasta 131.072 tokens Needle 3 en el runner de CPU incluido, con rechazo controlado por encima del límite.
- Ejecución determinista en CPU, sin GPU ni `llama.cpp` (no existe cargador para esta arquitectura en `llama.cpp`).
- Salida estructurada apta para revisión humana: la acción se entrega como dato, no se ejecuta.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni generación de texto libre.
- Multilingüismo: solo inglés.

## Casos de uso

- Triaje de tickets de facturación: el runner evalúa el texto del ticket y devuelve `category=billing` con `action=review_billing`, de modo que el sistema de soporte enruta el caso a la cola adecuada sin intervención manual.
- Filtro previo a un LLM generativo: usar MagicEightBall como guardarraíl determinista que decide si un mensaje entra en un flujo automatizado (`may_route=true`) o se deriva a revisión humana, reduciendo coste y latencia frente a un modelo grande.
- Cumplimiento de políticas de negocio: codificar reglas de elegibilidad o de escalado como frases declaradas y verificar cada solicitud contra la tabla I8, con trazabilidad completa gracias al informe de verificación.
- Procesamiento de documentos largos: aplicar la política sobre contratos o transcripciones de hasta 131.072 tokens con el runner de CPU, sin necesidad de infraestructura GPU.
- Despliegue en entornos con recursos mínimos: el contenedor de 1.024 bytes y el runner de CPU permiten ejecutar la política en dispositivos embebidos o en el borde de la red, incluida la ejecución física en Intel NCS1 según la página del modelo nativo.
- Pruebas de regresión de políticas: los 128 fixtures de texto corto y los documentos en el límite exacto sirven como suite de verificación reproducible en CI para detectar cambios no deseados en la política.
- Prototipado de arquitecturas GGUF personalizadas: sirve como referencia mínima para empaquetar motores de reglas en GGUF con un lector propio, útil para equipos que diseñan formatos de artefactos de decisión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta verificación funcional: 128 asignaciones de hechos, 128 fixtures de texto corto, dos documentos en el límite exacto y rechazo a 131.073 tokens, todo superado en CPU. Las comparativas de tamaño entre formatos son: ONNX 192 bytes, GGUF 1.024 bytes, FP32 densa 1.832 bytes.

## Requisitos de hardware

- VRAM: no aplica; la ejecución es en CPU y el contenedor pesa 1.024 bytes.
- GPU recomendadas: ninguna; no se requiere aceleración gráfica.
- GPU de consumo: irrelevante para este artefacto, ya que no hay inferencia neuronal.
- Dependencias del runner: `numpy`, `sentencepiece` y `gguf` (instalables con `pip`).
- Opciones de despliegue: `portable_runtime.py` incluido en el repositorio (lector de CPU propio); no hay soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles de forma numérica; la model card enlaza a una comparativa de tiempos de ejecución en CPU y NCS1 en la página del modelo nativo.

## Comparativa con modelos similares

| Modelo | Naturaleza | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MagicEightBall GGUF | Motor de reglas I8 en GGUF | 128 asignaciones de hechos | 131.072 tokens (runner CPU) | MIT + Apache-2.0 | Hugging Face |
| MagicEightBall ONNX (tablinum) | Motor de reglas en ONNX | no disponible | no disponible | no disponible en la informacion | Hugging Face |
| MagicEightBall FP32 (tablinum) | Motor de reglas denso FP32 | no disponible | no disponible | no disponible en la informacion | Hugging Face |

No se dispone de datos para comparar con modelos de lenguaje de la misma categoría, porque no existe una categoría equivalente: los artefactos comparables son las otras variantes de formato del mismo motor de reglas publicadas por tablinum.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona y no responde preguntas abiertas; solo evalúa la política fija declarada.
- Dependencia total de las frases de la política: entradas parafraseadas fuera de las frases declaradas no producen categoría ni acción, como reconoce la model card para solicitudes no relacionadas.
- Solo inglés; no hay soporte multilingüe.
- No existe cargador en `llama.cpp` para la arquitectura `magiceightball`; es obligatorio usar el lector de CPU incluido.
- Riesgo de alucinación no aplicable en el sentido generativo, pero sí de falsos negativos por falta de coincidencia de frases.
- La acción propuesta se entrega como dato para revisión; no debe ejecutarse automáticamente sin validación.
- La licencia combina MIT (reglas y runner) y Apache-2.0 (tokenizador Needle 3); conviene revisar `LICENSE` y `NOTICE.txt` antes de uso comercial.
- Trazabilidad limitada: 69 descargas y 0 likes en el momento de la consulta, sin pipeline declarado ni publicación de benchmarks de rendimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/chadstthomas/MagicEightBall-GGUF
- Modelo nativo (NCS1 y packs de industria): https://huggingface.co/tablinum/MagicEightBall
- Variante ONNX: https://huggingface.co/tablinum/MagicEightBall-ONNX
- Variante FP32: https://huggingface.co/tablinum/MagicEightBall-FP32
- Comparativa de tiempos de ejecución CPU y NCS1: https://huggingface.co/tablinum/MagicEightBall#runtime-comparison
- Comparativa de tamaños: https://huggingface.co/tablinum/MagicEightBall#size-comparisons
- Informe de verificación: `./verification.json` (en el repositorio)
- Licencia: `./LICENSE` (en el repositorio)
- Procedencia del tokenizador: `./NOTICE.txt` (en el repositorio)
- Sumas de verificación: `./SHA256SUMS.txt` (en el repositorio)
