# moconnor/gpt-oss-120b-qb2-regen

## Resumen

`moconnor/gpt-oss-120b-qb2-regen` es un empaquetado de inferencia para el modelo MoE `openai/gpt-oss-120b` (117B parámetros, 128 expertos con top-4, 36 capas y 131.072 tokens de contexto nativo) orientado específicamente al hardware Tenstorrent Blackhole QuietBox 2, compuesto por 2× p300c (4 chips, 480 núcleos Tensix y 128 GiB de GDDR6). Lo publica el usuario `moconnor` el 24 de diciembre de 2026 y combina los pesos cuantizados del modelo base con un drafter especulativo de 8 capas, `z-lab/gpt-oss-120b-DFlash`, en precisión BFP8.

El paquete no es una reimplementación del modelo, sino un runtime C++20 bare-metal (`runtime/tt-lab`) con 17 ELF de firmware RISC-V incrustados para las unidades BRISC, NCRISC, TRISC0-2 y ERISC1 de Blackhole. No requiere Python, PyTorch, TT-Metal, Docker ni compilación JIT en el host: solo un controlador KMD >= 2.11.0 en la QuietBox 2. Se distribuye como bundle v6 de `tt-model-manager` y expone una API compatible con OpenAI.

Su relevancia radica en que demuestra inferencia de un modelo MoE de 117B fuera de GPUs convencionales, sobre aceleradores Tensix, con decodificación especulativa, caché KV paginada de 1M de tokens y cifras medidas de rendimiento (hasta 534 t/s con B=8 a 8k, 331 t/s con B=1 a 1k y 290 t/s a 8k) y de consumo y temperatura (pico de T_asic <= 63,5 °C con relojes de precarga limitados a 1.050 MHz).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (modelo base `openai/gpt-oss-120b`), con drafter especulativo denso de 8 capas DFlash-BFP8 |
| Parametros totales | 117B |
| Parametros activos | No disponible en detalle; top-4 de 128 expertos por token |
| Longitud de contexto | 131.072 tokens nativos (caché KV paginada de hasta 1.048.576 tokens) |
| Tipos de cuantizacion | MXFP4/BF16 del modelo base, BFP8 para pesos y KV por defecto, opción asimétrica V-BFP4 en KV, DFlash-BFP8 para el drafter |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Bundle propietario de `tt-model-manager` v6 con pesos pre-cuantizados; el modelo base original está en safetensors MXFP4/BF16 |

## Arquitectura y entrenamiento

El modelo base `openai/gpt-oss-120b` es un transformer con mezcla de expertos: 36 capas, 128 expertos y enrutamiento top-4, con formato Harmony para razonamiento y llamadas a herramientas. Este repositorio no modifica ni reentrena el modelo: aporta un motor de inferencia escrito en C++20 y firmware RISC-V para Blackhole, con microkernels SFPU, decodificación MoE solapada en un único BRISC (120 núcleos, 502 GB/s por chip efectivos en `down_proj`) y precarga en bloques 64×64 con triple emisión de FlashAttention mediante aproximaciones de Remez de 19 bits.

La innovación principal es la decodificación especulativa con el drafter DFlash-BFP8 de 8 capas y 5 tomas del modelo objetivo (capas 1, 9, 17, 25 y 33), co-residente en 326 MiB por chip, con muestreo de rechazo de Leviathan en dispositivo (sin tráfico de logits por PCIe), tamaño de bloque adaptativo y bypass automático de autoregresión cuando B >= 4 y el contexto supera 2K. Además incorpora gestión de caché KV paginada con copia en escritura para prefijos (256 instantáneas, tasas de acierto del 92–99 % en flujos agénticos), enmascarado L1 de tokens permitidos para salidas JSON Schema Draft-2020-12 y control DVFS certificado (1.050 MHz en precarga y 1.300–1.350 MHz en decodificación). No se especifican datos de entrenamiento, número de tokens, composición del dataset ni uso de RLHF o DPO.

## Capacidades

