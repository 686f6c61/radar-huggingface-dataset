# FluidInference/gliner2-5-base-coreml

## Resumen

GLiNER2.5 base para Core ML es una exportación en formato Core ML del modelo de extracción de información estructurada GLiNER2.5 base, desarrollado originalmente por Fastino y convertido a Core ML por Fluid Inference. El modelo fuente cuenta con 193.581.591 parámetros y se distribuye bajo licencia Apache-2.0. No es un modelo generativo: es un extractor de entidades y estructuras (token-classification) que permite definir esquemas de extracción en tiempo de inferencia y obtener entidades, relaciones, atributos de entidad, elecciones de enum y registros estructurados a partir de texto libre.

La relevancia de esta conversión es que permite ejecutar el modelo íntegramente en Apple Silicon mediante Core ML, sin cargar pesos de PyTorch en tiempo de ejecución. Los paquetes exportados incluyen el encoder aprendido y las cabeceras de clasificación, límites (boundary), relación, span explícito y registro. La forma de los tensores es fija: el bucket de extracción admite hasta 128 subword tokens combinados, 64 palabras de texto, 8 consultas de extracción y 8 opciones de clasificación.

El repositorio incluye variantes FP32 y FP16, además de paquetes opcionales con compresión int8 solo de pesos (W8) sobre el embedding de palabras. La conversión mantiene el tokenizador original y el esquema de GLiNER2, con la dependencia `gliner2==2.0.0`, pero no carga pesos nativos de PyTorch.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder con cabeceras de clasificacion, boundary, relacion, span explicito y registro (exportado a Core ML) |
| Parametros totales | 193.581.591 (checkpoint fuente) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Bucket fijo de hasta 128 subword tokens combinados y 64 palabras de texto por peticion |
| Tipos de cuantizacion | FP32, FP16 y compresion int8 solo de pesos (W8) sobre el embedding de palabras |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Core ML (.mlpackage); tokenizador original de GLiNER2 |

## Arquitectura y entrenamiento

El modelo subyacente es GLiNER2.5 base, un extractor de información estructurada basado en encoder transformer con cabeceras especializadas para clasificación, detección de límites, relaciones, spans explícitos y registros. La exportación a Core ML conserva el encoder aprendido y todas las cabeceras entrenadas, con formas fijas determinadas por el bucket de exportación: hasta 128 subword tokens combinados, 64 palabras de texto, 8 consultas de extracción y 8 opciones de clasificación. Las capacidades de candidatos, spans explícitos, pares de relación y registros están fijadas en los nombres de los paquetes; las peticiones que exceden el bucket lanzan `ValueError` y requieren una exportación de mayor tamaño.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en la información proporcionada. La innovación técnica destacable de esta conversión es la ejecución nativa en Apple Silicon: en una prueba con FP16 y CPU+Neural Engine, el grafo de cómputo público asignó el 53,13 % de las operaciones al ANE y el 46,87 % a la CPU. La compresión W8 del embedding reduce el paquete de características FP16 de 391 MB a 196 MB, aunque solo mantiene paridad en 10/11 estructuras seleccionadas, por lo que se omite del repositorio.

## Capacidades

- Extracción de entidades con esquemas definidos en tiempo de inferencia (persona, organización, localización, etc.).
- Extracción de relaciones entre entidades.
- Extracción de atributos de entidad y elecciones de enum.
- Extracción de registros en modos natural, latente y anchorless.
- Esquemas mixtos que combinan extracción y clasificación.
- Clasificación de texto con hasta ocho etiquetas por bucket (paquetes L128/K8).
- Soporte de spans explícitos en la salida.
- Ejecución nativa en Apple Silicon mediante Core ML, con reparto entre CPU y Neural Engine.
- No es un modelo generativo: no produce texto libre ni mantiene conversaciones multi-turno.

## Casos de uso

- Extracción de entidades en documentos empresariales: el modelo permite definir un esquema con entidades como persona, organización y localización, y procesar texto con hasta 64 palabras por petición, adecuado para extraer campos estructurados de contratos o facturas en local.
- Procesamiento de formularios y registros: los modos de registro natural, latente y anchorless permiten mapear texto libre a estructuras de campos predefinidos, útil para digitalizar formularios sin enviar datos a la nube.
- Análisis de relaciones en textos: la cabecera de relación permite identificar vínculos entre entidades extraídas, por ejemplo proveedor-producto o empleado-departamento, en pipelines de enriquecimiento de datos.
- Clasificación de documentos con etiquetas personalizadas: los paquetes de clasificación L128/K8 admiten hasta ocho etiquetas por petición, lo que sirve para triaje de correos o categorización de tickets en aplicaciones macOS/iOS.
- Procesamiento en local con privacidad: al ejecutarse mediante Core ML en Apple Silicon sin cargar pesos de PyTorch, es adecuado para aplicaciones donde los datos no pueden salir del dispositivo, como historiales clínicos o documentos legales.
- Extracción de atributos y enum en catálogos: permite extraer valores categóricos controlados (por ejemplo, estado de un pedido o tipo de contrato) junto con entidades, útil en sistemas de gestión documental.
- Integración en aplicaciones de escritorio y móviles de Apple: la latencia medida de 9,93 ms en FP32 y 8,98 ms en FP16 (petición de tres etiquetas de entidad, M5 Pro) facilita su uso interactivo en interfaces de usuario.

