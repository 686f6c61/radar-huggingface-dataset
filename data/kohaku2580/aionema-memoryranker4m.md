# Kohaku2580/Aionema-MemoryRanker4M

## Resumen
Aionema MemoryRanker4M es un reranker de memoria de 4,15 millones de parametros desarrollado por Kohaku2580 para el sistema Aionema (恒宇). Su funcion no es generar texto, sino seleccionar un subconjunto complementario de memorias candidatas a partir de una consulta, relaciones entre elementos y senales de personalidad, pudiendo incluso devolver un conjunto vacio (cero recuperacion) cuando ninguna candidata resulta adecuada. La planificacion y la redaccion de la respuesta quedan delegadas a un modelo de lenguaje externo.

El modelo emplea una arquitectura de tipo set-transformer con tres bloques de self-attention conscientes de relaciones, dos bloques de cross-attention, cuatro cabezas de prediccion y un decodificador por pasos. Trabaja sobre vectores semanticos E5 multilingues de 384 dimensiones, 24 caracteristicas por elemento, 16 relaciones dirigidas con mascaras de valores ausentes y hasta seis senales opcionales provenientes de Ethos5M. Admite hasta 64 candidatos y 16 selecciones por grupo.

Es relevante porque propone un enfoque de recuperacion de memoria para agentes conversacionales orientado a inferencia local (formato ONNX FP32, opset 18), con un contrato de modelo explicito y verificacion de integridad mediante SHA256SUMS. Su licencia AGPL-3.0-only y la ausencia de anotacion humana original en el entrenamiento son factores clave a evaluar antes de adoptarlo en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Set-transformer: 3 bloques de self-attention conscientes de relaciones, 2 bloques de cross-attention, 4 cabezas de prediccion y decodificador por pasos |
| Parametros totales | 4.152.158 en 114 tensores |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (limites operativos: hasta 64 candidatos y 16 selecciones por grupo) |
| Tipos de cuantizacion | No disponible (pesos distribuidos en FP32; ONNX en FP32, opset 18) |
| Idiomas soportados | Chino (zh) e ingles (en) |
| Licencia | AGPL-3.0-only |
| Formato de pesos | safetensors y ONNX (FP32); paquete completo ranker4m.zip |

## Arquitectura y entrenamiento
El modelo es un set-transformer disenado para seleccion de conjuntos, no para generacion autoregresiva de texto. Recibe como entrada vectores semanticos E5 multilingues de 384 dimensiones, 24 caracteristicas por elemento, 16 relaciones dirigidas con mascaras para valores ausentes y hasta seis senales opcionales de personalidad procedentes de Ethos5M. Procesa estas entradas mediante tres bloques de self-attention conscientes de relaciones y dos bloques de cross-attention, y produce la seleccion final a traves de cuatro cabezas de prediccion y un decodificador por pasos que puede detenerse sin elegir ningun elemento.

La revision del modelo es 20261215-231323-966252-v4. La politica v4 permite ajustes personales acotados unicamente dentro de grupos elegibles, mutuamente visibles y con el mismo objetivo; la calibracion cubre el patron completo de seis senales, y la identidad ausente permanece enmascarada. El handoff de entrenamiento no reporta ninguna fuente de anotacion humana original, por lo que no se dispone de datos sobre volumen de tokens, composicion del dataset ni uso de RLHF o DPO. La validacion reportada cubre consistencia de implementacion: la implementacion nativa en Rust FP32 supero los diez casos sinteticos incluidos y ONNX Runtime en CPU coincidio en los nueve casos no vacios; el caso vacio lo gestiona el host directamente.

## Capacidades
- Seleccion de conjuntos de memorias complementarias a partir de una consulta y candidatos elegibles.
- Capacidad de no seleccionar ningun elemento (cero recuperacion) cuando ninguna candidata cumple los criterios.
- Modelado de relaciones dirigidas entre elementos (16 relaciones con mascaras de valores ausentes).
- Incorporacion de hasta seis senales opcionales de personalidad (Ethos5M) dentro de grupos elegibles y mutuamente visibles.
- Procesamiento de hasta 64 candidatos y hasta 16 selecciones por grupo.
- Operacion en inferencia local mediante ONNX Runtime en CPU (FP32, opset 18) y mediante implementacion nativa en Rust.
- Soporte de idiomas chino e ingles a traves de los vectores E5 multilingues.
- No incluye generacion de texto, tool calling, razonamiento multi-paso ni capacidades de vision o audio: esas funciones corresponden al modelo de lenguaje externo del host.

