# McSlyver/FuxSmall-gemma-4-26B-A4B-it-9.10GiB

## Resumen

FuxSmall-gemma-4-26B-A4B-it-9.10GiB es una cuantización de 3 bits del modelo MoE Gemma-4-26B-A4B-IT de Google, publicada por el usuario independiente McSlyver bajo el paraguas de su proyecto FuxSmall/FuxFast. El objetivo es empaquetar un modelo de 26.000 millones de parámetros (con 4.000 millones activos por token) en un archivo de pesos de 9,10 GiB, lo que supone una compresión de 5,17x respecto a BF16 y permite ejecutarlo en GPUs de 12-16 GB y en Macs con 24-32 GB de memoria unificada.

La propuesta técnica va más allá de la mera cuantización: el repositorio incluye motores propios de inferencia para Apple Silicon (Metal, ABI v3) y Windows (OpenCL, ABI v3), una interfaz web de chat de escritorio, decodificación especulativa en GPU de 150,5 MiB y soporte de contexto de 128K con una caché KV de 1,47 GiB. No requiere PyTorch ni llama.cpp, y los pesos usan un formato propietario `.astca`.

Es relevante ahora porque demuestra que es posible servir un MoE de 26B con calidad cercana a Q4_0 en hardware de consumo sin depender del stack CUDA/ROCm, abriendo la puerta a despliegues en Windows con OpenCL 1.2+ y en Apple Silicon. El autor reporta una divergencia KL respecto a BF16 de 0,15483, un 35% menor que su variante anterior de 7,53 GiB.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Gemma-4-26B-A4B-IT) |
| Parámetros totales | 26B (heredados del modelo base) |
| Parámetros activos | 4B (heredados del modelo base) |
| Longitud de contexto | 128K (131.072 tokens; caché KV de 1,47 GiB) |
| Tipos de cuantización | 3-bit (formato propietario `.astca`, variante B-v4) |
| Idiomas soportados | en (inglés) |
| Licencia | Pesos Apache-2.0; motor AGPL-3.0 |
| Formato de pesos | `.astca` (propietario; no safetensors ni GGUF) |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer de mezcla de expertos (MoE) con 26B parámetros totales y 4B activos por token, según la nomenclatura A4B del modelo base de Google. Esta versión es una cuantización de 3 bits compilada directamente desde los pesos BF16 oficiales de Google mediante el pipeline FuxMul del autor. No se dispone de información sobre el dataset de entrenamiento original, el número de tokens ni si hubo fases de RLHF o DPO; esos datos corresponden a la model card de Gemma-4, no a esta ficha.

La innovación principal reside en el formato de empaquetado bitplane de 3 bits y en los motores de inferencia propios: uno para Metal en Apple Silicon (ABI v3) y otro para OpenCL en Windows (ABI v3), ambos compatibles con los pesos `.astca` existentes sin necesidad de re-descargar el modelo. Incluye decodificación especulativa acelerada por GPU (150,5 MiB) y soporte de MTP (multi-token prediction) que puede desactivarse con `--no-mtp` en Macs con 16 GB ajustados. El autor declara una divergencia KL frente a BF16 de 0,15483, un 35% inferior a la de su variante de 7,53 GiB.

## Capacidades

- Generación de texto conversacional en inglés, con modo de razonamiento activable mediante `--thinking` y etiquetas think.
- Razonamiento multi-paso y respuesta a preguntas de conocimiento general (MMLU, HellaSwag).
- Soporte de contexto largo de hasta 131.072 tokens, útil para documentos extensos y conversaciones multi-turno.
- Decodificación especulativa en GPU y multi-token prediction (MTP) para acelerar la generación.
- Inferencia sin dependencias de PyTorch ni llama.cpp, mediante motores propios en Metal y OpenCL.
- Interfaz web de chat local incluida (`fuxmul_chat.py`) y modo terminal interactivo.
- Verificación rápida de paridad y pruebas unitarias de 4 prompts (`--quick-verify`).
- No se documentan capacidades de visión, audio, tool calling ni function calling en la información disponible.

## Casos de uso

- Asistente conversacional local en Mac: con 24-32 GB de memoria unificada se puede ejecutar el modelo en Apple Silicon (M1-M4) usando Metal, con una interfaz web incluida en `http://127.0.0.1:8765`, sin conexión a internet ni dependencias de CUDA.
- Chat de escritorio en Windows con GPU de 12-16 GB: el motor OpenCL ABI v3 permite servir el modelo en GPUs AMD, Intel o NVIDIA sin instalar ROCm, CUDA ni Vulkan, lo que simplifica el despliegue en equipos de oficina.
- Procesamiento de documentos largos: los 128K tokens de contexto (con caché KV de 1,47 GiB) permiten resumir o analizar contratos, informes o transcripciones extensas en una sola pasada.
- Prototipado rápido de aplicaciones de IA generativa: al no requerir PyTorch ni llama.cpp, el stack se instala con `numpy`, `tokenizers` y `huggingface_hub`, lo que reduce el tiempo de puesta en marcha en entornos de investigación.
- Evaluación de cuantizaciones de 3 bits: investigadores interesados en estudiar la degradación de calidad de MoE a 3 bits pueden comparar esta variante B-v4 con la A-v4.1 (6,40 GiB) y la A-v3 (7,53 GiB) del mismo autor.
- Despliegue en hardware heterogéneo sin CUDA: equipos con GPU integrada OpenCL 1.2+ o Apple Silicon pueden servir el modelo con decodificación especulativa, útil en entornos educativos o de demostración.
- Inferencia en movilidad: aunque esta variante de 9,10 GiB está pensada para 12-16 GB, el autor remite a su variante de 7,53 GiB para Android y CPU-only, lo que permite llevar el modelo a tablets y móviles de gama alta.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente):

