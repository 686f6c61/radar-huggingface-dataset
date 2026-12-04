# cetusian/spinnex-0.8b

## Resumen

spinnex-0.8b es un adaptador LoRA sobre el modelo base Qwen/Qwen3.5-0.8B, desarrollado por el usuario cetusian dentro de su colección denominada "cetus fleet". El modelo está especializado en una única tarea: la extracción estructurada de documentos. Recibe como entrada un documento (correo electrónico, recibo, escaneo de acreditación, aviso escolar) junto con un esquema JSON, y devuelve el objeto JSON relleno con los datos extraídos, ajustándose al esquema solicitado. Cubre 30 tipos de documento, 16 idiomas y entre 6 y 13 campos de nivel superior por tipo.

La relevancia del modelo reside en su enfoque de eficiencia: un adaptador de rango 16 entrenado en 60 pasos de GRPO (optimización de política proximal relativa a grupo) sobre una única GPU L40S en 27 minutos, que eleva la precisión de campos correctos del 67,6 % al 87,8 % sobre 500 documentos reservados. El autor lo presenta como una alternativa para ejecutar extracción estructurada en un portátil, sin necesidad de infraestructura de gran escala.

Arquitectura y tamaño: el modelo base Qwen3.5-0.8B emplea un diseño híbrido con 24 capas en una proporción 3:1 (18 capas de DeltaNet con compuertas, descritas como memoria de ejecución rápida, y 6 capas de atención completa), con una anchura de 1024. El adaptador añade un ajuste fino LoRA sobre esta base. No se especifican parámetros totales del modelo base ni longitud de contexto en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido (18 capas gated DeltaNet + 6 capas de atención completa, proporción 3:1), adaptador LoRA r16 sobre Qwen3.5-0.8B |
| Parametros totales | no disponible (modelo base de 0,8B; el adaptador LoRA no añade parámetros significativos) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible de forma explícita; entrenado con documentos de hasta ~2.000 tokens |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantización depende del modelo base) |
| Idiomas soportados | 16 idiomas (según la model card; no se enumeran) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 16 sobre Qwen3.5-0.8B, un transformer híbrido que combina capas de DeltaNet con compuertas (mecanismo de memoria lineal recurrente) y capas de atención completa en una proporción 3:1. Esta combinación busca eficiencia en el procesamiento de secuencias manteniendo capacidad de atención global en capas clave.

El entrenamiento se realizó con GRPO (Group Relative Policy Optimization), un algoritmo de aprendizaje por refuerzo, durante 60 pasos sobre una GPU L40S en 27 minutos. La receta emplea 16 documentos por paso con 8 rollouts cada uno, respuestas de hasta 512 tokens y el modo de pensamiento desactivado (thinking off). El conjunto de datos es LiquidAI/structured-extraction (licencia Apache 2.0), con 5.888 documentos de entrenamiento. La función de recompensa mide la proporción de campos de nivel superior que coinciden tras normalizar formatos (fechas aaaa-mm-dd, horas hh:mm, importes como números); un JSON malformado puntúa 0. El entrenamiento se ejecutó con el motor surogate, que coloca entrenador e inferencia en la misma tarjeta gráfica.

## Capacidades

- Extracción estructurada de documentos: convierte correos, recibos, escaneos de acreditación y avisos en objetos JSON conforme a un esquema proporcionado.
- Cobertura de 30 tipos de documento con 6 a 13 campos de nivel superior cada uno.
- Soporte multilingüe en 16 idiomas, incluyendo ejemplos en alemán (acreditación de evento) y coreano (aviso escolar).
- Normalización de formatos: fechas a aaaa-mm-dd, horas a hh:mm e importes como valores numéricos.
- Generación de JSON válido: el modelo aprende a devolver el objeto relleno en lugar del esquema en sí (fallo observado en el modelo base).
- Modo de pensamiento desactivado (thinking off) para respuestas directas y económicas.
- No se documentan capacidades de tool calling, agentes, visión ni audio en la información disponible.

## Casos de uso

