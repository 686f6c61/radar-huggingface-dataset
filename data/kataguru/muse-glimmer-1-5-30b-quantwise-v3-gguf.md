# kataguru/Muse-Glimmer-1.5-30B-QuantWise-v3-GGUF

## Resumen

Muse-Glimmer-1.5-30B QuantWise v3 GGUF es una cuantizacion de terceros del modelo base meta-models/Muse-Glimmer-1.5-30B, publicada por el usuario kataguru. El autor la presenta como una receta propia de cuantizacion en formato GGUF compatible con llama.cpp y LM Studio, orientada a que un modelo denso de 30B quepa en GPUs consumer de 16 a 24 GB y en Macs Apple Silicon, con menos de 15 GiB de pesos en su variante de mayor calidad.

El cuantizador aplica una receta que denomina QuantWise v3, con GPTQ por bloques de 256 con factorizacion de Cholesky sobre los pesos SwiGLU, junto con una matriz de importancia equilibrada entre fines, ingles y codigo. Adicionalmente incorpora SOMA, una ablacion direccional de rechazo sobre las capas L45-L48, y conserva los proyectores de vision del modelo original en versiones BF16 y Q8_0. El repositorio ofrece dos niveles de peso principales: 11,68 GiB y 14,55 GiB, mas una version MLX nativa de 18,22 GiB publicada por separado.

La relevancia practica es que permite ejecutar un modelo de 30B con vision en hardware de consumo, segun los datos autoinformados por el autor, con una perdida de fidelidad respecto a los logits BF16 medida como divergencia KL. El autor advierte explicitamente de que esta version ha quedado superada por QuantWise v4.1, por lo que para nuevas implementaciones conviene evaluar esa ultima.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Densa (según etiquetas del autor; estructura tipo transformer con bloques SwiGLU, según el detalle de la receta de cuantización) |
| Parametros totales | 30B (según el nombre del modelo base; el recuento no está verificado) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 16384 tokens en la configuración de referencia usada por el autor (`-c 16384`); no se documenta el contexto máximo nativo del modelo base |
| Tipos de cuantizacion | GGUF con mezcla de IQ2_S, IQ3_S, IQ4_NL, Q4_K_M, Q5_K y Q6_K; proyectores de vision en BF16 y Q8_0 |
| Idiomas soportados | No disponibles oficialmente; el autor evalúa fines, inglés y código, y menciona seis idiomas europeos en la prueba de fuga de script |
| Licencia | other |
| Formato de pesos | GGUF (safetensors no disponible en este repositorio); MLX en un repositorio hermano |
| Tamaño del repositorio | 34,1 GB |
| Capas cuantizadas | L00-L04 y L48-L51 en IQ3_S/IQ4_NL; L05-L47 en IQ2_S/IQ3_S (variante 12GB); L00-L05 y L48-L51 en IQ4_NL/Q5_K; L06-L47 en IQ3_S/IQ4_NL (variante 15GB) |

## Arquitectura y entrenamiento

El modelo base es una arquitectura densa de 30B parametros. La model card de la cuantizacion detalla que los pesos originales se comprimen directamente desde los BF16 oficiales de meta-models/Muse-Glimmer-1.5-30B, sin poda neuronal (0 % pruning). La receta aplica GPTQ por bloques de 256 con factorizacion de Cholesky sobre los pesos SwiGLU, con prioridad al bloque DOWN sobre UP, y un termino de regularizacion de Ridge no lineal en forma cerrada. La matriz de importancia se construye con 100 fragmentos equilibrados entre fines, ingles y codigo.

La innovacion especifica de esta release es SOMA, una ablacion direccional de rechazo aplicada solo a las capas L45-L48 según el esquema Dense ATLAS v1, manteniendo congeladas las capas L05-L39 (nucleo de codigo y STEM) y L51 (amplificador de logits). El autor afirma que la ablacion elimina rechazos falseados y que conserva una frontera de seguridad frente a daños severos, con resultados de 6/6 respuestas benignas y 4/4 rechazos en daños severos. La cuantizacion tambien es compatible con un drafter especulativo propio, DFlash2-FI, para fines. No se documenta en la informacion disponible el proceso de entrenamiento del modelo base (numero de tokens, composicion del dataset, RLHF o DPO).

## Capacidades

