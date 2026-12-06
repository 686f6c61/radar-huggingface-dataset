# karwin7664/VX-P6-Uncensored-FITQ-4.2bpw

## Resumen
VX-P6-Uncensored-FITQ-4.2bpw es una cuantización GGUF de tipo FITQ-128 (Hadamard-trellis) del modelo Qwen3.8-Flash-Next-Uncensored, un transformer MoE de aproximadamente 176.900 millones de parámetros totales. La publica el usuario karwin7664 y está pensada exclusivamente para el motor de inferencia VoltaXceed (a partir de v0.1.8), no para llama.cpp estándar, porque emplea tipos de tensor GGUF nativos FITQ_T2..FITQ_T5 (identificadores 58..63) que el upstream no decodifica.

La receta es "calibration-free": no usa imatrix ni dataset de calibración. Aplica FITQ_T4 a las proyecciones gate/up/down del MoE, mantiene las proyecciones densas en Q8_0 sin pérdida y el router en BF16 (SQNR 22,24 dB). El resultado son 67,63 GB de shards de núcleo en GPU a 4,30 bpw, más 28,80 GB de PLE en IQ4_NL residentes en RAM. El objetivo es ejecutar un MoE de gran tamaño en 80 GB de VRAM, por ejemplo 5× V100-16GB o 3× V100-32GB.

Su relevancia práctica es doble: por un lado demuestra una vía de cuantización de 4 bits que iguala o supera a un Q4 estándar (T4-IQ4XS) con menor tamaño y sin imatrix; por otro, incluye un drafter universal mtp.vxd de 1,89 GB para decodificación especulativa. La licencia es Apache-2.0 y los idiomas declarados son inglés, coreano y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (base Qwen3.8-Flash-Next, familia qwen4exp) |
| Parametros totales | 176.943.899.520 (~176,9 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la tabla de tiers menciona 128K f16 KV para el tier 3.4bpw) |
| Tipos de cuantizacion | FITQ-128 (FITQ_T4 en gate/up/down), Q8_0 sin perdida en proyecciones densas, BF16 en router, IQ4_NL para PLE |
| Idiomas soportados | en, ko, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (5 shards, tipos nativos FITQ_T2..FITQ_T5) |
| Bits por peso (nucleo) | 4,30 bpw |
| Tamano del nucleo en GPU | 67,63 GB |
| PLE en RAM | 28,80 GB (IQ4_NL) |
| Drafter incluido | mtp.vxd universal, 1,89 GB |
| Motor compatible | VoltaXceed >= v0.1.8 (rama feat/qfn-fitq-2p5-4p5); llama.cpp estandar no soportado |
| Hardware objetivo | 80 GB VRAM (5× V100-16GB, 3× V100-32GB o 64 GB de offload ligero a RAM) |
| Tamano del repo | 98,3 GB |
| Descargas / likes | 144 / 0 |

## Arquitectura y entrenamiento
El modelo base es un transformer con mezcla de expertos (MoE) de la familia qwen4exp, del que no se detallan en la información disponible el número de expertos, el ratio de activación ni la composición exacta del dataset de preentrenamiento. La ficha del autor no documenta el número de tokens de entrenamiento ni si hubo fases de RLHF o DPO; el pipeline declarado es text-generation y la variante base es una versión "uncensored" derivada de Qwen3.8-Flash-Next.

La innovación técnica está en la cuantización, no en el entrenamiento. FITQ-128 combina una transformada de Hadamard con un esquema trellis de 128 estados y se aplica sin imatrix, es decir, sin calibración sobre datos: el autor reporta que el resultado a 4,30 bpw (KL_mean 0,00731 frente a Q8_0) supera al Q4 estándar T4-IQ4XS (70,6 GB, KL_mean 0,00743) siendo 3 GB más pequeño. Las proyecciones densas se conservan en Q8_0 sin pérdida y el router se mantiene en BF16 para no degradar la selección de expertos. Además se incluye un drafter mtp.vxd para decodificación especulativa, con soporte de decodificación estricta sin relajación (--no-relax) en VoltaXceed.

