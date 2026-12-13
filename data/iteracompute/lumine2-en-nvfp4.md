# IteraCompute/Lumine2-EN-NVFP4

## Resumen

Lumine2-EN-NVFP4 es una cuantización de precisión mixta NVFP4 (W4A16) del modelo LumineResearch/Lumine2-EN, un transformer multimodal de 9.650 millones de parámetros (arquitectura Qwen3_5ForConditionalGeneration) entrenado en inglés para actuar como agente generalista en videojuegos y entornos GUI en tiempo real, con control de teclado y ratón. La desarrolla IteraCompute, un proyecto de cuantización de pesos abiertos, sobre el checkpoint base de LumineResearch publicado bajo licencia Apache 2.0.

El problema que resuelve es de despliegue: el checkpoint BF16 original ocupa 17,98 GiB solo en pesos, lo que obliga a GPUs de 24-32 GB y deja poco margen para co-ejecutar un juego AAA en la misma máquina. Esta build comprime los pesos un 51,5 % (hasta 8,73 GiB) manteniendo en BF16 nativo el codificador visual, las compuertas de estado recurrente y la cabeza de control, lo que habilita servir el agente en GPUs de 12-16 GB (RTX 5080, 5070 Ti, 4080) y en una RTX 5090 de 32 GB junto a un juego en marcha.

La relevancia es doble: por un lado, demuestra un pipeline de cuantización NVFP4 reproducible con validación estructural y telemetría SQNR; por otro, hace viable un agente multimodal de tiempo real en hardware de consumo, algo que el modelo base en BF16 no permite con holgura.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido Qwen3_5ForConditionalGeneration: 24 capas Gated DeltaNet (recurrente lineal) + 8 capas de atención completa, con codificador visual de 27 bloques y Multi-Token Prediction (MTP) |
| Parámetros totales | 9.653.104.368 (9,65 B) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | NVFP4 W4A16 (E2M1, group_size=16, escalas FP8-E4M3 por bloque); pesos sensibles en BF16 nativo |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors), librería vLLM |

## Arquitectura y entrenamiento

El modelo base es un transformer híbrido: 24 capas Gated DeltaNet, un mecanismo de atención lineal recurrente con compuertas de decaimiento (SASH), combinadas con 8 capas de atención completa. Incorpora un codificador visual de 27 bloques con merger, un vocabulario de 248K tokens y un módulo de Multi-Token Prediction (15 tensores) que actúa como decodificación especulativa para reducir latencia. La salida es multimodal image-text-to-text orientada a control de teclado y ratón y a transiciones de etiquetas think.

Esta build de IteraCompute parte del commit `6bad6ea` del checkpoint LumineResearch/Lumine2-EN y cuantiza a NVFP4 las 200 matrices lineales 2D del backbone lingüístico (32 bloques MLP, proyecciones `in_proj_qkv`/`in_proj_z`/`out_proj` de las capas DeltaNet y `q/k/v/o_proj` de las capas de atención completa), con escalas compartidas alineadas con vLLM para `(gate_proj, up_proj)`, `(q_proj, k_proj, v_proj)` e `(in_proj_qkv, in_proj_z)`. Se mantienen en BF16 nativo los 333 tensores del codificador visual, las compuertas de estado recurrente (`in_proj_a`, `in_proj_b`, `conv1d`, `A_log`, `dt_bias`), los embeddings de 248K, el `lm_head` y los 15 tensores MTP (5,11 GiB protegidos). No se detalla en la información disponible el volumen de tokens ni la composición del dataset de entrenamiento del modelo base, ni si hubo RLHF o DPO.

## Capacidades

- Generación multimodal image-text-to-text: interpreta capturas de pantalla y fotogramas de juego junto con instrucciones en lenguaje natural.
- Control de teclado y ratón en tiempo real, con logits de control preservados en BF16 para mantener la precisión de las acciones.
- Modo de razonamiento con etiquetas think, con transiciones preservadas en la cuantización.
- Agente generalista de videojuegos y GUI: navegación de menús, HUD, minimapas, marcadores de misión y elementos de interfaz.
- Memoria recurrente de largo plazo mediante las compuertas SASH de Gated DeltaNet, pensada para sesiones de varias horas.
- Decodificación especulativa vía Multi-Token Prediction para reducir latencia de generación.
- Soporte multilingüe limitado a inglés y chino.
- No se documenta soporte explícito de tool calling ni de function calling en la información disponible.

## Casos de uso