## Casos de uso
- Gestion de memoria de agentes conversacionales: el reranker selecciona que recuerdos previos son relevantes y complementarios para una consulta, permitiendo que el LLM externo responda con contexto curado en lugar de volcar toda la memoria disponible.
- Filtrado de candidatos en pipelines RAG con presupuesto limitado: el host fija un presupuesto de seleccion y el modelo elige hasta 16 elementos por grupo, reduciendo el numero de fragmentos enviados al modelo generador.
- Control de cero recuperacion en atencion al cliente: cuando ninguna memoria candidata es fiable, el modelo puede devolver un conjunto vacio y evitar que el LLM base una respuesta en informacion no verificada.
- Personalizacion acotada de respuestas: las seis senales de personalidad permiten ajustar la seleccion dentro de grupos con el mismo objetivo, manteniendo enmascarada la identidad ausente.
- Integracion en sistemas locales con requisitos de privacidad: al ejecutarse en ONNX Runtime sobre CPU y no requerir credenciales de mensajeria ni archivos de conversacion del Hub, encaja en despliegues on-premise.
- Verificacion de integridad en pipelines de despliegue: el paquete incluye SHA256SUMS, descripciones de features y modelo, calibracion y metadatos de entrenamiento, lo que facilita auditorias antes de aplicar la politica de seleccion.
- Evaluacion comparativa en modo observacion: el sistema permite ejecutar el ranker en modo observacion conservando la base de respuesta existente, lo que sirve para medir su comportamiento local antes de activar la seleccion.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La unica validacion reportada es de consistencia de implementacion: la implementacion nativa en Rust FP32 supero los diez casos sinteticos incluidos y ONNX Runtime en CPU coincidio en los nueve casos no vacios. El autor indica explicitamente que estas comprobaciones no miden calidad conversacional.

## Requisitos de hardware
- VRAM estimada: no disponible de forma explicita; con 4,15 millones de parametros en FP32, el peso de los tensores ronda los 16,6 MB, por lo que la huella de memoria es muy reducida.
- GPU recomendadas: no se especifican; el modelo esta pensado para inferencia local en CPU mediante ONNX Runtime.
- Cabe en GPU consumer: si, por el tamano reducido del modelo, aunque no hay datos oficiales de rendimiento en GPU.
- Opciones de despliegue: ONNX Runtime (CPU, FP32, opset 18), implementacion nativa en Rust, y el paquete ranker4m.zip para instalacion en el sistema Aionema.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
No disponible. No se han proporcionado modelos comparables de la misma categoria (rerankers de memoria para agentes con seleccion de conjuntos) en la informacion disponible.

## Limitaciones y advertencias
- La validacion publicada mide consistencia de implementacion, no calidad conversacional; el autor recomienda revisar el comportamiento local en modo observacion antes de aplicar la politica de seleccion.
- El handoff de entrenamiento no reporta ninguna fuente de anotacion humana original, lo que limita la trazabilidad de los datos de entrenamiento.
- La licencia AGPL-3.0-only impone obligaciones de copyleft que pueden afectar al uso comercial y a la distribucion de productos derivados.
- El modelo no genera texto ni planifica: depende de un LLM externo y de que el host gestione autorizacion, evidencia obligatoria, costes reales, permisos de mencion y comprobaciones de entrega.
- Los limites operativos son de 64 candidatos y 16 selecciones por grupo; no se especifica una longitud de contexto en tokens.
- El soporte linguistico se limita a chino e ingles.
- La identidad ausente permanece enmascarada y los ajustes personales solo se permiten dentro de grupos elegibles, mutuamente visibles y con el mismo objetivo.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia publica de adopcion.

## Enlaces
- Hugging Face: https://huggingface.co/Kohaku2580/Aionema-MemoryRanker4M
- Repositorio Aionema: https://github.com/Aionema/Aionema
- Modelo Ethos5M: https://huggingface.co/Kohaku2580/ethos-5m-open-v0.1.0
- Fichero de integridad: https://huggingface.co/Kohaku2580/Aionema-MemoryRanker4M/blob/main/SHA256SUMS
- Descripcion del modelo: https://huggingface.co/Kohaku2580/Aionema-MemoryRanker4M/blob/main/model.json
- Licencia: https://huggingface.co/Kohaku2580/Aionema-MemoryRanker4M/blob/main/LICENSE
