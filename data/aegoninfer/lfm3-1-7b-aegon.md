# AegonInfer/LFM3-1.7B-aegon

## Resumen

LFM3-1.7B-aegon es un paquete de pesos cuantizados en formato propietario `.aegon` v1 del modelo base LiquidAI/LFM3-1.7B, publicado por AegonInfer para su motor de inferencia on-device Aegon, orientado a Android sobre plataformas Snapdragon 8 Gen 3 (GPU Adreno vía Vulkan y NPU Hexagon v75). No es un modelo nuevo: se trata de una conversión cuantizada derivada de los safetensors BF16 oficiales de Liquid AI, empaquetada con alineación de 128 bytes por tensor, config y tokenizador embebidos para arranque por `mmap` sin copias.

El modelo base es un transformer híbrido de 24 capas que combina convolución corta (`conv_L_cache=7`) con atención GQA (16 cabezas Q, 4 KV, atención deslizante y completa), tamaño oculto 2048 y vocabulario de 128.000 tokens. El repositorio incluye además los pesos del drafter especulativo oficial LiquidAI/LFM3-1.7B-DSpark, que permite decodificación especulativa de hasta 7 tokens por ronda en Vulkan.

Su relevancia es práctica: ofrece inferencia de un modelo de 1,7B parámetros íntegramente en un smartphone sin SDK de proveedor, con perfiles de cuantización orientados a aceleración vectorial (HVX/NEON/Vulkan) y benchmarks medidos y reproducibles sobre un Galaxy S24 Ultra en el propio repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido: 24 capas con convolución corta (`conv_L_cache=7`) + atención GQA (16 cabezas Q / 4 KV, atención deslizante y completa) |
| Parametros totales | No disponible en la informacion (modelo base de 1,7B por nombre; el archivo q4 pesa 934,56 MiB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Contexto máximo usado en benchmarks: 2048 tokens (`--max-ctx 2048`); límite nativo no disponible |
| Tipos de cuantizacion | Perfil `q4`: proyecciones lineales del tronco en 4 bits simétrico grupo-32 SoA (Q4_G32, 4,5 bits/peso, escalas FP16 alineadas a 128 bytes); pesos RMSNorm en FP32 |
| Idiomas soportados | No disponibles oficialmente; los benchmarks incluyen prompts en inglés, español y citas literales |
| Licencia | LFM Open License v1.0 (etiquetada como `other` / `lfm1.0`) |
| Formato de pesos | `.aegon` v1 (archivo cuantizado propietario, alineación 128 bytes, config y tokenizador embebidos); el drafter incluido usa `safetensors` + `config.json` |

## Arquitectura y entrenamiento

El tronco tiene 24 capas híbridas que alternan convolución corta (`conv_L_cache=7`) y bloques de atención con query-grouped attention (16 cabezas de query y 4 de clave/valor), con atención tanto deslizante como completa; el tamaño oculto es 2048 y el vocabulario 128.000 tokens. La cuantización es específica: proyecciones lineales en Q4 simétrico grupo-32 en formato Structure-of-Arrays (4,5 bits por peso), con escalas FP16 por cada 32 elementos alineadas a 128 bytes para cargas directas con instrucciones HVX, NEON o Vulkan; los pesos de RMSNorm se mantienen en FP32.

El modelo no se ha entrenado desde cero en este repositorio: es una conversión cuantizada derivada de los safetensors BF16 oficiales de LiquidAI/LFM3-1.7B (revisión `f72dfe953f534820b0cbbbff63b003fd2d43ced5`). La innovación destacable del paquete es el soporte de decodificación especulativa con el drafter oficial `lfm3_dspark` (LiquidAI/LFM3-1.7B-DSpark), que redacta hasta 7 tokens por ronda en la GPU Vulkan; en Hexagon y Hybrid se usa en su lugar n-gram speculative decoding integrado. Los detalles de composición del dataset y de entrenamiento del modelo original (tokens, RLHF/DPO) no están disponibles en la información proporcionada.

## Capacidades

- Generación de texto autoregresiva (pipeline `text-generation`).
- Razonamiento y matemáticas: los benchmarks incluyen problemas de matemáticas (integrales polinómicas, problemas de trenes) con mejoras de hasta 1,98× con decodificación especulativa.
- Generación de código: prompts de Python y Rust (merge de listas, LRU cache, árbol AVL) evaluados en los benchmarks.
- Copia literal y citado: tareas de "quoting" (informes de incidencias, especificaciones de API) donde la decodificación especulativa logra hasta 3,38× de aceleración.
- Soporte multilingüe parcial: hay un prompt de benchmark en español, pero no se publica una lista de idiomas oficial.
- Decodificación especulativa integrada con drafter DSpark (Vulkan) y n-gram drafting (Hexagon y Hybrid).
- Sin visión: modelo solo texto (no tiene codificador visual).
- Tool calling y function calling: no disponibles en la información proporcionada.
- Capacidades de agente o multi-step reasoning: no documentadas.
- Modo thinking: no disponible.

## Casos de uso

- Asistentes conversacionales offline en Android: el paquete está pensado para inferencia en dispositivo con arranque por `mmap` zero-copy y 1,0-1,24 GB de RSS pico en S24 Ultra, lo que permite chat local sin conexión en un teléfono de gama alta.
- Autocompletado y generación de código en editores móviles: los benchmarks de código Python y Rust (LRU cache, AVL tree, merge de listas) a 32-50 tok/s indican viabilidad para sugerencias en tiempo real.
- Copia y resumen literal de documentos en el dispositivo: las tareas de quoting alcanzan hasta 100,6 tok/s con DSpark, idóneas para transcribir apuntes, informes o especificaciones sin enviar datos a la nube.
- Privacidad para datos sensibles: al ejecutarse íntegramente en Snapdragon con backends Vulkan/Hexagon sin SDK propietario de proveedor, evita salida de datos a servidores externos, útil en escenarios sanitarios, legales o empresariales.
- Evaluación comparativa de motores on-device: el repo publica `BENCHMARKS.md` y `manifest.json` con checksums SHA-256 y latencias por backend (Vulkan, Hexagon, Hybrid), lo que permite reproducir y contrastar el motor Aegon frente a otras alternativas.
- Pruebas de decodificación especulativa: la suite comparativa plain vs DSpark sobre 37 pares con salidas idénticas byte a byte sirve para validar implementaciones de speculative decoding en producción móvil.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K) en la información disponible. El autor publica, en cambio, benchmarks de rendimiento en decodificación sobre Samsung Galaxy S24 Ultra (SM-S928U1, Snapdragon 8 Gen 3, `--temp 0`, 160 tokens nuevos, `--max-ctx 2048`), con tok/s en decodificación plain / speculative:

