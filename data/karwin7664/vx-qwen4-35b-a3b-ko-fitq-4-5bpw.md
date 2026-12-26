# karwin7664/VX-Qwen4-35B-A3B-KO-FITQ-4.5bpw

## Resumen

VX-Qwen4-35B-A3B-KO-FITQ-4.5bpw es una cuantizacion GGUF-nativa en formato FITQ-128 a 4,5 bits por peso del modelo base Qwen/Qwen4-35B-A3B, publicada por el usuario karwin7664 dentro del ecosistema CUDAXceed. El modelo conserva la arquitectura MoE del original (40 capas, H = 2048, 256 expertos enrutados con 8 activos mas 1 compartido, d.ff = 512) y anade una adaptacion especifica al coreano mediante una LoRA denominada KO-LoRA (m = 0.15) que, segun el autor, reduce la probabilidad de fuga de tokens extranjeros no protegidos en un factor de 87,7x (de 1,9206 % a 0,0219 %).

La cuantizacion es "calibration-free" (sin imatrix): emplea FITQ_T4 para las matrices gate/up, FITQ_T5 para down, proyecciones densas en Q8_0 con la mencionada LoRA coreana, routers en BF16 y un borrador MTP (multi-token prediction) oficial incrustado correspondiente a la actualizacion del 7 de diciembre de 2026 de Qwen4-35B-A3B, junto con un vocabulario de borrador de 64K preservando Hangul. El resultado ocupa unos 21,86 GB en GPU mas 11,52 GB de shard PLE IQ4_NL residente en RAM.

Su relevancia actual es doble: por un lado, demuestra una receta de cuantizacion sin calibracion que mantiene una divergencia KL media de 0,07574 frente a la variante KO-Q8_0 (medida sobre 4.946 posiciones en 27 prompts), y por otro permite ejecutar un MoE de 35B con decodificacion especulativa y KV en f16 a 128K sobre hardware Volta antiguo (V100), un segmento habitualmente excluido de los stacks modernos de inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), 40 capas, H = 2048, 256 expertos enrutados con 8 activos + 1 experto compartido, d.ff = 512 |
| Parametros totales | 56.376.690.560 (metadatos del Hub); el nombre comercial indica 35B-A3B |
| Parametros activos | Aproximadamente 3B (segun la nomenclatura A3B del modelo base) |
| Longitud de contexto | No disponible de forma explicita; la documentacion menciona configuraciones con KV f16 de 128K en 4x V100-16GB |
| Tipos de cuantizacion | FITQ-128 a 4,5 bpw: FITQ_T4 (gate/up), FITQ_T5 (down), Q8_0 en proyecciones densas, BF16 en routers, IQ4_NL en shard PLE y expertos del MTP |
| Idiomas soportados | Coreano (ko), ingles (en), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (tipos nativos FITQ_T2..FITQ_T5, ids 58..63) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del MoE Qwen4-35B-A3B (denominado internamente "qwen4exp" en la model card). La arquitectura mantiene las 40 capas, dimension oculta 2048 y 256 expertos enrutados con 8 activos mas 1 compartido, con dimension de feed-forward por experto de 512. Sobre esa base, el autor aplica una receta FITQ-128 sin imatrix: las matrices de la puerta y subida usan el tipo de tensor FITQ_T4, las de bajada FITQ_T5 y las proyecciones densas se almacenan en Q8_0. Los routers permanecen en BF16, con una relacion senal-ruido de cuantizacion (SQNR) reportada de 22,25 dB y 27,95 dB.

