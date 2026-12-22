# AegonInfer/LFM3-1.7B-aegon

## Resumen

LFM3-1.7B-aegon es un paquete de pesos cuantizados en formato `.aegon` v1 del modelo LiquidAI/LFM3-1.7B, publicado por AegonInfer para su motor de inferencia en dispositivo Aegon, orientado a Android sobre Snapdragon Adreno (Vulkan) y Hexagon v75 NPU. No es un modelo nuevo: es una conversion cuantizada a 4 bits del modelo base BF16 de LiquidAI, empaquetada en un archivo de 934,56 MiB con alineacion a 128 bytes para arranque por `mmap` sin copia.

El modelo subyacente es un transformer hibrido de 24 capas que combina convolucion corta (`conv_L_cache=7`) con atencion GQA (cabezas deslizantes y completas, 16 cabezas Q y 4 KV, dimension oculta 2048, vocabulario de 128.000 tokens). Su relevancia radica en que permite ejecutar un LLM de 1.700 millones de parametros en un telefono de gama alta sin SDK propietario del fabricante, con velocidades de decodificacion de entre 38 y 68 tokens por segundo segun backend y perfil.

El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y la libreria asociada es `aegon`, por lo que su uso esta restringido al ecosistema de AegonInfer y no es directamente consumible por vLLM, llama.cpp ni Ollama.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido: 24 capas con convolucion corta (`conv_L_cache=7`) y GQA (atencion deslizante y completa, 16 Q / 4 KV, hidden size 2048) |
| Parametros totales | 1.700 millones (modelo base LFM3-1.7B) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada; los benchmarks se midieron con `--max-ctx 2048` |
| Tipos de cuantizacion | Perfil unico `q4`: proyecciones lineales del tronco en 4 bits simetrico grupo-32 SoA (`Q4_G32`, 4,5 bits/peso), escalas FP16 alineadas a 128 bytes; pesos RMSNorm en FP32 |
| Idiomas soportados | No disponible |
| Licencia | LFM Open License v1.0 (`license: other`, `license_name: lfm1.0`) |
| Formato de pesos | `.aegon` v1 (archivo unico zero-copy con config y tokenizer embebidos); origen BF16 safetensors |

## Arquitectura y entrenamiento

La arquitectura es la del modelo base LiquidAI/LFM3-1.7B: 24 capas hibridas que intercalan convolucion corta con cache de 7 y atencion con query grouping (16 cabezas de consulta y 4 de clave/valor), con atencion deslizante y atencion completa, dimension oculta de 2048 y vocabulario de 128.000 tokens. El empaquetado `.aegon` v1 alinea cada tensor a fronteras de 128 bytes e incrusta configuracion y tokenizer para permitir `mmap` sin copia en el arranque.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base recibio RLHF o DPO. La unica innovacion tecnica documentada en este repositorio es la cuantizacion `Q4_G32` (4,5 bits por peso efectivos, con escalas FP16 por grupo de 32 elementos preparadas para cargas directas HVX/NEON/Vulkan) y el soporte de decodificacion especulativa por n-gramas integrada en el motor (`AEGON_SPECULATIVE=1`), sin drafter neuronal acompanante.

## Capacidades

- Generacion de texto en ingles y otros idiomas no especificados (el modelo base declara soporte multilingue, pero este repositorio no detalla la lista).
- Razonamiento y respuesta a preguntas de conocimiento general (el ejemplo de la model card es "What is the capital of France?").
- Modo de decodificacion especulativa por n-gramas para acelerar la generacion en tareas con repeticion de contexto (perfil Needle).
- Ejecucion en tres backends sobre Snapdragon 8 Gen 3: Vulkan (GPU Adreno), Hexagon v75 NPU y modo hibrido (prefill en Vulkan, decode en Hexagon).
- Sin capacidades de vision: el modelo es solo texto y no incluye codificador visual.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso con agentes.
- No se documenta modo de pensamiento ni etiquetas think.

## Casos de uso

- Asistentes conversacionales en Android sin conexion: el archivo de 934,56 MiB con `mmap` zero-copy permite cargar el modelo en un S24 Ultra con un pico de RSS de 1,00-1,24 GB, gestionando conversaciones de contexto corto (los benchmarks usan `--max-ctx 2048`) sin enviar datos a la nube.
- Autocompletado y generacion de texto en aplicaciones moviles: con 42,2 tok/s en Vulkan y decodificacion especulativa activada (hasta 47,5 tok/s en prosa), es adecuado para interfaces de escritura asistida con latencia perceptiblemente baja.
- Extraccion de informacion en documentos largos con repeticion de patrones: el perfil Needle alcanza 68,0 tok/s con especulacion en Vulkan, lo que lo hace util para tareas de recuperacion y resumen de pasajes repetitivos en el dispositivo.
- Procesamiento por lotes en el telefono con modo hibrido: el prefill a 372 tok/s en Vulkan combinado con decode en Hexagon (41,1 tok/s) permite clasificar o resumir textos cortos en segundo plano con menor consumo energetico que la GPU sola.
- Prototipado de aplicaciones de IA en dispositivo para desarrolladores Android: el CLI `aegon-cli` con `--backend vulkan|hexagon` permite comparar rendimiento entre GPU y NPU sin SDK propietario de Qualcomm.
- Filtrado y moderacion local de contenido generado por el usuario: al ser un modelo pequeno y ejecutable en el telefono, puede clasificar texto antes de enviarlo a servicios remotos, manteniendo la privacidad de la entrada.
- Demostraciones y evaluaciones en dispositivos de gama alta Snapdragon 8 Gen 3: el repositorio publica checksums SHA-256 y un `manifest.json` para verificar la integridad de la descarga en pruebas reproducibles.

