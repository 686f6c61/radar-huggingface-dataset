# alphawolfdev/Sundance-E2B-it-qat-DPO

## Resumen

Sundance-E2B-it-qat-DPO es un ajuste fino de tipo DPO orientado a escritura creativa y roleplay, publicado por el usuario alphawolfdev sobre la base `Huihui-gemma-4-E2B-it-qat-q4_0-unquantized-abliterated-GGUF`, que a su vez deriva de una variante Gemma 4 E2B con cuantizacion QAT (quantization-aware training) y ablation de los mecanismos de rechazo. El modelo esta especializado en narrativa ambientada en el siglo XIX, con especial enfasis en escenarios fronterizos del Viejo Oeste, y conserva capacidad de razonamiento paso a paso (chain of thought) para planificar motivaciones de personajes y mantener coherencia narrativa.

El autor lo construyo mezclando tres colecciones literarias de 4.000 muestras cada una: Timberline (libros fronterizos del siglo XIX en ingles y castellano), Penny (articulos del Irish Penny Journal del siglo XIX) y Nifty (literatura adulta en ambos idiomas). El resultado es un modelo bilingue ingles-castellano con voz de epoca, orientado a narracion madura sin rechazos rigidos y con un peso de 4.628.569.379 parametros registrado en los metadatos del Hub y un repositorio de 9,3 GB.

Su relevancia practica radica en que demuestra un caso de personalizacion de un modelo Gemma 4 pequeno mediante DPO sobre corpus literarios especializados, con versiones GGUF listas para ejecucion local en GPUs de consumo de 8 GB o mas. No obstante, la informacion publicada es escasa: no se detallan parametros activos, longitud de contexto, licencia, benchmarks ni pipeline de despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Gemma 4 (familia `gemma4_text`) segun los tags del repositorio; detalles internos no disponibles |
| Parametros totales | 4.628.569.379 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_0 y Q4_0/Q8_0 en las versiones GGUF publicadas; pesos en safetensors sin cuantizar en el repositorio principal |
| Idiomas soportados | Ingles y castellano |
| Licencia | no disponible |
| Formato de pesos | safetensors; versiones GGUF (`.gguf`) disponibles en repositorios enlazados |

## Arquitectura y entrenamiento

El modelo se presenta como un ajuste fino y alineado (DPO) sobre `Huihui-gemma-4-E2B-it-qat-q4_0-unquantized-abliterated-GGUF`, una variante de Gemma 4 E2B con cuantizacion consciente del entrenamiento y ablation de los gradientes que inducen rechazo. El sufijo DPO indica optimizacion directa de preferencias, presumiblemente orientada a favorecer prosa literaria, voz de personaje y tolerancia a temas adultos, aunque el autor no detalla hiperparametros, numero de pasos ni datos de preferencia.

El entrenamiento de estilo se realizo combinando tres conjuntos de 4.000 muestras: Timberline (libros fronterizos del siglo XIX en ingles y castellano), Penny (Irish Penny Journal del siglo XIX) y Nifty (literatura adulta en ingles y castellano). El autor indica que el modelo conserva la capacidad de chain of thought: mantiene etiquetas think para razonar sobre motivaciones y continuidad escenica antes de escribir la respuesta final. Recomienda desactivar DRY sampling (valor 0) cuando el modo de razonamiento este activo, para evitar penalizar frases reutilizadas entre el razonamiento y la respuesta. Los parametros de muestreo sugeridos son `temp 1.0`, `top-k 64`, `top-p 0.95`, `min-p 0.05`, `repeat-penalty 1.05` y `repeat-last-n 64`.

## Capacidades

- Generacion de texto narrativo con voz de epoca del siglo XIX, especialmente en ambientaciones fronterizas, salones, campamentos mineros y parlamentos victorianos.
- Roleplay orientado a personaje, con dialogo caracterizado, cartas, entradas de diario y descripcion prosodica de epoca.
- Razonamiento paso a paso (chain of thought con etiquetas think) para planificar motivaciones, seguir detalles de escena y mantener consistencia narrativa.
- Narrativa bilingue en ingles y castellano, con cambio natural de idioma entre dialogo y narracion.
- Temas maduros y conflicto explicito sin rechazos rigidos, orientado a literatura para adultos.
- Adaptacion a otros generos narrativos (misterio, drama gotico, aventura, romance, ficcion contemporanea o especulativa) segun la model card del autor.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y multi-step reasoning: no disponible mas alla de la cadena de pensamiento mencionada.
- Capacidades de vision, audio u otras modalidades: no disponible.

## Casos de uso