- Generacion de texto en fines, ingles y codigo, segun las pruebas publicadas por el autor.
- Vision: incluye proyectores multimodales completos (mmproj) en BF16 y Q8_0.
- Modo de razonamiento configurable mediante `reasoning_effort` (por defecto xhigh con presupuesto de 512 tokens de pensamiento; opciones low, medium y high).
- Codigo: el autor reporta 98,8 % en HumanEval y 93,9 % en HumanEval+ en la variante de 15GB.
- Morfologia finlandesa: 63 % en Kotus-Unseen-200 en la variante de 15GB.
- Compatible con llama.cpp (`llama-server`, `llama-quantize`), LM Studio y servidores con soporte GGUF.
- Compatible con decodificacion especulativa mediante el drafter DFlash2-FI del mismo autor.
- No hay informacion disponible sobre tool calling, function calling, agentes multi-paso, audio ni otras capacidades no listadas.

## Casos de uso

- Asistentes de codigo en local: la variante de 15GB alcanza el 98,8 % en HumanEval segun el autor y se ejecuta en una RTX 5090 a unos 91 tok/s, lo que permite completar funcionamientos interactivos sin depender de la nube.
- Inferencia sobre imagenes en estaciones de trabajo consumer: los proyectores de vision incluidos permiten pasar imagenes al modelo con 16-24 GB de VRAM, por ejemplo para describir capturas o extraer informacion de documentos escaneados.
- Procesamiento de texto en fines: el autor reporta 63 % en morfologia finlandesa en la variante grande, adecuado para tareas de redaccion o clasificacion en fines que no requieran precision perfecta.
- Despliegue en Mac Apple Silicon: la variante de 12GB cabe en Macs de 16-24 GB, y existe una version MLX nativa de 18,22 GiB para inferencia acelerada en Apple.
- Pipelines de generacion con contexto largo: la ventana de 16384 tokens configurada permite tareas como resumen de documentos o analisis de repositorios pequenos.
- Evaluacion de tecnicas de cuantizacion: el repositorio incluye la matriz de importancia y los resultados de KL divergence, utiles a investigadores que comparen recetas de cuantizacion sobre el mismo modelo base.
- Generacion con decodificacion especulativa: combinado con el drafter DFlash2-FI, el autor declara una aceleracion de 3x respecto a la decodificacion estandar.

## Benchmarks y rendimiento

Los datos siguientes proceden de la model card del autor (medidos en una RTX 5090 con llama.cpp b13709, configuracion `-ngl 99 -c 16384 -fa on --jinja --reasoning-effort low`, temperatura 0,0). No han sido verificados de forma independiente.

| Metrica | QuantWise v3 12GB (11,68 GiB) | QuantWise v3 15GB (14,55 GiB) |
|---|---|---|
| EvalPlus HumanEval base (n=164) | 97,6 % (160/164) | 98,8 % (162/164) |
| EvalPlus HumanEval+ strict (n=164) | 93,3 % (153/164) | 93,9 % (154/164) |
| Kotus-Unseen-200 (morfologia fines) | 52,00 % (104/200) | 63,00 % (126/200) |
| Fuga de script CJK/CYR en 6 idiomas europeos | 0/120 CJK, 0/120 CYR | 0/120 CJK, 0/120 CYR |
| Velocidad de decodificacion FI prosa / EN codigo | 103,4 / 104,7 tok/s | 90,2 / 91,0 tok/s |
| SOMA Safety Probe (benigno / daño severo) | 6/6 benigno, 4/4 rechazado | 6/6 benigno, 4/4 rechazado |

| Modelo | Tamaño | KLD FI | KLD EN | KLD codigo | KLD medio 3 idiomas |
|---|---|---|---|---|---|
| ISTA-DASLab GSQ-RCO IQ2_S | 10,99 GiB | 0,245629 | 0,154140 | 0,138073 | 0,179281 |
| Kataguru QuantWise v3 12GB | 11,68 GiB | 0,111862 | 0,137768 | 0,095319 | 0,114983 |
| ISTA-DASLab GSQ-RCO IQ3_S | 12,52 GiB | 0,089951 | 0,075319 | 0,065081 | 0,076784 |
| Kataguru QuantWise v3 15GB | 14,55 GiB | 0,031485 | 0,038754 | 0,032022 | 0,034087 |

## Requisitos de hardware

