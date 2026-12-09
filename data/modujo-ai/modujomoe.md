# Modujo-AI/ModujoMoE

## Resumen

ModujoMoE es un repositorio de pesos de la organizacion Modujo-AI que agrupa varias variantes de un modelo de lenguaje con arquitectura de mezcla de expertos (MoE) basada en `Qwen4ExpForCausalLM`. El artefacto principal disponible es `pretrain/Modujo-1B-A0.75B`, un modelo base de preentrenamiento continuado con 1B de parametros totales y aproximadamente 0,75B activos por token. El repositorio conserva el nombre historico de una arquitectura 9B-A1B cuyos shards originales fueron eliminados, por lo que la raiz no contiene pesos cargables y debe indicarse siempre el subdirectorio.

El modelo resuelve el caso de uso de experimentacion con arquitecturas MoE eficientes en computo: combina capas de atencion lineal (Gated DeltaNet) con capas de atencion densa en un patron 3:1, lo que reduce el coste de inferencia en contextos largos manteniendo capacidad de recuperacion exacta. La configuracion declara 32K posiciones maximas, aunque el entrenamiento se realizo con secuencias de hasta 2.048 tokens, una discrepancia relevante para produccion.

Es relevante ahora porque el autor ha publicado una hoja de ruta explicita de tres vias (SFT, indexadores de atencion dispersa QSA y transformer con bucles de capas reutilizadas) y porque existen snapshots intermedios de 4B-A0.66B en fase PT y SFT experimental. No obstante, el modelo no esta alineado para conversacion y su licencia no esta declarada, lo que limita su adopcion comercial sin aclaracion previa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4ExpForCausalLM; MoE con 36 capas, 8 expertos enrutados por capa, top-2 routing y un experto compartido; atencion hibrida 3 capas Gated DeltaNet + 1 capa de atencion densa |
| Parametros totales | 1B (variante `pretrain/Modujo-1B-A0.75B`); 4B en las variantes `pt/` y `sft/` de Modujo-4B-A0.66B |
| Parametros activos | Aproximadamente 0,75B por token en la variante 1B; A0.66B en la variante 4B |
| Longitud de contexto | 32K posiciones maximas declaradas; entrenamiento con secuencias de hasta 2.048 tokens |
| Tipos de cuantizacion | No disponible (solo se publican pesos BF16 safetensors) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | Safetensors en BF16 |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only con mezcla de expertos dispersa. Cada una de las 36 capas contiene 8 expertos enrutados con seleccion top-2 mas un experto compartido siempre activo, lo que explica la relacion entre 1B de parametros totales y 0,75B activos. El layout de atencion alterna tres capas de Gated DeltaNet (atencion lineal con estado recurrente) por cada capa de atencion densa, un patron habitual para reducir el coste cuadratico en secuencias largas sin perder capacidad de atencion exacta en puntos clave. Esta release no incluye el indexador disperso QSA.

El entrenamiento corresponde a un preentrenamiento continuado sobre un checkpoint previo; la model card no especifica el numero de tokens, la composicion del dataset ni si hubo fases de RLHF o DPO. Las variantes de 4B-A0.66B incluyen un snapshot PT (continuacion de preentrenamiento, sin instruction tuning) y un snapshot SFT experimental que, segun el autor, aun no ha completado su etapa de destilacion de profesor. La hoja de ruta menciona tres lineas de experimentacion independientes: SFT para seguimiento de instrucciones y estabilidad multi-turno, QSA para atencion dispersa en contexto largo, y un transformer con bucles que reutiliza capas seleccionadas para aumentar profundidad efectiva sin aumentar parametros.

## Capacidades

- Generacion de texto autoregresiva y completado de texto corto.
- Razonamiento basico derivado del preentrenamiento, sin garantias de calidad por falta de alineacion.
- Capacidad multilingue: no documentada; no se declaran idiomas soportados.
- Tool calling y function calling: no soportado de forma nativa ni documentado.
- Uso como agente o razonamiento multi-paso: no soportado; el modelo base no esta instruction-tuned.
- Modo thinking: no disponible.
- Vision o audio: no disponible.
- Contexto largo: configuracion de 32K posiciones, pero sin validacion publicada mas alla de 2.048 tokens de entrenamiento.

## Casos de uso

