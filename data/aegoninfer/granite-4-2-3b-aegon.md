# AegonInfer/granite-4.2-3b-aegon

## Resumen

Granite 4.2 3B (Aegon) es un paquete de pesos cuantizados en formato `.aegon` v1 del modelo `ibm-granite/granite-4.2-3b` de IBM, preparado por AegonInfer para su motor de inferencia en dispositivo Aegon, orientado a Android sobre chips Snapdragon (GPU Adreno con Vulkan y NPU Hexagon v75). No es un modelo nuevo: es una redistribucion empaquetada del modelo base, con cuantizacion de 4 bits y alineacion de tensores para arranque por `mmap` sin copias.

El modelo subyacente es un decoder denso de 40 capas con atencion GQA (40 cabezas de consulta, 8 de clave/valor), SwiGLU, tamano oculto 2560, tamano intermedio 8192 y vocabulario de 100.352 tokens. El archivo `granite-4.2-3b-q4.aegon` ocupa 2.061.488.128 bytes (2,06 GB) y usa cuantizacion simetrica de grupo 32 a 4 bits (`Q4_G32`, 4,5 bits por peso) en todas las proyecciones lineales del tronco, manteniendo los pesos RMSNorm en FP32.

Su relevancia es practica: permite ejecutar un modelo de 3.000 millones de parametros en un telefono de gama alta sin SDK propietario del fabricante, con decodificacion especulativa n-grama integrada y tres backends seleccionables (Vulkan, Hexagon e hibrido). El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y la libreria declarada es `aegon`, no una libreria estandar del ecosistema.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder denso, GQA + SwiGLU, 40 capas |
| Parametros totales | 3B (segun el nombre del modelo base; no se detalla el recuento exacto) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada (los benchmarks usan `--max-ctx 2048`) |
| Tipos de cuantizacion | Q4 simetrica de grupo 32 (`Q4_G32`, 4,5 bits/peso) en tronco; RMSNorm en FP32 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.aegon` v1 (archivo empaquetado con config y tokenizer embebidos, alineacion a 128 bytes) |
| Cabezas de atencion | 40 Q / 8 KV |
| Tamano oculto | 2560 |
| Tamano intermedio | 8192 |
| Vocabulario | 100.352 tokens |
| Libreria | `aegon` |
| Modelo base | `ibm-granite/granite-4.2-3b` (revision `4e9c275e232f10211ec88644d106a1f6a1b60e06`) |
| Tamano del repositorio | 2,1 GB |

## Arquitectura y entrenamiento

La arquitectura corresponde al modelo base de IBM: un decoder transformer denso de 40 capas con atencion de consultas agrupadas (GQA) de 40 cabezas Q y 8 KV, activacion SwiGLU, dimension oculta 2560 y dimension intermedia 8192, con un vocabulario de 100.352 tokens. No hay componentes MoE, SSM ni vision; el modelo es exclusivamente de texto.

El empaquetado de AegonInfer no reentrena ni modifica los pesos: parte de los safetensors BF16 oficiales del upstream y aplica cuantizacion simetrica de grupo 32 a 4 bits en todas las proyecciones lineales del tronco, con escalas FP16 alineadas a 128 bytes por cada 32 elementos para permitir cargas directas en HVX, NEON y Vulkan. Los tensores se alinean a 128 bytes y se embeben configuracion y tokenizer para arranque zero-copy por `mmap`. El paquete incluye decodificacion especulativa n-grama (`AEGON_SPECULATIVE=1`) sin drafter neuronal adicional. No se dispone de datos sobre el dataset de entrenamiento, el numero de tokens, ni sobre si el modelo base uso RLHF o DPO.

## Capacidades

- Generacion de texto autoregresiva en modo texto unicamente (sin codificador de vision).
- Razonamiento y generacion de codigo heredados del modelo base Granite 4.2 3B, aunque no se documentan capacidades especificas en la informacion disponible.
- Decodificacion especulativa n-grama integrada, activable con `AEGON_SPECULATIVE=1`.
- Ejecucion en tres backends: Vulkan (GPU Adreno), Hexagon v75 (NPU) e hibrido (prefill en Vulkan, decode en Hexagon).
- Arranque zero-copy por `mmap` con verificacion de integridad SHA-256 en la descarga desde la aplicacion Aegon Bench.
- Soporte de tool calling, function calling, agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistentes conversacionales completamente offline en Android: el modelo se ejecuta en el propio telefono con 2,07 GB de RSS pico en Vulkan, lo que permite conversaciones privadas sin enviar datos a la nube en dispositivos con Snapdragon 8 Gen 3.
- Autocompletado y generacion de texto en aplicaciones moviles: con 22,9-24,3 tok/s en Vulkan sobre S24 Ultra, es viable para respuestas cortas y resumenes en apps de notas o correo.
- Clasificacion y extraccion de informacion en local: el modelo cabe en 2 GB de memoria y puede etiquetar texto, extraer entidades o resumir documentos sin conexion.
- Prototipado de inferencia en dispositivo para desarrolladores: el CLI `aegon-cli` permite comparar backends (Vulkan, Hexagon, hibrido) con el mismo archivo y medir latencia y throughput antes de integrar en una app.
- Evaluacion de cuantizacion Q4_G32: util para investigar el impacto de la cuantizacion de 4 bits con grupo 32 en tareas de aguja en pajar (needle), donde el backend Vulkan alcanza 45,5 tok/s con decodificacion especulativa.
- Despliegue en entornos con requisitos de privacidad o sin conectividad: al ser Apache 2.0 y ejecutarse localmente, encaja en escenarios de campo, sanidad o industria donde no se permite salida de datos.
- Banco de pruebas de decodificacion especulativa n-grama: el paquete incluye metricas comparativas plain/spec que permiten validar el impacto de la decodificacion especulativa en movil.

## Benchmarks y rendimiento

Medidos en Samsung Galaxy S24 Ultra (SM-S928U1), Snapdragon 8 Gen 3 (Adreno 750 Vulkan 1.3 + Hexagon v75), `--temp 0`, 160 tokens nuevos, `--max-ctx 2048`. Las columnas Prose, Needle y Needle_long indican tok/s de decode en formato `plain / spec` (con decodificacion especulativa n-grama).

| Backend | Prose | Needle | Needle_long | Prefill Needle (tok/s) | RSS pico |
|---|---|---|---|---|---|
| Vulkan | 22,9 / 24,3 | 21,2 / 45,5 | 18,9 / 31,3 | 146 | 2,07 GB |
| Hexagon | 19,3 / 20,5 | 16,8 / 30,4 | 11,6 / 17,9 | 51 | 1,87 GB |
| Hibrido | 19,2 / 19,6 | 17,0 / 30,9 | 13,8 / 19,2 | 144 | 2,11 GB |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria: aproximadamente 2,06 GB para el archivo de pesos; RSS pico medido de 1,87 GB (Hexagon), 2,07 GB (Vulkan) y 2,11 GB (hibrido).
- GPU/NPU recomendados: Snapdragon 8 Gen 3 con Adreno 750 (Vulkan 1.3) y Hexagon v75. El backend Hexagon reduce el RSS pico a 1,87 GB pero con menor throughput de prefill (51 tok/s frente a 146 tok/s en Vulkan).
- Cabe en GPU de consumo: si, en moviles con Snapdragon 8 Gen 3; no hay datos sobre GPUs de escritorio (RTX 4090, A100, H100) porque el formato `.aegon` esta orientado a Android.
- Opciones de despliegue: aplicacion Aegon Bench (Android) y CLI `aegon-cli` con seleccion de backend (`--backend vulkan`, `--backend hexagon`). No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 22,9-24,3 tok/s en Vulkan (Prose), hasta 45,5 tok/s en Needle con especulacion; prefill de 146 tok/s en Vulkan y 51 tok/s en Hexagon.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / despliegue | Notas |
|---|---|---|---|---|---|
| Granite 4.2 3B (Aegon) | 3B | No disponible (benchmarks a 2048) | Apache 2.0 | `.aegon` v1, motor Aegon en Android | Cuantizado Q4_G32, backends Vulkan/Hexagon |
| `ibm-granite/granite-4.2-3b` | 3B | No disponible | Apache 2.0 | Safetensors BF16 | Modelo base oficial de IBM, sin empaquetado movil |
| Alternativas de ~3B en movil | No disponible | No disponible | No disponible | GGUF / llama.cpp | No se dispone de datos comparativos en la informacion proporcionada |

La unica comparativa directa disponible es con el modelo base upstream: mismo numero de parametros y licencia, pero el paquete Aegon anade cuantizacion Q4_G32, alineacion de tensores, tokenizer embebido y soporte de backends Vulkan/Hexagon. No hay datos de rendimiento del modelo base en la informacion proporcionada para comparar calidad.

## Limitaciones y advertencias

- Modelo solo de texto: no incluye codificador de vision ni capacidades multimodales.
- Idiomas soportados no documentados en la ficha; no se puede asumir cobertura multilingue sin verificar el modelo base.
- Longitud de contexto no especificada; los benchmarks se limitan a `--max-ctx 2048`, por lo que no hay evidencia de rendimiento con contextos largos.
- Riesgo de alucinacion inherente a modelos de 3B; no hay evaluaciones de fidelidad publicadas en la informacion disponible.
- Dependencia de hardware concreto: los backends Vulkan y Hexagon v75 estan orientados a Snapdragon 8 Gen 3; no se documenta compatibilidad con otros SoC.
- El repositorio tiene 0 descargas y 0 likes, y la libreria `aegon` es especifica del motor del autor; no hay evidencia de adopcion ni de soporte de la comunidad.
- La licencia Apache 2.0 permite uso comercial, pero el formato `.aegon` y el motor Aegon son propios de AegonInfer; conviene revisar los terminos del motor antes de integrarlo en produccion.
- No se documentan sesgos conocidos ni evaluaciones de seguridad en la informacion proporcionada.
- El paquete incluye un unico perfil de cuantizacion (`q4`); no hay variantes de mayor o menor precision.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/AegonInfer/granite-4.2-3b-aegon
- Modelo base: https://huggingface.co/ibm-granite/granite-4.2-3b
- Motor Aegon: https://aegoninfer.dev
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Archivo de pesos: `granite-4.2-3b-q4.aegon` (SHA-256 `05a55c130ce3abb01f176d330aa4423ca94a3aed683db0b6611ee267657d11b7`)
- Metadatos y checksums: `manifest.json` en el repositorio
