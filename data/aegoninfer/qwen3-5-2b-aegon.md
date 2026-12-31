# AegonInfer/Qwen3.5-2B-aegon

## Resumen

Qwen3.5-2B-aegon es un paquete de pesos del modelo Qwen3.5-2B de Qwen (Alibaba) preparado por AegonInfer para su motor de inferencia Aegon, un runtime on-device sin SDK pensado para Android sobre chips Snapdragon. El modelo base es un decodificador hibrido de 24 capas que combina Gated DeltaNet y atención GQA (3:1), con un encoder de visión integrado y un drafter MTP (Multi-Token Prediction) para decodificacion especulativa. El paquete se distribuye como archivos `.aegon` v1 con cuantizacion simetrica de 4 bits por grupo (Q4_G32) y alineacion de tensores a 128 bytes para carga zero-copy mediante `mmap`.

El problema que resuelve es la ejecucion de un modelo multimodal de 2.000 millones de parametros en un telefono de gama alta (Snapdragon 8 Gen 3) sin depender de la nube ni de SDKs propietarios del fabricante: ofrece backends Vulkan (GPU Adreno), Hexagon v75 (NPU) e hibrido (prefill en Vulkan, decode en Hexagon). La relevancia actual reside en que combina cuantizacion agresiva (4,5 bits por peso), vision integrada y decodificacion especulativa en un unico archivo de 1,73 GB, lo que permite inferencia local de un modelo con capacidad de imagen y texto en un entorno sometido a fuertes restricciones de memoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decodificador hibrido de 24 capas: Gated DeltaNet + GQA en proporcion 3:1, encoder de vision integrado |
| Parametros totales | 2B (modelo base Qwen3.5-2B); drafter MTP adicional de 116 MiB |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_G32 simetrica de 4 bits por grupo (4,5 bits/peso); RMSNorm en FP32; encoder de vision en F16 (mmproj-F16) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.aegon` v1 (archivo zero-copy alineado a 128 bytes) + `drafter/mtp.safetensors` |

Datos adicionales del empaquetado: `Qwen3.5-2B-S.aegon` ocupa exactamente 1.734.380.800 bytes (1,73 GB / 1,62 GiB); el repositorio completo suma 5,2 GB. Dimensiones declaradas del decodificador: hidden size 2048, intermediate size 6144, 24 capas.

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura hibrida: 24 capas de decodificador con combinacion 3:1 de Gated DeltaNet (atención lineal recurrente) y GQA (Grouped Query Attention), con hidden size de 2048 e intermediate size de 6144. El paquete Aegon incorpora dentro de cada archivo `.aegon` el encoder de vision (`mmproj-F16.gguf`, SHA-256 `7035e9cb8d7c6a9681d07eef9a364783e86ea4cd73faab2eabb4f43a101830c7`) y un drafter de Multi-Token Prediction (MTP) extraido de Qwen3.5-2B, distribuido aparte en `drafter/mtp.safetensors` (121.658.032 bytes).

Los pesos se empaquetaron desde la copia sin cuantizar BF16 publicada en `unsloth/Qwen3.5-2B-GGUF` (revision `f6d5376be1edb4d416d56da11e5397a961aca8ae`, SHA-256 `dc11be2ca4519954a3e4b013ef59497b5522209987d67891851113eda89619f1`), lo que evita la doble cuantizacion. La cuantizacion es simetrica Q4_G32: nibbles de 4 bits con escalas FP16 por cada 32 elementos, alineadas a 128 bytes para cargas directas HVX/NEON/Vulkan. La model card no aporta informacion sobre volumen de tokens de entrenamiento, composicion del dataset ni fases de RLHF o DPO del modelo base; estos datos corresponden al modelo Qwen3.5-2B upstream y no se detallan aqui.

## Capacidades

- Generacion de texto en modo autoregresivo con backend Vulkan, Hexagon v75 o hibrido.
- Comprension de imagen y texto (pipeline `image-text-to-text`), con el encoder de vision embebido en el archivo `.aegon` (sin descarga separada de `mmproj`).
- Decodificacion especulativa mediante drafter MTP (`qwen_mtp`) extraido de Qwen3.5-2B, que eleva el throughput de decode de 38,9 a 49,3 tok/s en Vulkan.
- Ejecucion zero-copy mediante `mmap` con todos los tensores alineados a 128 bytes y configuracion y tokenizer embebidos.
- Inferencia determinista con `--temp 0` documentada en los benchmarks publicados.
- No se documentan en la informacion disponible capacidades de tool calling, function calling, agentes, modo thinking ni multilinguespecificas; la model card no las menciona.

## Casos de uso

- Asistente multimodal offline en Android: el modelo acepta una imagen (por ejemplo, `--image photo.ppm` en `aegon-cli`) y responde con descripcion o analisis, ejecutandose integramente en el dispositivo sin conexion a la nube gracias a los 1,73 GB del archivo `.aegon`.
- Transcripcion y resumen visual en campo: tecnicos o inspectores pueden fotografiar una etiqueta, un panel o un documento y obtener texto estructurado en un telefono Snapdragon 8 Gen 3 sin enviar imagenes a servidores externos.
- Generacion de texto de baja latencia en dispositivo: la tasa de decode de 38,9 tok/s en Vulkan (34,3 tok/s en Hexagon) permite usos conversacionales de turno corto, con 239,5 tok/s de prefill (Q4) para prompts largos.
- Escenarios con estricta privacidad de memoria: el backend Hexagon v75 reduce el pico de RSS a 1000 MiB frente a los 2068 MiB de Vulkan, adecuado para terminales donde el presupuesto de memoria del proceso es critico.
- Reproduccion de texto determinista: el flujo `--temp 0` documentado permite generar salidas repetibles para pruebas, evaluaciones A/B y generacion controlada de prompts en aplicaciones de accesibilidad.
- Prototipado de decodificacion especulativa: el repositorio incluye el drafter MTP ya extraido (`drafter/config.json` + `drafter/mtp.safetensors`) para evaluar ganancias de throughput con `--draft-model ./drafter` frente a decode sin drafter.
- Evaluacion de arquitecturas hibridas Gated DeltaNet + GQA en moviles: investigadores pueden medir el rendimiento de un decodificador hibrido de 24 capas sobre GPU Adreno 750 y NPU Hexagon v75 sin SDKs propietarios.

## Benchmarks y rendimiento

Resultados publicados en la model card, medidos en Samsung Galaxy S24 Ultra (SM-S928U1), Snapdragon 8 Gen 3 (Adreno 750 Vulkan 1.3 + Hexagon v75), `--temp 0` y sin SDKs de fabricante. Nota del autor: estas cifras corresponden a packs `.aegon` del mismo perfil de cuantizacion construidos desde el GGUF upstream `Q4_K_M`, no desde el BF16 usado en este repositorio.

| Backend | Prefill (tok/s) | Decode simple (tok/s) | Prosa + drafter (tok/s) | Decode grounded (tok/s) | Handoff | Pico RSS |
|---|---|---|---|---|---|---|
| Vulkan (Adreno 750) | 239,5 (Q4) | 38,9 | 49,3 | 69,0 | — | 2068 MiB |
| Hexagon v75 | 116,1 | 34,3 | 39,2 | 56,6 | — | 1000 MiB |
| Hibrido | 215,5 | 34,5 | 42,8 | 59,9 | 12,7 ms | 2034 MiB |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM: el archivo principal pesa 1,73 GB; los benchmarks reportan 2068 MiB de RSS en Vulkan, 1000 MiB en Hexagon v75 y 2034 MiB en modo hibrido.
- Hardware objetivo: Snapdragon 8 Gen 3 (Samsung Galaxy S24 Ultra, SM-S928U1), con Adreno 750 (Vulkan 1.3) y Hexagon v75 NPU.
- No cabe en GPU consumer de escritorio segun la documentacion: el motor Aegon es exclusivo de Android y no se describen soporte CUDA, ROCm ni Metal en este repositorio.
- Backends de despliegue: Vulkan (GPU Adreno), Hexagon v75 (NPU) y hibrido (prefill Vulkan + decode Hexagon). Herramientas: app Aegon Bench para Android y CLI `aegon-cli` con opciones `--backend vulkan|hexagon` y `--draft-model ./drafter`.
- Latencia y throughput: prefill de 116,1 a 239,5 tok/s segun backend; decode de 34,3 a 38,9 tok/s sin drafter y de 39,2 a 49,3 tok/s con drafter; handoff entre backends de 12,7 ms en el perfil hibrido.
- Compatibilidad con vLLM, llama.cpp o TGI: no disponible; el formato `.aegon` v1 es propio del motor Aegon.

## Comparativa con modelos similares

No se dispone de datos comparativos publicados para este empaquetado frente a otros modelos de 2B on-device; la model card solo referencia su propio modelo base.

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-2B-aegon (este) | 2B | no disponible | Q4_G32 (4,5 bits/peso) | Apache 2.0 | Hugging Face, repo AegonInfer |
| Qwen/Qwen3.5-2B | 2B | no disponible | BF16 (original) | Apache 2.0 | Hugging Face, repo Qwen |
| unsloth/Qwen3.5-2B-GGUF | 2B | no disponible | GGUF (BF16, Q4_K_M, etc.) | Apache 2.0 | Hugging Face, repo unsloth |

Los datos de rendimiento de los modelos comparados no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Dependencia de hardware: el repo fija su objetivo en Snapdragon 8 Gen 3 (Adreno 750 + Hexagon v75); el rendimiento en otros SoC Android no esta documentado.
- Ausencia de soporte de escritorio: no se describe ejecucion en CUDA, ROCm, Metal ni en formatos GGUF/safetensors ejecutables por llama.cpp, vLLM o TGI.
- Contexto e idiomas no disponibles: la model card no declara longitud de contexto ni lista de idiomas; no se puede verificar cobertura multilingue.
- Riesgo de alucinacion: propio de un modelo de 2B con cuantizacion de 4 bits; no hay evaluaciones de calidad en la informacion disponible.
- Discrepancia de medicion: los benchmarks publicados se obtuvieron con packs construidos desde el GGUF `Q4_K_M`, mientras que los archivos de este repositorio se empaquetaron desde BF16 sin cuantizar; el rendimiento real de estos archivos puede diferir ligeramente.
- Drafter opcional: la decodificacion especulativa requiere descargar y pasar `--draft-model ./drafter`; sin el, el throughput cae a la columna de decode simple.
- Uso comercial: licencia Apache 2.0 permite uso comercial, pero conviene revisar el aviso de atribucion upstream (Qwen/Qwen3.5-2B) y la inclusion de la licencia en el directorio `LICENSE`.
- Repositorio sin adopcion documentada: 0 descargas y 0 likes en el momento de la ficha; el mantenimiento y el soporte del paquete no estan garantizados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/AegonInfer/Qwen3.5-2B-aegon
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Pesos fuente del empaquetado: https://huggingface.co/unsloth/Qwen3.5-2B-GGUF
- Motor Aegon: https://aegoninfer.dev
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Archivo `manifest.json` con checksums: https://huggingface.co/AegonInfer/Qwen3.5-2B-aegon/blob/main/manifest.json
