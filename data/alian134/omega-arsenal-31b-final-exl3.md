# Alian134/Omega-Arsenal-31B-Final-EXL3

## Resumen

Omega-Arsenal-31B-Final-EXL3 es una cuantizacion en formato EXL3 (ExLlamaV3) del modelo ReadyArt/Omega-Arsenal-31B-Final, un modelo afinado para roleplay y narrativa creativa sin alineamiento (unaligned) y con capacidad de vision. La publica el usuario Alian134 con el objetivo explicito de hacer viable un modelo de 31B en GPUs de 16 GB de VRAM mediante cuantizacion agresiva de pesos (2.88 y 2.70 bits por peso), preservando el cabezal de salida en 8 bits y las embeddings de entrada en BF16 sin perdida.

El modelo base se etiqueta como "gemma4", lo que sugiere una arquitectura derivada de la familia Gemma 4 de Google, con torre de vision SigLIP (Gemma4VisionModel). La cuantizacion emplea una receta de calibracion de 360 filas x 8.192 tokens (2.949.120 tokens) mezclando roleplay multiturno, ficcion creativa, fichas de personaje y logica, ademas de un bloqueo global de atencion de 10 capas para proteger las capas mas sensibles a la compresion.

Su relevancia practica es doble: por un lado demuestra que un modelo de ~31B (7.623.913.708 parametros segun metadatos del Hub, cifra que probablemente refleja solo una parte de los pesos) puede ejecutarse integramente en VRAM de 16 GB con contextos de entre 40k y 73k tokens; por otro, documenta con detalle metodologia de evaluacion (KLD de 8 filas, auditorias de haystack largo y roleplay multiturno) poco habitual en cuantizaciones comunitarias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Gemma 4 (etiqueta "gemma4"), con torre de vision SigLIP (Gemma4VisionModel) |
| Parametros totales | 7.623.913.708 segun metadatos del Hub (el nombre indica 31B; la cifra del Hub no cuadra con el tamano nominal) |
| Parametros activos | no disponible |
| Longitud de contexto | Hasta 74.752 tokens (73k) en 2.70bpw con cache 6,4 y techo de 16 GB; 40.960 (40k) en 2.88bpw con escritorio estandar |
| Tipos de cuantizacion | EXL3 a 2.88 bpw (rama main) y 2.70 bpw (rama 2.70bpw); cabezal lm_head en 8 bits; embeddings en BF16 sin perdida; torre de vision a 6.00 bpw |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (EXL3, libreria exllamav3) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base mas alla de la etiqueta "gemma4" y la presencia de una torre de vision SigLIP identificada como Gemma4VisionModel. Se trata, por tanto, de un transformer con atencion por ventanas deslizantes y atencion global (la model card menciona "sliding-window layers" y un "10-Layer Global Attention Lock" aplicado durante la cuantizacion), con soporte multimodal de imagen. No se documentan en la informacion proporcionada el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO.

Lo que si esta documentado con detalle es el proceso de cuantizacion: se parte de ReadyArt/Omega-Arsenal-31B-Final y se aplica EXL3 con escalas de salida (--out_scales), un perfilado de sensibilidad basado en la atribucion de error real de Gemma 4 (min_k = 2.0, head_bits = 8) para que las capas de ventana deslizante menos sensibles absorban mas compresion, y un bloqueo de 10 capas de atencion global que se mantienen a mayor precision. El dataset de calibracion son 360 filas de 8.192 tokens. La torre de vision se cuantiza a 6.00 bpw tras comparar VB4, VB6 y VB8 en similitud coseno y SQNR frente al BF16 original: VB6 alcanza 0.996350 de similitud coseno y 21.34 dB de SQNR, con un equilibrio deliberado entre fidelidad y contexto disponible.

## Capacidades

- Generacion de texto y narrativa creativa: el modelo esta afinado para roleplay, ficcion y fichas de personaje, con etiquetas think para modo de razonamiento (desactivable con enable_thinking: false).
- Vision: procesa imagenes mediante la torre SigLIP cuantizada a 6.00 bpw, con soporte de modo vision en tabbyAPI.
- Razonamiento de multiples pasos: la model card menciona auditorias con pensamiento desactivado y advierte de que la aritmetica mental puede fallar sin un scratchpad.
- Recuperacion en contexto largo: las pruebas de haystack a ~78k tokens con pistas encadenadas y distractores muestran recuperacion limpia de todas las pistas.
- Seguimiento estricto de formato y restricciones: las auditorias incluyen palabras prohibidas y bloqueos de formato negativo que el modelo respeta.
- Conversacion multiturno: probado en un registro de roleplay de 12 turnos y 68.061 tokens.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.

## Casos de uso

- Roleplay y narrativa interactiva de larga duracion: con 40k-73k tokens de contexto en 16 GB de VRAM, el modelo puede mantener personajes coherentes y memoria de eventos a lo largo de sesiones extensas sin salir de la GPU.
- Generacion de ficcion creativa asistida: el calibrado del modelo incluye ficcion creativa y fichas de personaje, lo que lo hace adecuado para redaccion de relatos, dialogos y desarrollo de tramas con consistencia de estilo.
- Analisis de documentos largos con imagenes: el modo vision (hasta ~33k tokens de contexto con vision activa) permite procesar capturas, diagramas o paginas escaneadas junto con texto extenso en una sola pasada.
- Recuperacion de informacion en corpus largos: las pruebas de haystack a ~78k tokens con pistas encadenadas y distractores respaldan su uso para preguntas y respuestas sobre novelas, informes o transcripciones.
- Prototipado en estaciones de trabajo con una sola GPU de 16 GB: investigadores y desarrolladores pueden desplegar un modelo de ~31B con vision y contexto largo en hardware de consumo (RTX 4080, 4090, 4060 Ti 16 GB) mediante tabbyAPI y ExLlamaV3.
- Evaluacion de tecnicas de cuantizacion: la documentacion de KLD, SQNR y auditorias de contexto largo convierte este repositorio en una referencia practica para comparar EXL3 frente a GGUF IQ4_XS en terminos de divergencia y huella de VRAM.
- Asistentes de escritura con restricciones de formato: la adherencia a palabras prohibidas y reglas de formato en las auditorias lo hace util para generar contenido sujeto a guias de estilo estrictas.

