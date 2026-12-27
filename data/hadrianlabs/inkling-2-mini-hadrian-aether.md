# HadrianLabs/Inkling-2-Mini-Hadrian-Aether

## Resumen

Hadrian-Inkling-2-Mini-Hadrian-Aether es una cuantización empaquetada del modelo multimodal thinkingmachines/Inkling-2-Mini, publicada por Hadrian Labs, un laboratorio de IA con sede en Nueva Zelanda. Se distribuye en formato `.aether` (AETHERMF v2), un contenedor único y autocontenido diseñado para el motor de inferencia open source Hadrian Aether v1.0.2 o superior, con empaquetado NVFP4 nativo de Blackwell.

El modelo es un MoE multimodal (image-text-to-text) con torre de visión `inkling2v` embebida, un borrador DFlash 2 para decodificación especulativa y una ventana de contexto de 1.048.576 tokens, todo preservado tras la cuantización. Su propuesta principal es ofrecer una alternativa de alta fidelidad frente a cuantizaciones GGUF: el pack NVFP4 alcanza 6,4754 de perplejidad en WikiText-2 frente a 6,4828 de la referencia GGUF UD-Q8_K_XL, con 16,47 GiB frente a 21,30 GiB.

Es relevante ahora porque demuestra que cuantizar en NVFP4 con precisión mixta calibrada en las capas críticas permite igualar o superar una cuantización de 8 bits en calidad, reduciendo el tamaño del checkpoint y habilitando despliegue en GPU de 24 GB o menos. El caso más extremo es la variante Compact, de 15,04 GiB, que cabe con el 100 % en VRAM tra la GPU de 16 GB de Blackwell con contexto de 16K a 64K.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (etiqueta `inkling2_loop`, `moe`), multimodal con torre de visión ViT `inkling2v` embebida |
| Parámetros totales | No disponible |
| Parámetros activos | No disponible (es MoE, pero el autor no publica el recuento) |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantización | NVFP4 (bit-exact en L0-L19; mixta calibrada NVFP4 en las capas BF16 Coda L20-L23); Compact: IQ2_S en L0-5, IQ3_S en L6-11, NVFP4 en L12-23; tronco denso Q8_0, embeddings y cabezales BF16, routers/normas/sesgos F32 |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | AETHERMF v2 (`.aether`); el modelo base se referencia también en GGUF (`UD-Q8_K_XL`, `Compact-IQ3_M`) |

| Variante | Tamaño | Receta de capas |
|---|---|---|
| Hadrian-Inkling-2-Mini-NVFP4.aether | 16,47 GiB | 24/24 NVFP4, sin capas de 2/3 bits |
| Hadrian-Inkling-2-Mini-Compact.aether | 15,04 GiB | L0-5 IQ2_S, L6-11 IQ3_S, L12-23 NVFP4 (down=IQ4_NL) |

## Arquitectura y entrenamiento

El modelo base Inkling-2-Mini es un modelo de mezcla de expertos (MoE) con capacidades visuales, identificado en los tags como `inkling2_loop` y `moe`. Hadrian Labs no modifica la arquitectura sino que la cuantiza: la capa de atención y los controladores de bucle se mantienen en BF16, los routers y normas en F32, el tronco denso en Q8_0 y la mayoría de los bloques MoE en NVFP4. Las capas L20-L23 (denominadas Coda, originalmente en BF16) reciben una cuantización NVFP4 calibrada que, según el autor, reduce el error de reconstrucción entre un 29,7 % y un 35,9 % frente a redondeo a más próximo (RTN) ingenuo.

El paquete `.aether` integra además dos componentes que en GGUF requerirían archivos separados: un drafter de bloques DFlash 2 (`incoai/Inkling-2-Mini-DFlash2`, 0,49 GiB de VRAM) que proporciona entre 1,88x y 2,00x de aceleración de decodificación, y la torre de visión `inkling2v` en BF16 que se carga dinámicamente cuando se envían imágenes (0 GiB de VRAM en reposo). El autor no documenta datos de entrenamiento del modelo base (número de tokens, composición del dataset, RLHF/DPO); esa información no está disponible en el repositorio. Se conservan las etiquetas think y los controles de `reasoning_effort` del modelo original.

## Capacidades

