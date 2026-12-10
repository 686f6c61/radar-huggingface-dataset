# ilhamfp/Pasal-Ministral-3-14B-Evidence

## Resumen

Pasal-Ministral-3-14B-Evidence es un adaptador LoRA de rango 16 (PEFT) sobre el modelo base mistralai/Ministral-3-14B-Instruct-2512-BF16, desarrollado por el usuario ilhamfp para la competicion White Circle Halo. El adaptador esta especializado en una tarea muy concreta: extraer y citar evidencia legal en sentencias judiciales indonesias, incluyendo la capacidad de abstenerse correctamente cuando la prueba citada no existe en el texto. No es un modelo generalista, sino un ajuste fino orientado a un contrato de salida JSON estricto con citas exactas.

El problema que aborda es el de la fiabilidad en la extraccion de evidencia legal: el modelo base sin ajustar tendia a envolver todas sus respuestas en bloques Markdown, lo que rompia cualquier servicio downstream que esperase un objeto JSON. El trabajo compara dos adaptadores entrenados con los mismos datos de origen pero con objetivos distintos (practica legal frente a copia de formato), aislando cuanto de la mejora proviene del cumplimiento del contrato de salida y cuanto de la capacidad de razonamiento legal.

La relevancia es metodologica y experimental: el autor documenta un protocolo de evaluacion con 80 sentencias indonesias, tres semillas de decodificacion y 240 observaciones pareadas, con intervalos de confianza del 95 %. El adaptador se distribuye con licencia Apache 2.0 y un unico idioma declarado (indonesio), sobre una base de 14 000 millones de parametros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rank 16) sobre transformer decoder-only Ministral-3-14B-Instruct |
| Parametros totales | 14 000 millones (modelo base); el adaptador LoRA anade un subconjunto reducido, no cuantificado en la informacion disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base; no especificada en la informacion proporcionada) |
| Tipos de cuantizacion | no disponible (los pesos se publican en safetensors; el entrenamiento se hizo en BF16) |
| Idiomas soportados | indonesio (id) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT; requiere cargar la base en BF16 y adjuntar los pesos con PEFT) |

## Arquitectura y entrenamiento

El adaptador se construye sobre la revision `e4cc03482199411cf0051723b3303e2c6a93c8b6` del modelo Ministral-3-14B-Instruct-2512-BF16, un transformer decoder-only de 14 000 millones de parametros. El ajuste se realiza con dos adaptadores LoRA de rango 16, cada uno entrenado con 72 conversaciones procedentes de 32 familias donantes, repartidas equitativamente por tribunal, con nueve pasos de optimizador y exactamente 1158 tokens nativos supervisados. Las fuentes de entrenamiento son disjuntas entre los dos brazos y respecto a las 80 sentencias de evaluacion.

El entrenamiento se ejecuto con Halo sobre GPUs Modal H200, con un coste maximo registrado de 9,44 dolares para los trabajos de ajuste y evaluacion completos. La innovacion metodologica no esta en la arquitectura sino en el diseno experimental: se entrena un segundo adaptador de control que copia la respuesta suministrada (mismos strings objetivo, mismo orden) para separar el efecto del cumplimiento del contrato de formato del de la practica legal real. Solo el brazo de practica legal debe derivar la respuesta a partir de los extractos. Los pesos del adaptador tienen SHA-256 `6ade4ca4c9044ef8cebab741729a8223fa975e91a283ca8e6a1e16910c1d5496`.

## Capacidades

- Generacion de respuestas legales estructuradas en JSON estricto, sin vallas Markdown, sobre sentencias judiciales indonesias.
- Deteccion de contradicciones explicitas entre pasajes de un documento legal.
- Citacion exacta de pasajes de soporte para una afirmacion dada.
- Abstencion calibrada: el modelo debe declarar ausencia de prueba cuando se elimina el pasaje decisivo.
- Solicitudes de herramienta (tool requests) en formato nativo, con 95 de 96 peticiones correctas en el brazo de practica legal.
- Manejo de vistas multiples de una misma sentencia (contradiccion, prueba eliminada, pasaje irrelevante intercambiado, afirmacion soportada).
- Capacidades multilingues limitadas al indonesio en el ajuste; el modelo base subyacente conserva las capacidades de Ministral, pero no se evaluan en esta ficha.

## Casos de uso

- Extraccion de evidencia en revision de sentencias: el adaptador recibe una sentencia y una afirmacion, y devuelve el pasaje exacto que la soporta o una abstencion razonada, util para sistemas de verificacion de citas en despachos y juzgados.
- Deteccion de contradicciones en expedientes: dado un documento con pasajes que se contradicen, el modelo identifica el par contradictorio y lo cita, lo que permite construir alertas automaticas en plataformas de gestion documental legal.
- Automatizacion de contratos de salida JSON: al eliminar las vallas Markdown, el adaptador puede integrarse directamente en pipelines que esperan objetos JSON validables, sin capa de post-procesado.
- Asistentes de investigacion juridica en indonesio: el modelo puede responder consultas sobre jurisprudencia citando fragmentos concretos, adecuado para herramientas de busqueda legal aumentada.
- Control de calidad de resumenes legales: comparar un resumen generado con el texto original para verificar que cada afirmacion tiene soporte textual, usando la vista de afirmacion soportada.
- Generacion de solicitudes de herramienta en agentes legales: el modelo emite peticiones de herramienta en formato nativo (95 de 96 correctas), lo que permite orquestar busquedas en bases de datos de jurisprudencia dentro de un agente multi-paso.
- Evaluacion comparativa de adaptadores: el protocolo y los datos liberados permiten reproducir el experimento y medir el efecto del formato frente al razonamiento en tareas de evidencia legal.

