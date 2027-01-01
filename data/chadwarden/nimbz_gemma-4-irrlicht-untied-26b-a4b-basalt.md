# Chadwarden/Nimbz_Gemma-4-Irrlicht-Untied-26B-A4B-basalt

## Resumen

Nimbz_Gemma-4-Irrlicht-Untied-26B-A4B-basalt es un paquete de cuantización en formato Basalt del modelo Irrlicht Untied 26B A4B, un merge de tipo MoE (mixture of experts) construido con mergekit a partir de cuatro ajustes finos de la familia Gemma 4 26B A4B: Gemma-4-26B-A4B-StyleTune-QK-Heretic, Kitchoon V2, google/gemma-4-26B-A4B-it y G4-MeroMero. Lo publica el usuario Chadwarden en Hugging Face y la conversión sigue la receta estándar de gemma4 para Basalt: atención, MLP compartido y cabeza LM en FP8 E4M3, embeddings en BF16, torre de visión en BF16 y un drafter asistente para decodificación especulativa.

El paquete se ofrece en dos variantes que solo difieren en la precisión de los expertos enrutados: NVFP4-F8 (expertos a 4 bits, 17,16 GiB) y MXFP8-F8 (expertos a 8 bits, 27,79 GiB). La primera usa el formato nativo NVFP4 de las GPU Blackwell (sm_120 en adelante) y maximiza cuántos expertos caben en VRAM; la segunda prioriza fidelidad numérica. Ambos packs soportan visión y una ventana de contexto configurable de hasta 262 144 tokens según los comandos de ejecución de la model card.

Su relevancia radica en que permite ejecutar un MoE de 26B parámetros totales con 4B activos en tarjetas consumer de 16 GB, sirviendo parte de los expertos desde RAM, gracias a la cuantización agresiva de los expertos y al drafter asociado. No obstante, el repo registra 0 descargas y 0 likes en el momento de la consulta, y no hay benchmarks propios publicados para este merge concreto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts), con torre de visión y drafter asistente |
| Parametros totales | 26B (A4B: aproximadamente 4B activos por token) |
| Parametros activos | ~4B (segun el sufijo A4B del modelo base) |
| Longitud de contexto | Hasta 262 144 tokens (segun `--max-context 262144` en la model card) |
| Tipos de cuantizacion | Expertos en NVFP4 (4 bits E2M1 con escala UE4M3 por bloque de 16) o MXFP8 (8 bits E4M3 con escala UE8M0 por bloque de 32); atención y MLP compartido en FP8 E4M3; embeddings en BF16; router, normas y escalas en F32 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Basalt (packs `.basalt`); procede de checkpoint BF16 en safetensors |

## Arquitectura y entrenamiento

El modelo base es Irrlicht Untied 26B A4B, un merge con mergekit de cuatro finetunes de Gemma 4 26B A4B, entre ellos google/gemma-4-26B-A4B-it como ancla instructiva. La arquitectura es MoE con 30 capas y 128 expertos enrutados por capa, de anchura 704. La cabeza LM está separada de los embeddings (untied), a diferencia de otros merges de la familia como Orion. El MLP compartido tiene anchura intermedia de 2112 (razón por la cual la model card indica que no se puede cuantizar a 4 bits, ya que 2112 no es múltiplo de 256).

Las dos variantes del paquete se obtienen re-cuantizando una sola vez desde el checkpoint BF16 (11 shards más la cabeza untied, ~50 GB) con la herramienta `tools/convert/convert.py` de Basalt (main, commit `0ef033aee`, era v0.12.0). Se añade el drafter Google gemma-4-26b-a4b-it-assistant para decodificación especulativa. La model card señala que, como el drafter se entrenó sobre el modelo instruct de Google y no sobre este merge, la tasa de aceptación puede ser más baja que en un finetune directo, con impacto en velocidad pero no en fidelidad de la salida. No se detallan en la información disponible los datos de entrenamiento originales del merge (número de tokens, composición del dataset, RLHF o DPO).

## Capacidades

- Generación de texto en el marco de un modelo Gemma 4 con merge multilingüe y ajustes como Kitchoon V2 y un estilo sensible al rol (StyleTune).
- Razonamiento y capacidad instruct heredada de google/gemma-4-26B-A4B-it, aunque el merge mezcla instrucciones de otros finetunes.
- Comprensión de imágenes mediante la torre de visión heredada del checkpoint (sección `vision/mmproj`, 1,11 GiB en BF16).
- Modo MoE con expertos enrutados (30 capas × 128 expertos, anchura 704) que reducen el coste de cómputo por token.
- Decodificación especulativa asistida por un drafter FP8 (Google gemma-4-26b-a4b-it-assistant), integrada en el motor Basalt.
- Tokenizer y plantilla de chat heredados del checkpoint.
- No se documenta en la información disponible soporte explícito de tool calling, function calling, agentes o modo thinking; el repo y la model card no lo detallan.

## Casos de uso