| Backend | Prose | Needle | Needle_long | Prefill Needle (tok/s) | RSS máximo |
|---|---|---|---|---|---|
| Vulkan | 42,2 / 47,5 | 43,6 / **68,0** | 42,8 / 46,2 | 373 | 1,19 GB |
| Hexagon | 41,0 / 43,4 | 39,5 / 55,5 | — | 109 | 1,00 GB |
| Hybrid | 41,1 / 43,9 | 39,7 / 56,2 | 38,2 / 42,0 | 372 | 1,24 GB |

Con el drafter DSpark en Vulkan (`BENCHMARKS.md` §T1, 256 tokens nuevos, medianas de 3 pares), la ganancia es tarea-dependiente: 1,10× en prosa (sailing), 1,41× en código Python (merge de listas), 1,98× en integral polinómica y 3,38× en citado de informe de incidencias; en el par frío a 1.000 MHz, de 43,4 a 67,9 tok/s. El RSS pico sube de 1.187 MiB a 1.531 MiB (+344 MiB) y las salidas fueron idénticas byte a byte en los 37 pares evaluados.

## Requisitos de hardware

- VRAM/RAM: el archivo `q4` ocupa 934,56 MiB; los benchmarks reportan RSS pico de 1,00 GB (Hexagon), 1,19 GB (Vulkan) y 1,24 GB (Hybrid), que sube a ~1,53 GB con el drafter DSpark activo.
- El drafter añade 625,06 MiB en disco (655.422.810 bytes), empaquetado aparte en `drafter/model.safetensors`.
- Hardware objetivo: Snapdragon 8 Gen 3 (Adreno 750 con Vulkan 1.3 y Hexagon v75); todos los benchmarks se midieron en Galaxy S24 Ultra.
- No hay datos sobre ejecución en GPUs de escritorio (A100, H100, RTX 4090) ni en GPUs de consumo estándar: el formato `.aegon` es propietario del motor Aegon.
- Opciones de despliegue: motor Aegon (app Aegon Bench en Android y herramienta `aegon-cli`, con `--backend vulkan --draft-model ./drafter` para activar DSpark). No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Throughput medido: 39-43 tok/s en decodificación plain y hasta 100,6 tok/s con DSpark en tareas de copia; prefill de 373 tok/s en Vulkan frente a 109 tok/s en Hexagon.
- Latencia y consumo energético no disponibles; se menciona que los resultados dependen del estado térmico y de la frecuencia de la GPU (hasta 1.000 MHz en condiciones frías, con caídas a 366 MHz en un par anómalo).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato / despliegue | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM3-1.7B-aegon (este) | 1,7B (base) | 2048 en benchmarks | `.aegon` v1, solo motor Aegon en Android | LFM Open License v1.0 | Hugging Face (0 descargas, 0 likes) |
| LiquidAI/LFM3-1.7B | 1,7B | No disponible | Safetensors BF16; backend estándar | LFM Open License v1.0 | Hugging Face (oficial) |
| LiquidAI/LFM3-1.7B-DSpark | Drafter (625 MiB) | No disponible | Safetensors; drafter especulativo | LFM Open License v1.0 | Hugging Face (oficial) |