- Agente de juego en tiempo real en una sola GPU: el modelo procesa fotogramas y emite acciones de teclado y ratón con latencia baja; los 8,73 GiB de pesos dejan margen en una RTX 5090 de 32 GB para ejecutar el juego en paralelo.
- Automatización de pruebas de interfaz gráfica: sirve como agente que recorre menús y flujos de una aplicación de escritorio, leyendo el HUD y los elementos de UI con el codificador visual en BF16 para evitar errores de OCR.
- Asistente de escritorio co-residente: integrado en un harness tipo IteraBot Desktop, el agente convive con las aplicaciones del usuario en GPUs de 12-16 GB sin desplazar cargas gráficas.
- Servicio de inferencia dedicado con vLLM: al estar empaquetado en formato compressed-tensors y librería vLLM, se puede desplegar como endpoint image-text-to-text con batching continuo para varios clientes de agentes.
- Investigación en agentes multimodales: la build permite reproducir experimentos de control de GUI en hardware de consumo, con telemetría SQNR publicada y sumas SHA256 para verificar la integridad del artefacto.
- Evaluación comparativa de cuantización: al existir una build gemela MXFP4, permite medir el impacto de NVFP4 frente a MXFP4 en tareas de control fino sobre el mismo modelo base.
- Prototipado de asistentes de accesibilidad: el agente puede describir y operar interfaces para usuarios con dificultades motoras, aprovechando la ventana de contexto y la memoria recurrente para mantener el estado de la sesión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los únicos datos de rendimiento publicados son de fidelidad de cuantización y de memoria:

| Métrica | Valor |
|---|---|
| SQNR medio de matrices lineales | 20,469 dB |
| SQNR mínimo | 20,44 dB |
| Tamaño de pesos BF16 (base) | 17,98 GiB (19,31 GB) |
| Tamaño de pesos NVFP4 (esta build) | 8,73 GiB (9,37 GB) |
| Reducción de VRAM frente a BF16 | -51,5 % |
| Tensores en BF16 nativo | 333 del codificador visual, 24 compuertas SASH, embeddings, `lm_head` y 15 MTP (5,11 GiB) |

## Requisitos de hardware

- VRAM estimada para pesos: 8,73 GiB en NVFP4; el modelo base BF16 requiere 17,98 GiB solo en pesos.
- GPU objetivo: 12-16 GB dedicados (RTX 5080, RTX 5070 Ti, RTX 4080) para servir el agente en exclusiva; 24-32 GB (RTX 5090) para co-residencia con juegos AAA.
- Aceleración NVFP4 nativa en GPUs Blackwell (RTX 5090, RTX 5080); en arquitecturas anteriores el soporte depende de kernels de vLLM y puede no aprovechar el formato.
- Despliegue: vLLM es la vía documentada; no se mencionan llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles; la build incorpora MTP para decodificación especulativa, pero no se publican cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Pesos | Licencia | Notas |
|---|---|---|---|---|---|
| IteraCompute/Lumine2-EN-NVFP4 | 9,65 B | no disponible | 8,73 GiB NVFP4 W4A16 | Apache 2.0 | SQNR medio 20,469 dB; enfoque Blackwell |
| IteraCompute/Lumine2-EN-MXFP4 | 9,65 B | no disponible | 8,53 GiB MXFP4 | Apache 2.0 | SQNR medio 18,936 dB; compatible con Blackwell W4A4, Hopper/Ampere Marlin y ROCm |
| LumineResearch/Lumine2-EN (BF16) | 9,65 B | no disponible | 17,98 GiB BF16 | Apache 2.0 | Referencia sin pérdida de cuantización; requiere 24-32 GB |

No se dispone de datos de benchmarks de tareas que permitan comparar el rendimiento funcional con otros agentes multimodales de tamaño similar.

## Limitaciones y advertencias

- La cuantización introduce pérdida: SQNR medio de 20,469 dB frente al BF16 de referencia; el impacto en tareas de control fino no está medido con benchmarks publicados.
- Idiomas limitados a inglés y chino; no hay soporte declarado de castellano.
- Entrenado específicamente para juego y GUI en inglés; su comportamiento fuera de ese dominio no está documentado.
- Riesgo de alucinación en la interpretación de pantallas y en la planificación de acciones multi-paso, especialmente con HUD denso o texto pequeño.
- El soporte NVFP4 depende de kernels y versiones concretas de vLLM y de hardware Blackwell; en GPUs no Blackwell el rendimiento puede degradarse.
- No se documentan sesgos concretos ni evaluaciones de seguridad en la información disponible.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda verificar la licencia y las condiciones del modelo base LumineResearch/Lumine2-EN antes de producción.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta; es un artefacto reciente sin validación comunitaria independiente.

## Enlaces

- Hugging Face: https://huggingface.co/IteraCompute/Lumine2-EN-NVFP4
- Modelo base: https://huggingface.co/LumineResearch/Lumine2-EN
- Build gemela MXFP4: https://huggingface.co/IteraCompute/Lumine2-EN-MXFP4
- Colección de cuantizaciones FP4: https://huggingface.co/collections/IteraCompute/nvfp4-and-mxfp4-open-weight-quantizations-6b17b7402d966c3919ccd775
- Página de modelos de IteraCompute: https://iteracompute.com/models/
- Harness IteraBot Desktop: https://iteracompute.com/harness/
- Repositorio del pipeline de cuantización: https://github.com/IteraCompute/qwen4-35b-a3b-quant