## Benchmarks y rendimiento

| Formato / cuantizacion | Bitrate efectivo | Pesos de texto en GPU | KLD de 8 filas (65.528 tokens) | Encaje en 16 GB |
|---|---|---|---|---|
| 2.88bpw (EXL3) | 2.88 bpw | 12,8 GB | 0,365981 | Si (40k-53k de contexto) |
| 2.70bpw (EXL3) | 2.70 bpw | 12,1 GB | 0,414886 | Si (61k-73k de contexto) |
| i1-IQ4_XS (GGUF / Imatrix) | 4,25 bpw | 15,6 GB | 0,423727 | No, excede 16 GB con cache KV |

Resultados adicionales de la torre de vision (similitud coseno y SQNR frente a BF16):

| Bitrate de vision | Similitud coseno | RMSE | SQNR (dB) | Contexto con vision en 16 GB |
|---|---|---|---|---|
| VB4 (4,02 bpw) | 0,952367 | 0,438280 | 10,23 dB | 39.936 (39k) |
| VB6 (6,00 bpw, elegido) | 0,996350 | 0,121885 | 21,34 dB | 34.816 (34k) |
| VB8 (8,00 bpw) | 0,999677 | 0,037616 | 31,55 dB | 29.696 (29k) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 12,1 GB (2.70bpw) o 12,8 GB (2.88bpw) solo para pesos de texto; el total debe caber en 16 GB incluyendo cache KV y buffers.
- GPU recomendadas: cualquier GPU con 16 GB de VRAM (RTX 4060 Ti 16 GB, RTX 4080, RTX 4090, RTX 5070 Ti, A4000). Para contextos maximos se recomienda el techo de 16 GB con minimo de aplicaciones en segundo plano.
- Cabe en GPU de consumo: si, con contextos de 40k-73k tokens segun rama y configuracion de cache.
- Opciones de despliegue: tabbyAPI con ExLlamaV3 (soporte oficial de EXL3); no se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Ajustes documentados: chunk_size 2048 en Windows (WDDM) para evitar fragmentacion del asignador; cache_mode 6,4 preferible a 4,4; vision_offload: false; EXL3_QC_STAGING=0 libera ~4k de contexto adicional a costa de ~20% menos velocidad de prefill.
- Latencia y throughput: no disponible en la informacion proporcionada (solo se menciona la penalizacion relativa del ~20% en prefill con EXL3_QC_STAGING=0).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Omega-Arsenal-31B-Final-EXL3 (2.88bpw) | ~31B (nominal) | 40k-53k en 16 GB | EXL3 | apache-2.0 | KLD 0,365981; 12,8 GB |
| Omega-Arsenal-31B-Final-EXL3 (2.70bpw) | ~31B (nominal) | 61k-73k en 16 GB | EXL3 | apache-2.0 | KLD 0,414886; 12,1 GB |
| i1-IQ4_XS (GGUF del mismo base) | ~31B (nominal) | No cabe en 16 GB con cache KV | GGUF | apache-2.0 (heredada) | KLD 0,423727; 15,6 GB |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Contenido para adultos y sin alineamiento: el modelo esta etiquetado como nsfw y unaligned, con la marca not-for-all-audiences; no es apto para entornos infantiles ni para uso general sin moderacion.
- Riesgo de alucinacion: la model card advierte que con el modo de pensamiento desactivado la aritmetica mental puede fallar sin un scratchpad; en tareas de calculo conviene activar razonamiento o usar herramientas externas.
- Divergencia por cuantizacion: a 2.70bpw el KLD sube a 0,414886 frente a 0,365981 de 2.88bpw; para tareas sensibles a la fidelidad conviene la rama de mayor bitrate.
- Contexto dependiente del hardware: los limites de 40k-73k tokens asumen 16 GB de VRAM con escritorio limpio; en configuraciones con mas aplicaciones abiertas el contexto efectivo se reduce.
- Compatibilidad limitada: el formato EXL3 solo se ejecuta con ExLlamaV3 (tabbyAPI); no es portable a vLLM, llama.cpp u Ollama sin reconvertir a otro formato.
- Idiomas no documentados: no hay informacion sobre cobertura multilingue; el calibrado se centra en texto en ingles (Moby-Dick, Pride and Prejudice como relleno).
- Licencia: apache-2.0 declarada, pero conviene verificar la licencia del modelo base ReadyArt/Omega-Arsenal-31B-Final antes de uso comercial, ya que las obligaciones pueden heredarse.
- Metadatos inconsistentes: la cifra de parametros del Hub (7.623.913.708) no concuerda con el tamano nominal de 31B; conviene tratarla con cautela.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Alian134/Omega-Arsenal-31B-Final-EXL3
- Rama 2.70bpw: https://huggingface.co/Alian134/Omega-Arsenal-31B-Final-EXL3/tree/2.70bpw
- Modelo base: https://huggingface.co/ReadyArt/Omega-Arsenal-31B-Final
- ExLlamaV3: no disponible en la informacion proporcionada
- tabbyAPI: no disponible en la informacion proporcionada
- Paper o blog del modelo base: no disponible en la informacion proporcionada
