# lavendercomputing/Clover-35B-A3B-Preview-GSQ-RCO-GGUF

## Resumen

Clover-35B-A3B-Preview es un modelo de lenguaje de tipo mezcla de expertos (MoE) con 35.000 millones de parámetros totales y unos 3.000 millones activos por token, derivado de Qwen3.6-35B-A3B y mantenido por Diffuspace. El repositorio analizado, publicado por lavendercomputing, ofrece versiones cuantizadas en GGUF con una asignación de precisión mixta por tensor de estilo GSQ-RCO, pensadas para la rama de llama.cpp con soporte para Clover.

La relevancia de esta publicación radica en que permite ejecutar un MoE de 35B con contexto de 131.072 tokens en hardware muy modesto: las variantes van de 9,43 GiB (IQ2_XXS, 2,30 BPW) a 15,14 GiB (IQ3_M, 3,75 BPW). Es importante señalar que el modelo original incorpora una ruta de difusión por bloques y decodificación autoespeculativa que estos GGUF no conservan: solo preservan la ruta causal autorregresiva.

La ficha cubre el artefacto cuantizado, su procedencia y sus restricciones técnicas. No se dispone de información sobre idiomas soportados, datos de entrenamiento ni resultados de benchmarks en la documentación proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) derivado de Qwen3.6-35B-A3B; 40 capas, 256 expertos enrutados por capa, enrutamiento top-8 |
| Parametros totales | 34.660.610.688 (35B) |
| Parametros activos | ~3B por token |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | GGUF con cuantización por tensor de precisión mixta (estilo GSQ-RCO) e importance matrix; niveles IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ3_XXS, IQ3_XS, IQ3_S, IQ3_M (2,30 a 3,75 BPW) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (safetensors BF16 en el checkpoint base) |

## Arquitectura y entrenamiento

El checkpoint base es un MoE de 40 capas con 256 expertos enrutados por capa y enrutamiento top-8, con un total de 35B de parámetros y aproximadamente 3B activos por token. El modelo original (Diffuspace/Clover-35B-A3B-Preview) es un modelo derivado de Qwen3.6-35B-A3B que incorpora una ruta de difusión por bloques con tensores GDN bidireccionales y decodificación autoespeculativa propia (draft-self). No hay información disponible sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO.

El proceso de conversión documentado es: checkpoint BF16 (revisión 4b0402b65e523d0183a14c431955438714cb16ff) a GGUF BF16 con el convertidor de Clover (revisión ed26f2f7621306a8c393dd5193c18b3c3cea7940) y, después, asignación local por tensor de estilo GSQ-RCO combinada con el cuantizador con importance matrix de llama.cpp. El convertidor filtra los tensores GDN bidireccionales del denoiser de difusión: el resultado solo conserva el camino causal y no admite generación por difusión por bloques. La calibración se realizó con el corpus de texto quantization_calibration.txt y todo el proceso de conversión y cuantización se ejecutó solo en CPU. El autor aclara que «GSQ-RCO-style» describe un flujo de asignación local compatible con el formato, no una reproducción literal de los algoritmos GSQ y RCO.

## Capacidades

- Generación de texto conversacional y continuacion autoregresiva (etiqueta conversational en el repositorio).
- Razonamiento y generación de código: no hay confirmación explícita en la documentación disponible, pero la arquitectura base Qwen3.6-35B-A3B está orientada a tareas generales de texto y código.
- Ventana de contexto de 131.072 tokens para conversaciones largas y documentos extensos.
- Capacidad multilingue: no disponible (no se documentan idiomas).
- Soporte de tool calling y function calling: no disponible.
- Capacidades de agente y razonamiento multi-paso: no disponibles.
- Capacidad de visión: ausente; el checkpoint de origen es solo texto y no incluye torre de visión ni proyector de imagen.
- Modo de decodificación autoespeculativa (draft-self) y la ruta de difusión por bloques: no disponibles en este export GGUF, que solo ofrece decodificación causal.
- Decodificación especulativa con cabeza MTP independiente: no disponible; el índice safetensors de origen no contiene tensores de cabeza MTP ni de draft.

## Casos de uso

