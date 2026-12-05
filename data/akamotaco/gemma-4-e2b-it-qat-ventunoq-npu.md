# akamotaco/gemma-4-E2B-it-qat-ventunoq-npu

## Resumen

Gemma-4-E2B-it-qat-ventunoq-npu es un paquete de despliegue listo para ejecutar el modelo Gemma-4-E2B-it de Google (en su variante QAT, quantization-aware training) sobre la NPU Hexagon HTP v75 del SoC Qualcomm QCS8275, que equipa la placa Arduino Ventuno Q. Lo publica el usuario akamotaco y combina los pesos oficiales de Google con el asistente de decodificacion especulativa Multi-Token Prediction (MTP) del mismo fabricante, compilados para ventanas de contexto de 4K y 8K e incluyendo los codificadores multimodales de vision, video y audio ejecutados integramente en NPU.

El modelo base es un transformer multimodal de la familia Gemma 4 de Google, con licencia Apache 2.0, disenado para inferencia en el borde. Segun los datos de la model card, E2B emplea `hidden_size=1536`, 35 capas y atencion multi-query (`num_key_value_heads=1`), lo que le permite encajar en 1,70 GB de binarios de contexto repartidos en dos dominios de proteccion FastRPC. El paquete incluye cuantizacion W4A16 (pesos de 4 bits, activaciones de 16 bits) y soporte de decodificacion especulativa con hasta K=7 tokens de borrador.

Su relevancia actual reside en demostrar inferencia multimodal de un modelo de Google sobre hardware de borde con NPU dedicada, alcanzando 48,15 tok/s de media en 4K y 37,29 tok/s en 8K (medidos en placa real), con un consumo pico de 17,20 W y dejando mas de 10 GiB de RAM libres para otras cargas. Es un caso practico de despliegue edge para robótica, agentes locales y aplicaciones empotradas que requieren privacidad y baja latencia sin depender de la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Gemma 4) con atencion multi-query, compilado para Qualcomm QNN HTP v75 |
| Parametros totales | no disponible (la model card no indica el recuento; `hidden_size=1536`, 35 capas) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 4.096 tokens (`models_4k/`, `cl4096`) y 8.192 tokens (`models_8k/`, `cl8192`) |
| Tipos de cuantizacion | W4A16 (pesos 4 bits, activaciones 16 bits), QAT |
| Idiomas soportados | ingles (en) y coreano (ko) |
| Licencia | Apache 2.0 |
| Formato de pesos | Binarios QNN compilados para HTP v75 (8 particiones, 2 dominios de proteccion FastRPC); repo de 7,3 GB |
| Hardware objetivo | Qualcomm QCS8275 (Hexagon HTP v75 BURST), Arduino Ventuno Q, 14 GiB LPDDR5, Ubuntu 24.04 ARM64 |
| Decodificacion especulativa | MTP oficial de Google, K=7, borrador en CPU NEON |
| Modalidades | Texto, vision (imagen), video multi-frame, audio (speech) |

## Arquitectura y entrenamiento

El modelo subyacente es Gemma-4-E2B-it en su variante QAT, entrenada por Google con cuantizacion consciente para pesos de 4 bits. La arquitectura es un transformer denso con atencion multi-query (`num_key_value_heads=1`), 35 capas y dimension oculta de 1536, optimizado para ocupar poca memoria y aprovechar los motores matriciales HMX de la NPU Hexagon. El paquete de akamotaco no reentrena el modelo: toma los pesos oficiales `google/gemma-4-E2B-it-qat-q4_0-unquantized` y el asistente MTP `...-assistant`, y los compila con QNN para HTP v75 en dos variantes de contexto.

La innovacion tecnica principal es la integracion de decodificacion especulativa MTP con borrador ejecutado en CPU NEON (7 tokens, ~0,97 ms por token de borrador) y verificacion en NPU, con coincidencia exacta demostrada (4/4 casos, `AR-8 k=0 == k=7`), es decir, sin perdida de calidad. El paquete reparte el modelo en 8 particiones sobre 2 dominios de proteccion (`4+4`) y usa 130 buffers DMA-BUF compartidos. Los codificadores multimodales (vision, video, audio) se ejecutan tambien en NPU con latencias de 550 ms por imagen, 177 ms por frame de video y 66,2 ms para 7,34 s de audio (111x tiempo real). No se detalla en la informacion disponible el volumen de tokens de entrenamiento ni la composicion del dataset original de Google.

## Capacidades

