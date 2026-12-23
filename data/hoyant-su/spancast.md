# Hoyant-Su/Spancast

## Resumen

Spancast es un modelo borrador (drafter) de arquitectura nativa no-Transformer disenado especificamente para decodificacion especulativa en generacion de codigo. Lo desarrolla el autor Hoyant-Su y se publica bajo el identificador `Hoyant-Su/Spancast` en Hugging Face, acompanado del paper arXiv:2612.05048. Su proposito no es generar texto final, sino proponer secuencias candidatas que un modelo objetivo de mayor tamano verifica, acelerando la inferencia sin necesidad de ajuste fino especifico por modelo objetivo.

Con 98,6 millones de parametros y un vocabulario propio de 32.768 tokens (BPE a nivel de byte), Spancast opera sobre texto plano y acelera 17 modelos objetivo de 15 familias distintas, en rangos de 3B a 32B, con transferencia zero-shot. En las pruebas publicadas alcanza factores de aceleracion de entre 2,92x y 5,02x en una H100 con batch size 1 y longitud maxima de 8.192 tokens.

Su relevancia actual radica en que la decodificacion especulativa clasica exige un drafter alineado con el modelo objetivo (a menudo una version destilada del mismo), lo que multiplica el coste de mantenimiento cuando se sirven varios modelos. Spancast propone un unico drafter universal con vocabulario independiente, integrable en vLLM y SGLang mediante plugin sin parches al codigo fuente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No-Transformer (recurrente con Grouped State Channel + Null-Key Attention) |
| Parametros totales | 98.581.980 (6 bloques de prefijo + 2 celdas decodificadoras compartidas) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible de forma explicita; evaluado con max length 8.192 tokens |
| Tipos de cuantizacion | No disponible (pesos publicados en `bfloat16` segun los benchmarks) |
| Idiomas soportados | No disponible (enfocado a codigo y texto plano) |
| Licencia | No disponible |
| Formato de pesos | PyTorch (`step_72000.pt`) y safetensors en el repositorio |

## Arquitectura y entrenamiento

Spancast es un drafter nativo no-Transformer que combina dos mecanismos principales. El primero, Grouped State Channel (GSC), desacopla la propagacion de estado recurrente esferico con norma RMS unitaria de las lecturas de caracteristicas con compuerta, buscando continuidad sintactica en horizontes largos. El segundo, Null-Key Attention, amplia la atencion de prefijo con una clave nula aprendida de valor cero y RoPE de fase continua, de modo que los tokens nuevos pueden abstenerse de atender al prefijo mientras se refuerza la copia literal en fragmentos repetidos.

La decodificacion se realiza mediante arboles paralelos enmascarados: el drafter propone varios candidatos en paralelo y expande las ramas de mayor probabilidad en profundidad paralela constante, con una latencia reportada de aproximadamente 2,25 ms en CUDA Graph para K=32. El modelo dispone de tokenizer BPE a nivel de byte propio (`drafter_tokenizer.json`, 32.768 tokens), independiente del vocabulario del modelo objetivo.

No se han publicado en la informacion disponible datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. El checkpoint publicado corresponde al paso 72.000 (`step_72000.pt`) y la configuracion se corresponde con `config/drafter/spancast_98m.yaml`.

## Capacidades

- Generacion de borradores de tokens para decodificacion especulativa sobre modelos objetivo de 3B a 32B.
- Transferencia zero-shot a 17 modelos objetivo de 15 familias sin ajuste fino especifico.
- Decodificacion paralela en arbol con profundidad constante (~2,25 ms a K=32 en CUDA Graph).
- Copia literal reforzada en fragmentos repetidos gracias a Null-Key Attention.
- Integracion con vLLM (v0.32+) y SGLang 1.0+ mediante el plugin `spancast-serving` sin parches al codigo fuente.
- Modo adaptativo a roofline (`mode="auto"`): arbol de 127 nodos con concurrencia 1 y span por lotes con concurrencia >= 2.
- Enfoque especifico en generacion de codigo (tag `code-generation` y benchmark `canitedit` en los scripts de evaluacion).
- No se documentan capacidades de vision, audio, tool calling ni agentes; el modelo es exclusivamente un drafter de texto.

## Casos de uso

