# flintglass/Gemma-4-26B-A4B-PrismExtract-GGUF

## Resumen

Gemma-4-26B-A4B-PrismExtract es un modelo de lenguaje de tipo mezcla de expertos (MoE) desarrollado por el usuario flintglass a partir de la familia Gemma 4 de Google. Está especializado en una tarea muy concreta: la extracción de datos estructurados a partir de texto libre, validada contra esquemas JSON. Con 25.233.142.046 parámetros totales y aproximadamente 4.000 millones de parámetros activos por token, el modelo busca ofrecer el rendimiento de un modelo grande en tareas de extracción estructurada con el coste computacional de un modelo pequeño.

La versión publicada en este repositorio es una cuantización GGUF del modelo base `flintglass/Gemma-4-26B-A4B-PrismExtract`, pensada para su ejecución en llama.cpp y Ollama. El autor declara resultados destacados en su propio benchmark de extracción JSON-Schema (96,00 % de validación, 97,57 % en el conjunto difícil y 97,89 % en esquemas estrictamente no vistos), aunque estos datos proceden únicamente de la model card y no se han podido verificar de forma independiente.

El modelo resulta relevante para equipos que necesitan convertir documentos no estructurados en JSON conforme a un esquema, con la posibilidad de desplegarlo en hardware de consumo (24 GB de VRAM) gracias a la cuantización Q4_K_M de 16 GB. La licencia Apache 2.0 facilita su uso comercial, si bien el modelo solo declara soporte para inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) basada en Gemma 4 |
| Parametros totales | 25.233.142.046 (25,2 B) |
| Parametros activos | Aproximadamente 4 B (según nomenclatura A4B) |
| Longitud de contexto | No disponible (el ejemplo de la model card usa `--ctx-size 8192`) |
| Tipos de cuantizacion | Q4_K_M (16 GB) y Q5_K_M (18 GB) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo es una variante de la arquitectura Gemma 4 con mezcla de expertos: 25,2 B de parámetros totales de los que solo unos 4 B se activan por token, lo que reduce el coste de inferencia respecto a un modelo denso del mismo tamaño. La nomenclatura "A4B" del nombre confirma este diseño de parámetros activos. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO en la información proporcionada.

El autor lo presenta como un extractor especializado de JSON-Schema, lo que sugiere un ajuste fino orientado a producir salidas estructuradas conformes a un esquema dado. La model card menciona compatibilidad con `--jinja` en llama.cpp, lo que permite aplicar plantillas de chat y gramáticas de salida estructurada. No se detallan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional en inglés.
- Extracción de datos estructurados: genera JSON conforme a un esquema JSON proporcionado.
- Salida estructurada mediante gramáticas y esquemas en llama.cpp y Ollama.
- Compatible con endpoints de API (`endpoints_compatible` en los tags).
- Soporte de conversación multi-turno.
- No se declaran capacidades de visión, audio, tool calling explícito ni modo de razonamiento extendido en la información disponible.

## Casos de uso

- Extracción de datos de facturas y recibos: el modelo recibe el texto de una factura y un esquema JSON con campos como importe, fecha, emisor y líneas de detalle, y devuelve el JSON rellenado. Su especialización en esquemas no vistos (97,89 % declarado) lo hace adecuado para plantillas que cambian con frecuencia.
- Procesamiento de currículums: convertir CV en texto libre a un esquema estructurado con datos personales, experiencia y formación, integrándolo en un pipeline de selección.
- Normalización de documentación técnica: extraer parámetros, versiones y dependencias de manuales o README a un JSON consumible por herramientas internas.
- Enriquecimiento de bases de datos: transformar registros de texto libre (correos, notas, tickets) en columnas estructuradas conforme a un esquema definido por el equipo de datos.
- Integración en pipelines de CI/CD: usar el servidor llama.cpp con gramáticas JSON para validar que las salidas de un agente cumplen un contrato de esquema antes de publicarlas.
- Despliegue en local o en el borde: con la cuantización Q4_K_M (16 GB) puede ejecutarse en una GPU de 24 GB o en Apple Silicon, lo que permite procesar datos sensibles sin enviarlos a la nube.
- Extracción de entidades en atención al cliente: convertir conversaciones o correos en un JSON con categoría, urgencia y datos del cliente para enrutado automático.

## Benchmarks y rendimiento

Los únicos datos disponibles proceden de la model card del autor y no se han verificado de forma independiente:

| Benchmark (autor) | Resultado |
|---|---|
| Validación JSON-Schema | 96,00 % (+10,0 pts declarados) |
| Conjunto difícil (Hard) | 97,57 % |
| Esquemas estrictamente no vistos (OOD Schema EM) | 97,89 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 16 GB para Q4_K_M y 18 GB para Q5_K_M, más el espacio de contexto y caché KV (a 8.192 tokens conviene reservar 2-4 GB adicionales).
- GPU recomendadas: RTX 4090 (24 GB) para Q4_K_M, A100 o H100 para mayor contexto o concurrencia; también viable en Apple Silicon con memoria unificada de 24-32 GB.
- Cabe en GPU de consumo: sí, en RTX 3090/4090 (24 GB) con Q4_K_M; Q5_K_M requiere 24-32 GB de memoria.
- Opciones de despliegue: llama.cpp (`llama-server`), Ollama y cualquier runtime compatible con GGUF.
- Latencia y throughput: no disponibles; al activar solo ~4 B de parámetros por token, se espera un rendimiento notablemente superior al de un modelo denso de 25 B, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Gemma-4-26B-A4B-PrismExtract (este) | 25,2 B | ~4 B | No disponible | Apache 2.0 | Especializado en extracción JSON-Schema |
| Modelo base flintglass/Gemma-4-26B-A4B-PrismExtract | 25,2 B | ~4 B | No disponible | Apache 2.0 | Pesos safetensors, sin cuantizar |
| Alternativas genéricas de extracción JSON | No disponible | No disponible | No disponible | No disponible | No se dispone de datos comparables verificados |

No se dispone de información suficiente para comparar con alternativas concretas de la misma categoría.

## Limitaciones y advertencias

- Solo declara soporte de inglés; el rendimiento en castellano u otros idiomas no está garantizado.
- Modelo especializado: su rendimiento fuera de tareas de extracción estructurada puede ser inferior al de un modelo generalista del mismo tamaño.
- Los benchmarks son autoinformados por el autor y no se han replicado de forma independiente; el repositorio no tiene descargas ni valoraciones.
- Riesgo de alucinación en campos del esquema cuando el texto de entrada no contiene la información solicitada; conviene validar la salida contra el esquema y aplicar valores por defecto.
- La longitud de contexto no está documentada; el ejemplo usa 8.192 tokens, por lo que documentos largos pueden requerir truncado o fragmentación.
- Aunque la licencia es Apache 2.0, el modelo deriva de Gemma 4; conviene revisar los términos de la familia Gemma por si imponen condiciones adicionales al uso comercial.
- Al ser una cuantización GGUF, puede haber una ligera pérdida de precisión frente a los pesos originales en safetensors.

## Enlaces

- Repositorio GGUF: https://huggingface.co/flintglass/Gemma-4-26B-A4B-PrismExtract-GGUF
- Modelo base: https://huggingface.co/flintglass/Gemma-4-26B-A4B-PrismExtract