## Benchmarks y rendimiento

Resultados del autor sobre 80 sentencias indonesias, tres semillas de decodificacion (240 observaciones pareadas). La columna de practica legal es este adaptador.

| Medida (tres semillas) | Base sin ajustar | Practica de formato | Practica legal |
|---|---:|---:|---:|
| Pares completos, JSON estricto sin vallas | 0/240 | 124/240 | 165/240 |
| Pares completos, una valla exterior permitida | 134/240 | 124/240 | 165/240 |
| Afirmaciones soportadas con citas exactas, una valla permitida | 223/240 | 222/240 | 211/240 |
| Las cuatro vistas correctas, una valla permitida | 120/240 | 111/240 | 139/240 |
| Solicitudes de herramienta nativas | 0/96 | 96/96 | 95/96 |
| Controles generales | 137/240 | 196/240 | 195/240 |

La ganancia de la practica legal sobre el control de formato emparejado es de 17,08 puntos porcentuales en pares completos (intervalo del 95 % a nivel de sentencia: +10,42 a +24,58). Frente al base sin ajustar, permitiendo una valla exterior, la ganancia es de 12,92 puntos (intervalo: +6,67 a +20,00). La perdida en afirmaciones soportadas (211 frente a 223 del base) supero la tolerancia predeclarada de dos puntos, por lo que el autor mantiene el adaptador fuera de la fase de confirmacion.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 14 000 millones en BF16 requiere aproximadamente 28 GB solo para pesos, mas overhead de activaciones y KV cache; no se dispone de cifras medidas en la informacion proporcionada.
- GPU recomendadas: el autor ejecuto ajuste y evaluacion en NVIDIA H200 (Modal). Para inferencia del base en BF16 se recomienda H100, H200 o A100 de 80 GB.
- Cabe en GPU de consumo: no en BF16; con cuantizacion de 4 bits (no publicada para este adaptador) podria caber en una RTX 4090 de 24 GB, pero no hay datos verificados.
- Opciones de despliegue: PEFT sobre el base en BF16; el autor menciona Halo y un contenedor fijado para generacion. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI para este adaptador.
- Latencia y throughput: no disponibles. El coste registrado de los trabajos de ajuste y evaluacion fue de 9,44 dolares como cota superior.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Pasal-Ministral-3-14B-Evidence | 14 000 M (base) + LoRA r16 | no disponible | Evidencia legal indonesia, JSON estricto | Apache 2.0 | Hugging Face (PEFT) |
| Ministral-3-14B-Instruct-2512-BF16 | 14 000 M | no disponible | Instruccion general | no disponible en esta ficha | Hugging Face (Mistral) |
| Adaptador de control (practica de formato) | 14 000 M (base) + LoRA r16 | no disponible | Copia de formato JSON | Apache 2.0 | No liberado como modelo independiente |

No se dispone de comparaciones con otros adaptadores legales del mismo tamano en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador esta ajustado exclusivamente para indonesio y para la tarea de evidencia legal; su rendimiento fuera de ese dominio no esta evaluado.
- La perdida en afirmaciones soportadas con citas exactas (211/240 frente a 223/240 del base) supero la tolerancia predeclarada, lo que indica una regresion en esa vista concreta.
- El autor mantiene el adaptador fuera de la fase de confirmacion: los resultados establecen una mejora en la tarea de desarrollo, no competencia legal general.
- La evaluacion no fue calificada por un profesional legal independiente; las revisiones ciegas las realizaron Codex y Gemini.
- Riesgo de alucinacion en citas: aunque el modelo cita pasajes, no hay garantia de que la cita corresponda al texto original en todos los casos; se recomienda validacion automatica contra el documento fuente.
- Los dos adaptadores comparados usan familias donantes distintas, por lo que la comparacion estima el efecto de las dos recetas completas, no de un unico factor aislado.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Ministral puede tener sus propias condiciones que deben verificarse por separado.
- No se documentan sesgos especificos ni evaluaciones de robustez frente a texto legal adversarial.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/ilhamfp/Pasal-Ministral-3-14B-Evidence
- Modelo base: https://huggingface.co/mistralai/Ministral-3-14B-Instruct-2512-BF16
- Dataset de entrenamiento upstream: https://huggingface.co/datasets/ilhamfp/Pasal-Evidence-Tool-Training-ID
- Repositorio Halo: https://github.com/whitecircle/halo