- Servicio de inferencia de codigo en produccion con vLLM: desplegar un modelo objetivo como Falcon3-7B-Instruct o Qwen3-8B junto a Spancast como drafter reduce la latencia inter-token de 5,79 a 1,50 ms/tok y de 6,61 a 1,90 ms/tok respectivamente, manteniendo el modelo objetivo intacto.
- Plataformas multi-modelo con un unico drafter: al no requerir ajuste fino por modelo objetivo, un solo checkpoint de 98,6M parametros sirve para todas las familias soportadas (Llama, Qwen, Gemma, StarCoder2, GLM, entre otras), simplificando el mantenimiento del stack.
- Asistentes de autocompletado de codigo en IDE: la profundidad paralela constante y la latencia de ~2,25 ms a K=32 permiten generar candidatos en el tiempo de respuesta percibido por el usuario.
- Evaluacion de modelos grandes en investigacion: Spancast acelera modelos de 27B-32B (Gemma-3-27B, Qwen2.5-32B, GLM-4-32B) con factores de 4,27x a 4,84x, reduciendo el coste de experimentacion con modelos que de otro modo serian lentos en batch 1.
- Servicio con SGLang y backend FlashInfer: la integracion zero-patch permite activar la decodificacion especulativa con `--speculative-algorithm SPANCAST` y `--speculative-num-draft-tokens 17` sin modificar el servidor.
- Reproduccion de resultados academicos: el repositorio de inferencia incluye scripts (`run_inference.sh`) para evaluar sobre benchmarks como `canitedit` con modelos como `qwen3_8b`, util para validar la transferencia zero-shot en entornos propios.
- Optimizacion de throughput en despliegues con concurrencia: el modo `auto` cambia de arbol de 127 nodos a span por lotes cuando la concurrencia es >= 2, adaptandose al regimen de memoria del servidor.

## Benchmarks y rendimiento

Resultados zero-shot publicados en la model card: media de longitud de aceptacion (tau), latencia inter-token (ITL) y speedup wall-clock bajo decodificacion greedy, `bfloat16`, batch size 1, longitud maxima 8.192, en NVIDIA H100.

| Modelo objetivo | Familia | AR ITL (ms/tok) | Spancast tau | Spancast ITL (ms/tok) | Speedup |
|---|---|---:|---:|---:|---:|
| SmolLM3-3B | HuggingFace SmolLM | 3,36 | 8,17 | 1,08 | 3,11x |
| Phi-4-mini | Microsoft Phi | 3,80 | 7,81 | 1,30 | 2,92x |
| Falcon3-7B | TII Falcon | 5,79 | 8,30 | 1,50 | 3,86x |
| OLMo-2-7B | AI2 OLMo | 6,03 | 6,79 | 1,80 | 3,35x |
| EXAONE-3.5-7.8B | LG EXAONE | 6,26 | 6,59 | 1,79 | 3,50x |
| Qwen3-8B | Alibaba Qwen3 | 6,61 | 6,98 | 1,90 | 3,48x |
| Llama-3.1-8B | Meta Llama | 6,16 | 7,49 | 1,64 | 3,76x |
| OpenCoder-8B | OpenCoder | 6,02 | 8,15 | 1,52 | 3,96x |
| Granite-3.3-8B | IBM Granite | 6,94 | 8,12 | 1,88 | 3,69x |
| InternLM3-8B | Shanghai AI Lab | 7,28 | 6,20 | 2,17 | 3,35x |
| Yi-1.5-9B | 01.AI Yi | 7,62 | 9,17 | 1,75 | 4,35x |
| Qwen3-14B | Alibaba Qwen3 | 11,03 | 7,17 | 2,93 | 3,76x |
| StarCoder2-15B | BigCode StarCoder2 | 12,11 | 9,02 | 2,41 | 5,02x |
| Gemma-3-27B | Google Gemma | 21,06 | 10,31 | 4,35 | 4,84x |
| Muse-Glimmer-30B | Meta Muse | 21,16 | 7,61 | 5,80 | 3,65x |
| Qwen2.5-32B | Alibaba Qwen2.5 | 24,26 | 6,88 | 5,68 | 4,27x |
| GLM-4-32B | Zhipu GLM | 24,14 | 7,83 | 5,33 | 4,53x |

