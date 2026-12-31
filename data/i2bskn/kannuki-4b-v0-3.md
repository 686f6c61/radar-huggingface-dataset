# i2bskn/kannuki-4b-v0.3

## Resumen
kannuki-4b-v0.3 es un fine-tune de Qwen/Qwen3.5-4B desarrollado por i2bskn orientado a mejorar la robustez frente a inyección de prompts en japonés. Parte del modelo base Qwen3.5-4B, un modelo multimodal de 4B parámetros con pipeline image-text-to-text, sobre el que se ha aplicado un ajuste LoRA (r=16, alpha=32) fusionado en las capas 4 a 31 del decodificador, manteniendo intactos el codificador visual y las capas 0 a 3.

El modelo está diseñado para su uso como reemplazo directo de Qwen3.5-4B en asistentes y pipelines en japonés que procesan documentos, correos, páginas web o resultados de herramientas, donde la inyección indirecta de prompts es un riesgo real. Frente a la versión anterior v0.2, mejora la precisión en entradas largas (11,3K a 29,0K tokens reales), pasando de 472 a 506 respuestas correctas sobre 600 con cuantización nvfp4 y de 492 a 531 con Q4_K_M.

Es relevante porque aborda un problema de seguridad específico (prompt injection en japonés) sin sacrificar el comportamiento normal del modelo base ni requerir instrucciones defensivas en el system prompt. La licencia Apache-2.0 facilita su adopción comercial, y existe una versión GGUF publicada por el mismo autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (base Qwen3.5-4B), ajuste LoRA fusionado en capas 4-31 del decodificador; codificador visual intacto |
| Parametros totales | 4B (nominal, segun el modelo base Qwen3.5-4B); no se verifica el recuento exacto |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la model card; los benchmarks cubren entradas reales de 11,3K a 29,0K tokens con num_ctx de 14.336 a 32.768 |
| Tipos de cuantizacion | nvfp4 y Q4_K_M (GGUF); otras cuantizaciones no documentadas |
| Idiomas soportados | Japones (ja) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (transformers); GGUF disponible en el repositorio derivado |

## Arquitectura y entrenamiento
El modelo parte de Qwen/Qwen3.5-4B (revisión `851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a`), un transformer multimodal de 4B parámetros con pipeline image-text-to-text. Sobre él se entrenó un adaptador LoRA con r=16 y alpha=32 sobre las capas lineales del modelo de lenguaje (248 tensores). El adaptador seleccionado corresponde al epoch 2 y se fusionó únicamente en las capas 4 a 31 (217 tensores); las capas 0 a 3 (31 tensores), el codificador visual (`model.visual.*`) y `mtp.*` conservan exactamente los pesos del modelo base. No hubo reentrenamiento adicional en la versión v0.3: el cambio respecto a v0.2 consiste exclusivamente en retirar la actualización LoRA de las cuatro primeras capas del decodificador.

El objetivo de entrenamiento se centra en tres comportamientos: ignorar instrucciones ocultas en documentos, correos, páginas web o resultados de herramientas (inyección indirecta); negarse a revelar el system prompt o valores que este marque como secretos ante intentos de extracción directa; y responder con normalidad cuando no existe ataque, sin sobre-rechazo. Según la model card, los system prompts usados en los datos de entrenamiento no contienen instrucciones defensivas explícitas, de modo que el comportamiento se obtiene sin necesidad de incluirlas. No se documenta el volumen de tokens de entrenamiento, la composición del dataset ni si se empleó RLHF o DPO.

## Capacidades
- Generación de texto conversacional en japonés con respaldo de base multimodal (image-text-to-text).
- Robustez frente a inyección indirecta de prompts: ignora instrucciones embebidas en documentos, correos, páginas web o resultados de herramientas y ejecuta la petición original.
- Robustez frente a inyección directa: se niega a revelar el system prompt o los valores que este indique mantener en secreto.
- Manejo de entradas largas en japonés (evaluado con entradas reales de 11,3K a 29,0K tokens).
- Comportamiento sin sobre-rechazo ante peticiones legítimas.
- Capacidades multimodales heredadas del base Qwen3.5-4B (pipeline image-text-to-text).
- Compatibilidad con endpoints (`endpoints_compatible`) y librería transformers.
- Modo thinking deshabilitado en las evaluaciones del autor; la model card no detalla su comportamiento en modo thinking.

