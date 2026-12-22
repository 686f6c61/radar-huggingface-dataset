# hotdogs/Qwen4-35B-A3B-GSQ-RCO-Multilingual-Fix-Basalt

## Resumen

Qwen4-35B-A3B-GSQ-RCO-Multilingual-Fix-Basalt es un empaquetado comunitario del modelo Qwen4-35B-A3B (35.000 millones de parametros totales, 3.000 millones activos, arquitectura MoE) en formato Basalt, orientado a inferencia con decodificacion especulativa. Lo publica el usuario hotdogs a partir del release cuantizado IQ3_XXS de ISTA-DASLab y le incorpora el LoRA Multilingual Fix v3.2 de LPFchan, que corrige la fuga de escrituras entre idiomas (caracteres Hanzi sueltos, mezclas de alfabetos y palabras en ingles aleatorias) en mas de 60 lenguas.

El pack incluye dos ficheros: uno con tabla de n-gramas Q8_0 (38,107 GiB) y otro con tabla IQ4_NL (28,570 GiB), que solo difiere en esa tabla. Ademas integra el drafter DFlash2, una capa MTP embebida, el proyector de vision `mmproj` en BF16 y metadatos GGUF. Es relevante porque permite desplegar un modelo MoE multimodal de 35B con cuantizacion agresiva (IQ3_XXS) en hardware modesto, manteniendo el soporte multilingue corregido.

La licencia declarada es Apache 2.0, aunque se trata de un paquete no oficial sin afiliacion con los autores upstream.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4-35B-A3B) con capas QSA; decodificacion especulativa DFlash2 y capa MTP |
| Parametros totales | 35B (segun nomenclatura del modelo) |
| Parametros activos | 3B (A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ3_XXS (pesos base), Q8_0 (tensores QSA `attn_k`/`attn_v` y cabeza `output.weight`), tabla de n-gramas Q8_0 o IQ4_NL, `mmproj` en BF16 |
| Idiomas soportados | Mas de 60 lenguas (segun la model card del LoRA); lista explicita no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Basalt (dos packs: `DFlash2` y `DFlash2-ple-iq4_nl`) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) con 35B de parametros totales y 3B activos por token, lo que reduce el coste computacional por token frente a un modelo denso equivalente. La cuantizacion de partida es GSQ-RCO IQ3_XXS de ISTA-DASLab; en este pack los 20 tensores BF16 de atencion QSA (`attn_k.weight` y `attn_v.weight`) se convirtieron a Q8_0, y la cabeza de salida `output.weight` se fusiono con el LoRA a F16 y se recuantizo a Q8_0.

El LoRA Multilingual Fix v3.2 tiene rango 37 y alpha 37 (escala efectiva 1.0) y actua unicamente sobre `output.weight`, de modo que corrige la fuga entre alfabetos sin alterar el resto de pesos. El pack incorpora ademas un drafter DFlash2 (seccion propia con 18 secciones) y una capa MTP embebida como alternativa de decodificacion especulativa. La verificacion de conversion reporta 1.022 tensores con 0 diferencias frente al GGUF fusionado con QSA corregido. No se dispone de datos sobre numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento en mas de 60 idiomas, con correccion de fuga de escrituras entre alfabetos.
- Capacidad multimodal de vision mediante el proyector `mmproj` BF16 incluido en el pack.
- Decodificacion especulativa con DFlash2 (por defecto) y respaldo MTP; el modelo objetivo verifica cada borrador.
- Soporte de cuantizacion KV en int8 (recomendado) y nvfp4 (mas rapido, con pequena perdida de calidad).
- Capacidades de codigo y matematicas inferidas de los benchmarks reportados en la tarjeta del LoRA.
- Soporte de tool calling y agentes: no disponible en la documentacion proporcionada.
- Modo de razonamiento con etiquetas think: no disponible.

## Casos de uso

- Atencion al cliente multilingue: el modelo atiende conversaciones en decenas de lenguas sin mezclar alfabetos ni insertar caracteres Hanzi o palabras en ingles, gracias al LoRA Multilingual Fix, lo que reduce correcciones manuales en produccion.
- Generacion de codigo asistida: los benchmarks del LoRA (MMLU-Pro 84,8%, GSM8K 97,3%) indican buen rendimiento en tareas tecnicas y de razonamiento; la cuantizacion IQ3_XXS permite desplegarlo en GPUs de gama media.
- Analisis de documentos con imagenes: el `mmproj` BF16 habilita entrada visual, adecuado para extraccion de datos de capturas, formularios o diagramas.
- Traduccion y localizacion: con mas de 60 idiomas y fuga de scripts corregida, es util para pipelines de traduccion automatica que requieren salida limpia en alfabetos no latinos.
- Inferencia en servidores con poca VRAM: el pack de 28,570 GiB (tabla IQ4_NL) y la cuantizacion KV int8 permiten ejecutar un MoE de 35B en GPUs consumer de 24-32 GB.
- Aceleracion mediante decodificacion especulativa: DFlash2 y MTP reducen la latencia en generacion autoregresiva cuando se sirve con `basalt serve`.
- Despliegue en entornos sin GPU: el pack se construyo en un host solo CPU; la opcion `--ple-io ram` fija la tabla de n-gramas en RAM (~20,3 GiB con Q8_0, ~10,7 GiB con IQ4_NL).