La model card indica que la evaluacion cubre 18 benchmarks y 17 modelos objetivo. No se han publicado en la informacion disponible resultados de MMLU, HumanEval o GSM8K del drafter, ya que no es un modelo generativo autonomo.

## Requisitos de hardware

- VRAM estimada para el drafter: el repositorio ocupa 0,8 GB y el checkpoint tiene 98,6M parametros; en `bfloat16` los pesos ocupan aproximadamente 0,2 GB, mas el coste del arbol de borradores y el estado recurrente.
- El cuello de botella real de VRAM lo marca el modelo objetivo (de 3B a 32B); el drafter anade una huella marginal.
- GPU de referencia en los benchmarks: NVIDIA H100, con backend `FLASH_ATTN` en vLLM o `flashinfer` en SGLang.
- El uso de CUDA Graph para la latencia de ~2,25 ms a K=32 implica GPU NVIDIA; no se documenta soporte CPU.
- Opciones de despliegue: vLLM v0.32+ con `--speculative-config '{"method":"spancast",...}'`, SGLang 1.0+ con `--speculative-algorithm SPANCAST`, y evaluacion standalone mediante el repositorio de GitHub con `run_inference.sh`.
- No se documenta compatibilidad con llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput reportados: ITL de 1,08 ms/tok con SmolLM3-3B hasta 5,80 ms/tok con Muse-Glimmer-30B, con speedups de 2,92x a 5,02x en H100 a batch 1.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Spancast | Drafter no-Transformer | 98,6M | No disponible (evaluado a 8.192) | Zero-shot sobre 17 objetivos | No disponible | Hugging Face + plugin vLLM/SGLang |
| Drafters destilados tipo EAGLE | Drafter Transformer | Variable (tipicamente cientos de M) | Depende del objetivo | Requiere ajuste por modelo objetivo | Segun el modelo base | Repositorios de investigacion |
| Medusa heads | Cabezas especulativas | Variable (decenas de M por modelo) | Depende del objetivo | Requiere entrenamiento por modelo objetivo | Segun el modelo base | Repositorios de investigacion |
| Lookahead decoding | Metodo sin drafter | No aplica | Depende del objetivo | Sin modelo adicional, menor speedup tipico | No aplica | Integraciones en frameworks |

La ventaja diferencial de Spancast es la transferencia zero-shot con un unico checkpoint y vocabulario independiente, frente a EAGLE o Medusa, que exigen entrenar un drafter o cabezas por cada modelo objetivo. No se dispone de datos comparativos de speedup frente a esas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar el uso comercial sin consultar al autor; el repositorio de Hugging Face no declara licencia.
- Idiomas soportados no disponibles: el entrenamiento y la evaluacion se centran en generacion de codigo en texto plano; no hay evidencia de rendimiento multilingue.
- Longitud de contexto no declarada explicitamente; los resultados se limitan a 8.192 tokens y no se documenta comportamiento mas alla.
- Los speedups publicados se miden en H100 con batch size 1 y decodificacion greedy; el rendimiento en otras GPU, batch mayor o muestreo no esta documentado.
- El modelo es un drafter: no debe usarse como generador autonomo, ya que su salida son candidatos que requieren verificacion por el modelo objetivo.
- El tokenizer independiente (32.768 tokens) implica remapeo entre vocabularios, lo que puede introducir ineficiencias en dominios con vocabulario muy especializado.
- El plugin `spancast-serving` y las versiones minimas de vLLM (v0.32+) y SGLang (1.0+) son dependencias criticas; versiones anteriores no son compatibles.
- No se documentan sesgos conocidos ni tasas de alucinacion del drafter; al ser verificado por el modelo objetivo, el riesgo de alucinacion final recae en el modelo objetivo.
- El paper tiene identificador arXiv:2612.05048 y el modelo se creo en diciembre de 2026; conviene verificar la vigencia de los resultados y del plugin antes de adoptarlo en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Hoyant-Su/Spancast
- Paper: https://arxiv.org/abs/2612.05048
- Pagina del proyecto: https://hoyant-su.github.io/Spancast/
- Codigo en GitHub: https://github.com/Hoyant-Su/Spancast
- Plugin de serving en PyPI: https://pypi.org/project/spancast-serving/
