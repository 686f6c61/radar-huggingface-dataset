# abacusai/Smaug-Nemotron-3.5

## Resumen

Smaug-Nemotron-3.5 es un ajuste fino (fine-tune) de tipo agéntico sobre NVIDIA Nemotron 3.5 Super VL 120B-A12B, desarrollado por Abacus.AI. Se trata de un modelo vision-lenguaje de 120.000 millones de parámetros totales con 12.000 millones activos, construido sobre una arquitectura híbrida Mamba-2 + MoE + Attention, con un codificador visual C-RADIO y una cabeza MTP (multi-token prediction). El modelo conserva intactas todas las características arquitectónicas de su base: mismo tokenizador, misma plantilla de chat, mismo conmutador de razonamiento y misma ventana de contexto de hasta 1 millón de tokens.

El problema que aborda es concreto: los modelos abiertos ya son competentes en ingeniería de software, pero a veces fallan en tareas que son capaces de resolver. El ajuste fino actúa sobre el comportamiento (cómo actúa el modelo) sin alterar el razonamiento (cómo piensa). La innovación técnica central es el entrenamiento "merge-aware": en cada paso de entrenamiento, los pesos base más la actualización se redondean al formato de publicación (BF16 o NVFP4), de modo que las ganancias sobreviven al proceso de fusión y cuantización. Según el paper asociado, en una publicación mixta FP8/NVFP4 aproximadamente el 93% de una actualización convencional se pierde en el redondeo; este enfoque evita esa pérdida.

El resultado es una mejora de hasta 8,4 puntos en Terminal-Bench 2.1 y ganancias medibles en SWE-bench Verified (+1,2), SWE-bench Multilingual (+1,2), DeepSWE (+2,7) y los tableros Agentic y Coding de LiveBench 2.0 (+2,3 y +0,7), manteniendo el rendimiento en razonamiento, instrucciones, contexto largo y visión a la par que el modelo base. Es relevante ahora porque demuestra que un ajuste fino quirúrgico y consciente de la cuantización puede mejorar capacidades agénticas en producción sin reentrenar ni alterar la arquitectura.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida Mamba-2 + MoE + Attention, con codificador visual C-RADIO y cabeza MTP |
| Parametros totales | 124.453.395.976 (según safetensors); 120B nominales |
| Parametros activos | 12B (MoE) |
| Longitud de contexto | Hasta 1M tokens |
| Tipos de cuantizacion | BF16 (este repositorio); NVFP4 (repositorio separado Smaug-Nemotron-3.5-NVFP4) |
| Idiomas soportados | en, es, fr, de, it, ja |
| Licencia | OpenMDW License Agreement 1.1 (heredada del base) |
| Formato de pesos | safetensors (BF16); transformers con código personalizado (custom_code) |

## Arquitectura y entrenamiento

La arquitectura es la del modelo base sin modificaciones: un transformer híbrido que combina capas Mamba-2 (modelo de espacio de estados) con capas de mezcla de expertos (MoE) y atención, más un codificador visual C-RADIO para entradas de imagen y vídeo, y una cabeza de predicción multi-token (MTP). El modelo totaliza 120B parámetros con 12B activos por token, lo que permite un equilibrio entre capacidad y coste de inferencia. La ventana de contexto alcanza 1M tokens. El modo de razonamiento está activado por defecto y es configurable mediante la plantilla de chat (enable_thinking=True/False).

El entrenamiento consiste en ajuste fino supervisado (SFT) sobre trayectorias de codificación agénticas multiturno con uso de herramientas, filtradas. No se reporta RLHF ni DPO en la información disponible. La innovación clave es el entrenamiento merge-aware: en cada paso, los pesos base más la actualización se redondean al formato de publicación (BF16 o NVFP4) y el entrenamiento opera a través de ese redondeo, de forma que las ganancias persisten en los archivos descargables. El ajuste adapta únicamente el comportamiento; todos los parámetros arquitectónicos permanecen idénticos al base, por lo que cualquier stack de inferencia que sirva Nemotron 3.5 Super VL BF16 puede servir este modelo como reemplazo directo.

## Capacidades

- Generación de texto conversacional multiturno en seis idiomas (inglés, español, francés, alemán, italiano y japonés).
- Razonamiento con modo thinking configurable mediante la plantilla de chat (etiquetas think).
- Codificación agéntica: resolución de tareas de ingeniería de software, parcheo de repositorios y ejecución de comandos en terminal.
- Uso de herramientas y function calling, con trayectorias multiturno que encadenan llamadas a herramientas.
- Razonamiento multi-paso y comportamiento agéntico autónomo.
- Visión: entrada de imágenes y vídeo, con salida de texto (pipeline image-text-to-text).
- Contexto largo de hasta 1M tokens para documentos extensos y sesiones agénticas prolongadas.
- Predicción multi-token (MTP) para decodificación más eficiente.
- Conmutador de razonamiento on/off sin cambios respecto al base.

## Casos de uso