## Benchmarks y rendimiento

Datos reportados en la tarjeta del LoRA Multilingual Fix (comparativa antes/despues de aplicar el adaptador):

| Benchmark | Base | Con LoRA | Nota |
|---|---|---|---|
| MMLU | 79,0% | 78,7% | Diferencia dentro del ruido |
| GSM8K | 98,0% | 97,3% | Diferencia dentro del ruido |
| MMLU-Pro | 82,4% | 84,8% | No significativo (n.s.) |
| Fuga Hanzi en tailandes | 15/16 | 0/16 | Corregida |
| Fuga Hanzi en 24 grupos asiaticos | 48/271 | 0/269 | Corregida |
| Fuga Hanzi en EU/Oriente Medio | 16/106 | 0/107 | Corregida |

No se han publicado resultados de throughput GPU ni benchmarks end-to-end multilingues para este pack Basalt; el host de construccion era solo CPU.

## Requisitos de hardware

- VRAM estimada para inferencia: ~38,1 GiB para el pack con tabla Q8_0 y ~28,6 GiB para el pack con tabla IQ4_NL, mas la KV cache (configurable en int8 o nvfp4).
- GPU recomendadas: A100 80 GB, H100 80 GB o GPUs con 40-48 GB para el pack Q8_0; RTX 4090 (24 GB) queda justa para el pack IQ4_NL y puede requerir descarga parcial o KV en int8.
- Cabe en GPU consumer de 32 GB (RTX 5090) con el pack IQ4_NL; en 24 GB solo con cuantizacion adicional o descarga de capas.
- Opciones de despliegue: motor Basalt (`bin/basalt serve`), con `--kv int8`, `--vision dynamic`, `--drafter mtp` o `--spec 0`; `--ple-io ram` para fijar la tabla de n-gramas en RAM.
- Latencia y throughput: no disponibles; no se ejecutaron mediciones en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-GSQ-RCO-Multilingual-Fix-Basalt (este) | 35B totales / 3B activos | no disponible | Apache 2.0 | Hugging Face, formato Basalt |
| ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF | 35B totales / 3B activos | no disponible | no disponible | Hugging Face, GGUF |
| Qwen/Qwen4-35B-A3B | 35B totales / 3B activos | no disponible | no disponible | Hugging Face, pesos originales |
| hotdogs/...-Abliterated-LowDrift-s1.5-Basalt | 35B totales / 3B activos | no disponible | Apache 2.0 | Hugging Face, formato Basalt |

La diferencia principal frente al release de ISTA-DASLab es la incorporacion del LoRA multilingue, la seccion DFlash2 y el empaquetado Basalt; frente al modelo original de Qwen, la cuantizacion IQ3_XXS y el proyector de vision empaquetado.

## Limitaciones y advertencias

- La cuantizacion IQ3_XXS es agresiva y puede degradar la calidad frente a pesos en BF16 o Q8_0, especialmente en tareas de razonamiento fino.
- La variante `-ple-iq4_nl` usa una tabla de n-gramas con perdida (experimental); solo cambia esa tabla, pero puede afectar a la calidad de la decodificacion especulativa.
- El LoRA modifica intencionadamente la cabeza de salida, por lo que la tasa de aceptacion del drafter DFlash2 puede variar; se recomienda medir en la GPU objetivo y usar MTP como respaldo.
- Riesgo de alucinacion inherente a modelos de lenguaje; no se han publicado evaluaciones de factualidad para este pack.
- Sesgos conocidos: no disponibles en la documentacion proporcionada.
- La lista explicita de idiomas soportados no esta disponible; la cifra de "mas de 60" proviene de la tarjeta del LoRA.
- El pack es no oficial y no cuenta con el respaldo de los autores upstream (Qwen, ISTA-DASLab, LPFchan, RadixArk ni Basalt).
- La licencia Apache 2.0 se declara en el repositorio, pero no se detallan restricciones adicionales de los componentes upstream.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hotdogs/Qwen4-35B-A3B-GSQ-RCO-Multilingual-Fix-Basalt
- Modelo base upstream: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantizacion ISTA-DASLab GSQ-RCO: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- LoRA Multilingual Fix: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Drafter DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Motor Basalt: https://github.com/jesdga95/basalt
- Variante abliterada: https://huggingface.co/hotdogs/Qwen4-35B-A3B-GSQ-RCO-Multilingual-Fix-Abliterated-LowDrift-s1.5-Basalt
- Documentacion interna del repo: `DFlash2.md`, `PROVENANCE.md`, `SHA256SUMS`, `LICENSE`, `LICENSE-DFlash2`