## Capacidades
- Generación de texto conversacional multi-turno, con pipeline text-generation y endpoints compatibles.
- Razonamiento y respuesta en inglés, coreano y chino; no se declaran otros idiomas.
- Variante "uncensored": el modelo base ha sido desinhibido respecto a los filtros del original, según la denominación del autor.
- Decodificación especulativa nativa mediante el drafter mtp.vxd incluido, y compatibilidad con drafters auxiliares 4+1 (vx-p6-ko-dmtp y vx-p6-ko-dflash2-gen3) a través del soporte Q8_0 de embeddings y cabeza en VoltaXceed.
- Servido como API compatible con OpenAI y Ollama mediante el subcomando `vx serve`.
- No se documentan en la información disponible capacidades de visión, audio, tool calling ni agentes multi-paso.

## Casos de uso
- Despliegue de un MoE de ~177 B en infraestructura V100 heredada: con 5× V100-16GB (80 GB) se mantiene el 100 % de residencia en VRAM y se obtienen 95,31 tok/s con lote concurrente R=8, lo que permite reutilizar clústeres antiguos para inferencia de gran modelo.
- Servicio de chat compatible con OpenAI: el subcomando `vx serve` expone un endpoint HTTP local que se puede integrar en aplicaciones existentes que ya consumen la API de OpenAI, sin cambiar el cliente.
- Generación de contenido en coreano y chino: al declarar en, ko y zh, es adecuado para asistentes o herramientas editoriales dirigidas a esos mercados.
- Investigación sobre cuantización sin calibración: sirve como referencia reproducible para comparar FITQ-128 frente a imatrix (NL3-XXS, NL3-CNY256) y frente a Q4 estándar con métricas KL sobre 307 posiciones.
- Evaluación de decodificación especulativa: el drafter mtp.vxd incluido y los drafters auxiliares permiten medir aceleraciones y validar el modo estricto (`--no-relax`) en pipelines de investigación.
- Prototipado de asistentes sin restricciones de contenido: la variante uncensored encaja en entornos de investigación controlados donde se necesita estudiar el comportamiento del modelo sin rechazos, asumiendo los riesgos descritos abajo.

## Benchmarks y rendimiento
Los datos publicados por el autor son métricas de fidelidad de cuantización frente a Q8_0 y de throughput, no benchmarks de tareas (MMLU, HumanEval, GSM8K no aparecen en la información disponible).

| Metrica | VX-P6-FITQ-4.2bpw | T4-IQ4XS (Q4 estandar) | NL3-CNY256 (imatrix 300K) | NL3-XXS (imatrix 300K) |
|---|---|---|---|---|
| Tamano del nucleo | 67,63 GB (4,30 bpw) | 70,6 GB (4,36 bpw) | 55,5 GB (3,53 bpw) | 46,5 GB (2,97 bpw) |
| KL_mean vs Q8_0 | 0,00731 | 0,00743 | 0,02789 | 0,05716 |
| KL_med vs Q8_0 | 0,00011 | 0,00010 | 0,00114 | 0,00166 |
| argmax (307 posiciones) | 300/307 (97,7 %) | 301/307 (98,0 %) | 298/307 (97,1 %) | 292/307 (95,1 %) |
| VRAM recomendada | 80 GB | 80 GB | 64 GB | 48 GB |

Rendimiento medido en 5× V100-16GB (80 GB, PP-5, 0 misses): 95,31 tok/s con lote concurrente R=8 y residencia completa en VRAM. No se han publicado resultados de benchmarks de tareas en la información disponible.

