# fnassss/Qwen4-35B-A3B-SpellbreakV2-STQ-4bpw-BF16PLE-Basalt

## Resumen

Qwen4-35B-A3B-SpellbreakV2-STQ-4bpw-BF16PLE-Basalt es un empaquetado cuantizado en formato Basalt del modelo MoE Qwen4-35B-A3B en su variante sin censura (uncensored). Lo publica el usuario fnassss en Hugging Face el 27 de diciembre de 2026 y combina tres componentes especializados: expertos enrutados cuantizados a 4.000 bpw con STQ PAIR1, las 100 proyecciones de atencion del checkpoint uncensored de benthecarman y la tabla PLE (n-gram) en BF16 tomada del modelo original.

El problema que resuelve es la falta de un tier intermedio de cuantizacion para GPUs de consumo con VRAM limitada: los packs comunitarios de Qwen4 solian quedarse en 2.0-3.0 bpw (donde STQ pierde fidelidad frente a NVFP4), mientras que a 4.000 bpw STQ supera a NVFP4 en fidelidad de pesos (KLD BF16 0.0628 frente a 0.0721 en `basalt-quality-v2`) y reduce los expertos enrutados unos 1.73 GiB.

Incluye ademas modos de pensamiento, vision (pipeline image-text-to-text), MTP y un drafter DFlash 2 para decodificacion especulativa. El archivo unico `.basalt` ocupa 57.712 GiB y esta pensado para ejecutarse en GPU NVIDIA Blackwell con el motor Basalt (>= v0.11.0 recomendado).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4, `qwen4exp`) con MTP y vision; tabla PLE n-gram |
| Parametros totales | 35B (nombre del modelo; reparto exacto no disponible) |
| Parametros activos | 3B (denominacion A3B) |
| Longitud de contexto | 524.288 tokens (valor usado con `--max-context`) |
| Tipos de cuantizacion | STQ PAIR1 4.000 bpw (expertos enrutados, `n64`), int8 denso (`dense_i8`), FP8 (`hc_fp8`), Q8_0 (embedding), BF16 (PLE n-gram), KV cache NVFP4-QAT o int8 |
| Idiomas soportados | Ingles, chino y multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | `.basalt` v2 (archivo unico, revision de control de integridad SHA-256) |
| Tamano del repositorio | 62,0 GB (57.712 GiB el archivo `.basalt`) |
| Libreria | basalt |
| Pipeline | image-text-to-text |
| Modelo base | benthecarman/Qwen4-35B-A3B-uncensored (relacion: quantized) |
| Descargas / likes | 251 / 1 |

## Arquitectura y entrenamiento

El modelo es un MoE de Qwen4 con 40 capas y 256 expertos enrutados por capa (10.240 expertos en total). En este pack, los expertos proceden byte a byte de florian862-art/Qwen4-35B-A3B-STQ-Basalt, cuantizado con `stq-quant 2.3.0` directamente desde BF16 puro (`Qwen/Qwen4-35B-A3B`); el conjunto de expertos ocupa 15.15 GiB frente a 16.88 GiB en NVFP4. El resto del backbone no experto (cabezal `head_i8`, `hc_fp8`, `mtp/*`, `vision/*`, DFlash 2 y tokenizer) se conserva del pack STQ de base derivado del oficial.

El elemento de "uncensoring" proviene del checkpoint v2 Zero-SFT Bounded-IPO de spellbreak/benthecarman, que modifica unicamente 100 tensores lineales de atencion y deja intactos los expertos, routers, expertos compartidos, PLE, vision, MTP, tokenizer y chat template respecto al modelo original. Esos 100 tensores BF16 se convierten una sola vez a filas int8 de Basalt (`dense_i8`), sin volver a cuantizar los expertos. La tabla PLE (`per_layer_token_embd.weight`, tipo 30, forma 128 x 160.003.584, 38.15 GiB) se copia tal cual en BF16 dentro de la seccion `gguf`. La verificacion reportada indica que las 20/20 secciones del contenedor pasaron SHA-256, que 100 de 100 codigos int8 de las atenciones coincidieron en la conversion de control y que exactamente 100 registros de `dense_i8` cambiaron tras aplicar los tensores uncensored. No se proporcionan datos sobre el numero de tokens de entrenamiento ni sobre procesos RLHF/DPO.

