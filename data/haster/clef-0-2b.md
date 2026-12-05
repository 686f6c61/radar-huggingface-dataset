# haster/Clef-0.2B

## Resumen

Fermata-0.2B-v1 (anteriormente `haster/Clef-0.2B`) es un modelo de lenguaje decoder-only de aproximadamente 0,2 mil millones de parametros, desarrollado por el usuario `haster`, especializado en generacion de musica simbolica en formato MusicXML y MIDI. A diferencia de los modelos de audio generativo, opera directamente sobre la notacion musical: dado un encabezado de condicionamiento (genero, ensemble, tempo, tonalidad, compas y plan de instrumentos), produce una partitura multi-pista coherente.

El modelo se entrena desde cero sobre partituras simbolicas y posteriormente se ajusta por instrucciones para tres tareas: GENERATE (composicion completa), CONTINUE (extension de un prefijo) e INFILL (relleno de compases enmascarados). Su arquitectura es un transformer estandar con RoPE, RMSNorm, SwiGLU y atencion GQA, con 17 capas, dimension 1024 y 4096 tokens de contexto maximo.

Su relevancia radica en que aborda un nicho poco cubierto: la generacion musical simbolica controlable y multi-instrumento con licencia Apache 2.0, un tamano que cabe en GPU de consumo y un tokenizador especifico (REMI+ bar-major) disenado para que las voces empiecen y terminen juntas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con RoPE, RMSNorm, SwiGLU y GQA |
| Parametros totales | 201.398.272 (~0,2B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 tokens (entrenado con ventanas de 2048) |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | no disponible (modelo de musica simbolica, no de lenguaje natural) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en layout Llama (`LlamaForCausalLM`), bf16 |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 17 capas con `d_model` = 1024, 16 cabezas de consulta y 4 cabezas KV (GQA), FFN de 2816 y normalizacion RMSNorm. Usa RoPE para posiciones y SwiGLU como activacion. El tokenizador es propio: REMI+ bar-major con vocabulario de 9507 tokens y 24 TPQN (ticks por negra), donde las pistas se intercalan compas a compas para que todos los instrumentos avancen simultaneamente, lo que da al modelo una nocion explicita de simultaneidad y favorece la terminacion conjunta de las voces.

El preentrenamiento se realizo desde cero durante 3 epocas (13.821 pasos), con batch global de 256, en fp8 con `torchao` y `torch.compile`. El corpus consta de aproximadamente 1,18 millones de ventanas bar-major construidas a partir de fuentes publicas, con aumento de datos por transposicion x12. El ajuste por instrucciones (el checkpoint publicado) mezcla las tareas GENERATE, CONTINUE e INFILL con curacion tonal (in-key >= 0,88) y un conjunto de replay para limitar el olvido catastrofico: 760 pasos (2 epocas), mejor perdida de validacion 0,3088 en el paso 299. El entrenamiento se ejecuto en una unica RTX PRO 6000 Blackwell (96 GB) a ~80k tok/s durante unos 45 minutos. Los pesos se publican en bf16 y se verifico numericamente que el layout Llama reproduce token a token la decodificacion greedy del checkpoint nativo.

## Capacidades

- Generacion de partituras simbolicas multi-pista en MusicXML y MIDI a partir de un encabezado de condicionamiento.
- Control explicito de genero (9 categorias: classical, popular, jazz, folk, electronic, soundtrack, world, religious, unknown).
- Control de ensemble (7 categorias: solo, duo, band, chamber, orchestral, choir, other).
- Seleccion de instrumentos mediante programas General MIDI (`<TRACK_n>`, n = 0-127) y pista de percusion (`<DRUM_TRACK>`).
- Control de tonalidad con armadura de -7 a +7 sostenidos/bemoles y 7 modos (major, minor, dorian, phrygian, lydian, mixolydian, none).
- Control de tempo (BPM entero de 5 a 999) y compas (por ejemplo 4/4, 3/4, 6/8).
- Tarea CONTINUE: extension de un prefijo musical dado.
- Tarea INFILL: relleno de compases enmascarados dentro de una pieza existente.
- Codificacion de percusion con el numero real de percusion General MIDI, con renderizado directo de bombo, caja y charles sin remapeo.
- Preservacion de velocidad de nota y dinamicas.
- No soporta tool calling, function calling ni razonamiento multi-paso en el sentido de los LLM de texto; es un modelo de dominio especifico.

## Casos de uso

- Composicion asistida por bloques: un compositor define tonalidad, tempo y plan de instrumentos, y el modelo genera compases iniciales que sirven como borrador para refinar manualmente en un editor de partituras.
- Relleno de huecos en arreglos existentes: mediante INFILL, se enmascaran compases concretos de una pieza y el modelo propone material coherente con la armonia y el compas condicionados, util para completar secciones inacabadas.
- Extension de piezas mas alla de la ventana de contexto: con CONTINUE y encadenamiento de ventanas (como en las muestras promocionales de ~3 minutos), se pueden alargar bocetos cortos hasta duraciones mayores.
- Generacion de acompanamientos para practica: se condiciona un ensemble tipo band o chamber con un instrumento solista y el modelo produce las pistas de acompanamiento en MIDI, que luego se renderizan con cualquier SoundFont GM.
- Prototipado rapido de bandas sonoras: con el genero `soundtrack` y un ensemble orquestal se obtienen esbozos orquestales en MusicXML que se importan directamente en DAW o software de notacion.
- Generacion de material de percusion realista: al codificar los drums como voces GM reales, la salida se reproduce correctamente en cualquier sintetizador GM, util para bibliotecas de loops o demos.
- Investigacion en generacion musical simbolica: modelo pequeno (0,2B), licencia Apache 2.0 y pesos en formato Llama, lo que facilita reproducir experimentos, hacer fine-tuning y comparar tokenizadores bar-major frente a enfoques track-major.

## Benchmarks y rendimiento

Metricas automaticas sobre prompts de generacion reservados (2 semillas). Los valores de partituras humanas son solo una referencia aproximada.

| Metrica | Fermata-0.2B-v1 | Partituras reales (ref.) |
|---|---:|---:|
| Ratio in-key (mayor mejor) | 0,81 | ~0,96 |
| Disonancia (menor mejor) | 0,29 | ~0,15 |
| Dispersion de co-terminacion (menor mejor) | 0,14 | no disponible |
| Muerte temprana de voces (menor mejor) | 0,10 | no disponible |

Exito de tarea (el modelo emite al menos un compas valido nuevo):

| Tarea | Exito |
|---|---:|
| CONTINUE | 12/12 |
| INFILL | 12/12 |

No se han publicado resultados de benchmarks estandar de LLM (MMLU, HumanEval, GSM8K) en la informacion disponible; no aplican a un modelo de musica simbolica.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 0,4-0,5 GB solo para pesos; con cache KV para 4096 tokens y overhead de runtime, el consumo realista ronda 1-2 GB.
- Cabe holgadamente en cualquier GPU de consumo: RTX 3060 12 GB, RTX 4060 8 GB, RTX 4090, e incluso GPUs con 4-6 GB.
- GPU profesionales (A100, H100, RTX PRO 6000) no son necesarias para inferencia; solo se usaron para el entrenamiento.
- Despliegue: compatible con `transformers` y `vLLM` gracias al layout `LlamaForCausalLM`, pero el tokenizador es personalizado (REMI+ bar-major en `tokenizer/`), no es `AutoTokenizer`, por lo que la codificacion/decodificacion a MusicXML/MIDI requiere el pipeline del proyecto.
- No se documentan opciones GGUF ni llama.cpp/Ollama en la informacion disponible.
- Throughput de entrenamiento: ~80k tok/s en una RTX PRO 6000 Blackwell (96 GB). No se publican cifras de latencia o throughput de inferencia.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. Existen otros sistemas de generacion musical simbolica (por ejemplo, Music Transformer, MuseNet o modelos basados en REMI), pero no se han facilitado sus especificaciones ni resultados en esta ficha, por lo que no se ofrece una comparacion numerica.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Fermata-0.2B-v1 | ~0,2B | 4096 tokens | Apache 2.0 | Hugging Face (`haster/Clef-0.2B`) |
| Alternativas | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Calidad armonica por debajo de partituras humanas: ratio in-key de 0,81 frente a ~0,96 de referencia y disonancia de 0,29 frente a ~0,15.
- Riesgo de errores estructurales en la salida: el modelo puede producir compases invalidos o terminaciones abruptas, aunque las tareas CONTINUE e INFILL tuvieron exito 12/12 en la evaluacion.
- Contexto limitado a 4096 tokens; las piezas largas requieren encadenamiento CONTINUE, lo que puede introducir costuras o inconsistencias.
- Tokenizador no estandar: no funciona con `AutoTokenizer`; integrarlo en pipelines existentes exige usar el codigo del proyecto.
- Etiquetas de genero y ensemble deliberadamente gruesas (`unknown` y `other` son validas y frecuentes), lo que limita el control fino de estilo.
- No es un modelo de lenguaje natural: no soporta tool calling, agentes ni razonamiento textual, y no se declaran idiomas soportados.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre la originalidad de las piezas generadas ni sobre posibles similitudes con el corpus de entrenamiento.
- El modelo fue renombrado de `Clef-0.2B` a `Fermata-0.2B-v1`; la URL antigua redirige. No guarda relacion con los modelos de decision Clef de Cloudflare.
- Esta previsto un sucesor con nuevo tokenizador y arquitectura hibrida GDN bajo el nombre Fermata; este checkpoint quedara obsoleto.

## Enlaces

- Hugging Face: https://huggingface.co/haster/Clef-0.2B
- Muestras promocionales: `samples/promo_rock.mid` y `samples/promo_piano_concerto.mid` dentro del repositorio
- Tokenizador: carpeta `tokenizer/` del repositorio
- No se han encontrado en la busqueda web papers, blogs, repositorios adicionales ni demos mas alla de la model card y el repositorio de Hugging Face.