- Atención al cliente automatizada: el modelo gestiona conversaciones multi-turno con contexto amplio gracias a sus 131.072 tokens de ventana, y su coste de inferencia se mantiene bajo porque solo activa unos 3B parámetros por token.
- Procesamiento de documentos extensos en local: resúmenes, extracción de datos y preguntas y respuestas sobre contratos o informes que caben en la ventana de 131K, ejecutando una variante IQ3_S (14,13 GiB) en una GPU de consumo de 16 GB o superior.
- Generación de código en entornos autónomos: integración en pipelines de CI/CD o estaciones de desarrollo sin acceso a la nube, ejecutando el modelo con llama.cpp en una única GPU de 16-24 GB; la disponibilidad de tool calling no está confirmada y habría que validarla antes de producción.
- Asistentes conversacionales embebidos en portátil o mini-PC: las variantes IQ2 (9,43-11,82 GiB) permiten ejecutar el modelo en hardware con 12-16 GB de VRAM o incluso en configuraciones con memoria unificada.
- Prototipado e investigación de cuantización: el repositorio sirve como referencia reproducible para comparar BPW frente a calidad con asignación por tensor y importance matrix, en un rango de 2,30 a 3,75 BPW.
- Servidores de inferencia de bajo coste: al tener 3B parámetros activos por token, el despliegue con llama.cpp o un runtime compatible con Clover ofrece mayor throughput que un denso de 35B del mismo tamaño de contexto.
- Evaluación de modelos Qwen3.6 cuantizados: para equipos que ya usan la familia Qwen3.6, este MoE derivado sirve como punto de comparación en tareas de generación conversacional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (según la variante GGUF): 9,43 GiB (IQ2_XXS), 10,09 GiB (IQ2_XS), 10,91 GiB (IQ2_S), 11,82 GiB (IQ2_M), 12,12 GiB (IQ3_XXS), 13,12 GiB (IQ3_XS), 14,13 GiB (IQ3_S) y 15,14 GiB (IQ3_M), más overhead de KV cache y del runtime (la caché conjunta de 131K tokens puede añadir varios GB según el tipo de KV). Para contexto máximo conviene añadir entre 4 y 12 GB adicionales, o reducir el contexto.
- GPU recomendadas: RTX 4090 (24 GB) o RTX 3090 (24 GB) para todas las variantes con contexto moderado; RTX 4080/4070 Ti Super (16 GB) para IQ2_XXS a IQ3_M con contexto reducido; A100 40/80 GB y H100 80 GB para servicio de alto contexto.
- Cabe en GPU de consumo: sí, desde una GPU de 12 GB (IQ2_XXS) hasta 16 GB (IQ3_M). Las variantes IQ2 también pueden ejecutarse con offload parcial en GPU de 8-10 GB, sacrificando velocidad.
- Opciones de despliegue: llama.cpp con la rama que soporta Clover (revisión ed26f2f7621306a8c393dd5193c18b3c3cea7940) es la opción documentada. No hay información sobre compatibilidad con vLLM, Ollama o TGI; al ser GGUF con cuantización personalizada y arquitectura Clover, es probable que requieran soporte específico.
- Latencia y throughput estimados: no disponible. Al activar ~3B parámetros por token, cabría esperar un rendimiento notablemente superior a un denso de 35B, pero no hay mediciones publicadas. Tampoco hay datos de la decodificación especulativa draft-self, que no está presente en este export.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Clover-35B-A3B-Preview (GSQ-RCO GGUF, este repo) | 35B | ~3B | 131.072 | Apache-2.0 | GGUF (IQ2/IQ3) | Solo ruta causal; sin difusión ni speculative draft |
| Diffuspace/Clover-35B-A3B-Preview (base) | 35B | ~3B | 131.072 | Apache-2.0 | safetensors BF16 | Incluye bloque de difusión y draft-self |
| Qwen/Qwen3.6-35B-A3B | 35B | ~3B | no disponible | Apache-2.0 | safetensors / GGUF estándar | Modelo base upstream |
| MoEs densos de ~35B con contexto de 32K | ~35B | 35B | 32K | según autor | GGUF | Sin decir nombres concretos; no disponible para comparación directa |

No hay resultados de benchmarks disponibles para establecer una comparación de rendimiento con alternativas.

## Limitaciones y advertencias

- Perdida de capacidades del modelo original: estos GGUF no incluyen los tensores GDN bidireccionales del denoiser, por lo que no admiten difusión por bloques; la decodificación especulativa draft-self tampoco está disponible.
- Uso restringido a decodificación causal: requiere un runtime de llama.cpp con soporte Clover; el modelo no funcionará en builds estándar.
- No es un export completo del modelo de difusión: la documentación lo indica explícitamente.
- Sin visión ni cabezas MTP/draft: no hay torre de visión, proyector de imagen ni tensores de cabeza MTP.
- Idiomas no documentados: no se especifica qué idiomas maneja; la evaluación multilingüe queda pendiente.
- Riesgo de alucinación: intrínseco a los modelos de lenguaje; no hay datos de mitigación.
- Cuantizaciones IQ2 e IQ3 a 2,3-3,75 BPW: las perdidas de precisión pueden ser apreciables, especialmente en las variantes IQ2_XXS e IQ2_XS; no se publican evaluaciones de calidad para confirmar el impacto.
- Advertencia de procedencia: el autor declara que la asignación es «GSQ-RCO-style» (flujo local compatible con el formato) y que los BPW son valores objetivo; el tamaño final y el BPW real pueden variar.
- Licencia Apache-2.0: uso comercial permitido bajo los términos de la licencia; el modelo base y el derivado comparten licencia Apache-2.0, pero conviene revisar las obligaciones de atribución del checkpoint de Diffuspace y de Qwen.
- Contexto máximo y memoria: 131.072 tokens requieren una KV cache considerable; usar el contexto completo puede disparar los requisitos de VRAM por encima de lo estimado para el peso.
- Sin datos de benchmarks ni de hiperparámetros de entrenamiento: no se puede verificar su calidad en tareas concretas antes de desplegarlo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/lavendercomputing/Clover-35B-A3B-Preview-GSQ-RCO-GGUF
- Modelo base Clover: https://huggingface.co/Diffuspace/Clover-35B-A3B-Preview
- Modelo base Qwen: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Paper GSQ: https://huggingface.co/papers/2604.18556
- Paper RCO: https://huggingface.co/papers/2605.00649
