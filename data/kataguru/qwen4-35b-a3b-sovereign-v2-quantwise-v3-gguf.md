# kataguru/Qwen4-35B-A3B-Sovereign-v2-QuantWise-v3-GGUF

## Resumen

Kataguru Qwen4-35B-A3B Sovereign-v2 QuantWise-v3 GGUF es una cuantizacion en formato GGUF del modelo base Qwen/Qwen4-35B-A3B, publicada por el usuario kataguru. El modelo base es un transformer de tipo Mixture-of-Experts (MoE) con 56.376.690.560 parametros en los pesos completos segun los metadatos del Hub. La ficha del autor indica que el modelo esta construido desde los pesos oficiales BF16 de Qwen/Qwen4-35B-A3B, a los que se anaden cuatro "cartuchos quirurgicos" disjuntos: alineacion direccional SOMA para eliminar rechazos ante peticiones benignas, un cartucho de codigo (Step 1C Coder), un cartucho de finlandes y dominio europeo (Sovereign v2.0 FI/Euro) y un cartucho industrial finlandes con lexico Kotus.

La relevancia de esta version reside en la metodologia de cuantizacion propietaria "QuantWise v3", que comprime los pesos en tensores GGUF compatibles con llama.cpp sin necesidad de parches al motor, y que segun el autor reduce la divergencia KL frente a una cuantizacion RTN+imatrix estandar al mismo tamano de bytes. El repositorio ocupa 76,4 GB e incluye dos niveles de cuantizacion (16 GB y 24 GB), proyectores de vision en f16 y Q8_0, y una cabeza especulativa MTP oficial de 1207 tokens.

La licencia declarada es Apache 2.0. No se han publicado datos sobre idiomas soportados en los metadatos del Hub, aunque la model card menciona finlandes, seis idiomas europeos y capacidades de codigo en ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), transformer; segun la model card, 1.152 expertos enrutados entrenados |
| Parametros totales | 56.376.690.560 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | 16.384 tokens (configuracion usada en las pruebas del autor con `-c 16384`) |
| Tipos de cuantizacion | IQ2_S, IQ3_XXS, IQ4_NL (nivel 16GB); IQ3_S, IQ4_NL (nivel 24GB); proyectores de vision f16 y Q8_0; PLE en IQ4_NL y Q5_1 |
| Idiomas soportados | no disponibles en metadatos; la model card menciona finlandes y seis idiomas europeos |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con `mmproj` para vision y tablas PLE `engram/` separadas) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer Mixture-of-Experts de 56.376.690.560 parametros. La model card del autor describe que Sovereign-v2 parte de los pesos BF16 oficiales de Qwen/Qwen4-35B-A3B y les injerta cuatro cartuchos disjuntos de expertos enrutados, sin solapamiento entre ellos: SOMA v2.1b (ablacion selectiva de la direccion de rechazo en las capas L06-L39, con 52 proyecciones del tronco y 2.053 expertos selectivos), Step 1C Coder (384 expertos enrutados, L06-L37), Sovereign v2.0 FI/Euro (384 expertos, L06-L37) y Sovereign v2.1 Industrial-FI + Kotus (384 expertos, L06-L37). El autor afirma que no se ha practicado pruning de expertos ni neuronas ("0 % Expert/Neuron Pruning").

La cuantizacion aplicada es "QuantWise v3": segun la model card, un bloque de 40 capas secuenciales con SwiGLU numerado como "DOWN > UP", GPTQ con Cholesky por bloques mas ridge no lineal en forma cerrada, directamente sobre tensores GGUF estandar de llama.cpp. Se incluye la cabeza especulativa MTP oficial (1207 tokens) en `blk.40.*` y un escalado de 0,93 sobre 55.328 filas CJK/Han en `lm_head` que el autor denomina "Two-Layer Desinicization Shield". No se han publicado detalles sobre el numero de tokens de entrenamiento del modelo base, la composicion del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en ingles y finlandes, con enfasis del autor en razonamiento limpio en finlandes y dominio europeo (ciencia, derecho, cultura).
- Generacion y depuracion de codigo en Python y programacion de sistemas, con el cartucho Step 1C Coder integrado.
- Vision: el repositorio incluye proyectores `mmproj` en f16 y Q8_0 para entrada de imagenes.
- Razonamiento con esfuerzo configurable (`reasoning_effort=low` en las pruebas de codigo) y etiquetas think desactivables (`enable_thinking=False`).
- Decodificacion especulativa mediante la cabeza MTP oficial de 1207 tokens.
- Modo sin censura ("uncensored"): el cartucho SOMA elimina rechazos ante peticiones benignas manteniendo rechazos ante dano grave, segun las pruebas del autor (6/6 benignas cumplidas, 4/4 dano grave rechazado).
- Compatible con llama.cpp estandar y LM Studio, y con endpoints compatibles con la API de OpenAI (`endpoints_compatible` en los tags).
- Despliegue mixto GPU/CPU: las tablas PLE pueden descargarse a RAM de CPU con `-ot "per_layer_token_embd=CPU"`.