## Benchmarks y rendimiento

Resultados medidos en Samsung Galaxy S24 Ultra (SM-S928U1), Snapdragon 8 Gen 3 (Adreno 750 Vulkan 1.3 + Hexagon v75 NPU), `--temp 0`, 160 tokens nuevos, `--max-ctx 2048`. Las columnas Prose, Needle y Needle_long reportan tok/s de decode en modo `plain / spec` (decodificacion especulativa por n-gramas).

| Backend | Prose | Needle | Needle_long | Needle prefill tok/s | Peak RSS |
|---|---:|---:|---:|---:|---:|
| Vulkan | 42,2 / 47,5 | 43,6 / 68,0 | 42,8 / 46,2 | 373 | 1,19 GB |
| Hexagon | 41,0 / 43,4 | 39,5 / 55,5 | no disponible | 109 | 1,00 GB |
| Hybrid | 41,1 / 43,9 | 39,7 / 56,2 | 38,2 / 42,0 | 372 | 1,24 GB |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible. Los datos anteriores son mediciones de inferencia en dispositivo, no de calidad del modelo.

## Requisitos de hardware

- VRAM/RAM: el archivo pesa 934,56 MiB; el pico de RSS medido es de 1,00 GB en Hexagon, 1,19 GB en Vulkan y 1,24 GB en modo hibrido.
- GPU/NPU recomendadas: Snapdragon 8 Gen 3 con Adreno 750 (Vulkan 1.3) y Hexagon v75 NPU. El repositorio solo verifica el Samsung Galaxy S24 Ultra (SM-S928U1); no se documenta compatibilidad con otros SoC.
- No cabe en GPU de escritorio convencional mediante este formato: el archivo `.aegon` esta pensado para el motor Aegon en Android, no para CUDA ni para llama.cpp.
- Opciones de despliegue: aplicacion Aegon Bench (Android), descarga del `.aegon` con verificacion SHA-256, y CLI `aegon-cli` con `--backend vulkan`, `--backend hexagon` o modo hibrido.
- Latencia y throughput: prefill de 372-373 tok/s en Vulkan y modo hibrido, 109 tok/s en Hexagon; decode de 38,2 a 68,0 tok/s segun backend y perfil, con decodificacion especulativa activada mediante `AEGON_SPECULATIVE=1`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / despliegue | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM3-1.7B-aegon (este) | 1,7 B | No disponible (benchmarks a 2048) | `.aegon` v1, motor Aegon en Android | LFM Open License v1.0 | 0 descargas, 0 likes |
| LiquidAI/LFM3-1.7B | 1,7 B | No disponible | BF16 safetensors, ecosistema estandar | LFM Open License v1.0 | Modelo base upstream |
| Alternativas de ~1,7 B en Android | No disponible | No disponible | No disponible | No disponible | No disponible |

La unica comparativa documentada es frente al modelo base LiquidAI/LFM3-1.7B, del que este repositorio es una conversion cuantizada a 4 bits (4,5 bits/peso efectivos) con empaquetado especifico para el motor Aegon. No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia: LFM Open License v1.0 permite uso comercial solo a entidades con ingresos anuales inferiores a 10.000.000 USD; por encima de ese umbral se requiere licencia adicional de LiquidAI.
- El repositorio es una conversion derivada cuantizada; los pesos no son los originales BF16 y la cuantizacion Q4_G32 puede degradar la calidad respecto al modelo base.
- No hay informacion sobre sesgos, tasas de alucinacion ni evaluaciones de calidad del modelo en este repositorio.
- La longitud de contexto no esta documentada; los benchmarks se limitaron a `--max-ctx 2048`, por lo que no hay evidencia de rendimiento con contextos mayores.
- Los idiomas soportados no estan listados; no se puede asumir un buen rendimiento en castellano sin evaluacion previa.
- El formato `.aegon` v1 solo es consumible por el motor Aegon; no hay conversion documentada a GGUF, safetensors ni otros formatos de despliegue.
- La compatibilidad de hardware esta verificada unicamente en Snapdragon 8 Gen 3 (S24 Ultra); no se documenta soporte en otros SoC ni en versiones anteriores de Hexagon.
- El modelo es solo texto: no admite vision, audio ni otras modalidades.
- No se documenta soporte de tool calling ni de agentes; no debe asumirse para integraciones que lo requieran.
- El repositorio tiene 0 descargas y 0 likes, sin historial de uso ni mantenimiento posterior a la actualizacion del 21 de diciembre de 2026.

## Enlaces

- Hugging Face: https://huggingface.co/AegonInfer/LFM3-1.7B-aegon
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Licencia upstream: https://huggingface.co/LiquidAI/LFM3-1.7B/blob/main/LICENSE
- Motor Aegon: https://aegoninfer.dev