| Benchmark | Métrica | Resultado | Condiciones |
|---|---|---|---|
| cais/mmlu (57 asignaturas, 20 preguntas/asignatura) | Accuracy | 77,11% | 5-shot, greedy, sin modo thinking, 1.140 preguntas |
| Rowan/hellaswag (primeros 1.000 ítems de validación) | Accuracy | 82,5% | 0-shot, greedy, sin modo thinking, 1.000 preguntas |

El informe fuente se ejecutó en una Radeon 890M con OpenCL ABI v3. El autor también reporta velocidad de generación: 118,2 tok/s de pico en Mac M1 Pro y 79,2 tok/s de pico en Windows con GPU 890M.

## Requisitos de hardware

- VRAM/RAM estimada: 9,10 GiB de pesos más 1,47 GiB de caché KV a contexto completo; descarga de aproximadamente 9,55 GiB.
- macOS: Apple Silicon M1-M4 (solo ARM64), mínimo 16 GB de RAM, recomendado 24-32 GB; en Macs de 16 GB ajustados usar `--no-mtp`.
- Windows: Windows 10/11 x86-64 con GPU OpenCL 1.2+, 12-16 GB de VRAM o 24-32 GB de memoria unificada.
- GPU recomendadas: Radeon 890M (probada por el autor), GPUs de 12-16 GB en general; no se documentan pruebas en A100, H100 ni RTX 4090.
- Consumer GPU: sí, en GPUs de 12-16 GB; para 8 GB o CPU-only el autor remite a la variante A-v4.1 de 6,40 GiB.
- Opciones de despliegue: motores propios `engine/fuxmul_mac.py` (Metal) y el motor OpenCL para Windows, más la interfaz web `engine/fuxmul_chat.py`. No compatible con vLLM, llama.cpp, Ollama ni TGI al usar formato `.astca`.
- Latencia y throughput: 118,2 tok/s de pico en M1 Pro y 79,2 tok/s de pico en Radeon 890M, según el autor.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Calidad reportada |
|---|---|---|---|---|---|
| FuxSmall-gemma-4-26B-A4B-it-9.10GiB (B-v4) | 26B totales / 4B activos | 128K | `.astca` 3-bit | Apache-2.0 pesos / AGPL-3.0 motor | MMLU 77,11% (5-shot) |
| FuxSmall-gemma-4-26B-A4B-it-7.53GiB (A-v3) | 26B totales / 4B activos | 128K | `.astca` 3-bit | Apache-2.0 pesos / AGPL-3.0 motor | KL BF16 0,15483 (+35% vs B-v4) |
| FuxSmall-gemma-4-26B-A4B-it-6.40GiB (A-v4.1) | 26B totales / 4B activos | 128K | `.astca` 3-bit | Apache-2.0 pesos / AGPL-3.0 motor | No disponible |
| Google Gemma-4-26B-A4B-IT (BF16) | 26B totales / 4B activos | 128K | safetensors BF16 | Gemma Terms of Use | Referencia de calidad (KL 0) |

No se dispone de datos de benchmarks comparables frente a otras cuantizaciones de la comunidad (GGUF Q4_0, AWQ, GPTQ) en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta inglés según la model card; no se documenta multilingüismo.
- La cuantización a 3 bits introduce degradación respecto a BF16 (KL 0,15483); el autor la sitúa cerca de Q4_0, pero no hay verificación independiente.
- Los benchmarks son declarados por el autor, no verificados (`verified: false`), y el propio informe se titula "Trust Me Bro", lo que invita a la cautela.
- El formato de pesos `.astca` es propietario y no es compatible con el ecosistema estándar (vLLM, llama.cpp, Ollama, TGI, Transformers); obliga a usar los motores del autor.
- La licencia del motor es AGPL-3.0, lo que impone obligaciones de copyleft sobre el software que lo integre; los pesos son Apache-2.0, pero conviene revisar `LICENSING.md`.
- Riesgo de alucinación inherente al modelo base; no se documentan evaluaciones específicas de fidelidad factual.
- No se documentan capacidades de tool calling, agentes ni visión, por lo que no es adecuado para pipelines que requieran function calling.
- El proyecto tiene 32 descargas y 0 likes en el momento de la consulta, lo que indica adopción muy limitada y escaso escrutinio de la comunidad.
- En Macs de 16 GB es necesario desactivar MTP (`--no-mtp`), lo que reduce el rendimiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/McSlyver/FuxSmall-gemma-4-26B-A4B-it-9.10GiB
- Informe de benchmarks (MMLU y HellaSwag): https://huggingface.co/McSlyver/FuxSmall-gemma-4-26B-A4B-it-9.10GiB/blob/main/benchmarks/gemma4_26b_astca_mmlu_hellaswag_report.json
- Licencia: https://huggingface.co/McSlyver/FuxSmall-gemma-4-26B-A4B-it-9.10GiB/blob/main/LICENSING.md
- Variante 7.53 GiB (A-v3, Android/CPU): https://huggingface.co/McSlyver/FuxSmall-gemma-4-26B-A4B-it-7.53GiB
- Variante 6.40 GiB (A-v4.1, 8 GB GPU): https://huggingface.co/McSlyver/FuxSmall-gemma-4-26B-A4B-it-6.40GiB
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