- Generacion de texto y respuesta a preguntas en ingles y coreano.
- Razonamiento matematico y generacion de codigo (dominios MATH y CODE con las mayores tasas de decodificacion).
- Salida estructurada en JSON (dominio JSON evaluado en la suite).
- Vision: descripcion y comprension de imagenes con codificador en NPU (coseno 0,9993).
- Video multi-frame: procesamiento de frames a 177 ms por frame en NPU.
- Audio: transcripcion/comprension de speech a 111x tiempo real en NPU.
- Decodificacion especulativa MTP con hasta 7 tokens de borrador y verificacion sin perdida.
- Contexto largo con atencion de ventana deslizante (SWA) y recuperacion tipo needle hasta 8K tokens.
- Inferencia completamente local en NPU, sin dependencia de nube.
- No se documenta soporte explicito de tool calling ni de agentes multi-paso en la informacion disponible.

## Casos de uso

- Robotica empotrada y ROS2: el paquete deja 10,5 GiB de RAM libres en la placa Ventuno Q, por lo que puede convivir con el stack de control del robot y procesar comandos en lenguaje natural o vision en local.
- Asistente de voz en el borde: el codificador de audio procesa 7,34 s de WAV en 66 ms (111x tiempo real), habilitando interfaces conversacionales con latencia baja y sin enviar audio a la nube.
- Inspeccion visual industrial: con 550 ms por imagen y 177 ms por frame de video en NPU, el modelo puede etiquetar o describir imagenes y secuencias de camara en lineas de produccion.
- Procesamiento de documentos con contexto largo: la variante de 8K permite resumir o extraer datos de documentos extensos manteniendo recuperacion fiable (needle a mas de 4.096 tokens).
- Generacion de codigo y JSON en herramientas de campo: las tasas de 61 tok/s (CODE) y 53,58 tok/s (JSON) en 4K lo hacen util para autocompletado o validacion de esquemas en dispositivos sin conectividad.
- Educacion y tutoria offline: con MATH a 63,73 tok/s y soporte bilingue en/coreano, puede resolver y explicar problemas matematicos en dispositivos de bajo consumo (17 W pico).
- Despliegue en flotas de dispositivos: la carga en frio de 1,42 s y la ausencia de fugas de RAM en ciclos 4K/8K lo hacen adecuado para arranques frecuentes y reinicios en campo.

## Benchmarks y rendimiento

Resultados medidos en Arduino Ventuno Q (HTP v75 BURST), `--max-tokens 96 --mtp-k 7`:

| Metrica | E2B 4K | E2B 8K | Referencia E4B 4K |
|---|---:|---:|---:|
| Media 6 dominios, decode MTP K=7 (wall) | 48,15 tok/s | 37,29 tok/s | 35,47 tok/s |
| Media 6 dominios, decode MTP K=7 (NPU pura) | 56,15 tok/s | 42,33 tok/s | 39,66 tok/s |
| Pico MATH / CODE (wall) | 63,73 / 61,06 tok/s | 51,30 / 43,22 tok/s | 56,47 / 50,45 tok/s |
| Baseline un token (`AR-1` / `AR-8 k=0`) | 18,61 / 20,67 tok/s | — / 15,70 tok/s | 11,40 / 11,42 tok/s |
| Coincidencia exacta MTP (`k=0 == k=7`) | 4/4 (100%) | 4/4 (100%) | 4/4 (100%) |
| Prefill contexto largo (NPU pura) | 2.949 tok/s (643 tok) | 3.173 tok/s (4.491 tok) | 1.146 tok/s |
| Recuperacion needle | SWA >512 PASS | SWA >512 y 8K >4.096 PASS | PASS |
| Carga en frio (8 partes, 2 PD) | 1,42 s (1,70 GB) | 1,49 s (1,70 GB) | 2,95 s (3,38 GB) |
| RAM total en inferencia | 3,97 / 14 GiB | 4,40 / 14 GiB | 6,48 / 14 GiB |
| Huella DMA-BUF / FDs | 110,2 MB (130 buffers) | 136,4 MB (130 buffers) | 262,7 MB (346 bufs) |
| Potencia pico / temperatura SoC | 17,20 W / 37,3 °C | 17,52 W / 37,7 °C | 17,8 W / 38,4 °C |
| Vision NPU (imagen / frame) | 550 ms / 177 ms (cos 0,9993) | 550 ms / 177 ms (cos 0,9993) | misma torre |
| Audio NPU (7,34 s WAV) | 66,2 ms (111x RT, cos 0,9948) | 66,3 ms (111x RT, cos 0,9948) | misma torre |