La adaptacion linguistica se realiza mediante KO-LoRA con magnitud m = 0.15 incorporada en las proyecciones densas Q8_0, disenada para reducir las fugas hacia tokens de otros alfabetos. Se complementa con una guarda de idioma en el motor (`--lang-guard auto`) que, segun el autor, lleva las fugas CJK a 0/15 en el conjunto komix15 sin interferir con prompts en chino o japones ni con peticiones JSON/GBNF. Ademas, el repo incrusta el borrador MTP oficial del 7 de diciembre de 2026, correspondiente al commit e45bb95 del modelo base, con proyecciones densas en Q8_0 y expertos en IQ4_NL, mas el vocabulario de borrador de 64K con Hangul. No se dispone de informacion sobre el numero de tokens de entrenamiento ni sobre las etapas de RLHF/DPO del modelo base en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional en coreano, ingles y chino.
- Razonamiento y matematicas propias del modelo base Qwen4-35B-A3B (sin cifras especificas publicadas).
- Generacion de codigo (capacidad heredada del modelo base; sin benchmarks en la informacion disponible).
- Decodificacion especulativa mediante el borrador MTP oficial incrustado y, opcionalmente, con un borrador auxiliar de 770 MiB.
- Compatibilidad con peticiones estructuradas JSON/GBNF, que segun el autor pasan sin modificacion por la guarda de idioma.
- Adaptacion especifica al coreano con reduccion de fugas a tokens extranjeros.
- Etiquetas think heredadas del modelo base (mencionadas implicitamente en la configuracion de chat, no detalladas en la informacion disponible).
- Tool calling y function calling: no documentado explicitamente en la informacion proporcionada.
- Vision, audio y modalidades adicionales: no disponibles.

## Casos de uso

- Atencion al cliente en coreano: el modelo puede mantener conversaciones multi-turno en coreano con hasta 128K de contexto en configuraciones de KV en f16 y 4x V100, y la guarda de idioma evita respuestas contaminadas con caracteres chinos o japoneses, un fallo habitual en modelos multilingues.
- Asistentes de codigo en entornos con GPU Volta: un MoE con 8 expertos activos y decodificacion especulativa MTP resulta adecuado para completar codigo en pipelines locales sobre V100, hardware con abundante oferta de segunda mano.
- Generacion de texto estructurado (JSON/GBNF): la model card indica que las peticiones estructuradas pasan intactas a traves de la guarda de idioma, lo que permite usarlo en extraccion de datos o validacion de esquemas.
- Entrenamiento y evaluacion de tecnicas de cuantizacion: el repositorio incluye mediciones de divergencia KL frente a KO-Q8_0 que sirven como referencia para investigadores que comparan recetas FITQ con imatrix o con metodos sin calibracion.
- Despliegue en servidores con RAM compartida: el shard PLE IQ4_NL de 11,52 GB puede residir en memoria del host, lo que permite ejecutar el modelo en nodos con GPU modestas pero RAM abundante.
- Decodificacion especulativa con borrador auxiliar: se puede emparejar con Qwen4-35B-A3B-KO-DMTP-v3 (770 MiB) en una V100 auxiliar para investigar aceleracion de inferencia en MoE sobre arquitecturas antiguas.
- Evaluacion comparativa de fidelidad de cuantizacion: la metrica de argmax coincidente del 90,17 % frente a Q8_0 y la KL p95 de 0,29241 permiten a ingenieros decidir si 4,5 bpw es aceptable para su tarea antes de desplegar.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| KL media frente a KO-Q8_0 (27 prompts, 4.946 posiciones) | 0,07574 [0,0626; 0,0899] (IC bootstrap al 95 %) |
| KL mediana | 0,01422 |
| KL p95 | 0,29241 |
| Coincidencia de argmax con Q8_0 | 90,17 % (4.460/4.946) |
| SQNR routers BF16 | 22,25 dB / 27,95 dB |
| Reduccion de fuga de tokens extranjeros (KO-LoRA) | 87,7x (1,9206 % -> 0,0219 %) |
| Fugas CJK en komix15 con guarda de idioma | 0/15 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Los datos de rendimiento en inferencia (throughput y latencia) aparecen truncados en la model card proporcionada: solo se menciona la configuracion de 4x V100-16GB NVLink a reloj de stock de 877,5 MHz, sin cifras de tokens por segundo.

## Requisitos de hardware

