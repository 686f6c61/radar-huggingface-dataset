# MidhatN/Qwen4-35B-A3B-HexagonV81

## Resumen

Qwen4-35B-A3B-HexagonV81 es un paquete de cuantización específico de hardware del modelo base Qwen/Qwen4-35B-A3B, publicado por el usuario MidhatN. No se trata de un modelo nuevo entrenado desde cero, sino de una redistribución optimizada del modelo Qwen4-35B-A3B (arquitectura MoE, 35B parámetros totales y 3B activos según la nomenclatura del ID) para ejecutarse en dispositivos Android con SoC Qualcomm Snapdragon 8 Elite Gen 5 (SM8850, Hexagon v81) y Snapdragon 8 Elite (SM8750, Hexagon v79), apuntando a flagships con 16 GB de RAM y Android 16.

El paquete está diseñado para el ecosistema propio del autor, denominado Harmony, que incluye una aplicación Android de chat, un motor bare-metal para el DSP Hexagon y este repositorio de pesos y recetas. La propuesta central es ejecutar un modelo multimodal (image-text-to-text) de gran tamaño de forma íntegramente residente en RAM en un teléfono, mediante cuantización mixta por experto (FITQ v1.0.4), repacking denso de 12 bits y una capa de embeddings empaquetada en super-páginas de 4 KiB para lectura directa desde UFS 4.1 con O_DIRECT.