- Generación de texto conversacional y de razonamiento mediante el formato Harmony del modelo base, con `reasoning_effort` configurable en low, medium y high.
- Llamadas a herramientas y function calling con streaming, más aislamiento de comentarios que no son herramientas.
- Salidas estructuradas con JSON Schema Draft-2020-12 mediante enmascarado de tokens en L1.
- Flujos agénticos de varios pasos gracias a la caché de prefijos con copia en escritura y tasas de acierto del 92–99 %.
- Soporte de hasta 8 usuarios concurrentes con 1.048.576 tokens de caché KV total.
- API compatible con OpenAI: `/v1/chat/completions`, `/v1/completions`, `/v1/responses`, `/v1/models`, `/tokenize`, `/health` y `/metrics`.
- Capacidades multilingües y de visión: no disponibles en la información proporcionada.
- Modos alternativos: autoregresión sin especulación (`--no-spec`) y KV asimétrico V-BFP4 (`--kv-fmt v_bfp4`).

## Casos de uso

- Servicio de chat o asistentes en producción sobre QuietBox 2: el servidor OpenAI-compatible con hasta 8 usuarios simultáneos permite atender conversaciones multi-turno con el contexto nativo de 131.072 tokens, sin pila Python en el host.
- Automatización agéntica con caché de prefijos: los flujos de varios pasos reutilizan prefijos largos con copia en escritura (256 instantáneas), lo que reduce el recálculo de contexto en agentes que llaman repetidamente a herramientas.
- Generación de salidas estructuradas: el enmascarado de tokens en L1 garantiza JSON válido conforme a un esquema Draft-2020-12, adecuado para pipelines de extracción de datos o relleno de formularios.
- Inferencia en entornos con restricciones energéticas: el runtime limita la precarga a 1.050 MHz con telemetría de potencia INA228 y T_asic <= 63,5 °C, lo que lo hace apto para despliegues con presupuesto térmico y eléctrico estricto en borde o sala de servidores compacta.
- Prototipado de investigación sobre decodificación especulativa: el código C++20 del drafter DFlash, el muestreo de rechazo y el motor de gramáticas es inspeccionable en `extra_code/`, lo que facilita experimentar con proporciones de aceptación y tamaños de bloque.
- Inferencia de contexto largo para análisis de documentos: la caché paginada de 1M de tokens repartida entre usuarios permite procesar contratos, expedientes o repositorios extensos sin trocear el contexto.
- Banco de pruebas de cuantización: los interruptores de formato KV (BFP8, V-BFP4) y la desactivación de la especulación permiten medir el compromiso entre calidad y rendimiento en el propio hardware.

## Benchmarks y rendimiento

| Metriche | Valor medido |
|---|---|
| Throughput, B=8, contexto 8k | 534 tokens/s |
| Throughput, B=1, contexto 1k | 331 tokens/s |
| Throughput, B=1, contexto 8k | 290 tokens/s |
| Latencia hasta el primer token, contexto 128k | 14,1 s |
| Contexto nativo | 131.072 tokens |
| Caché KV total | 1.048.576 tokens |
| Consumo de caché KV | 26,67 / 31,00 GiB por chip |
| Reloj de precarga / decodificación | 1.050 MHz / 1.300–1.350 MHz |
| Potencia máxima sostenida | 0 picos >= 1.600 W, 0 ms de estrangulamiento en 7 de 7 cargas certificadas a 1 kHz |
| Temperatura máxima de ASIC | <= 63,5 °C (<= 64,5 °C en SPEED-Bench a 20 Hz) |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible; las cifras anteriores son de rendimiento y fiabilidad del servidor.

## Requisitos de hardware

