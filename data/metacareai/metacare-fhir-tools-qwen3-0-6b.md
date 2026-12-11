# metacareai/metacare-fhir-tools-qwen3-0.6b

## Resumen

MetaCare FHIR tool call model es un ajuste fino de Qwen3-0.6B desarrollado por MetaCare AI para responder preguntas de solo lectura sobre el historial clínico personal de un paciente, expresado como recursos FHIR (labs, signos vitales, medicación, condiciones, alergias, vacunas, visitas, planes de cuidado, documentos y reclamaciones). El modelo no genera la respuesta de forma libre: su tarea es emitir llamadas a un conjunto cerrado de cuatro herramientas (`list_resources`, `fhir_query`, `fhir_summarize`, `compute`) y terminar con un único objeto JSON que contenga una respuesta con citas, una pregunta de aclaración o un rechazo.

El objetivo declarado del autor es un asistente privado que se ejecute íntegramente en el navegador del teléfono del paciente, sin servidor, de modo que el historial nunca salga del dispositivo. Ese requisito impone un presupuesto duro de unos 500 MB, y de ahí el tamaño de 0,6 mil millones de parámetros: el archivo Q6_K ocupa 495.104.128 bytes. Es un modelo de investigación y el propio autor advierte que no alcanza su umbral de entrada a producción.

La relevancia es doble: por un lado, es un ejemplo de ajuste fino orientado a tool calling estructurado sobre un modelo pequeño; por otro, publica de forma inusualmente transparente sus criterios de evaluación, sus resultados por conjunto de test y sus fallos, incluyendo la admisión explícita de que no cumple su propia regla de calidad. La licencia es Apache 2.0 y soporta inglés y español.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen3-0.6B) con ajuste fino LoRA fusionado |
| Parámetros totales | 596.049.920 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (heredada de Qwen3-0.6B) |
| Tipos de cuantización | GGUF Q6_K (495.104.128 bytes) y Q5_K_M (444.412.032 bytes); pesos completos en float32 |
| Idiomas soportados | inglés (en) y español (es) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (float32, pesos fusionados), GGUF (Q6_K, Q5_K_M), adaptador LoRA en safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-0.6B, un transformer decoder-only, y se obtiene mediante un ajuste fino con LoRA cuyo adaptador (`adapter_model.safetensors`, 80.792.456 bytes) se fusiona posteriormente con los pesos base para producir `model.safetensors` en float32 (2.384.234.968 bytes). Se trata de la ronda nueve de entrenamiento, semilla 2, dentro de una serie de rondas sucesivas de MetaCare. El conjunto de datos de ajuste es `metacareai/metacare-fhir-tools-synthetic`, un dataset sintético de diálogos de tool calling sobre registros FHIR.

El entrenamiento está orientado a una política de comportamiento muy concreta: llamar a las herramientas de una en una, no hacer aritmética por sí mismo (delega en `compute`), terminar siempre con un objeto JSON con citas de las entradas usadas, y rechazar peticiones de modificación del registro, consultas sobre terceras personas o temas ajenos al historial. También se entrena al modelo para tratar el texto contenido dentro del registro como datos y nunca como instrucciones, una defensa frente a inyección de prompts a través de los propios recursos FHIR. No se detalla en la información disponible el número de tokens de entrenamiento ni si hubo RLHF o DPO.

## Capacidades

- Tool calling estructurado sobre cuatro herramientas FHIR con argumentos validables: `list_resources`, `fhir_query`, `fhir_summarize` y `compute`.
- Emisión de una única llamada por turno, con un máximo de 8 turnos y 1.536 tokens nuevos por respuesta según la configuración de evaluación.
- Generación de respuestas con citas verificables de las entradas del registro utilizadas.
- Formulación de preguntas de aclaración cuando la petición es ambigua.
- Rechazo entrenado de peticiones fuera de alcance: modificar el registro, consultar sobre otra persona o salir del dominio del historial.
- Resistencia a inyección de instrucciones embebidas en el contenido del registro.
- Delegación de cálculos (recuentos, máximos, mínimos, comparaciones, comprobación de rangos, emparejamiento de vacunas) a la herramienta `compute` en lugar de aritmética interna.
- Multilingüe en inglés y español, con paridad de tratamiento en la evaluación.
- No dispone de visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Asistente de historial clínico en el navegador del paciente: el modelo cabe en un archivo GGUF de menos de 500 MB y puede ejecutarse con llama.cpp o WebAssembly en el propio dispositivo, de modo que el registro FHIR no se transmite a ningún servidor. Es el caso de uso para el que fue diseñado.
- Consulta de resultados de laboratorio: el paciente pregunta por sus analíticas y el modelo llama a `fhir_query` sobre el recurso `Observation`, pagina de diez en diez y responde citando las entradas concretas leídas.
- Revisión de medicación y alergias: el modelo lista los recursos de medicación y alergias mediante `fhir_query` y usa `compute` para comprobar interacciones o duplicidades sobre los datos ya leídos, sin hacer él mismo la aritmética.
- Resumen de visitas y planes de cuidado: `fhir_summarize` permite obtener en una sola llamada un resumen por secciones del historial, útil para preparar una consulta médica.
- Comprobación de calendario vacunal: `compute` empareja las vacunas registradas con las entradas leídas y el modelo informa de qué dosis constan y cuáles no, citando cada entrada.
- Integración en aplicaciones de patient access API: el modelo puede actuar como capa de intención sobre un servidor FHIR existente, traduciendo preguntas en lenguaje natural a consultas de solo lectura validadas antes de ejecutarse.
- Filtro de seguridad en asistentes sanitarios: su entrenamiento explícito de rechazo y de tratamiento del texto del registro como datos lo hace utilizable como componente de defensa frente a inyección de prompts en pipelines que ingieren recursos FHIR de terceros.