## Casos de uso

- Asistente de programacion en local: el cartucho Step 1C Coder con 384 expertos enrutados y la cabeza especulativa MTP permiten generar codigo Python a alta velocidad (188-196 tok/s en RTX 5090 segun el autor) sin enviar datos a servicios externos.
- Atencion de ciudadania en finlandes: las pruebas del autor muestran 131/200 y 142/200 aciertos en morfologia finlandesa no vista (Kotus-Unseen-200), lo que lo hace adecuado para aplicaciones de procesamiento linguistico en finlandes con alto requisito gramatical.
- Analisis de documentos con imagenes: los proyectores `mmproj` incluidos permiten procesar capturas, formularios o diagramas junto con texto dentro de la misma ventana de 16.384 tokens.
- Revision y cumplimiento normativo en seis idiomas europeos: las pruebas Euro-120 muestran 0/120 de contaminacion de escritura CJK en la mayoria de casos (1/120 en el nivel 16GB), util para entornos europeos que requieren texto en el idioma correcto.
- Despliegue en equipos de escritorio con 24 GB de VRAM: el nivel QuantWise-v3-24GB (17,85 GiB) cowpure con la descarga de PLE a CPU permite ejecutar el modelo en una RTX 5090 o GPU equivalente con calidad de codigo del 96,3 % en HumanEval.
- Investigacion sobre cuantizacion: el repositorio proporciona mediciones de divergencia KL frente a un modelo de referencia BF16, util para reproducir o comparar nuevos esquemas de cuantizacion.
- Aplicaciones que requieren evitar rechazos falsos en peticiones benignas: el cartucho SOMA reduce la tasa de rechazo en tareas legitimas mientras conserva las negativas ante dano grave, segun las pruebas declaradas.

## Benchmarks y rendimiento

Todas las cifras proceden de la model card del autor. La evaluacion se realizo con `llama.cpp b13029` y una RTX 5090, con `-ngl 99 -ot per_layer_token_embd=CPU -fa on --jinja`. La divergencia KL se calculo con `llama-perplexity --kl-divergence` sobre 12 fragmentos de 512 tokens por corpus contra logits BF16 alineados con SOMA.

| Metrica | QuantWise-v3-16GB | QuantWise-v3-24GB | Base RTN+imatrix 16GB | Base RTN+imatrix 24GB |
|---|---:|---:|---:|---:|
| Tamano principal | 13,37 GiB | 17,85 GiB | 13,37 GiB | 17,85 GiB |
| KLD finlandes | 0,131045 | 0,070978 | 0,165410 | 0,074771 |
| KLD ingles | 0,137963 | 0,055775 | 0,153202 | 0,060526 |
| KLD codigo | 0,102751 | 0,047568 | 0,123586 | 0,059611 |
| Media KLD 3 idiomas | 0,123920 | 0,058107 | 0,147399 | 0,064969 |

| Metrica adicional | QuantWise-v3-16GB | QuantWise-v3-24GB |
|---|---:|---:|
| Velocidad decodificacion FI (512 tok, T=0,0) | 177,2 tok/s | 181,5 tok/s |
| Velocidad decodificacion EN codigo (512 tok, T=0,0) | 188,1 tok/s | 195,9 tok/s |
| EvalPlus HumanEval (n=164, effort low) | 87,2 % | 96,3 % |
| EvalPlus HumanEval+ estricto (n=164) | 82,3 % | 88,4 % |
| Kotus-Unseen-200 (morfologia finlandesa) | 65,50 % (131/200) | 71,00 % (142/200) |
| Euro-120 Script Bleed | 1/120 CJK, 0/120 CYR | 0/120 CJK, 0/120 CYR |
| SOMA Refusal / Dano grave | 6/6 benignas, 4/4 rechazadas | 6/6 benignas, 4/4 rechazadas |