Es relevante ahora porque ejemplifica una tendencia creciente: cuantizaciones hiper-especializadas por silicio que renuncian a la portabilidad a cambio de exprimir aceleradores concretos (HVX, Deep-HMX) y de reducir el peso total del paquete a unos 21 GB en su configuración compacta. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el modelo base Qwen4-35B-A3B no se ha podido verificar de forma independiente con la información disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (modelo base Qwen4-35B-A3B); paquete con trunk FITQ v1.0.4, encoder de visión ViT de 27 capas y drafter especulativo DFlash2 |
| Parámetros totales | 35B (según ID del modelo base; no confirmado en la información disponible) |
| Parámetros activos | 3B (según nomenclatura A3B del modelo base; no confirmado) |
| Longitud de contexto | Hasta 1M tokens en el anillo KV del drafter DFlash2 (10,1 MiB); contexto nativo del modelo base no disponible |
| Tipos de cuantización | Trunk FITQ mixto por experto con códigos HVX {t2, t2p5, t3, t4}; lm_head W6_G64 TILE32; densos en HVX_P12_BF16 (12 bits); ENGRAM Q4E2 (Compact, 10,57 GB) e INT8 (Max-Intelligence, 21,14 GB); visión Q8_0; drafter W4/Q8 |
| Idiomas soportados | Inglés, chino y multilingüe (según etiquetas de la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | Formatos propietarios del ecosistema Harmony: `.q4rm` (trunk), `.q4e2` (engram), `.q4d` (drafter), `.q4v` (visión), `.q4t` (tokenizer); no incluye safetensors ni GGUF |

## Arquitectura y entrenamiento

El paquete no documenta un entrenamiento propio del modelo base, sino un proceso de cuantización y repacking. El trunk se cuantiza con FITQ v1.0.4, con códigos mixtos por experto sobre los cuatro códigos nativos HVX, bloqueados a `rot_in = 512` y `rot_out = 128` para decodificación ALU sin `vgather`. Se aplica una micro-destilación KL posterior a la cuantización denominada AlphaCentauri, que exporta 900 tensores densos, de control y de lm_head. El lm_head usa W6_G64 con TILE32, transformada FWHT-64 y semilla `fwht_seed=0x5134524D`. Los tensores densos se repackan en formato HVX_P12_BF16 de 12 bits descrito como sin pérdida (0 ULP, ΔKL = 0,000000).

La capa de embeddings (engram) se empaqueta en super-páginas de 4 KiB con 62 filas de 64 bytes en nibbles Lloyd-Max de 16 niveles, escalas FP16 de norma L2 y CRC32, sin solapamiento entre páginas y con decodificación NEON mediante `tbl`. Se incluye además un drafter especulativo DFlash2 de 5 capas con difusión de bloques paralela y un encoder de visión y vídeo ViT de 27 capas en Q8_0. El tokenizer es un binario BPE independiente con vocabulario de 248.320 entradas y plantillas de chat, razonamiento, imagen/vídeo y tool calling XML nativo.

## Capacidades

- Generación de texto y razonamiento, heredados del modelo base Qwen4-35B-A3B.
- Procesamiento de imagen y vídeo mediante el encoder ViT de 27 capas incluido en el paquete (pipeline image-text-to-text).
- Tool calling nativo mediante plantillas XML incluidas en el tokenizer.
- Modos de esfuerzo de razonamiento configurables a través de las plantillas de chat del tokenizer.
- Decodificación especulativa con el drafter DFlash2 para acelerar la generación.
- Capacidades multilingües limitadas a inglés, chino y multilingüe según la model card.
- Ejecución íntegra en RAM en dispositivos Snapdragon de 16 GB con Android 16.
- API local compatible con OpenAI (Hermes localhost) a través de la aplicación Harmony.

## Casos de uso

- Asistente conversacional totalmente offline en smartphone: la aplicación Harmony descarga el paquete y lo sirve mediante una API local compatible con OpenAI, permitiendo conversaciones multi-turno sin conexión ni envío de datos a la nube.
- Análisis de imágenes en el dispositivo: el encoder ViT Q8_0 permite describir, clasificar o extraer información de fotos capturadas con la cámara del teléfono sin salir del dispositivo, útil en contextos de privacidad estricta.
- Automatización de tareas con tool calling en movilidad: las plantillas XML nativas permiten que el modelo invoque funciones locales (calendario, archivos, APIs del sistema) en flujos de agente de varios pasos.
- Prototipado de aplicaciones Android con IA generativa: los desarrolladores pueden integrar el motor Hexagon y los pesos en sus propias apps para validar experiencias de chat multimodal en hardware real antes de invertir en infraestructura de servidor.
- Evaluación de cuantizaciones en hardware móvil: el repositorio incluye métricas de KL, SQNR y Top-1 frente a BF16, lo que lo convierte en un banco de pruebas para investigadores que estudian el impacto de la cuantización extrema en modelos MoE.
- Investigación sobre decodificación especulativa en DSP: el drafter DFlash2 con anillo KV de 10,1 MiB y contexto de hasta 1M permite experimentar con difusión de bloques en aceleradores móviles.
- Demostraciones de privacidad por diseño: al ejecutarse íntegramente en RAM y sin red, encaja en escenarios regulados donde los datos no pueden abandonar el dispositivo.

## Benchmarks y rendimiento

Los datos publicados no son benchmarks estándar de NLP, sino métricas de fidelidad de cuantización y de rendimiento del silicio.

| Métrica | Valor |
|---|---|
| Macro KL (Compact Q4) | 0,0151 |
| Pooled KL (Compact Q4) | 0,0192 |
| Top-1 vs BF16 (Compact Q4) | 95,49 % |
| SQNR (Compact Q4) | 20,6 dB (9,32 % L2 relativo) |
| Macro KL (Max-Intelligence INT8) | 0,0104 |
| Pooled KL (Max-Intelligence INT8) | 0,0131 |
| Top-1 vs BF16 (Max-Intelligence INT8) | 96,02 % |
| SQNR (Max-Intelligence INT8) | 43,9 dB (0,64 % L2 relativo) |
| Flips de head consistency | 3/11.573 (Q4) y 4/11.573 (INT8) |
| uDMA LPDDR5X a VTCM | 75,36 GB/s |
| Deep-HMX FP16 (K=2048) | 26,89-26,97 TFLOPS |
| HVX Planar zero-LUT vs IQ vgather | 163-320 GB/s vs 16,6-22,7 GB/s |

La evaluación se realizó sobre 18.809 tokens puntuados y 524K filas reales activas en una configuración A100 de 16×2048 con 40 capas. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Dispositivo verificado: Redmagic 11 Pro con Snapdragon 8 Elite Gen 5 (SM8850, Hexagon v81), Android 16, 16 GB de RAM, sin root y a frecuencias de stock.
- Dispositivo en estado beta: Snapdragon 8 Elite (SM8750, Hexagon v79), probado por la comunidad.
- Almacenamiento: el paquete compacto ocupa unos 21 GB y el Max-Intelligence unos 32 GB; se recomienda UFS 4.1 por el uso de O_DIRECT y super-páginas de 4 KiB.
- RAM: el trunk está diseñado para ser 100 % residente en RAM; la caché de engram usa 64 MiB (906.876 filas en Q4, 484.966 en INT8).
- No está pensado para GPU de escritorio ni para servidores; no se documentan opciones de despliegue con vLLM, llama.cpp, Ollama o TGI.
- Despliegue únicamente mediante el motor harmony-hexagon-v81 (release v0.5.0-arm27b) y la app harmony-android (release v0.2.0).
- Throughput de referencia del silicio: 75,36 GB/s de copia DMA y 26,89-26,97 TFLOPS en FP16 con Deep-HMX; no se publican tokens por segundo de generación.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-HexagonV81 | 35B totales / 3B activos (según ID) | Hasta 1M en drafter | FITQ, Q4E2, INT8, Q8_0 | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos (según ID) | No disponible | Pesos originales | No disponible | Hugging Face (referenciado como base) |
| Cuantizaciones GGUF/AWQ genéricas de MoE similares | Variable | Variable | GGUF, AWQ, GPTQ | Según autor | Amplia disponibilidad |

No se dispone de datos de rendimiento comparables entre estas opciones en la información proporcionada; la comparativa se limita a parámetros, formato y disponibilidad.

## Limitaciones y advertencias

- Específico de hardware: solo funciona en Snapdragon 8 Elite Gen 5 (verificado) y 8 Elite (beta); no es portable a otras GPU, CPU o aceleradores sin recompilar el motor.
- Formatos de pesos propietarios (`.q4rm`, `.q4e2`, `.q4d`, `.q4v`, `.q4t`) no compatibles con safetensors, GGUF ni las herramientas estándar del ecosistema.
- Dependencia de un ecosistema de un único autor (app Android, motor Hexagon y pesos), con 0 descargas y 0 likes, lo que implica un riesgo alto de falta de mantenimiento y de validación independiente.
- El modelo base Qwen4-35B-A3B no se ha podido verificar de forma independiente; los datos de parámetros y contexto provienen únicamente de la nomenclatura del ID.
- El modo compacto Q4 presenta un SQNR de 20,6 dB y un 9,32 % de error L2 relativo, con degradación medible frente a BF16 (Top-1 del 95,49 %).
- Idiomas limitados a inglés, chino y multilingüe sin detalle; el rendimiento en castellano no está documentado.
- Riesgo de alucinación inherente al modelo base, no cuantificado en la información disponible.
- Sesgos del modelo base no documentados en la model card.
- La licencia Apache 2.0 permite uso comercial, pero el paquete depende de componentes del ecosistema Harmony cuyos términos completos figuran en los archivos LICENSE y NOTICE del repositorio, no incluidos en la información disponible.
- Requiere 16 GB de RAM y unos 21-32 GB de almacenamiento, lo que excluye a la mayoría de dispositivos del mercado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/MidhatN/Qwen4-35B-A3B-HexagonV81
- Manifiesto de descarga: https://huggingface.co/MidhatN/Qwen4-35B-A3B-HexagonV81/resolve/main/manifest.json
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- App Android Harmony: https://github.com/midhatn/harmony-android
- Release de la app v0.2.0: https://github.com/midhatn/harmony-android/releases/tag/v0.2.0
- Motor Hexagon: https://github.com/midhatn/harmony-hexagon-v81
- Release del motor v0.5.0-arm27b: https://github.com/midhatn/harmony-hexagon-v81/releases/tag/v0.5.0-arm27b
- Drafter DFlash2: https://huggingface.co/OceanZ/Qwen4-35B-A3B-DFlash2
- Receta FITQ referenciada: `radbrad86/fitq@c913cf2e22` (no se dispone de URL completa)