No se dispone de datos de benchmarks comparativos frente a otros modelos de 1,7B en la información proporcionada; los benchmarks del repositorio solo comparan backends del propio motor Aegon.

## Limitaciones y advertencias

- Licencia: LFM Open License v1.0 permite uso comercial solo a entidades con ingresos anuales inferiores a 10.000.000 USD; por encima se requiere licencia adicional. El repositorio incluye el texto `LICENSE` copiado literalmente del upstream.
- El formato `.aegon` v1 es propietario: no se puede cargar en vLLM, llama.cpp, Ollama o TGI; el uso queda atado al motor Aegon en Android.
- Modelo solo texto: no tiene codificador de visión ni soporte multilingüe documentado.
- Riesgo de alucinación: heredado del modelo base de 1,7B; no hay evaluación de seguridad o factualidad en la información disponible.
- Sesgos: no documentados por el autor.
- Benchmark con sesgos de medición: el propio autor advierte de un par plain/DSpark afectado por frecuencia de GPU baja (366 MHz frente a 500-1.000 MHz), lo que puede distorsionar medianas.
- El rendimiento depende fuertemente del backend: Hexagon y Hybrid no usan DSpark y el prefill en Hexagon cae a 109 tok/s, casi 3,4 veces menos que Vulkan.
- El drafter incrementa el RSS en 344 MiB, lo que puede ser crítico en dispositivos con poco margen de memoria.
- Repositorio recién publicado (creado el 2026-12-21) con 0 descargas y 0 likes: sin evidencia de uso en producción.
- Los pesos son un derivado cuantizado de terceros; la calidad numérica de la conversión a Q4_G32 no está validada con benchmarks académicos.

## Enlaces

- Hugging Face: https://huggingface.co/AegonInfer/LFM3-1.7B-aegon
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Drafter DSpark: https://huggingface.co/LiquidAI/LFM3-1.7B-DSpark
- Licencia upstream: https://huggingface.co/LiquidAI/LFM3-1.7B/blob/main/LICENSE
- Motor Aegon: https://aegoninfer.dev
- Archivos del repo: `LFM3-1.7B-q4.aegon`, `drafter/config.json`, `drafter/model.safetensors`, `manifest.json`, `LICENSE`, `BENCHMARKS.md` (referenciado en la model card)