- Razonamiento multimodal en tarjetas de 16 GB: el pack NVFP4-F8 (17,16 GiB) permite servir gran parte de los expertos en VRAM y el resto desde RAM, con visión activable por `--vision dynamic`, adecuado para prototipos con entrada de imagen más texto.
- Preguntas y respuestas con contexto muy largo: la ventana configurable de 262 144 tokens permite resumir documentación extensa o mantener conversaciones multi-turno con historiales muy grandes, aunque el rendimiento dependerá del KV cache en FP16 y de la VRAM disponible.
- Sustituto instructivo con estilo de rol: gracias al componente StyleTune del merge, se puede usar como personaje o asistente con personalidad marcada en entornos tipo chat interactivo.
- Evaluación comparada de cuantizaciones: las dos variantes (NVFP4 y MXFP8) permiten medir en la misma máquina el impacto de la precisión en el cuantizado del router y los expertos frente al BF16, útil para investigar robustez de MoE a baja precisión.
- Experimentación con decodificación especulativa: el drafter asociado permite probar trade-offs de aceptación y latencia en un MoE cuantizado, con la advertencia documentada de que la aceptación puede ser menor para este merge.
- Despliegue local en workstation con GPU Blackwell: el soporte nativo NVFP4 (sm_120) hace que este pack sea relevante en entornos con RTX 50-series o superiores, donde las instrucciones de MMA de NVFP4 son nativas.
- Producción interna de bajo tráfico: al ser un modelo cuantizado con licencia Apache 2.0 y sin dependencia de un proveedor de API, puede incrustarse en servicios internos de redacción, resumen o respuesta sobre documentos.

## Benchmarks y rendimiento

No hay benchmarks publicados propios de este paquete. La model card cita, como referencia, cifras medidas en un paquete equivalente de jesdga/geoffsym sobre el modelo Orion con la misma receta de cuantización:

| Metrica | Valor (referencia de Orion, no de Irrlicht) |
|---|---|
| Concordancia top-1 vs BF16 | 96,25 % |
| KLD vs BF16 | 0,0293 |
| MMLU cuantizado NVFP4 | 65,83 |
| MMLU Q6_K | 66,18 |

## Requisitos de hardware

- VRAM estimada: NVFP4-F8 pesa 17,16 GiB en disco; MXFP8-F8 pesa 27,79 GiB. A esto hay que sumar el KV cache en FP16 para el contexto elegido y una reserva de VRAM (la model card usa `--vram-reserve-mib 1024`).
- GPU recomendadas: RTX 50-series o superior (sm_120) para aprovechar NVFP4 nativo; en tarjetas de 24-32 GB los packs cabe completos; en Blackwell con más VRAM se pueden mantener más expertos en memoria.
- Tarjetas consumer de 16 GB: la model card advierte que parte de los expertos queda residente en RAM; el pack NVFP4 es la opción razonable en ese rango, el MXFP8 pide más espacio.
- Despliegue: el único motor documentado en la información disponible es Basalt (ejecutable `basalt.exe serve` con parámetros `--kv fp16 --max-context 262144 --vision dynamic --vram-reserve-mib 1024`). No se reporta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Irrlicht Untied 26B A4B (Basalt, este repo) | 26B totales, ~4B activos | Hasta 262 144 | Basalt NVFP4 / MXFP8 | Apache 2.0 | Merge de 4 finetunes de Gemma 4 26B A4B, cabeza untied, drafter Google |
| Gemma-4 26B A4B (jesdga Basalt, Orion, Voidspark) | 26B totales, ~4B activos | Hasta 262 144 segun configuracion | Basalt con la misma receta F8 para atención/MLP | Apache 2.0 | Mencionados en la model card; Orion usa cabeza tied y sí permite `--mlp-nvfp4` segun la model card |
| google/gemma-4-26B-A4B-it | 26B totales, ~4B activos | No disponible en la informacion | BF16 safetensors | Apache 2.0 | Modelo instruct original de Google, base del merge |
| Nimbz/Gemma-4-Irrlicht-Untied-26B-A4B | 26B totales, ~4B activos | No disponible en la informacion | BF16 safetensors, ~50 GB | Apache 2.0 | Checkpoint de origen del que salen estos packs |

## Limitaciones y advertencias

- Repo con 0 descargas y 0 likes en el momento de la consulta; sin comunidad que reporte resultados reales en producción.
- No hay benchmarks propios de este merge cuantizado; las cifras de la model card son referencias medidas sobre Orion con la misma receta, no sobre este modelo.
- La mezcla de cuatro finetunes puede degradar el alineamiento instructivo respecto a google/gemma-4-26B-A4B-it; el propio merge no aporta evaluación de seguridad o fidelidad.
- El drafter es Google gemma-4-26b-a4b-it-assistant (entrenado sobre el modelo instruct oficial): la aceptación de la decodificación especulativa será probablemente menor en este merge, lo que afecta a throughput pero no a la salida (el ancla verifica la propuesta).
- El router se calcula en float64 y se redondea a F32; los expertos se redondean una sola vez desde BF16 con un esquema diseñado para minimizar error, pero el modelo no ofrece medidas locales de degradación de tarea.
- En tarjetas de 16 GB, parte de los expertos quedan en RAM y con ellos la latencia aumenta; la página de estadísticas de Basalt muestra los niveles de expertos y la aceptación del drafter.
- El formato Basalt y el NVFP4 dependen de hardware Blackwell (sm_120) para el rendimiento nativo; en otras GPU no se describe comportamiento del pack en la información disponible.
- Idiomas soportados: no disponible; conviene verificar el comportamiento multilingüe antes de usarlo en producción.
- Sin advertencias específicas sobre sesgos ni alucinación en la model card; serán las habituales en un modelo de 26B MoE ajustado con merges.

## Enlaces

- Repo de Hugging Face: https://huggingface.co/Chadwarden/Nimbz_Gemma-4-Irrlicht-Untied-26B-A4B-basalt
- Modelo base (BF16): https://huggingface.co/Nimbz/Gemma-4-Irrlicht-Untied-26B-A4B
- Modelo instruct de Google: https://huggingface.co/google/gemma-4-26B-A4B-it
- Drafter asociado: https://huggingface.co/google/gemma-4-26b-a4b-it-assistant
- Otros repositorios citados en la model card (sin enlace en la informacion disponible): jesdga Basalt pack, geoffsym Orion pack, Voidspark pack.