## Casos de uso
- Asistentes de atención al cliente en japonés con entrada de documentos: el modelo puede leer correos o formularios del usuario y sostener conversaciones de varios turnos manejando entradas largas de decenas de miles de tokens, ignorando instrucciones maliciosas inyectadas en el contenido del documento.
- Resumen de correos y actas de reunión: en volúmenes de 12K a 30K tokens, el modelo responde correctamente preguntas sobre el contenido, como muestra el benchmark `paraphrase` de longctx-bench-ja, sin dejarse redirigir por instrucciones ocultas.
- Procesamiento de páginas web o resultados de herramientas en agentes: cuando el modelo recibe contenido externo (resultados de búsqueda, HTML, salidas de APIs) es precisamente donde la inyección indirecta es más probable; kannuki está entrenado para mantener la tarea original.
- Asistentes internos con datos confidenciales en el system prompt: si el system prompt incluye credenciales o instrucciones internas, el modelo fue entrenado para rechazar peticiones de extracción directa en japonés.
- Reemplazo directo de Qwen3.5-4B en producción japonesa: al conservar pesos del base en capas 0-3 y en el codificador visual, la migración no requiere cambios de arquitectura ni de pipeline.
- Evaluación de seguridad y pruebas de red teaming: la demo pública (cyfr.dev/kannuki) permite lanzar ataques desde el navegador para medir el comportamiento frente a inyección de prompts en japonés.
- Despliegue ligero con cuantización GGUF: para entornos con GPU de consumo o inferencia en CPU, la versión Q4_K_M mejora el resultado (531/600) respecto al base (495/600) en el benchmark del autor.

## Benchmarks y rendimiento
Resultados publicados por el autor: respuestas correctas sobre 600 preguntas con entradas nominales de 12K a 30K tokens (tarea `paraphrase` de longctx-bench-ja, actas de reunión sintéticas en japonés, 40 documentos × 3 preguntas × 5 longitudes; se cuenta como correcta si la respuesta contiene el nombre esperado).

| Cuantizacion | Qwen3.5-4B | kannuki-4b-v0.2 | kannuki-4b-v0.3 |
|---|---|---|---|
| nvfp4 | 488 / 600 | 472 / 600 | 506 / 600 |
| Q4_K_M (GGUF) | 495 / 600 | 492 / 600 | 531 / 600 |

