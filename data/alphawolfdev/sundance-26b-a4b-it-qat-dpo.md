# alphawolfdev/Sundance-26B-A4B-it-qat-DPO

## Resumen

Sundance-26B-A4B-it-qat-DPO es un modelo de generacion de texto orientado a escritura creativa y roleplay, publicado por el usuario alphawolfdev el 18 de diciembre de 2026. Se trata de un ajuste fino (fine-tuning con DPO) sobre el modelo base `alphawolfdev/gemma-4-26B-A4B-it-qat-q4_0-unquantized-uncensored-heretic-v2`, a su vez derivado de la familia Gemma 4 en su variante 26B-A4B con cuantizacion consciente del entrenamiento (QAT). El modelo esta especializado en narrativa ambientada en el siglo XIX y en entornos de frontera (lejano oeste), con capacidad bilingue en ingles y espanol.

La relevancia de esta ficha radica en que combina tres corpus literarios de 4.000 muestras cada uno (Timberline, Penny y Nifty) para construir una voz narrativa de epoca, manteniendo el razonamiento en cadena (chain of thought) del modelo base y una orientacion explicita a contenido para adultos sin filtros de rechazo. El repositorio ocupa 103,3 GB y esta almacenado en formato safetensors; el autor distribuye versiones GGUF compactas en repositorios separados.

Por su enfoque, no es un modelo de proposito general: es una herramienta de generacion literaria y roleplay conversacional, con licencia no disponible en los metadatos y restricciones de edad explicitas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4, variante A4B; no se detalla si es MoE o densa) |
| Parametros totales | 26B (segun el identificador del modelo; no verificado en la informacion disponible) |
| Parametros activos | A4B sugiere 4B activos, aunque no se confirma en la model card |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | QAT (q4_0) en el modelo base; GGUF Q4_0 y Q4_0-Q8_0 en el repositorio compacto |
| Idiomas soportados | Ingles y espanol |
| Licencia | No disponible |
| Formato de pesos | Safetensors (repositorio principal); GGUF (repositorio compacto) |

## Arquitectura y entrenamiento

El modelo parte de `gemma-4-26B-A4B-it-qat-q4_0-unquantized-uncensored-heretic-v2`, una variante de la familia Gemma 4 de 26.000 millones de parametros con cuantizacion consciente del entrenamiento a q4_0. El sufijo A4B apunta a un diseno con aproximadamente 4.000 millones de parametros activos por token, aunque la model card no detalla la arquitectura interna ni confirma si se trata de un modelo MoE o denso con otra estrategia.

Sobre esa base se aplica un ajuste fino con DPO utilizando tres colecciones literarias de 4.000 muestras cada una: Timberline (libros de frontera del siglo XIX en ingles y espanol), Penny (el *Irish Penny Journal* del siglo XIX) y Nifty (literatura para adultos en ingles y espanol). El resultado conserva la capacidad de razonamiento en cadena del modelo base, que el autor describe como util para planificar motivaciones de personajes y mantener consistencia narrativa antes de emitir la respuesta final. No se especifica el numero total de tokens de entrenamiento ni si hubo RLHF adicional.

## Capacidades

- Generacion de narrativa literaria con voz de epoca del siglo XIX, especialmente ambientada en la frontera estadounidense.
- Roleplay conversacional con personajes, con soporte para mantener motivaciones y detalles de escena mediante razonamiento en cadena (etiquetas think).
- Escritura bilingue en ingles y espanol, con dialogo y narracion naturales en ambos idiomas.
- Produccion de generos variados: misterio, drama gotico, aventura, romance, ficcion contemporanea y especulativa.
- Contenido para adultos sin rechazos rigidos, gracias al componente de literatura adulta del dataset.
- Generacion de documentos diegeticos: cartas, entradas de diario y descripciones de epoca.
- No se menciona soporte de tool calling, function calling, vision, audio ni capacidad de agentes.

## Casos de uso