- VRAM estimada: 21,86 GB para el nucleo del modelo en GPU, mas 11,52 GB de shard PLE IQ4_NL que puede cargarse en RAM del host.
- GPU recomendadas: 4x Tesla V100-16GB con NVLink para la configuracion de 128K de contexto con KV en f16; 1x V100-32GB como configuracion de una sola tarjeta; 2x V100-16GB como configuracion "Flagship" con 0 fallos segun el autor.
- Compatibilidad con consumer GPU: no se indica soporte en tarjetas de consumo; el ecosistema CUDAXceed cubre Turing (2080 Ti, T4), Ada (RTX 40), Ampere y Blackwell, por lo que modelos como la RTX 4090 podrian ejecutarlo a traves de AdaXceed si la memoria alcanza, aunque el autor no publica pruebas en esas tarjetas.
- Motores de despliegue: VoltaXceed (obligatorio para los tipos de tensor FITQ nativos), CUDAXceed como hub unificado y forks por arquitectura (AmpereXceed, TuringXceed, AdaXceed, BlackwellXceed). Para llama.cpp o vLLM no hay soporte documentado de los tipos FITQ; el autor remite a la variante KO-Q8_0 para compatibilidad con llama.cpp.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| VX-Qwen4-35B-A3B-KO-FITQ-4.5bpw | 56.376.690.560 totales, ~3B activos | Hasta 128K (KV f16, 4x V100) | GGUF FITQ-128 a 4,5 bpw | Apache-2.0 | Loop adaptada al coreano, MTP oficial incrustado, requiere VoltaXceed |
| Qwen/Qwen4-35B-A3B | 35B-A3B (MoE) | No disponible | Pesos completos | Apache-2.0 | Modelo base sin adaptacion coreana ni cuantizacion FITQ |
| karwin7664/VX-Qwen4-35B-A3B-KO-Q8_0 | Mismo modelo base | No disponible | GGUF Q8_0 | Apache-2.0 | Variante de 8 bits compatible con llama.cpp, usada como referencia de calidad |
| karwin7664/Qwen4-35B-A3B-KO-DMTP-v3 | Borrador auxiliar (770 MiB) | No aplica | Borrador MTP | No disponible | Complemento opcional para decodificacion especulativa, no un modelo independiente |

## Limitaciones y advertencias

- La cuantizacion FITQ-128 sin imatrix introduce una divergencia frente a Q8_0 no despreciable en la cola (KL p95 de 0,29241), por lo que tareas sensibles a la precision pueden requerir la variante de 8 bits.
- Requiere un motor especifico (VoltaXceed o forks de CUDAXceed) que soporte los tipos de tensor FITQ; no es un GGUF estandar utilizable sin mas en llama.cpp, Ollama o vLLM.
- La licencia Apache-2.0 procede del modelo base, pero la cadena de cuantizacion y el ecosistema Xceed son mantenidos por un autor individual, con el riesgo de continuidad que ello implica.
- La LoRA coreana esta pensada para preservar el coreano y controlar fugas de otros alfabetos; su comportamiento fuera de los idiomas declarados (ko, en, zh) no esta documentado y puede degradar la calidad en prompts en castellano u otras lenguas.
- La guarda de idioma es una funcionalidad del motor de inferencia, no del archivo de pesos: sin activarla explicitamente (`--lang-guard auto`) no se aplica la reduccion de fugas reportada.
- No hay resultados de benchmarks academicos publicados ni evaluaciones independientes; todas las metricas proceden del autor.
- Los metadatos del Hub indican 56.376.690.560 parametros, muy por encima de los 35B que sugiere el nombre; conviene verificar el total real en el archivo GGUF antes de dimensionar infraestructura.
- No se documentan capacidades de tool calling, vision ni audio; si la aplicacion depende de ellas, deben validarse experimentalmente.

## Enlaces

- Hugging Face: https://huggingface.co/karwin7664/VX-Qwen4-35B-A3B-KO-FITQ-4.5bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Hub CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- Fork principal VoltaXceed: https://github.com/wjsghk7664/VoltaXceed
- Fork AmpereXceed: https://github.com/wjsghk7664/AmpereXceed
- Fork TuringXceed: https://github.com/wjsghk7664/TuringXceed
- Fork AdaXceed: https://github.com/wjsghk7664/AdaXceed
- Fork BlackwellXceed: https://github.com/wjsghk7664/BlackwellXceed
- Herramienta de cuantizacion fitq-Volta: https://github.com/wjsghk7664/fitq-Volta
- Simulador y configuracion de GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- Perfil X: https://x.com/CudaXceed
- Patrocinio: https://github.com/sponsors/wjsghk7664
- Variante Q8_0 compatible con llama.cpp: https://huggingface.co/karwin7664/VX-Qwen4-35B-A3B-KO-Q8_0
- Borrador auxiliar DMTP-v3: https://huggingface.co/karwin7664/Qwen4-35B-A3B-KO-DMTP-v3