- Generación de texto en inglés con razonamiento y control de esfuerzo (`reasoning_effort`, evaluado con `effort=0`).
- Generación y ejecución de código; HumanEval pass@1 del 95,12 % en el pack NVFP4.
- Razonamiento en varias etapas y memoria conductual de conversación (98,00 % en el test de 200 casos de la variante Compact).
- Entrada de imágenes junto con texto (pipeline image-text-to-text) mediante la torre ViT `inkling2v`.
- Ventana de contexto de 1.048.576 tokens, útil para documentos extensos y repositorios.
- Decodificación especulativa integrada con DFlash 2 para acelerar la inferencia.
- Compatibilidad con etiquetas think y control del presupuesto de razonamiento.
- Soporte de tool calling y agentes: no disponible de forma explícita en la documentación proporcionada.

## Casos de uso

- Análisis de documentación extensa: gracias a la ventana de 1.048.576 tokens, el modelo puede ingerir libros técnicos, expedientes o repositorios completos sin truncar y responder preguntas que cruzan decenas de secciones.
- Generación de código en producción: con un 95,12 % de pass@1 en HumanEval puede usarse como asistente de programación en pipelines de revisión o generación de pruebas, siempre que se ejecute sobre Blackwell.
- Despliegue en estación de trabajo con GPU de 16 GB: la variante Compact ofrece el 100 % en VRAM a 15K de contexto y 155,1 tok/s de decodificación en una RTX 5060 Ti, lo que permite prototipos locales con privacidad total.
- Automatización con imágenes: la torre `inkling2v` embebida permite clasificar capturas, extraer texto de documentos escaneados o responder sobre diagramas sin un segundo proceso de visión.
- Asistente conversacional con memoria de sesión: el 98,00 % de acierto en el test de memoria conductual lo hace apto para chats multi-turno largos en atención al cliente o soporte interno.
- Evaluación comparativa de cuantizaciones: su perplejidad y divergencia KL publicadas lo convierten en referencia para experimentos de compresión NVFP4 frente a GGUF.
- Prefill de documentos largos con baja latencia: con 3.659 tok/s de prefill en frío a 16K de contexto, es viable indexar o resumir lotes de documentos en un servicio por lotes.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados), ejecutados en una RTX 5060 Ti de 16 GB por PCIe Gen 5 con `temperature=0`, `seed=42`, `effort=0` y sin caché de prompt.

| Build | Formato | Tamaño | KLD WikiText-2 | PPL WikiText-2 | Top-1 agreement | HumanEval pass@1 | Memoria conductual |
|---|---|---:|---:|---:|---:|---:|---:|
| Hadrian-Inkling-2-Mini-NVFP4.aether | AETHERMF v2 | 16,47 GiB | 0,01194 | 6,4754 | 95,70 % | 95,12 % (156/164) | 8/8 canary; 40/40 term |
| Hadrian-Inkling-2-Mini-Compact.aether | AETHERMF v2 | 15,04 GiB | 0,02006 | 6,5400 | 93,86 % | 94,51 % (155/164) | 98,00 % (196/200) |
| Hadrian Compact-IQ3_M (referencia GGUF) | GGUF | 11,97 GiB | 0,02728 | 7,2925 | ~92,0 % | 92,68 % (152/164) | ~90,6 % |
| ISTA-DASLab GSQ-RCO | 4-bit pack | - | 0,04001 | 7,2764 | 91,84 % | - | - |
| Unsloth UD-Q8_K_XL (referencia) | GGUF | 21,30 GiB | 0,00000 | 6,4828 | 100,0 % | - (spill de 4 capas) | - |

La referencia de perplejidad base declarada es 6,4828 (UD-Q8_K_XL). Los intervalos de confianza del 95 % de Wilson para HumanEval son [90,7 %, 97,5 %] en NVFP4 y [89,9 %, 97,1 %] en Compact. No se han publicado resultados de benchmarks en MMLU, GSM8K ni otros datasets estándar en la información disponible.

Rendimiento de la variante Compact en RTX 5060 Ti de 16 GB: 155,1 tok/s a 15K de contexto con el 100 % en VRAM; prefill en frío de 3.659 tok/s a 16K (+32 % frente al pack oficial de 19,6 GB); mediana de 181,5 tok/s en HumanEval.

## Requisitos de hardware