- Escritura creativa asistida de novelas historicas: el modelo genera pasajes con voz de epoca del siglo XIX (dialogue, cartas, diarios) y puede mantener consistencia de personaje a lo largo de capitulos gracias a su razonamiento interno sobre motivaciones y detalles de escena.
- Roleplay narrativo para juegos de mesa o ficcion interactiva: con un system prompt que fije un personaje y una ambientacion de la frontera o de la epoca victoriana, el modelo responde en personaje con prosa de epoca y tolerancia a conflictos duros.
- Generacion de contenido literario bilingue para publicacion multilingue: el mismo prompt puede producir versiones en ingles y castellano con registro sostenido, lo que simplifica la localizacion de relatos y guiones.
- Prototipado local de experiencias narrativas: las versiones GGUF Q4_0 y Q4_0/Q8_0 permiten ejecutar el modelo en GPUs de consumo de 8 GB o mas mediante llama.cpp u Ollama, apto para demos, talleres y pruebas sin servidor.
- Creacion de personajes y guiones para juegos de rol de mesa: el modelo produce trasfondos, biografias y fichas con voz consistente para ambientaciones del siglo XIX, aprovechando su capacidad de adaptarse a generos como misterio, drama gotico o aventura.
- Generacion de material de escritura para adultos bajo editorial: la ausencia de rechazos rigidos y el entrenamiento con literatura adulta permiten redactar romance y conflicto explicito con una voz menos aseptica que la de modelos alineados de forma estricta; el autor advierte que el contenido es para mayores de 18 años.
- Experimentos academicos sobre ajuste fino con DPO: el repositorio sirve como ejemplo reproducible de personalizacion de un Gemma 4 E2B con cuantizacion consciente del entrenamiento y corpus literarios, aunque el autor no publica el codigo de entrenamiento ni los datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no aporta cifras de MMLU, HumanEval, GSM8K ni evaluaciones comparativas con otros modelos.

## Requisitos de hardware

- VRAM estimada: el autor indica que el modelo cabe en GPUs de consumo de 8 GB o mas en cuantizacion Q4_0 o Q4_0/Q8_0, y requiere 12-16 GB o mas en BF16.
- GPU recomendadas: no se especifican modelos concretos; por tamano, encaja en RTX 3060 12 GB, RTX 4070, RTX 4090, A100 y H100, con margen creciente segun precision.
- GPU de consumo: si, segun la model card cabe en GPUs consumer de 8 GB o mas en Q4_0 / Q4_0-Q8_0.
- Opciones de despliegue: llama.cpp u Ollama mediante los GGUF publicados; no se documenta soporte de vLLM, TGI, transformers o TensorRT-LLM.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sundance-E2B-it-qat-DPO | 4.628.569.379 (total) | no disponible | Sin benchmarks publicados | no disponible | Hugging Face, safetensors y GGUF |
| Huihui-gemma-4-E2B-it-qat-q4_0-unquantized-abliterated-GGUF (base) | Familia Gemma 4 E2B (tamano exacto no disponible) | no disponible | Sin benchmarks publicados | no disponible | Hugging Face, GGUF |
| Modelos de roleplay de la familia Gemma 2 / Gemma 3 de ~2B-4B afinados por la comunidad | no disponible | no disponible | no disponible | Segun la familia base (Gemma Terms probablemente) | Hugging Face |

La comparativa cuantitativa con alternativas concretas no esta disponible: el autor no publica evaluaciones ni se han podido identificar desde la informacion proporcionada modelos directamente comparables en tarea, tamano e idiomas.

## Limitaciones y advertencias

- La licencia no esta declarada en el repositorio ni en la model card; cualquier uso comercial queda sujeto a los terminos del modelo base (familia Gemma de Google, probablemente Gemma Terms of Use), que el autor no ha detallado. Debe verificarse antes de produccion.
- El modelo se entreno parcialmente con literatura adulta explicitamente marcada como NSFW; no es apto para menores ni para desplegar sin filtrado en entornos publicos.
- La ablation de los mecanismos de rechazo (variante "abliterated") incrementa la probabilidad de respuestas a contenidos delicados; conviene una capa de moderacion externa si se expone al publico.
- Existe riesgo normal de alucinacion: la model card no reporta evaluaciones de factualidad y el entrenamiento se centra en estilo literario, no en precision factual.
- El soporte declarado se limita a ingles y castellano; el comportamiento en otros idiomas no esta documentado.
- La longitud de contexto no se indica; el autor advierte que el modo de chain of thought puede consumir parte del contexto y recomienda desactivar DRY sampling para evitar penalizaciones.
- El modelo es un ajuste fino de la comunidad, sin evaluaciones publicadas de MMLU, HumanEval o GSM8K; no hay evidencia cuantitativa de su rendimiento en tareas no literarias.
- El repositorio registra 0 descargas y 0 likes en el momento de redactar esta ficha, y fue publicado el mismo dia de su creacion, por lo que no existe validacion externa ni pruebas independientes.
- El modelo hereda cualquier sesgo de su base Gemma 4 E2B y del corpus de entrenamiento, que incluye literature victoriana y textos de la frontera con carga de epoca; es esperable sesgo historico en representaciones de genero, raza o violencia.

## Enlaces

- Repositorio principal en Hugging Face: https://huggingface.co/alphawolfdev/Sundance-E2B-it-qat-DPO
- Modelo base: https://huggingface.co/alphawolfdev/Huihui-gemma-4-E2B-it-qat-q4_0-unquantized-abliterated-GGUF
- Version "full" (segunda iteracion DPO, segun la model card): https://huggingface.co/alphawolfdev/Sundance-E2B-it-qat-DPO-DPO
- Versiones GGUF listas para ejecutar: https://huggingface.co/alphawolfdev/Sundance-E2B-it-qat-DPO-DPO-DPO-GGUF
- Paper, blog o demo del autor: no disponibles en la informacion proporcionada.