Desglose por dominio en 4K (wall): EN_QA 40,79; KO_QA 35,52; CODE 61,06; MATH 63,73; JSON 53,58; TECH 34,19 tok/s. En 8K: EN_QA 33,01; KO_QA 28,62; CODE 43,22. No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo unico: Arduino Ventuno Q con Qualcomm QCS8275 (Hexagon HTP v75), 14 GiB LPDDR5 y Ubuntu 24.04 ARM64. No es un paquete portable a GPU de escritorio.
- VRAM/RAM: 3,97 GiB en 4K y 4,40 GiB en 8K de RAM total durante inferencia; binarios de contexto de 1,70 GB; huella DMA-BUF de 110-136 MB.
- No cabe en GPU de consumidor convencional por formato: los pesos estan compilados como binarios QNN para HTP v75, no como safetensors o GGUF.
- Despliegue: runtime QNN incluido en el bundle (`runtime/qa_suite.py`), con `OMP_NUM_THREADS=4 OMP_WAIT_POLICY=ACTIVE` y afinidad de CPU a los nucleos Cortex-A78C 0-3.
- Latencia por particion (AR-8, 47,5 ms/paso): p01 4,7 ms; p02 4,0; p03 3,9; p04 6,1; p05 6,1; p06 6,4; p07 6,2; p08 (lm_head) 10,1 ms.
- Potencia y termica: 17,20-17,52 W pico de placa y 37,3-37,7 °C de SoC, sin throttling reportado.
- Throughput: 48,15 tok/s (4K) y 37,29 tok/s (8K) de media; hasta 63,73 tok/s en matematicas.
- No se documenta soporte para vLLM, llama.cpp, Ollama o TGI; el despliegue es especifico del bundle QNN.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento medido | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-E2B-it-qat-ventunoq-npu (este) | no disponible (`hidden_size=1536`, 35 capas) | 4K / 8K | 48,15 tok/s (4K), 37,29 tok/s (8K) | Apache 2.0 | Hugging Face, bundle QNN |
| akamotaco/gemma-4-E4B-it-qat-ventunoq-npu | no disponible (mayor que E2B) | 4K | 35,47 tok/s, 6,48 GiB RAM | Apache 2.0 | Hugging Face, bundle QNN |
| Gemma-4-E2B-it QAT original de Google | no disponible | no disponible | no disponible (pesos sin compilar) | Apache 2.0 | Hugging Face (Google) |
| Alternativas en NPU de otros fabricantes | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa directa con modelos edge de otros ecosistemas (por ejemplo, Llama o Phi en NPU Qualcomm) no esta cubierta en la informacion proporcionada.

## Limitaciones y advertencias

- Idiomas limitados: solo ingles y coreano; el castellano no esta soportado oficialmente y el rendimiento en otros idiomas no esta medido.
- Hardware especifico: los binarios QNN HTP v75 solo funcionan en QCS8275; no son reutilizables en otras NPU ni en GPU.
- Riesgo de alucinacion inherente a modelos de 2B de parametros; la model card no reporta evaluaciones de veracidad.
- No se documentan sesgos conocidos ni evaluaciones de seguridad en la informacion disponible.
- El rendimiento en 8K es inferior al de 4K (37,29 frente a 48,15 tok/s); el desglose completo de 8K aparece truncado en la model card.
- La decodificacion especulativa depende de la CPU para el borrador; con `OMP_NUM_THREADS` mal configurado o CPU saturada el beneficio puede reducirse.
- Aunque la licencia es Apache 2.0, conviene verificar los terminos de la licencia Gemma de Google para el modelo base en usos comerciales.
- El paquete tiene 0 descargas y 0 likes en el momento de la consulta; no hay validacion independiente de terceros.
- La suite de benchmarks es propia del autor (`qa_suite.py`) y no corresponde a evaluaciones academicas estandar.

## Enlaces

- Hugging Face: https://huggingface.co/akamotaco/gemma-4-E2B-it-qat-ventunoq-npu
- Modelo hermano mayor: https://huggingface.co/akamotaco/gemma-4-E4B-it-qat-ventunoq-npu
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it-qat-q4_0-unquantized
- Asistente MTP: https://huggingface.co/google/gemma-4-E2B-it-qat-q4_0-unquantized-assistant
- README en coreano: https://huggingface.co/akamotaco/gemma-4-E2B-it-qat-ventunoq-npu/blob/main/README_ko.md
- Paper, blog o repositorio adicional: no disponible en la informacion proporcionada.