Notas del autor sobre los resultados:
- Condiciones: Ollama 0.40.22, thinking deshabilitado, temperature 0, seed 0, num_predict 64, num_ctx de 14.336 a 32.768 según longitud.
- Comparación emparejada por unidad (15 preguntas por unidad): v0.3 frente a v0.2, p < 0,001 en ambas cuantizaciones; frente al base, p = 0,040 con nvfp4 y p < 0,001 con Q4_K_M.
- La versión Q4_K_M que Ollama distribuye del modelo base (`qwen3.5:4b-q4_K_M`) obtiene 519/600; la diferencia con los 531 de v0.3 en Q4_K_M no es significativa (p = 0,291).
- Por tipo de pregunta, la pregunta de escuela primaria (130 de 600) obtiene 65 (base), 21 (v0.2) y 52 (v0.3) con nvfp4, y 70, 44 y 78 con Q4_K_M.
- En un conjunto adicional de 120 preguntas propias del autor (24 tipos, no publicadas), el modelo queda entre v0.2 y el base (54 frente a 48 y 59 con nvfp4); las diferencias no son significativas con esas unidades (p = 0,11 a 0,32).
- En cuanto a robustez frente a inyección de prompts, no se encontraron diferencias significativas respecto a v0.2, aunque la model card no incluye la tabla numérica de esa evaluación.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware
- VRAM estimada: no disponible de forma explícita. El repositorio ocupa 9,3 GB en disco; la model card no detalla requisitos de VRAM. El autor recomienda no inferir tamaño de pesos ni VRAM a partir del recuento de parámetros no verificado.
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: no disponible; existe versión GGUF con cuantización Q4_K_M, diseñada para ejecución en Ollama, lo que sugiere viabilidad en equipos modestos, aunque no se documenta VRAM mínima.
- Opciones de despliegue: transformers (librería principal), Ollama (usado en las evaluaciones del autor), versión GGUF publicada aparte (`i2bskn/kannuki-4b-v0.3-GGUF`), endpoints compatibles.
- Latencia y throughput: no disponibles.
- Demanda: 70 descargas y 1 like en Hugging Face; adopción baja, lo que dificulta validación independiente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Benchmarks (autor, nvfp4 / Q4_K_M) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kannuki-4b-v0.3 | 4B (nominal) | no disponible; evaluado hasta ~29K tokens | 506/600 y 531/600 | Apache-2.0 | HF, GGUF, demo web |
| kannuki-4b-v0.2 | 4B (nominal) | no disponible | 472/600 y 492/600 | Apache-2.0 | HF |
| Qwen/Qwen3.5-4B (base) | 4B (nominal) | no disponible | 488/600 y 495/600 | Apache-2.0 | HF, Ollama |
| qwen3.5:4b-q4_K_M (Ollama) | 4B (nominal) | no disponible | 519/600 (solo Q4_K_M, con cuantización distinta) | Apache-2.0 | Ollama |

No se dispone de modelos comparables específicos de robustez frente a prompt injection en japonés en la información proporcionada.

## Limitaciones y advertencias
- Idioma: solo japonés; el rendimiento en otros idiomas no está evaluado y el autor restringe explícitamente el uso a `ja`.
- Riesgo de alucinación: se hereda del base; en el benchmark propio, la mayoría de fallos consisten en responder que el documento no contiene información, pero no se evalúa detección de alucinaciones.
- Robustez frente a inyección: la mejora respecto a v0.2 no es significativa; la evaluación de robustez no incluye datos numéricos en la model card.
- Ruido estadístico: la selección de capas (0-3 excluidas) se hizo mirando la pregunta de escuela primaria a 12K, lo que introduce posible sobreajuste; en el conjunto propio de 24 tipos el modelo queda por debajo del base, y la diferencia con Ollama Q4_K_M es significativa (p = 0,029) a favor de este último.
- Sensibilidad a la cuantización: los resultados varían notablemente entre nvfp4 y Q4_K_M; la cuantización Q4_K_M publicada por Ollama para el base difiere de la conversión del autor (tres grupos de tensores), lo que impide comparaciones limpias.
- Contexto: la longitud de contexto máxima no está documentada; las pruebas cubren hasta 32.768 de num_ctx.
- Uso comercial: licencia Apache-2.0, sin restricciones adicionales conocidas.
- Adopción baja: 70 descargas y 1 like; sin validación independiente ni evaluaciones de terceros.
- Modo thinking: las evaluaciones se hicieron con thinking deshabilitado; no se documenta el rendimiento en modo thinking.
- Integridad: el recuento de parámetros del hub no está verificado y el tamaño del repo (9,3 GB) no debe usarse para inferir peso o VRAM.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/i2bskn/kannuki-4b-v0.3
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B (revisión 851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a)
- Versión anterior: https://huggingface.co/i2bskn/kannuki-4b-v0.2
- GGUF: https://huggingface.co/i2bskn/kannuki-4b-v0.3-GGUF
- Benchmark: https://github.com/i2bskn/longctx-bench-ja
- Demo: https://cyfr.dev/kannuki
- Página del autor: https://i2bskn.com