- VRAM estimada: 16,47 GiB para NVFP4 y 15,04 GiB para Compact, más 0,49 GiB del drafter DFlash 2; la torre de visión consume 0 GiB en reposo (se carga al recibir imágenes).
- GPU recomendadas: RTX 50-series y RTX PRO Blackwell para servicio en tarjeta única (la Compact cabe en 16 GB; la NVFP4 requiere 24 GB o más para contexto largo). Para multi-GPU no hay especificaciones publicadas.
- Restricción críptica: solo arquitecturas Blackwell, `sm_120` / `sm_121`; no arranca en RTX 40 o anteriores.
- No cabe en GPU consumer no-Blackwell (por ejemplo, RTX 4090), ni es compatible con llama.cpp, Ollama, LM Studio ni TGI.
- Único runtime documentado: Hadrian Aether v1.0.2 o superior, con entregas precompiladas para Windows y Linux; el binario incluye el soporte `inkling2`.
- Latencia y throughput medidos en Compact sobre RTX 5060 Ti: 155,1 tok/s de decodificación a 15K, 181,5 tok/s mediana en HumanEval, 3.659 tok/s de prefill en frío a 16K. Para NVFP4 no se publican cifras de velocidad.

## Comparativa con modelos similares

| Modelo | Formato | Tamaño | Contexto | KLD WT2 | PPL WT2 | HumanEval | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---:|---:|---|---|
| Hadrian Inkling-2-Mini NVFP4 | AETHERMF v2 | 16,47 GiB | 1.048.576 | 0,01194 | 6,4754 | 95,12 % | Apache 2.0 | Aether, Blackwell |
| Hadrian Inkling-2-Mini Compact | AETHERMF v2 | 15,04 GiB | 1.048.576 | 0,02006 | 6,5400 | 94,51 % | Apache 2.0 | Aether, Blackwell |
| Unsloth UD-Q8_K_XL (Inkling-2-Mini) | GGUF | 21,30 GiB | 1.048.576 | 0,00000 (ref) | 6,4828 | no disponible | Apache 2.0 | llama.cpp y derivados |
| ISTA-DASLab GSQ-RCO | 4-bit pack | no disponible | no disponible | 0,04001 | 7,2764 | no disponible | no disponible | no disponible |

En términos de calidad frente a la referencia de 8 bits, el pack NVFP4 iguala la perplejidad con 4,83 GiB menos, a costa de limitar la plataforma a Blackwell y al motor Aether.

## Limitaciones y advertencias

- Solo funciona en GPU NVIDIA Blackwell (`sm_120` / `sm_121`) con el motor Hadrian Aether v1.0.2 o posterior; no hay soporte para llama.cpp, Ollama, LM Studio ni TGI, lo que bloquea despliegues estándar.
- Idioma: el modelo solo declara inglés; el rendimiento en castellano u otros idiomas no está evaluado.
- El empaquetado es de formato propietario (`AETHERMF v2`); migrar a otro runtime exigiría reprocesar los pesos.
- Los benchmarks publicados son de autoría propia, marcados como no verificados y medidos en una única GPU de gama media; no hay resultados de MMLU, GSM8K ni evaluaciones externas independientes.
- La variante Compact degrada calidad de forma medible (KLD 0,02006 frente a 0,01194; PPL 6,54 frente a 6,4754) y su límite de contexto práctico es de 16K a 64K, muy inferior al millón de tokens del modelo.
- El pack NVFP4 en GPU de 16 GB obliga a contexto corto; no se documenta el punto exacto de desbordamiento a RAM.
- Persiste el riesgo de alucinación intrínseco de los modelos de lenguaje; no hay documentación de sesgos del modelo base.
- Licencia Apache 2.0: permite uso comercial sin restricciones adicionales, pero no exime de revisar la licencia del modelo base `thinkingmachines/Inkling-2-Mini`.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; la comunidad y el soporte son mínimos.

## Enlaces

- Repositorio de Hugging Face: https://huggingface.co/HadrianLabs/Inkling-2-Mini-Hadrian-Aether
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Motor de inferencia Hadrian Aether: https://github.com/hadrian-labs/aether
- Organización Hadrian Labs: https://github.com/hadrian-labs
- Drafter DFlash 2: https://huggingface.co/incoai/Inkling-2-Mini-DFlash2
- Dataset WikiText-2: https://huggingface.co/datasets/Salesforce/wikitext
- Dataset HumanEval: https://huggingface.co/datasets/openai/openai_humaneval
