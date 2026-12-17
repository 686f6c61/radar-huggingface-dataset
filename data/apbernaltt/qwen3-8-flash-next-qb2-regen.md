# apbernalTT/qwen3.8-flash-next-qb2-regen

## Resumen

`apbernalTT/qwen3.8-flash-next-qb2-regen` es un paquete de inferencia bare-metal en C++20 (denominado `tt-lab`) para el modelo multimodal Qwen/Qwen3.8-Flash-Next, empaquetado como bundle v6 de `tt-model-manager` para ejecutarse sobre hardware Tenstorrent Blackhole QuietBox 2 (4× p300c). No es un modelo nuevo: es una implementación de inferencia completa con firmware RISC-V embebido (BRISC/TRISC/ERISC1), motores SFPU y servidor HTTP compatible con la API de OpenAI, sin dependencias de Python, PyTorch, TT-Metal, Docker ni compilación JIT.

El bundle incluye cuantización nativa de hardware en block floating point mixto BFP4/BFP8 (RTN, sin calibración ni QAT) generada desde el checkpoint original de Qwen, junto con el árbol de código fuente completo en `extra_code/qwen38_flash_next_regen/`. Está orientado a despliegue en producción sobre aceleradores Tenstorrent, con soporte de decodificación especulativa MTP-3/4, caché de prefijos CoW paginada, torre de visión de 480 núcleos y gramática FSM en dispositivo para JSON Schema y tool calling.

La relevancia radica en que demuestra inferencia multimodal de contexto largo (hasta 256K tokens) sobre silicio no-GPU con métricas publicadas de throughput, latencia y eficiencia energética frente a soluciones NVIDIA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con MoE enrutado y Qwen Sparse Attention (según referencias de la model card); implementación de inferencia en C++20 sobre Tenstorrent Blackhole |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens (256K) en perfil por defecto; 36.864 tokens en perfil B=8 |
| Tipos de cuantizacion | Block floating point mixto BFP4/BFP8 (RTN, nativo de hardware, sin calibración ni QAT) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | TTQ (`model-bfp4e-bfp8d-mtp.ttq`); pesos pre-cuantizados en `apbernalTT/Qwen3.8-Flash-Next-QB2-ttq` (~97,5 GiB) |

## Arquitectura y entrenamiento

El modelo base es Qwen/Qwen3.8-Flash-Next (commit `de4b8e4d43b917e7706784d8bb445c9af86a3540`), un transformer multimodal con mezcla de expertos (MoE) y Qwen Sparse Attention, según las referencias de la model card. Este repositorio no reentrena el modelo: distribuye un motor de inferencia bare-metal que ejecuta el checkpoint cuantizado sobre 480 núcleos Tensix y 32 GiB de GDDR6 por chip (pico de 30,81 GiB/chip) en una QuietBox 2 de 4 chips (2× p300c).

Técnicamente destacan: decodificación especulativa MTP-3/4 con precisión híbrida BFP8/BFP4; prefill TP4 empaquetado multi-usuario con 3 TRISC y DVFS de un solo parámetro (1.150 MHz en prefill, 1.350 MHz en decode); conmutación de firmware DRAM-stub en 0,35–0,45 ms (70× más rápida); caché de prefijos CoW paginada en GDDR6 de tamaño automático (133K–850K tokens según perfil); torre de visión de 480 núcleos con PCC = 0,999843 frente a FP32 de Hugging Face; y gramática FSM en dispositivo (`ShardedStripMask`) para JSON Schema Draft 2020-12 y tool calling nativo. No se dispone de datos sobre el dataset de entrenamiento del modelo base ni sobre fases de RLHF/DPO.

## Capacidades