- Investigacion en arquitecturas MoE hibridas: el modelo permite estudiar el equilibrio entre capas Gated DeltaNet y atencion densa en un patron 3:1, comparando calidad y coste frente a transformers densos de tamano similar.
- Experimentos de eficiencia en inferencia: con 0,75B activos por token, sirve para medir throughput y consumo de memoria de routing top-2 con experto compartido en GPUs de gama media.
- Completado de texto en dominios acotados: util para tareas de autocompletado sobre corpus especificos tras un ajuste fino, dado que el checkpoint base no sigue instrucciones de forma fiable.
- Base para SFT propio: al ser un checkpoint de preentrenamiento, es un punto de partida razonable para equipos que quieran aplicar su propio dataset de instrucciones y evaluar la estabilidad multi-turno.
- Reproduccion de la hoja de ruta QSA: los investigadores pueden anadir indexadores de atencion dispersa sobre esta base y comparar calidad en contexto largo, velocidad y memoria frente a la atencion densa, tal como propone el autor.
- Pruebas de transformer con bucles: la base permite implementar la reutilizacion de capas seleccionadas y medir si la profundidad efectiva con parametros compartidos aporta ganancia practica.
- Evaluacion de la discrepancia contexto entrenamiento/configuracion: util para estudiar el comportamiento de modelos con 32K posiciones declaradas pero entrenados a 2.048 tokens, un escenario frecuente en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para la variante 1B-A0.75B en BF16: en torno a 2 GB solo para pesos, mas overhead de activaciones, cache KV y buffers de routing; con contexto de 2.048 tokens es viable en GPUs consumer de 8 GB.
- VRAM estimada para las variantes 4B-A0.66B en BF16: aproximadamente 8 GB para pesos, por lo que se recomienda un minimo de 12-16 GB para inferencia comoda.
- GPU recomendadas: RTX 4090 o RTX 3090 para la variante 1B y para las 4B con cuantizacion; A100 40/80 GB o H100 para evaluacion a contexto maximo y para las variantes 4B sin cuantizar.
- Cabe en GPU consumer: si, la variante 1B en GPUs de 8 GB o superior; las variantes 4B requieren al menos 12 GB o cuantizacion.
- Opciones de despliegue: transformers con `subfolder` explicito es la via documentada; vLLM, llama.cpp, Ollama y TGI no estan confirmados para esta arquitectura hibrida con Gated DeltaNet y no se documenta soporte.
- Latencia y throughput: no disponibles. La relacion 1:0,75 entre parametros totales y activos sugiere un coste por token inferior al de un denso de 1B, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Modujo-1B-A0.75B | 1B / ~0,75B | 32K declarados, 2.048 entrenados | No disponible | Pesos BF16 en HF |
| Modujo-4B-A0.66B (PT/SFT) | 4B / ~0,66B | No disponible en la informacion | No disponible | Pesos en subdirectorios, SFT experimental |
| Alternativas MoE de ~1B activos | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de rendimiento ni de especificaciones verificables de modelos comparables en la informacion proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable.

## Limitaciones y advertencias

- Modelo base sin instruction tuning: el seguimiento de instrucciones no es estable y las generaciones largas pueden entrar en bucles de repeticion.
- Discrepancia de contexto: se declaran 32K posiciones pero el entrenamiento uso secuencias de hasta 2.048 tokens; el rendimiento mas alla de ese limite no esta validado.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad frente a alternativas.
- Licencia no declarada: no se puede asumir uso comercial permitido; es necesario contactar con el autor antes de desplegar en produccion.
- Idiomas no documentados: el soporte multilingue es incierto y no debe asumirse.
- Riesgo de alucinacion: inherente a un modelo base sin alineacion; no apto para respuestas factuales sin verificacion.
- Snapshots 4B en estado intermedio: el SFT experimental no ha completado su etapa de destilacion y el PT no esta ajustado a instrucciones.
- Carga incorrecta frecuente: intentar cargar la raiz del repositorio falla por diseno; es obligatorio indicar el subdirectorio.
- Sesgos: no documentados por el autor; se heredan los del corpus de preentrenamiento, no especificado.
- Ecosistema de inferencia limitado: la arquitectura hibrida con Gated DeltaNet puede no estar soportada por vLLM, llama.cpp o TGI en sus versiones actuales.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Modujo-AI/ModujoMoE
- Metadatos de parametros de la variante 1B: https://huggingface.co/Modujo-AI/ModujoMoE/blob/main/pretrain/Modujo-1B-A0.75B/parameter_summary.json
- Subdirectorio del modelo base: https://huggingface.co/Modujo-AI/ModujoMoE/tree/main/pretrain/Modujo-1B-A0.75B
- Subdirectorio PT 4B: https://huggingface.co/Modujo-AI/ModujoMoE/tree/main/pt/Modujo-4B-A0.66B
- Subdirectorio SFT 4B experimental: https://huggingface.co/Modujo-AI/ModujoMoE/tree/main/sft/Modujo-4B-A0.66B