## Benchmarks y rendimiento

Los datos disponibles son pruebas de paridad y latencia local, no evaluaciones sobre datasets completos.

| Prueba | Resultado |
|---|---|
| Paridad FP32 en extracción (11 fixtures seleccionados) | 11/11 estructuras coincidentes; diferencia máxima de confianza 0,00000114 |
| Paridad FP16 en extracción | 11/11 estructuras coincidentes; diferencia máxima de confianza 0,1653 (caso de registro latente) |
| Paridad W8 embedding FP16 | 11/11 estructuras; diferencia máxima 0,16604 |
| Paridad W8 embedding FP32 | 11/11 estructuras; diferencia máxima 0,00334 |
| Paridad clasificación FP16 (100 elecciones) | 100/100 coincidentes |
| Latencia FP32 end-to-end (M5 Pro, macOS 27.0, All) | Mediana 9,93 ms |
| Latencia FP16 end-to-end (All) | Mediana 8,98 ms |
| Latencia FP16 end-to-end (CPU+Neural Engine) | Mediana 10,26 ms |
| Latencia FP16 end-to-end (CPU Only) | Mediana 21,39 ms |
| Latencia W8 FP16 (CPU+Neural Engine) | Mediana 10,29 ms |
| Latencia W8 FP16 (All) | Mediana 9,19 ms |
| Latencia W8 FP32 (All) | Mediana 12,35 ms |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible, ni se han reproducido las puntuaciones de tarea y dataset del checkpoint completo.

## Requisitos de hardware

- Ejecución exclusiva en Apple Silicon mediante Core ML; no se proporcionan paquetes para GPU NVIDIA ni CPU x86.
- Tamaño del repositorio: 2,7 GB, que incluye paquetes FP32, FP16 y W8 opcionales.
- Paquete de características FP16 sin comprimir: 391 MB; con W8 en el embedding: 196 MB.
- Paquete de características FP32: 780,9 MB; con W8: 486,6 MB.
- Memoria unificada recomendada: no disponible de forma explícita; el tamaño de los paquetes sugiere que un Mac con 16 GB de memoria unificada es suficiente para las variantes FP16.
- GPU/SoC recomendados: Apple M5 Pro (mediciones disponibles); se espera funcionamiento en otros chips Apple Silicon con Neural Engine, aunque no se han publicado mediciones.
- Opciones de despliegue: Core ML mediante `coremltools` y el runtime `extraction_runtime` del repositorio; no compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia medida: 8,98-9,93 ms end-to-end en M5 Pro para una petición de tres etiquetas de entidad; el throughput no se ha publicado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| FluidInference/gliner2-5-base-coreml | 193,6 M (fuente) | 128 subword tokens / 64 palabras por bucket fijo | Core ML | Apache-2.0 | Exportación para Apple Silicon |
| fastino/gliner2.5-base-v1 | 193,6 M | no disponible | PyTorch/safetensors | Apache-2.0 | Modelo fuente original |
| GLiNER base (versiones previas) | no disponible | no disponible | PyTorch | no disponible | Familia predecesora; no se dispone de datos comparativos en la información proporcionada |

No se dispone de datos de rendimiento comparativo con alternativas en la información proporcionada.

## Limitaciones y advertencias

- Formas fijas: el bucket limita a 128 subword tokens combinados, 64 palabras de texto, 8 consultas de extracción y 8 opciones de clasificación; las peticiones mayores lanzan `ValueError` y requieren una exportación de mayor tamaño.
- No es un modelo generativo: no admite conversación, generación de texto libre ni razonamiento multi-paso.
- Idiomas soportados no documentados; no se garantiza cobertura multilingüe.
- La paridad FP16 muestra una diferencia de confianza de hasta 0,1653 en el caso de registro latente; para valores de confianza o decisiones de registro latente que requieran mayor fidelidad al modelo nativo debe usarse FP32.
- La compresión W8 es solo de pesos: no implica aritmética int8 en activaciones ni matrices.
- Las pruebas de paridad se basan en fixtures seleccionados, no en una evaluación completa del dataset ni en el Decision Index.
- No se han reproducido las puntuaciones de tarea y dataset del checkpoint completo.
- Riesgo de sesgos y alucinación no evaluado en la información disponible; al ser un extractor, el riesgo se manifiesta como extracciones espurias o incorrectas.
- Licencia Apache-2.0 permite uso comercial, pero deben conservarse los avisos de licencia correspondientes.
- Dependencia de Apple Silicon y Core ML: no hay soporte para otras plataformas de hardware en este repositorio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/FluidInference/gliner2-5-base-coreml
- Modelo base: https://huggingface.co/fastino/gliner2.5-base-v1
- Revisión del checkpoint fuente: `1a8bc24e00dc7300b9017c81d63e3dcdabb26596`
- Librería coremltools: https://github.com/apple/coremltools