## Capacidades

- Generacion de texto y razonamiento multilingue (ingles, chino y otros idiomas).
- Procesamiento de imagen y texto en conjunto (pipeline image-text-to-text; modulo de vision con modo dinamico `--vision dynamic`).
- Soporte de modo de pensamiento (thinking), habitual en la familia Qwen; la model card no detalla variantes, por lo que no hay informacion especifica mas alla de las etiquetas think.
- Decodificacion especulativa mediante drafter DFlash 2 (`--drafter dflash2`, `--spec 8`).
- Prediccion multi-token (MTP) presente en el backbone no experto.
- Capacidad de ejecucion con KV cache NVFP4-QAT nativo o int8.
- Comportamiento "uncensored" derivado del checkpoint v2 Zero-SFT Bounded-IPO de spellbreak.
- No se documentan en la informacion disponible capacidades de tool calling, agentes o audio.

## Casos de uso

- Inferencia local en GPU Blackwell de consumo: con `--resident-budget-gib 12` el pack cabe en una RTX 5070 Ti Laptop de 12 GB (probado a 130 W) manteniendo 0 expertos en SSD, ideal para prototipos en estacion de trabajo.
- Analisis de imagenes con descripcion y preguntas sobre contenido visual: el pipeline image-text-to-text permite procesar capturas o diagramas y devolver texto o codigo asociado.
- Trabajos en ingles y chino con contexto muy largo: los 524.288 tokens de ventana sirven para resumir o buscar en documentos extensos y conversaciones multi-turno largas.
- Generacion de codigo en asistentes locales: el modelo base Qwen4 tiene uso habitual en tareas de programacion; aqui se apoya en decodificacion especulativa para reducir latencia.
- Experimentacion en investigacion sobre cuantizacion STQ: el pack incluye verificaciones de integridad (SHA-256 por seccion, control de conversion de atenciones) utiles para reproducir estudios de fidelidad frente a NVFP4.
- Despliegue de modelos sin filtros en entornos de investigacion controlada: al estar bajo Apache 2.0 y sin ajustes restrictivos de seguridad del checkpoint uncensored, es util para estudiar comportamiento con menos sesgos de rechazo.
- Servicio de inferencia en infraestructura con NVMe: la tabla PLE de 38.15 GiB se transmite desde disco con `--ple-io direct`, liberando RAM y VRAM, lo que lo hace viable en servidores modestos con SSD NVMe.

## Benchmarks y rendimiento

La informacion proporcionada incluye un dato de fidelidad cuantitativa, no un benchmark de tarea:

| Metrica | Valor |
|---|---|
| KLD BF16 (pack stock STQ 4.000 bpw) frente a referencia | 0.0628 |
| KLD BF16 del NVFP4 oficial | 0.0721 |
| Conjunto de evaluacion | basalt-quality-v2 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM: disenado para GPU con 12 GB en configuracion de referencia (RTX 5070 Ti Laptop 12 GB, limite de 130 W) con `--resident-budget-gib 12`, `--kv nvfp4` y 30 GB de RAM. El pack no publica cifras de VRAM para otros presupuestos.
- GPU recomendadas: NVIDIA Blackwell (`sm_120`/`sm_121`, serie RTX 50). No se indica compatibilidad con arquitecturas anteriores como Ampere o Hopper.
- RAM/Disco: 32 GB de RAM y SSD NVMe recomendados con `--ple-io direct`, que evita cargar la tabla PLE de 38.15 GiB en RAM o VRAM.
- Sobremesa/consumo: el modelo cabe en una GPU de consumo de 12 GB (series RTX 50), siempre que se use streaming desde NVMe para la tabla PLE y se gestione el presupuesto de expertos en RAM.
- Despliegue: motor Basalt (>= v0.7.3 para STQ v8; v0.11.0 `14a54d7236` probada). No se indica soporte en vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no se incluyen tasas de tokens/s ni latencias concretas en la informacion disponible; el pack activa decodificacion especulativa con DFlash 2 (`--spec 8`).
- Descarga: el archivo unico supera el limite de 50 GB de HTTP basico de Hugging Face, por lo que se recomienda `hf download` (cliente Xet-capable).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Estado de cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-SpellbreakV2-STQ-4bpw-BF16PLE-Basalt (este) | 35B (3B activos) | 524.288 tokens | STQ 4.000 bpw + BF16 PLE | Apache 2.0 | Hugging Face (fnassss) |
| Qwen4-35B-A3B-STQ-Basalt (florian862-art) | 35B (3B activos) | 524.288 tokens (aplicable) | STQ PAIR1 4.000 bpw | no disponible en la informacion proporcionada | Hugging Face |
| Qwen4-35B-A3B-uncensored (benthecarman) | 35B (3B activos) | 524.288 tokens (aplicable) | BF16 (modifica 100 tensores de atencion) | no disponible en la informacion proporcionada | Hugging Face |
| Qwen4-35B-A3B (oficial) | 35B (3B activos) | 524.288 tokens (aplicable) | BF16 / NVFP4 oficial | no disponible en la informacion proporcionada | Hugging Face |

