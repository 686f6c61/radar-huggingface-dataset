# IteraCompute/Sico-GUI-4B-NVFP4

## Resumen

Sico-GUI-4B-NVFP4 es una cuantización de precisión mixta del modelo multimodal microsoft/Sico-GUI-4B, un agente GUI para Android de 4B parámetros construido sobre Qwen/Qwen3.5-4B y entrenado mediante un bucle cerrado de co-evolución datos-modelo. La versión aquí descrita la publica IteraCompute y aplica el formato NVFP4 (W4A16) mediante compressed-tensors, reduciendo el peso de los pesos en GPU un 56,5 % (de 8,46 GiB en BF16 a 3,68 GiB), lo que permite ejecutar el agente en GPUs consumer de 8 a 12 GB.

El modelo resuelve el problema de desplegar agentes de interfaz gráfica (computer-use) en hardware modesto sin sacrificar la precisión del grounding visual ni la memoria recurrente. Para ello mantiene en BF16 nativo el encoder de visión completo (297 tensores), las compuertas de estado recurrente de DeltaNet (24 bloques) y los embeddings atados de 248.320 tokens, y cuantifica solo las 200 matrices lineales pesadas del backbone lingüístico a NVFP4 E2M1 con escalas FP8-E4M3 por bloque.

Es relevante ahora porque demuestra que un agente GUI multimodal de 4B puede operar en una RTX 5090 o RTX 5080 con margen amplio de caché KV para trayectorias de múltiples pantallas, y porque publica telemetría de fidelidad (SQNR medio de 20,456 dB) y artefactos verificables (SHA256SUMS, quantization-run.json, script de validación estructural) bajo licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido multimodal: backbone Qwen3.5-4B con 32 bloques Dense MLP, 24 bloques Gated DeltaNet y 8 bloques de atención completa; encoder de visión de 24 bloques con merger |
| Parametros totales | 4.539.265.536 (4,54B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 W4A16 (E2M1, group_size=16, escalas FP8-E4M3 por bloque, weight_global_scale compartido alineado con vLLM); tensores protegidos en BF16 nativo |
| Idiomas soportados | en, zh |
| Licencia | MIT |
| Formato de pesos | safetensors (compressed-tensors), librería vLLM |
| Tamano del repo | 4,0 GB |
| Tamano de pesos en GPU | 3,68 GiB (3,95 GB), un 56,5 % menos que BF16 (8,46 GiB) |
| Vocabulario | 248.320 tokens (embeddings atados, en BF16) |
| Fidelidad de cuantizacion | SQNR medio 20,456 dB; minimo 20,43 dB |
| Hardware objetivo | Blackwell (RTX 5090, RTX 5080); GPUs de 8-12 GB |
| Modelo base | microsoft/Sico-GUI-4B (commit 957a5a826427f933853282d9ae7a0bfe83120ada) |

## Arquitectura y entrenamiento

El modelo base Sico-GUI-4B parte de Qwen/Qwen3.5-4B y adopta una arquitectura híbrida: 32 bloques con MLP denso, 24 bloques Gated DeltaNet (atención lineal recurrente con compuertas de estado) y 8 bloques de atención completa, más un encoder de visión de 24 bloques con merger. Esta combinación busca mantener memoria de estado a lo largo de trayectorias largas de interacción con la pantalla sin el coste cuadrático de la atención completa. El entrenamiento del modelo original se describe como un bucle cerrado de co-evolución datos-modelo, orientado específicamente a la operación de interfaces Android (grounding de iconos, etiquetas de texto y coordenadas de clic).

La contribución de esta versión es exclusivamente de cuantización. Se cuantizan las 200 matrices lineales 2D del backbone lingüístico: 96 matrices de los 32 bloques Dense MLP, 72 de los 24 bloques Gated DeltaNet (in_proj_qkv, in_proj_z, out_proj) y 32 de los 8 bloques de atención completa (q/k/v/o_proj). Se mantienen en BF16 nativo 1,81 GiB de tensores críticos: los 297 tensores del encoder de visión y merger, las compuertas de estado recurrente de DeltaNet (in_proj_a, in_proj_b, conv1d, A_log, dt_bias, norm) y los embeddings atados junto con las RMSNorm, para preservar la precisión de los tokens de acción estructurados y las coordenadas de clic. El desglose exacto es 1,87 GiB de FP4 más escalas y 1,81 GiB de BF16 protegido. No se dispone de información sobre el número de tokens de entrenamiento ni sobre si hubo RLHF o DPO en el modelo base.

## Capacidades

- Comprensión de imágenes de pantalla y generación de acciones GUI: grounding de iconos, etiquetas de texto y coordenadas de clic sobre interfaces Android.
- Generación de texto conversacional multimodal (pipeline image-text-to-text).
- Razonamiento multi-paso y ejecución de trayectorias de agente a lo largo de múltiples pantallas, apoyado en la memoria recurrente de los bloques DeltaNet.
- Emisión de tokens de acción estructurados para control de dispositivo móvil.
- Soporte multilingüe limitado a inglés y chino.
- No se documenta soporte de tool calling ni function calling en la información disponible.
- No se documentan modos de razonamiento explícito (thinking mode), audio ni otras modalidades distintas de imagen y texto.

## Casos de uso

- Automatización de pruebas de aplicaciones Android: el agente puede interpretar capturas de pantalla y emitir clics y entradas de texto para recorrer flujos de UI de forma autónoma, reduciendo la necesidad de scripts de test frágiles ligados a selectores.
- Asistentes de accesibilidad en dispositivo: al caber en 8-12 GB de VRAM, puede desplegarse junto a otros servicios para guiar a usuarios con dificultades motoras a través de la interfaz mediante instrucciones en lenguaje natural.
- RPA móvil en flotas de dispositivos: el reducido peso (3,68 GiB) permite alta concurrencia en un solo servidor con varias GPUs consumer, gestionando tareas repetitivas de introducción de datos o navegación entre pantallas.
- Agentes de atención al cliente sobre apps nativas: el modelo puede operar la interfaz de una aplicación corporativa para resolver solicitudes, manteniendo el historial de pantallas gracias a la memoria de estado recurrente.
- Investigación en computer-use y evaluación de agentes GUI: al ser MIT y verificable (SHA256SUMS, quantization-run.json), sirve como referencia reproducible para comparar estrategias de cuantización en tareas de grounding visual.
- Despliegue en estaciones de trabajo con RTX 5090 o RTX 5080: prototipado local de agentes móviles sin acceso a clúster, con margen de caché KV para trayectorias de múltiples capturas.
- Extracción de información estructurada desde capturas de pantalla: identificación de campos, valores y estados de la UI para alimentar pipelines de datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, tasas de éxito en tareas GUI) en la información disponible. Los únicos datos de rendimiento publicados son de fidelidad de cuantización y de memoria:

| Metrica | BF16 (base) | NVFP4 (este repo) | MXFP4 (hermano) |
|---|---|---|---|
| Tamano de safetensors | 8,46 GiB | 3,68 GiB | 3,58 GiB |
| Reduccion vs BF16 | referencia | -56,5 % | -57,7 % |
| SQNR lineal medio | referencia | 20,456 dB | 18,974 dB |
| SQNR lineal minimo | referencia | 20,43 dB | no disponible |
| GPU objetivo | 12-16 GB | 8-12 GB | 8-12 GB+ (Blackwell W4A4, Hopper/Ampere Marlin, ROCm) |

## Requisitos de hardware

- VRAM estimada para inferencia: 3,68 GiB solo de pesos; con caché KV para trayectorias de múltiples pantallas, el objetivo práctico es una GPU de 8-12 GB.
- GPUs recomendadas: Blackwell, en concreto RTX 5090 y RTX 5080, que son los objetivos declarados por el autor para el formato NVFP4.
- Cabe en GPU consumer: sí, en tarjetas de 8 GB en adelante, con margen para caché KV; la versión BF16 del modelo base requiere 12-16 GB y queda ajustada con caché de múltiples capturas.
- Opciones de despliegue: vLLM es la vía soportada (librería declarada y escalas alineadas con vLLM); el formato compressed-tensors NVFP4 está orientado a Blackwell. No se documentan llama.cpp, Ollama ni TGI para esta build.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / memoria | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| IteraCompute/Sico-GUI-4B-NVFP4 | 4,54B | no disponible | NVFP4 W4A16, 3,68 GiB | MIT | Hugging Face, vLLM, Blackwell |
| IteraCompute/Sico-GUI-4B-MXFP4 | 4,54B | no disponible | MXFP4, 3,58 GiB, SQNR 18,974 dB | MIT | Hugging Face, Blackwell W4A4, Hopper/Ampere Marlin, ROCm |
| microsoft/Sico-GUI-4B (BF16) | 4,54B | no disponible | BF16, 8,46 GiB | MIT | Hugging Face |

No se dispone de datos de benchmarks de tareas que permitan comparar la calidad funcional frente a otros agentes GUI de tamaño similar; la comparativa se limita a memoria, formato y licencia.

## Limitaciones y advertencias

- Idiomas: solo inglés y chino; el rendimiento en castellano no está documentado y probablemente sea deficiente.
- La cuantización introduce pérdida de precisión (SQNR medio 20,456 dB); aunque los tensores críticos se mantienen en BF16, no se han publicado evaluaciones de tasa de éxito en tareas GUI que confirmen la paridad funcional con el modelo base.
- El formato NVFP4 está orientado a Blackwell; en GPUs Hopper o Ampere puede no ser la opción adecuada (para esos casos el autor ofrece la build MXFP4).
- Riesgo de alucinación en la identificación de elementos de UI y en la generación de coordenadas de clic; en producción conviene validar acciones antes de ejecutarlas sobre dispositivos reales.
- Sesgos conocidos del modelo base no documentados en la información disponible.
- Longitud de contexto no especificada; las trayectorias muy largas pueden degradar la memoria recurrente.
- Licencia MIT permite uso comercial, pero se recomienda revisar las condiciones del modelo base microsoft/Sico-GUI-4B y de Qwen3.5-4B.
- Modelo recién publicado (0 descargas, 0 likes) sin validación comunitaria; tratar como artefacto de investigación.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/IteraCompute/Sico-GUI-4B-NVFP4
- Modelo base: https://huggingface.co/microsoft/Sico-GUI-4B
- Build hermana MXFP4: https://huggingface.co/IteraCompute/Sico-GUI-4B-MXFP4
- Colección de cuantizaciones NVFP4 y MXFP4: https://huggingface.co/collections/IteraCompute/nvfp4-and-mxfp4-open-weight-quantizations-6b17b7402d966c3919ccd775
- Página de modelos de IteraCompute: https://iteracompute.com/models/
- IteraBot Desktop: https://iteracompute.com/harness/
- Repositorio de herramientas de cuantización: https://github.com/IteraCompute/qwen4-35b-a3b-quant
