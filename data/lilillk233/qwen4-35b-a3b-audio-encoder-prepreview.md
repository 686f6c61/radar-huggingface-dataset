# lilillk233/qwen4-35b-a3b-audio-encoder-prepreview

## Resumen

O4 (Platonic Grafting O4, pre-preview) es un paquete experimental publicado por el usuario lilillk233 que aporta un codificador de audio nativo a un modelo de lenguaje congelado, identificado en la model card como Qwen4-35B-A3B. El paquete no es un modelo de chat completo: contiene un codificador de audio derivado de Qwen2.5-Omni-3B (torre de audio y las cuatro primeras capas Thinker) más un puente aprendido que traduce sus salidas a la representación interna que el modelo anfitrion espera en la capa 2.

La propuesta tecnica es evitar el paso intermedio de transcripcion: el audio se convierte en embeddings que se inyectan directamente en el LLM congelado, de modo que una misma grabacion puede alimentar una busqueda de ticket, una nota o una respuesta, segun la instruccion textual. El repositorio ocupa 3,0 GB y los metadatos del Hub declaran 965.174.426 parametros en los pesos, aunque la nomenclatura "35B-A3B" del nombre no se corresponde con esos metadatos y la model card no aclara el desajuste.

Es relevante ahora como ejemplo de investigacion en alineacion de representaciones multimodales con pesos GGUF y ejecucion en CPU/GPU sin PyTorch, pero debe tratarse como material de evaluacion no comercial: la licencia es la Qwen Research License, el paquete no funciona en aplicaciones GGUF de chat convencionales y el motor de servicio completo y los pesos del anfitrion de 35B no se publican.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador de audio (torre de audio y 4 capas Thinker de Qwen2.5-Omni-3B) con puente aprendido hacia un LLM congelado Qwen4-35B-A3B |
| Parametros totales | 965.174.426 (metadatos del Hub); el anfitrion de 35B no se distribuye |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF; se evalua el paquete F16 y se menciona Q8_0 como pendiente de probar |
| Idiomas soportados | zh, en |
| Licencia | qwen-research-license (uso no comercial, investigacion y evaluacion) |
| Formato de pesos | GGUF; salida intermedia en ficheros de embedding SVE3 |

## Arquitectura y entrenamiento

El diseno es un injerto ("grafting") sobre un modelo de texto congelado. Se toman prestadas la torre de audio y las cuatro primeras capas Thinker de Qwen2.5-Omni-3B; un puente aprendido traduce la salida de esas capas a la representacion que Qwen4 usa en la capa 2. Durante el entrenamiento se ajustaron el puente, unos tokens de frontera aprendidos y el donante mediante LoRA, manteniendo intactos todos los pesos del modelo de lenguaje anfitrion. El anfitrion conserva su propio tokenizador, plantilla de chat y generacion de texto.

El flujo es: grabacion, codificador de audio O4, puente aprendido, embeddings de audio, e inyeccion en la capa 2 del Qwen4-35B-A3B congelado junto con instrucciones y herramientas para producir una respuesta o una llamada a funcion propuesta. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se empleo RLHF o DPO. La innovacion destacable es precisamente el puente de alineacion de representaciones entre dos modelos de familias y tamanos distintos, mas la distribucion en GGUF con un codificador nativo que convierte WAV a SVE3 en CPU o GPU sin adaptador adicional ni instalacion de PyTorch.

## Capacidades

- Entrada de audio directa hacia un LLM de texto congelado, sin transcripcion intermedia obligatoria.
- Clasificacion y comprension de audio: habla, sonidos ambientales y musica (subconjuntos de MMAU).
- Razonamiento sobre preguntas habladas, con un modo de razonamiento "low" que mejora la precision en OpenBookQA.
- Llamada a funciones a partir de voz: SpeechFC en ingles (BFCL Single) y en chino (SmartInteract).
- Extraccion de acciones y datos de comandos hablados: busqueda, notas, extraccion de digitos.
- Transcripcion de voz con acento (L2-ARCTIC) como capacidad derivada del codificador.
- Multilingue limitado a chino e ingles.
- No incluye generacion de voz, vision ni salida de audio; el modelo anfitrion debe aportar el texto.

## Casos de uso

- Atencion al cliente con voz: el codificador convierte la grabacion en embeddings y la instruccion textual decide la tarea (consulta de ticket, nota interna o respuesta con el numero de ticket). En la evaluacion Breeze paso 38/38 peticiones de accion y 38/38 busquedas sobre 152 tareas.
- Enrutado de llamadas a herramientas sin transcripcion: SpeechFC obtuvo 42/50 en BFCL Single y 38/50 en SmartInteract, lo que permite proponer una llamada a funcion con nombre y argumentos a partir de la voz.
- Extraccion de datos estructurados de grabaciones: digitos y campos concretos (37/38 en la prueba de extraccion de digitos), util en formularios telefonicos o verificacion de identidad.
- Asistencia a agentes con razonamiento: activando el modo de razonamiento "low" con 256 tokens, OpenBookQA sube del 53% al 79%, adecuado para preguntas habladas que requieren inferencia.
- Analisis de audio ambiental y musica: 60/100 en sonido ambiental y 65/100 en musica en MMAU test-mini, util para etiquetado o triaje de contenido.
- Investigacion en alineacion de representaciones: el paquete y su codigo permiten reproducir el injerto de un codificador de audio sobre un LLM congelado y medir el efecto en tareas de voz.
- Transcripcion de habla con acento: 7,85% de tasa de error de palabra en L2-ARCTIC, aprovechable en pipelines de evaluacion de ASR.

## Benchmarks y rendimiento

Resultados publicados por el autor con O4 F16 sobre Qwen4-35B-A3B UD-Q4_K_XL, comparados con Qwen2.5-Omni-3B nativo en Q8_0 y con Qwen4 sin audio:

| Subconjunto | O4 F16 + Qwen4 | Omni-3B nativo | Qwen4 sin audio |
|---|---:|---:|---:|
| MMAU test-mini | 185/300 (61,7%) | 196/300 (65,3%) | 144/300 (48%) |
| MMAU habla | 60/100 | 58/100 | 38/100 |
| MMAU sonido ambiental | 60/100 | 70/100 | 45/100 |
| MMAU musica | 65/100 | 68/100 | 61/100 |
| MMSU | 126/200 (63%) | 115/200 (57,5%) | 91/200 (45,5%) |
| MMSU percepcion | 44/100 | 41/100 | 40/100 |
| MMSU razonamiento | 82/100 | 74/100 | 51/100 |
| VoiceBench OpenBookQA, off, 16 tokens | 106/200 (53%) | 157/200 (78,5%) | no aplica |
| VoiceBench OpenBookQA, low, 256 tokens | 158/200 (79%) | no ejecutado | no aplica |

Tareas de voz solo con el sistema injertado (F16):

| Tarea | Resultado | Criterio |
|---|---:|---|
| SpeechFC BFCL Single (ingles) | 42/50 | 50/50 con nombre de funcion correcto |
| SpeechFC SmartInteract (chino) | 38/50 | 49/50 con nombre de funcion correcto |
| L2-ARCTIC ingles con acento | 7,85% WER | 72 ediciones sobre 917 palabras; 56/96 transcripciones exactas tras normalizar |
| Breeze | 149/152 tareas | 38/38 acciones, 36/38 notas, 37/38 digitos, 38/38 busquedas |

Notas del autor: el razonamiento "low" mejora OpenBookQA en 26 puntos porcentuales (62 aciertos nuevos frente a 10 perdidas); la latencia mediana pasa de 0,79 s a 3,51 s con hasta cuatro peticiones concurrentes. La comparacion con Omni nativo solo es valida en la fila de 16 tokens, porque Omni no se ejecuto con el presupuesto mayor. La precision de O4 Q8_0 no se ha probado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repo GGUF ocupa 3,0 GB y el paquete evaluado es F16, por lo que el codificador y el puente caben en GPU de consumo, pero la generacion de respuestas requiere ademas cargar Qwen4-35B-A3B.
- El codificador nativo puede ejecutarse en CPU o GPU para convertir WAV en ficheros SVE3.
- GPU recomendadas: no disponibles; para el anfitrion de 35B en cuantizacion UD-Q4_K_XL se necesita una GPU con memoria suficiente para un modelo de ese tamano, no especificada en la informacion.
- Opciones de despliegue: codigo nativo del repositorio platonic-grafting (etiqueta v0.3.0) y un motor anfitrion que acepte SVE3; no funciona abriendo el GGUF en una aplicacion de chat GGUF estandar. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: mediana de 0,79 s por peticion en modo off y 3,51 s en modo low con hasta cuatro peticiones concurrentes, segun la evaluacion del autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento de referencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| O4 + Qwen4-35B-A3B (este paquete) | 965.174.426 en el GGUF; anfitrion de 35B no publicado | no disponible | MMAU 61,7%; MMSU 63%; OpenBookQA 53% (off) / 79% (low) | qwen-research-license | GGUF publico; motor completo no |
| Qwen2.5-Omni-3B | 3B | no disponible | MMAU 65,3%; MMSU 57,5%; OpenBookQA 78,5% (16 tokens) | Qwen Research License | publico |
| Qwen4-35B-A3B sin audio | 35B (A3B) | no disponible | MMAU 48%; MMSU 45,5% | no disponible | pesos no incluidos en este repo |

## Limitaciones y advertencias

- Es un pre-preview experimental: la propia model card lo etiqueta como investigacion y evaluacion no comerciales.
- El GGUF no produce transcripciones ni respuestas por si solo; requiere Qwen4-35B-A3B y un motor que acepte SVE3. El motor de servicio completo y los pesos del anfitrion no se publican.
- La licencia Qwen Research License restringe el uso comercial.
- El nombre del repositorio ("35b-a3b") no concuerda con los 965.174.426 parametros declarados en los metadatos del Hub; el desajuste no se explica en la informacion disponible.
- Los resultados son de subconjuntos locales y los sistemas comparados difieren en tamano, cuantizacion, plantilla de chat y runtime, por lo que la comparacion no es estrictamente equivalente.
- La precision de O4 Q8_0 no se ha medido; solo se evaluo F16.
- La llamada a funciones nativa de Omni no se probo, y la comparacion de transcripcion se descarto porque Omni anadia comentarios.
- El razonamiento "low" triplica aproximadamente la latencia mediana (0,79 s a 3,51 s).
- Idiomas limitados a chino e ingles; no hay datos sobre sesgos ni tasas de alucinacion.
- No se especifican longitud de contexto ni requisitos de memoria del anfitrion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lilillk233/qwen4-35b-a3b-audio-encoder-prepreview
- Codigo fuente: https://github.com/113636xfh/platonic-grafting
- Guia de integracion: https://github.com/113636xfh/platonic-grafting/blob/main/native/o4/integration/SVE3_CONTRACT.md
- Notas del experimento: https://github.com/113636xfh/platonic-grafting/blob/main/results/q4_o4_agent/RELEASE_EVAL.md
- Incidencias: https://github.com/113636xfh/platonic-grafting/issues/new
- Codificador nativo (v0.3.0): https://github.com/113636xfh/platonic-grafting/tree/v0.3.0/native/o4
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Omni-3B
- Licencia: https://huggingface.co/Qwen/Qwen2.5-Omni-3B/blob/main/LICENSE