Nota: el KLD comparado (0.0628 STQ frente a 0.0721 NVFP4) se refiere al pack stock de florian862-art, no a este, aunque este compartes exactamente la seccion de expertos. No hay datos de parametros ni contexto adicionales de los modelos comparados en la informacion suministrada.

## Limitaciones y advertencias

- Modelo "uncensored": el checkpoint base elimina parte de los ajustes de seguridad mediante una edicion Zero-SFT en 100 proyecciones de atencion. En produccion puede generar contenido inadecuado y carece de garantias de alineacion; es responsabilidad del desplegador anadir filtros propios.
- Riesgo de alucinacion no cuantificado: no hay benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible que permitan estimar degradacion respecto al BF16 original.
- Sesgos: no se documentan analisis de sesgo; la edicion uncensored puede ampliar sesgos presentes en el modelo original.
- Compatibilidad de hardware restringida: requiere GPU Blackwell y el motor Basalt; no hay constancia de ejecucion en CUDA anteriores, Apple Silicon ni otros runtimes.
- Licencia Apache 2.0, permisiva para uso comercial, pero el modelo base y los componentes upstream pueden tener condiciones adicionales no detalladas en la informacion disponible.
- Tamano de archivo de 61.97 GB: obliga a usar `hf download` y a verificar el SHA-256 antes de servir; descargas parciales o por HTTP son propensas a fallos.
- Dependencia de NVMe: con la tabla PLE en BF16 (38.15 GiB) y stream desde disco, el rendimiento depende de la velocidad del SSD y de la RAM; no se han publicado cifras de latencia.
- KV cache NVFP4 e int8: aunque ahorra VRAM, introduce cuantizacion adicional en la atencion que puede afectar a contextos muy largos; no hay mediciones publicadas.
- Idiomas: el soporte se declara para ingles, chino y multilingue, pero no se publican evaluaciones de calidad en castellano ni en otras lenguas.
- El modelo tiene un numero de descargas bajo (251) y una fecha de creacion muy reciente (27/12/2026): la validacion comunitaria es practicamente inexistente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fnassss/Qwen4-35B-A3B-SpellbreakV2-STQ-4bpw-BF16PLE-Basalt
- Pack STQ de expertos (upstream): https://huggingface.co/florian862-art/Qwen4-35B-A3B-STQ-Basalt
- Modelo base uncensored: https://huggingface.co/benthecarman/Qwen4-35B-A3B-uncensored (referido en la model card; no se incluye URL explicita)
- Commit referenciado del checkpoint uncensored: `0e08e9077b8e7d4b95274ed3f83d9471c4b5aecc`
- Modelo oficial Qwen/Qwen4-35B-A3B: referido en la model card, sin URL explicita en la informacion disponible
- Paper tecnico, blogs, repositorios y demos: no disponibles en la informacion proporcionada