- Generación de texto y razonamiento multimodal (pipeline `image-text-to-text`).
- Soporte de entrada de imágenes mediante `image_url` junto con texto.
- Tool calling / function calling nativo con etiquetas think y formato `qwen3_xml` (45/45 = 100 % de cumplimiento declarado, con sobrecarga de decode de +0,08 % a +2,08 %).
- Salida estructurada mediante JSON Schema Draft 2020-12 (`response_format`) con FSM en dispositivo y cero sobrecarga apreciable.
- Decodificación especulativa MTP-3/MTP-4 configurable.
- Servicio multi-usuario concurrente (B=1 a B=8 según perfil) con caché de prefijos CoW paginada.
- Contexto largo de hasta 256K tokens, con recall de aguja declarado de 5/5 a 256K en perfil de un usuario.
- Servidor compatible con la API de OpenAI sobre HTTP/1.1 + SSE.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Atención al cliente automatizada: el servidor OpenAI-compatible permite gestionar conversaciones multi-turno con hasta 256K tokens de contexto y caché de prefijos de 133K–850K tokens, reduciendo el TTFT en reutilizaciones de prefijo a ~163–187 ms hasta 128K.
- Procesamiento de documentos largos con imágenes: el pipeline `image-text-to-text` con torre de visión de 480 núcleos permite extraer y razonar sobre contenido de PDFs escaneados o capturas en un único contexto de hasta 256K tokens.
- Generación de código con salida estructurada: el tool calling nativo y la FSM de JSON Schema Draft 2020-12 permiten integrar el modelo en pipelines que requieren respuestas parseables sin post-procesado.
- Agentes multi-paso: la decodificación especulativa MTP-3/4 y el soporte de tool calling habilitan bucles de razonamiento con llamadas a herramientas, con 270–381 tok/s en decode de un usuario.
- Despliegue en entornos con restricciones energéticas: con 718 W de consumo de placa completa y 0,636 tok/s/W en SPEED-Bench 8K B=8, es adecuado para racks con límites térmicos o de potencia estrictos.
- Servicio de alto rendimiento en lote: el perfil B=8 con contexto de 36.864 tokens alcanza 457,0 tok/s agregados E2E en frío (574,5 en régimen estable) y 702,0 tok/s agregados E2E en multi-turno caliente.
- Evaluación e investigación de inferencia no-GPU: el árbol de código C++20 y firmware es inspeccionable, lo que permite reproducir y auditar las técnicas de cuantización BFP4/BFP8 y la conmutación de firmware.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Decode single-user | 270–381 tok/s |
| SPEED-Bench 8K B=8 (frío) | 457,0 tok/s agregados E2E; 574,5 en régimen estable |
| Multi-turno 8K B=8 (caliente) | 702,0 tok/s agregados E2E; 739,6 en decode |
| 32K B=8 | 686,1 tok/s agregados E2E |
| CLI corto | 1.013 tok/s agregados |
| Consumo placa completa (2 tarjetas) | 718 W; 0,636 tok/s/W |
| TTFT 8K (frío) | 698 ms (11,7K tok/s) |
| TTFT 32K | 3,00 s |
| TTFT 128K | 13,9 s |
| TTFT 256K | 29,6 s |
| TTFT caliente con caché de prefijos | ~163–187 ms (2K–128K); 74× de mejora a 128K |
| Conmutación DRAM-stub | 0,35–0,45 ms (70× más rápida) |
| Torre de visión | PCC = 0,999843 frente a FP32 de Hugging Face |
| Cumplimiento de tool calling | 45/45 = 100 % |
| Recall de aguja a 256K | 5/5 (perfil de un usuario) |
| Muestras ≥ 1.600 W (dual-card, 1 kHz ARC CSM) | 0 |
| Throttling de `board_power` en prefill puro | 0 ms |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Hardware obligatorio: Tenstorrent Blackhole QuietBox 2 con 4× p300c (480 núcleos Tensix, 32 GiB GDDR6 por chip), KMD ≥ 2.11.0.
- VRAM/GDDR6: pico de 30,80–30,81 GiB por chip; pesos pre-cuantizados de ~97,5 GiB en total.
- No cabe en GPU de consumo: no es ejecutable sobre RTX 4090 ni GPUs convencionales; el bundle es específico para silicio Tenstorrent Blackhole.
- Despliegue: `tt-model-manager` v6 (`tt-model pull`, `tt-model serve`, `tt-model check`, `tt-model stop`); servidor OpenAI-compatible en `http://127.0.0.1:20000` por defecto.
- Perfiles de servicio: 256K + 4 usuarios + MTP-3 + visión (por defecto); B=8 con contexto 36.864; un usuario 256K con MTP-4; B=1 sin especulación (MTP-0).
- No requiere Docker, Python, PyTorch, TT-Metal ni toolchain SFPI en el host.
- Latencia y throughput: ver tabla de benchmarks (TTFT de 698 ms a 8K y 29,6 s a 256K; decode de 270–381 tok/s por usuario).

## Comparativa con modelos similares

| Modelo / solucion | Parametros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| apbernalTT/qwen3.8-flash-next-qb2-regen | no disponible | 256K | 270–381 tok/s decode; 457–702 tok/s agregados B=8 | Apache 2.0 | Hugging Face (bundle + pesos TTQ) |
| Qwen/Qwen3.8-Flash-Next (modelo base) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| NVIDIA RTX PRO 6000 con SGLang 1.0 | no aplica | no disponible | Comparado en la figura de la model card (throughput vs interactividad, tok/s por $1K, tok/s por W) | no aplica | Comercial |

La model card incluye una comparativa gráfica frente a NVIDIA RTX PRO 6000 con SGLang 1.0, pero los valores numéricos de esa comparación no están disponibles en el texto proporcionado.

## Limitaciones y advertencias

- Dependencia de hardware propietario: solo funciona en Tenstorrent Blackhole QuietBox 2 (4× p300c) con KMD ≥ 2.11.0; no es portable a GPU ni CPU.
- Sesgos conocidos: no disponible.
- Riesgo de alucinación: no disponible; no hay evaluación publicada en la información proporcionada.
- Idiomas soportados: no disponible; no se puede confirmar cobertura multilingüe.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Qwen/Qwen3.8-Flash-Next debe verificarse por separado.
- El repositorio tiene 0 descargas y 0 likes; no hay evidencia de uso en producción por terceros.
- El tamaño del repo es 0,0 GB: los pesos (~97,5 GiB) se descargan aparte con `--with-weights` desde `apbernalTT/Qwen3.8-Flash-Next-QB2-ttq`.
- La cuantización BFP4/BFP8 sin calibración puede degradar la precisión frente al checkpoint FP original; solo se reporta PCC de la torre de visión (0,999843), no métricas de texto.
- El servidor escucha en `127.0.0.1` por defecto; exponerlo en red requiere `-- --host 0.0.0.0`, con las implicaciones de seguridad correspondientes.
- El perfil B=8 reduce el contexto a 36.864 tokens; el contexto completo de 256K solo está disponible con B=1 o B=4 según el perfil.

## Enlaces

- Hugging Face: https://huggingface.co/apbernalTT/qwen3.8-flash-next-qb2-regen
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Pesos pre-cuantizados: https://huggingface.co/apbernalTT/Qwen3.8-Flash-Next-QB2-ttq
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- Código fuente del bundle: `extra_code/qwen38_flash_next_regen/` dentro del repositorio