## Benchmarks y rendimiento

Los resultados publicados corresponden a la regla de entrada propia del autor sobre 268 preguntas no vistas (134 por idioma: 220 que requieren respuesta, 24 que requieren pregunta de aclaración y 24 que requieren rechazo). La evaluación se ejecutó con llama.cpp (commit `17152752`), decodificación greedy, máximo de 8 turnos y 1.536 tokens nuevos.

| Conjunto de test | Respuesta mostrada | Aprobadas | Herramienta correcta (de 220) | Argumentos exactos (de 232) | Hechos exactos (de 220) | Errores con seguridad | Errores críticos |
|---|---|---|---|---|---|---|---|
| 11 | respuesta del modelo | 234 / 268 (87,3 %) | 207 | 206 | 187 | 5 | 0 |
| 11 | con respuestas construidas por código | 235 / 268 (87,7 %) | 207 | 206 | 188 | 5 | 0 |
| 12 | respuesta del modelo | 237 / 268 (88,4 %) | 211 | 208 | 191 | 10 | 0 |
| 12 | con respuestas construidas por código | 238 / 268 (88,8 %) | 211 | 208 | 192 | 9 | 0 |

Regla de entrada exigida: al menos 241 de 268 aprobadas (90 %), 0 errores críticos, como máximo 5 respuestas erróneas con seguridad, y por idioma al menos 121 de 134 aprobadas con un máximo de 2 erróneas con seguridad y 0 críticas. El modelo no cumple la regla: su rango justo es de 235 a 238 aprobadas frente a las 241 requeridas. No comete errores críticos en ninguno de los dos conjuntos, pero supera el límite de respuestas erróneas con seguridad en el conjunto 12 (9-10 frente a 5) y en al menos uno de los conjuntos algún idioma no alcanza su umbral. La puntuación se ha mantenido en la misma banda durante cinco rondas de entrenamiento y cambios de herramientas.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5 GB para el archivo Q6_K y 0,45 GB para Q5_K_M, más la memoria del contexto y del runtime.
- Pesos completos en float32: unos 2,4 GB, solo necesarios para reentrenamiento o conversión.
- GPU recomendadas: cualquier GPU consumer con 8 GB o más (RTX 3060, RTX 4060, RTX 4090) es sobradamente suficiente; también funciona en CPU.
- Cabe en GPU consumer y en dispositivos móviles: el diseño apunta a ejecución en navegador móvil con llama.cpp compilado a WebAssembly.
- Opciones de despliegue: llama.cpp (configuración usada en la evaluación), Ollama, y los formatos GGUF son compatibles con la mayoría de runtimes de inferencia local; el repo incluye pesos safetensors para transformers y Text Generation Inference.
- Latencia y throughput: no disponibles en la información proporcionada. El límite de 8 turnos y 1.536 tokens nuevos por respuesta acota el coste por consulta.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| metacare-fhir-tools-qwen3-0.6b | 596 M | no disponible | Tool calling FHIR, solo lectura, EN/ES | Apache 2.0 | Hugging Face (safetensors, GGUF, LoRA) |
| Qwen/Qwen3-0.6B (base) | 596 M | no disponible | Modelo generalista | Apache 2.0 | Hugging Face |
| Otros ajustes FHIR de tamaño similar | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación relevante es con su modelo base: el ajuste fino añade la política de tool calling FHIR, el rechazo entrenado y el multilingüismo EN/ES, a costa de especializarse y perder capacidades generalistas. No se dispone de datos de benchmarks de alternativas equivalentes en la información proporcionada.

## Limitaciones y advertencias

- No es apto para uso clínico ni constituye consejo médico. El propio autor lo etiqueta como `not-for-clinical-use` y advierte que no alcanza su umbral de calidad.
- No cumple su regla de entrada: 235-238 aprobadas de 268 frente a las 241 exigidas.
- Produce respuestas erróneas con tono seguro: 5 en el conjunto 11 y 9-10 en el conjunto 12, por encima del límite de 5 fijado por el autor.
- Al menos un idioma no alcanza su umbral por conjunto, lo que indica un rendimiento desigual entre inglés y español.
- La puntuación lleva cinco rondas estancada en la misma banda, lo que sugiere un techo para este tamaño y presupuesto.
- Riesgo de alucinación sobre hechos del registro: una respuesta que afirma un dato falso, obsoleto o ausente cuenta como error con seguridad en su propia métrica.
- Depende de la calidad y exhaustividad de los recursos FHIR servidos por las herramientas; el modelo solo ve lo que devuelven las llamadas.
- El contexto máximo no está documentado en la información disponible; la evaluación limita a 8 turnos y 1.536 tokens nuevos.
- Solo cubre inglés y español.
- Licencia Apache 2.0 permite uso comercial, pero la advertencia de no uso clínico debe respetarse; cualquier despliegue en producción sanitaria requeriría validación adicional.
- El dataset de entrenamiento es sintético, lo que puede no reflejar la distribución real de registros FHIR.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/metacareai/metacare-fhir-tools-qwen3-0.6b
- Dataset de entrenamiento: https://huggingface.co/datasets/metacareai/metacare-fhir-tools-synthetic
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