## Requisitos de hardware
- VRAM: 80 GB para el núcleo en GPU (67,63 GB) más margen para KV cache y buffers; el autor cita 5× V100-16GB o 3× V100-32GB.
- RAM: 28,80 GB adicionales para el PLE en IQ4_NL, o 64 GB de offload ligero si se reduce la VRAM dedicada.
- GPU recomendadas: V100-16GB y V100-32GB son el objetivo declarado; no se documenta soporte para A100, H100 ni RTX 4090 en la información disponible.
- GPU de consumo: no cabe en ninguna GPU consumer actual por el tamaño del núcleo; requeriría offload masivo a RAM no validado por el autor.
- Despliegue: exclusivamente VoltaXceed >= v0.1.8 (compilación `build-volta/vx`), con subcomandos `vx chat` y `vx serve` (API OpenAI/Ollama). llama.cpp estándar no decodifica los tipos FITQ; para ese caso el autor remite al tier VX-P6-Uncensored-T4-IQ4XS-IQ4NL.
- Latencia y throughput: 95,31 tok/s con R=8 en 5× V100-16GB; no se publican cifras para lote unitario ni para otras configuraciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tamano / bpw | Calidad (KL_mean) | Licencia | Motor |
|---|---|---|---|---|---|---|
| VX-P6-Uncensored-FITQ-4.2bpw | ~176,9 B MoE | no disponible | 67,63 GB / 4,30 | 0,00731 | Apache-2.0 | VoltaXceed |
| VX-P6-Uncensored-FITQ-3.4bpw | ~176,9 B MoE | 128K f16 KV (segun tabla) | 55,04 GB / 3,50 | 0,01124 | Apache-2.0 | VoltaXceed |
| VX-P6-Uncensored-T4-IQ4XS-IQ4NL | ~176,9 B MoE | no disponible | 70,6 GB / 4,36 | 0,00743 | Apache-2.0 | llama.cpp estandar |
| NL3-CNY256 (referencia imatrix) | no disponible | no disponible | 55,5 GB / 3,53 | 0,02789 | no disponible | no disponible |

## Limitaciones y advertencias
- Compatibilidad restringida: usa tipos de tensor GGUF propietarios (FITQ_T2..FITQ_T5) que solo decodifica VoltaXceed; llama.cpp, Ollama estándar, vLLM y TGI no pueden cargarlo.
- Requiere hardware Volta (V100) o configuraciones de 80 GB; no hay validación publicada en Ampere, Hopper ni Ada.
- El PLE de 28,80 GB vive en RAM, lo que añade latencia y dependencia del ancho de banda de memoria del host.
- Variante uncensored: el modelo base ha sido desinhibido, por lo que puede producir contenido inapropiado o dañino; no es apto para producción orientada al público sin filtros adicionales.
- Riesgo de alucinación inherente a un modelo de ~177 B sin datos de evaluación de tareas publicados; no hay benchmarks MMLU, HumanEval ni GSM8K que permitan calibrar su fiabilidad.
- Cobertura lingüística limitada a inglés, coreano y chino; el castellano no está declarado.
- Licencia Apache-2.0 permite uso comercial, pero la procedencia del modelo base "uncensored" y las obligaciones derivadas de Qwen3.8-Flash-Next deben verificarse antes de desplegar.
- Métricas de calidad basadas en KL sobre solo 307 posiciones y un único juez Q8_0; no sustituyen a una evaluación de tareas.
- Repositorio con 144 descargas y 0 likes: comunidad mínima, sin validación independiente conocida.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/karwin7664/VX-P6-Uncensored-FITQ-4.2bpw
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Variante uncensored: https://huggingface.co/orcarouter/Qwen3.8-Flash-Next-Uncensored
- GGUF intermedio de mradermacher: https://huggingface.co/mradermacher/Qwen3.8-Flash-Next-Uncensored-GGUF
- Motor VoltaXceed: https://github.com/wjsghk7664/VoltaXceed
- Tier compatible con llama.cpp: https://huggingface.co/karwin7664/VX-P6-Uncensored-T4-IQ4XS-IQ4NL
- Drafter auxiliar dmtp: https://huggingface.co/karwin7664/vx-p6-ko-dmtp
- Drafter auxiliar dflash2-gen3: https://huggingface.co/karwin7664/vx-p6-ko-dflash2-gen3
- Tiers de la escala FITQ: https://huggingface.co/karwin7664/VX-P6-Uncensored-FITQ-2.2bpw, https://huggingface.co/karwin7664/VX-P6-Uncensored-FITQ-2.8bpw, https://huggingface.co/karwin7664/VX-P6-Uncensored-FITQ-3.4bpw, https://huggingface.co/karwin7664/VX-P6-Uncensored-FITQ-3.7bpw, https://huggingface.co/karwin7664/VX-P6-Uncensored-FITQ-4.5bpw, https://huggingface.co/karwin7664/VX-P6-Uncensored-FITQ-5.1bpw