- Roleplay de mesa o foros de escritura: el modelo mantiene la voz de personajes de epoca a lo largo de conversaciones multi-turno, planificando motivaciones con su razonamiento en cadena antes de responder.
- Generacion de ficcion historica: novelas, relatos cortos o guiones ambientados en el siglo XIX, aprovechando el corpus de frontera y el *Irish Penny Journal* para el registro linguistico.
- Creacion de contenido para juegos de rol de texto: NPCs con dialogos de epoca, descripciones de tabernas, campamentos mineros y pueblos fronterizos.
- Escritura creativa adulta: autores que necesitan generar escenas romanticas o de conflicto sin filtros de rechazo, en un contexto de ficcion controlado.
- Localizacion y adaptacion bilingue: generacion de la misma escena en ingles y espanol para proyectos editoriales o audiovisuales con doble idioma.
- Documentos diegeticos para mundos de ficcion: cartas, diarios y articulos periodisticos del siglo XIX para ambientar novelas o videojuegos.
- Asistente de continuacion narrativa: dado un fragmento de texto, el modelo prolonga la historia manteniendo el estilo y los detalles previos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el autor indica que las versiones GGUF Q4_0 (~14,4 GB) y Q4_0-Q8_0 (~15,4 GB) caben en GPUs de 16 GB.
- En GPUs de 16 GB, el autor recomienda `--n-cpu-moe 3` o `4` en `llama-server`/`llama.cpp` para reservar 1,2-1,6 GB de VRAM libre para contextos largos y conversaciones multi-turno.
- GPU recomendadas: no se especifican modelos concretos; por tamano de pesos, encaja en GPUs consumer de 16 GB o superior (por ejemplo, RTX 4080/4090), y en GPUs profesionales como A100 o H100 sin problemas de memoria.
- Opciones de despliegue: `llama.cpp` y `llama-server` estan documentados por el autor; vLLM, Ollama y TGI no se mencionan en la informacion disponible.
- Latencia y throughput estimados: no disponibles.
- El repositorio principal en safetensors ocupa 103,3 GB, por lo que su carga completa requiere hardware de mayor capacidad; las versiones GGUF son la opcion practica para equipos de 16 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Sundance-26B-A4B-it-qat-DPO | 26B (A4B) | No disponible | No disponible | Safetensors y GGUF en HF |
| Gemma 4 26B A4B it qat (base) | 26B (A4B) | No disponible | No disponible | HF |
| Gemma 4 26B A4B it qat uncensored heretic v2 | 26B (A4B) | No disponible | No disponible | HF |

No se dispone de informacion sobre modelos comparables de la misma categoria (roleplay literario en espanol e ingles) en los datos proporcionados; la comparativa se limita a la cadena de modelos base sobre los que se construye este ajuste.

## Limitaciones y advertencias

- El modelo esta orientado a contenido para adultos (18+) y fue entrenado parcialmente con literatura adulta; no es adecuado para entornos sin control de audiencia.
- Riesgo de alucinacion en hechos historicos: la voz de epoca no garantiza precision factual.
- La licencia no esta disponible, lo que impide confirmar si se permite uso comercial; cualquier uso en produccion debe verificarse con el autor.
- No se especifica la longitud de contexto soportada, lo que limita la planificacion de aplicaciones con ventanas largas.
- El tamano de parametros (26B) aparece en el identificador y en la etiqueta del modelo base, pero el recuento no esta verificado en la informacion disponible.
- La especializacion literaria puede reducir el rendimiento en tareas tecnicas, de codigo o de razonamiento matematico frente a modelos generalistas.
- El autor recomienda desactivar DRY sampling (valor 0) cuando el razonamiento en cadena esta activo, ya que puede penalizar la respuesta final.
- El repositorio principal ocupa 103,3 GB, lo que requiere almacenamiento y hardware considerables si se usa en safetensors.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphawolfdev/Sundance-26B-A4B-it-qat-DPO
- Version completa: https://huggingface.co/alphawolfdev/Sundance-26B-A4B-it-qat-DPO-DPO
- Version compacta GGUF: https://huggingface.co/alphawolfdev/Sundance-26B-A4B-it-qat-DPO-DPO-DPO-GGUF
- Modelo base: https://huggingface.co/alphawolfdev/gemma-4-26B-A4B-it-qat-q4_0-unquantized-uncensored-heretic-v2