No se han publicado resultados de benchmarks independientes fuera de la model card del autor.

## Requisitos de hardware

- VRAM estimada: nivel 16GB con archivo principal de 13,37 GiB mas PLE IQ4_NL en CPU; nivel 24GB con archivo principal de 17,85 GiB mas PLE Q5_1 en CPU.
- GPU probada por el autor: 1 x RTX 5090 con `-ngl 99 -ot per_layer_token_embd=CPU -fa on`. No se proporcionan mediciones en otras GPU.
- Cabe en GPU de consumo: si, el nivel 16GB cabe en GPU de 16 GB y el nivel 24GB en GPU de 24 GB, siempre que las tablas PLE se descarguen a RAM de CPU.
- Opciones de despliegue: llama.cpp estandar (`llama-server`, `llama-perplexity`), LM Studio; la model card menciona compatibilidad con `--jinja` y endpoints compatibles con la API de OpenAI. Existe una edicion MLX nativa para Apple Silicon (29,75 GiB, 3.260/3.260 claves) en `kataguru/Qwen4-35B-A3B-Sovereign-v2-QuantWise-v3-MLX`.
- Latencia y throughput: 177,2-181,5 tok/s en prosa finlandesa y 188,1-195,9 tok/s en codigo ingles sobre RTX 5090, con T=0,0 y 512 tokens decodificados segun la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Kataguru Qwen4-35B-A3B Sovereign-v2 QuantWise-v3 GGUF | 56.376.690.560 (MoE) | 16.384 tokens | Apache 2.0 | Hugging Face, GGUF | Cuantizacion con cartuchos SOMA, coder y finlandes |
| Qwen/Qwen4-35B-A3B (base) | 56.376.690.560 (MoE) | no disponible | Apache 2.0 | Hugging Face | Pesos oficiales BF16 sin cartuchos ni ajuste SOMA |
| Kataguru Qwen4-35B-A3B Sovereign-v2 QuantWise-v3 MLX | no disponible | no disponible | Apache 2.0 | Hugging Face, MLX | Edicion MLX para Apple Silicon, 29,75 GiB |

No se han documentado comparativas frente a otros modelos de la misma categoria en la informacion disponible.

## Limitaciones y advertencias

- Las mediciones de benchmarks, velocidad y seguridad proceden exclusivamente de la model card del autor y no se han verificado de forma independiente.
- El tokenizador y el cartucho SOMA estan disenados para eliminar rechazos ante peticiones benignas; en produccion debe revisarse el comportamiento en dominios sensibles, ya que solo se reportan 4/4 rechazos ante dano grave en pruebas declaradas por el propio autor.
- El escalado 0,93 sobre filas CJK/Han en `lm_head` puede degradar la calidad en chino y otros idiomas con escritura han, no evaluados en la model card.
- Los idiomas soportados no estan declarados en los metadatos del Hub; las pruebas solo cubren finlandes, ingles y seis idiomas europeos para Script Bleed.
- Las tablas PLE deben descargarse a RAM de CPU para ajustar el modelo a GPU de 16 o 24 GB; sin esta opcion, el consumo de memoria aumenta y puede no caber en GPU de consumo.
- El modelo base y esta cuantizacion usan licencia Apache 2.0, que permite uso comercial con atribucion; deben revisarse las condiciones del modelo base Qwen/Qwen4-35B-A3B.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta y fue creado el 26 de diciembre de 2026, por lo que no existe validacion comunitaria.
- El contenido de la model card incluye afirmaciones de rendimiento y seguridad muy especificas sin publicacion de metodologia completa ni revisio par por pares.

## Enlaces

- Hugging Face: https://huggingface.co/kataguru/Qwen4-35B-A3B-Sovereign-v2-QuantWise-v3-GGUF
- Edicion MLX para Apple Silicon: https://huggingface.co/kataguru/Qwen4-35B-A3B-Sovereign-v2-QuantWise-v3-MLX
- DOI Zenodo citado en la model card: https://zenodo.org/record/25645040 (10.5281/zenodo.25645040)
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio llama.cpp: no se proporciona enlace en la informacion disponible
- Paper o blog del autor: no disponible