- Automatización de entrada de datos en gestoría: procesar correos y recibos para extraer importes, fechas y emisores directamente a un JSON que alimente el sistema contable, aprovechando la normalización de fechas e importes.
- Digitalización de acreditaciones en eventos: a partir del escaneo de una insignia, extraer nombre, cargo y empresa en el esquema definido, como muestra el ejemplo alemán de la model card.
- Procesamiento de avisos escolares o administrativos: extraer horarios, fechas y destinatarios de comunicaciones multilingües (por ejemplo, avisos en coreano) para integrarlos en calendarios o bases de datos.
- Extracción de datos de facturas y tickets en aplicaciones de gastos: el modelo devuelve los campos definidos por el esquema del usuario, lo que permite adaptar la salida a distintos sistemas sin reentrenar.
- Ejecución local en portátil: al ser un adaptador sobre un modelo de 0,8B, puede desplegarse en hardware de consumo para tareas de extracción en entornos con requisitos de privacidad (datos que no deben salir del dispositivo).
- Prototipado rápido de pipelines de extracción: el kit de entrenamiento (configuraciones, entorno, recompensa) es abierto, por lo que se puede reutilizar la receta para ajustar el modelo a un dominio propio con pocos recursos.
- Clasificación y estructuración de documentación interna: convertir documentación no estructurada en registros JSON para su carga en bases de datos o sistemas de gestión documental.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre 500 documentos reservados (decodificación greedy, mismo prompt y presupuesto que en entrenamiento, una sola ejecución):

| Modelo / paso | Campos correctos (500 reservados) |
|---|---|
| Qwen3.5-0.8B base | 67,6 % |
| Paso 20 | 84,5 % |
| Paso 40 | 86,4 % |
| Paso 60 (este adaptador) | 87,8 % |

Comprobación externa con transformers + peft sobre los primeros 48 documentos de test: 77,6 % → 91,6 % (2 de los 48 empeoraron).

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. Al tratarse de un adaptador sobre un modelo de 0,8B, la inferencia en bfloat16 requiere del orden de 1,6 GB para los pesos del modelo base, más el adaptador y el contexto; en cuantización de 4 bits cabría en menos de 1 GB, aunque estos cálculos no están confirmados en la información proporcionada.
- GPU recomendadas: el entrenamiento se realizó en una NVIDIA L40S. Para inferencia, cualquier GPU consumer reciente (RTX 3060 en adelante) debería ser suficiente por el tamaño del modelo base, si bien no se documentan requisitos oficiales.
- Cabe en GPU de consumo: sí, previsiblemente, dado el tamaño del modelo base (0,8B), aunque no se confirma en la model card.
- Opciones de despliegue: transformers + peft (procedimiento indicado en la model card); el ecosistema surogate para entrenamiento. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

Comparación con otros modelos de la misma flota (cetusian), que comparten base y metodología:

| Modelo | Tarea | Antes → después | Estado |
|---|---|---|---|
| spinnex-0.8b | documentos → JSON | 67,6 % → 87,8 % | activo |
| mantix-0.8b | peticiones telefónicas → llamadas a función | 74,2 % → 85,3 % | activo |
| sentrikat-0.8b | guardia de política de contenido | 54,4 % → 78,1 % | activo |
| corvex-0.8b | aritmética de cuenta atrás | 1 % → 69,5 % | activo |
| octorig-2b | agente sobre servidor MCP | 48,4 % → 81,5 % | activo |

No se dispone de comparación con modelos de extracción estructurada de otros desarrolladores en la información proporcionada.

## Limitaciones y advertencias

- La evaluación se realiza sobre campos de nivel superior; dentro de listas (asistentes, líneas de detalle) un solo error penaliza el campo completo.
- Entrenado con documentos de hasta ~2.000 tokens; 14 documentos de test no caben en ese presupuesto y se contabilizan como incorrectos antes y después del ajuste.
- Resultados basados en una sola ejecución y una sola semilla; no se reporta variabilidad.
- El modelo base tendía a devolver el esquema en lugar del objeto relleno; parte de la mejora consiste en corregir ese comportamiento, que podría reaparecer con esquemas muy distintos a los de entrenamiento.
- Especializado exclusivamente en extracción estructurada; no debe esperarse rendimiento general de chat, razonamiento o código.
- Licencia Apache 2.0, que permite uso comercial, pero hereda las condiciones del modelo base Qwen3.5-0.8B (no detalladas en la información disponible).
- Riesgo de alucinación en campos no presentes en el documento: no se documenta ningún mecanismo de abstención.
- Solo 16 descargas y 0 likes en el momento de la consulta; proyecto de un autor individual, sin validación independiente más allá de la comprobación externa de 48 documentos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cetusian/spinnex-0.8b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Dataset de entrenamiento: https://huggingface.co/datasets/LiquidAI/structured-extraction
- Motor surogate: https://github.com/invergent-ai/surogate
- Entorno de extracción de documentos: https://github.com/invergent-ai/surogate/blob/main/environments/doc-extract/doc_extract.py
- Documentación del kit de extracción: https://docs.surogate.ai/engine/examples/kits/extract/
- Perfil del autor: https://huggingface.co/cetusian
- Modelos relacionados: https://huggingface.co/cetusian/corvex-0.8b, https://huggingface.co/cetusian/mantix-0.8b, https://huggingface.co/cetusian/sentrikat-0.8b, https://huggingface.co/cetusian/octorig-2b, https://huggingface.co/cetusian/sonorca-2b