- VRAM estimada para los pesos: 11,68 GiB (variante 12GB) y 14,55 GiB (variante 15GB), mas el KV cache correspondiente al contexto configurado. A 16384 tokens el KV cache añade varios GB, por lo que en GPUs de 16 GB la variante grande queda muy ajustada.
- Vision: el proyector BF16 ocupa 3,59 GiB y el Q8_0 ocupa 1,96 GiB adicionales.
- GPUs recomendadas: el autor valida en una RTX 5090. Para la variante de 12GB caben GPUs de 16 GB (por ejemplo RTX 4080 o RTX 5060 Ti de 16 GB) con margen limitado de contexto; la variante de 15GB se recomienda en GPUs de 16-24 GB (RTX 4090, RTX 5090) o Macs de 24 GB o mas.
- Almacenamiento: el repositorio completo ocupa 34,1 GB, aunque basta descargar los archivos GGUF concretos que se vayan a usar.
- Opciones de despliegue: llama.cpp (llama-server, llama-quantize), LM Studio, y version MLX para Apple Silicon en el repositorio hermano.
- Latencia y throughput: aproximadamente 103/104 tok/s en la variante 12GB y 90/91 tok/s en la variante 15GB sobre una RTX 5090, segun el autor.

## Comparativa con modelos similares

| Modelo | Tamaño | KLD seguro (FI/EN/codigo) | Licencia | Disponibilidad |
|---|---|---|---|---|
| ISTA-DASLab GSQ-RCO IQ2_S | 10,99 GiB | 0,2456 / 0,1541 / 0,1381 | no disponible | como cuantizacion del mismo modelo base |
| ISTA-DASLab GSQ-RCO IQ3_S | 12,52 GiB | 0,0900 / 0,0753 / 0,0651 | no disponible | como cuantizacion del mismo modelo base |
| QuantWise v3 12GB | 11,68 GiB | 0,1119 / 0,1378 / 0,0953 | other | Hugging Face |
| QuantWise v3 15GB | 14,55 GiB | 0,0315 / 0,0388 / 0,0320 | other | Hugging Face |
| QuantWise v4.1 (Sucesor) | 14,55 / 11,69 / 9,52 GiB | no disponible | other | Hugging Face |
| Muse-Glimmer-1.5-30B BF16 (Base) | no disponible | referencia de logits | other | meta-models |

La comparativa solo cubre variantes del mismo modelo base; no se dispone de datos de modelos de 30B de otras familias en la informacion proporcionada.

## Limitaciones y advertencias

- La model card advierte de forma explicita de que el repositorio ha quedado superado por QuantWise v4.1; conviene usar esa version para casos nuevos.
- El modelo base y la cuantizacion se publican bajo una licencia "other" sin texto de terminos en la informacion disponible: es necesario revisar la licencia del modelo base antes de cualquier uso comercial.
- El modelo base lleva la etiqueta "uncensored" y la variante aplica ablacion SOMA de rechazos sobre L45-L48. Aunque el autor informa de 4/4 rechazos en daños severos, la frontera de seguridad debe validarse en el dominio de despliegue: las pruebas son solo 10 casos.
- Los benchmarks del autor proceden de una unica GPU y un unico motor; no hay evaluaciones independientes ni comparativa con la version BF16 completa en HumanEval.
- El rendimiento en fines de 63 % en morfologia indica que el modelo comete errores en un tercio de las pruebas de morfologia finlandesa: no es adecuado para tareas de alta precision gramatical sin revision humana.
- El contexto evaluado es de 16384 tokens; el contexto maximo nativo del modelo no se documenta.
- La cuantizacion de 2 y 3 bits puede degradar el razonamiento en tareas STEM complejas no cubiertas por las pruebas publicadas.
- El tamaño del repositorio (34,1 GB) incluye varias variantes y proyectores: hay que seleccionar archivos manualmente aun conviviendo en el mismo Len.
- La informacion de idiomas soportados no esta disponible oficialmente; los resultados de tokens/s y KLD corresponden solo a los corpus evaluados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kataguru/Muse-Glimmer-1.5-30B-QuantWise-v3-GGUF
- Sucesor QuantWise v4.1: https://huggingface.co/kataguru/Muse-Glimmer-1.5-30B-QuantWise-v4.1-GGUF
- Version MLX Apple Silicon: https://huggingface.co/kataguru/Muse-Glimmer-1.5-30B-QuantWise-v3-MLX-18GB
- Drafter especulativo DFlash2-FI: https://huggingface.co/kataguru/Muse-Glimmer-1.5-30B-DFlash2-FI
- Registro Zenodo del modelo base (DOI): https://zenodo.org/record/25645040
- Modelo base: meta-models/Muse-Glimmer-1.5-30B (no se proporciona URL directa en la informacion disponible)