- Agente de codificación autónomo en terminal: el modelo puede ejecutar tareas de Terminal-Bench 2.1 con +8,4 puntos sobre el base, resolviendo secuencias de comandos, edición de archivos y verificación de resultados en entornos reales de shell.
- Resolución de issues en repositorios: con 72,3 en SWE-bench Verified y 1M de contexto, puede ingerir un repositorio completo, localizar el fallo y generar un parche verificado, integrándose en pipelines de CI/CD.
- Mantenimiento de código multilingüe: su puntuación en SWE-bench Multilingual (+1,2 sobre el base) lo hace adecuado para bases de código con varios lenguajes de programación en un mismo proyecto.
- Atención al cliente automatizada: gestiona conversaciones multiturno con contexto largo gracias a su ventana de 1M tokens y soporte de seis idiomas, manteniendo el hilo de la conversación y llamando a herramientas de consulta de pedidos o cuentas.
- Automatización de tareas de oficina con visión: al aceptar imágenes y vídeo, puede extraer información de capturas de pantalla, documentos escaneados o diagramas y actuar sobre ella mediante function calling.
- Agente de investigación y análisis de documentos extensos: con 1M de contexto puede procesar informes, contratos o bases de conocimiento completas y razonar sobre ellos en modo thinking.
- Asistente de desarrollo integrado en IDE: como reemplazo directo del base en cualquier stack que sirva Nemotron 3.5 Super VL BF16, se puede desplegar sin cambios de infraestructura para autocompletado, revisión de código y generación de tests.

## Benchmarks y rendimiento

| Benchmark | Smaug-Nemotron-3.5 | Nemotron 3.5 Super VL (base) | Nemotron 3 Ultra |
|---|---|---|---|
| SWE-bench Verified | 72,3 | 71,1 | no disponible |
| SWE-bench Multilingual | +1,2 sobre base | referencia | no disponible |
| Terminal-Bench 2.1 | +8,4 sobre base | referencia | no disponible |
| DeepSWE | +2,7 sobre base | referencia | no disponible |
| LiveBench 2.0 Agentic | +2,3 sobre base | referencia | no disponible |
| LiveBench 2.0 Coding | +0,7 sobre base | referencia | no disponible |
| GPQA Diamond | paridad con base | referencia | no disponible |
| LiveCodeBench v6 | paridad con base | referencia | no disponible |
| SciCode | paridad con base | referencia | no disponible |
| IFBench | paridad con base | referencia | no disponible |
| AA-LCR | paridad con base | referencia | no disponible |
| V* | paridad con base | referencia | no disponible |

Los valores absolutos de la mayoría de benchmarks no se detallan en la información disponible; se reportan como delta respecto al base o como paridad. El dato absoluto confirmado es SWE-bench Verified: 72,3 frente a 71,1 del base.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 249 GB de pesos (tamaño del repositorio), por lo que se requieren múltiples GPU de alta gama; no cabe en una sola GPU consumer.
- En NVFP4 (repositorio separado) el peso se reduce aproximadamente a la mitad, pero sigue requiriendo hardware de centro de datos con soporte para FP4.
- GPU recomendadas: H100, H200 o B200 en configuraciones multi-GPU; A100 de 80 GB en número suficiente para alojar los 249 GB en BF16.
- No cabe en GPU consumer (RTX 4090 de 24 GB, RTX 5090 de 32 GB) ni siquiera en cuantizaciones agresivas de 4 bits, dado el tamaño base de 120B.
- Opciones de despliegue: transformers con código personalizado (custom_code); cualquier stack que sirva Nemotron 3.5 Super VL BF16 sirve este modelo como reemplazo directo. No se confirma soporte de vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada. La arquitectura MoE con 12B activos y la cabeza MTP favorecen un throughput superior al de un modelo denso de 120B, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | SWE-bench Verified | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Smaug-Nemotron-3.5 | 120B / 12B | 1M | 72,3 | OpenMDW 1.1 | Hugging Face (BF16 y NVFP4) |
| Nemotron 3.5 Super VL (base) | 120B / 12B | 1M | 71,1 | OpenMDW 1.1 | Hugging Face |
| Nemotron 3 Ultra | no disponible | no disponible | no disponible | no disponible | Hugging Face |

La comparativa con alternativas de otros fabricantes no está disponible en la información proporcionada. El competidor natural es su propio modelo base, del que mejora en tareas agénticas y de codificación manteniendo paridad en razonamiento, visión y contexto largo.

## Limitaciones y advertencias

- El ajuste fino está orientado a comportamiento agéntico y de codificación; no se reportan mejoras en razonamiento puro, y el modelo mantiene paridad, no superioridad, en GPQA Diamond, LiveCodeBench v6, SciCode, IFBench, AA-LCR y V*.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se documentan tasas específicas en la información disponible.
- Sesgos conocidos: no documentados en la información proporcionada; al heredar los pesos base, arrastra los sesgos del modelo de NVIDIA.
- Limitaciones de idioma: solo se declaran seis idiomas (en, es, fr, de, it, ja); el rendimiento en idiomas no listados no está garantizado.
- Restricciones de licencia: OpenMDW 1.1 es una licencia con condiciones; debe revisarse el texto completo antes de uso comercial.
- El modelo requiere infraestructura multi-GPU de centro de datos en BF16; el despliegue en consumer GPU no es viable.
- El modo de razonamiento está activado por defecto; en producción conviene evaluar el coste de latencia de las etiquetas think y desactivarlo cuando no sea necesario.
- El entrenamiento se basa en trayectorias de codificación filtradas; el comportamiento fuera de ese dominio puede no haberse visto reforzado.
- La fecha del modelo (2026) y el número de descargas (95) indican una adopción aún temprana; la comunidad y el ecosistema de herramientas pueden ser limitados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/abacusai/Smaug-Nemotron-3.5
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-BF16
- Versión NVFP4: https://huggingface.co/abacusai/Smaug-Nemotron-3.5-NVFP4
- Paper: https://arxiv.org/abs/2611.32064
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
- LiveBench: https://livebench.ai/
- Página de Abacus.AI: https://abacus.ai
- Organización en Hugging Face: https://huggingface.co/abacusai