- Hardware obligatorio: Tenstorrent QuietBox 2 con 2× p300c (4 chips Blackhole, 480 núcleos Tensix, 128 GiB de GDDR6) y KMD >= 2.11.0. No se contempla ejecución en GPU convencional.
- VRAM/GDDR6: el paquete completo ocupa 87,4 GB; el drafter consume 326 MiB por chip y la caché KV entre 26,67 y 31,00 GiB por chip según configuración.
- No cabe en GPU de consumo (RTX 4090, etc.): no existe ruta de despliegue CUDA documentada en este repositorio.
- Opciones de despliegue: `tt-model-manager` v6 (`tt-model pull`, `tt-model serve`, `tt-model stop`) o ejecución directa con `./run.sh --host 0.0.0.0 --port 20000 --users 8`; el binario `runtime/tt-lab` incluye glibc y libstdc++ empaquetados y verificación por `SHA256SUMS`.
- Latencia y throughput: 14,1 s hasta el primer token con 128k de contexto; 331–534 tokens/s según lote y contexto (véase la tabla de benchmarks).
- Requisitos de host: Linux x86_64, sin Python, PyTorch, TT-Metal, Docker ni compilación JIT; el binario lleva los 17 ELF de firmware incrustados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Ejecucion | Rendimiento en hardware Tensix |
|---|---|---|---|---|---|
| `moconnor/gpt-oss-120b-qb2-regen` | 117B MoE (top-4) | 131k nativo, 1M de KV paginada | Apache 2.0 | Blackhole QuietBox 2, runtime C++20 bare-metal | 534 t/s B=8 @ 8k; 331 t/s B=1 @ 1k |
| `openai/gpt-oss-120b` | 117B MoE (top-4) | 131k | Apache 2.0 | GPUs CUDA mediante pilas estándar (safetensors MXFP4/BF16) | No disponible en la información proporcionada |
| `z-lab/gpt-oss-120b-DFlash` | Drafter de 8 capas | No disponible | No disponible | Acoplado al objetivo en el mismo runtime | No medido de forma aislada en la información disponible |
| Alternativas de 100B+ con licencia abierta (Llama, Qwen, Mistral) | No disponible | No disponible | No disponible | GPUs CUDA y pilas habituales | No disponible |

La comparación con alternativas de la misma categoría y tamaño no está disponible en la información proporcionada; la diferencia constatable es el soporte específico de Blackhole frente a las rutas CUDA habituales.

## Limitaciones y advertencias

- Dependencia de hardware muy específica: solo funciona en Tenstorrent QuietBox 2 (2× p300c, 4 chips) con KMD >= 2.11.0; no hay ruta de ejecución en GPU ni en CPU documentada.
- La licencia Apache 2.0 del paquete ampara el runtime y los pesos base; conviene verificar por separado la licencia de `z-lab/gpt-oss-120b-DFlash`, no indicada en la información disponible.
- El RDMA y los ELF de firmware están incrustados en el binario y deben coincidir con el modelo de placa; no se documentan pruebas en otros modelos de placa Blackhole.
- Las salvaguardas de seguridad y los sesgos del modelo base `gpt-oss-120b` (alucinaciones, contenido sensible) no se detallan en la model card de este repositorio; se heredan del original y no están documentados aquí.
- Los idiomas soportados no están indicados; no hay confirmación explícita de cobertura multilingüe en esta ficha.
- El rendimiento depende de la configuración de relojes y del presupuesto eléctrico; el uso de precarga por encima de 1.050 MHz no está certificado con la fuente de alimentación de 4 puertas a 1 kHz.
- El valor de contexto máximo con usuarios concurrentes se reparte entre ellos: 1.048.576 tokens totales para 8 usuarios no equivale a 131.072 tokens por usuario de forma simultánea.
- Repositorio recién creado (24 de diciembre de 2026, 78 descargas, 0 "likes"): madurez comunitaria escasa y ausencia de evaluaciones externas independientes.
- Con uso de la especulación DFlash se aplica un bypass automático a autoregresión cuando B >= 4 y el contexto supera 2K, por lo que la aceleración no es homogénea en todos los regímenes.

## Enlaces

- Hugging Face: https://huggingface.co/moconnor/gpt-oss-120b-qb2-regen
- Modelo base: https://huggingface.co/openai/gpt-oss-120b
- Drafter especulativo: https://huggingface.co/z-lab/gpt-oss-120b-DFlash
- Herramienta de despliegue `tt-model-manager`: https://github.com/tenstorrent/tt-model-manager
- Código fuente C++20 y firmware incluido en el repositorio: `extra_code/gpt_oss_120b_qb2_regen/` (documentación de terceros en `THIRD_PARTY_LICENSES.md`)
