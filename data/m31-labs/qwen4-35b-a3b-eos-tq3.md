# M31-Labs/Qwen4-35B-A3B-Eos-TQ3

## Resumen

Qwen4-35B-A3B-Eos-TQ3 es un empaquetado cuantizado del modelo Qwen4-35B-A3B de Alibaba Qwen, publicado por M31-Labs. No se trata de un modelo nuevo: es una redistribución de los pesos del decodificador de texto de Qwen4-35B-A3B, con el banco completo de expertos enrutados (arquitectura MoE) cuantizado a un formato propietario denominado TurboQuant TQ3 y empaquetado junto a un ejecutable de inferencia en Go denominado Eos. El objetivo es permitir servir el modelo con todo el banco de expertos residente en memoria de GPU, sin subir pesos de expertos durante la generación.

El modelo base es un transformer MoE de 40 capas con 35B parámetros totales y aproximadamente 3B activos por token (según la nomenclatura A3B), aunque la model card no detalla la configuración exacta de expertos ni la longitud de contexto. La contribución de M31-Labs es exclusivamente de infraestructura y cuantización: el banco de expertos TQ3 ocupa 12,19 GiB en disco y 11,48 GiB en VRAM con normas de 8 bits, mientras que las proyecciones densas, la atención, el enrutamiento y el estado de secuencia se ejecutan en CPU en Go.

Es relevante porque demuestra una vía para desplegar un MoE de 35B en una GPU de consumo de 16 GB (RTX 5070 Ti) manteniendo todos los expertos residentes, a costa de una penalización de latencia notable (4,1 tokens/s en A100 en la configuración medida) y de una ligera pérdida de perplejidad frente a Q4. La licencia Apache-2.0 del checkpoint original se mantiene.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (40 capas en el decodificador de texto) |
| Parámetros totales | 35B (según nombre del modelo base) |
| Parámetros activos | ~3B (según nombre del modelo base, A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Expertos enrutados en TurboQuant TQ3 (normas de 8 bits); pesos densos en Q4 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Formato propietario Eos/TQ3 (80 ficheros de expertos, `manifest.json`, `quantizer.json`, `FORMAT.md`); no safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con mezcla de expertos (MoE) de 40 capas en su decodificador de texto, con 35B parámetros totales y aproximadamente 3B activos por token. M31-Labs no ha reentrenado ni ajustado el modelo: ha tomado el checkpoint Apache-2.0 de Qwen en la revisión `c06f0c19d9411aba77f8d5948f69ae825c7161cb` y ha cuantizado y reempaquetado únicamente los pesos de los expertos enrutados.

La innovación técnica está en el stack de serving Eos, escrito en Go. Los expertos enrutados se almacenan en un banco TurboQuant TQ3 con rotación y codebook definidos en `quantizer.json`; las normas se guardan a 8 bits. Las proyecciones densas, la atención, el enrutamiento y el estado de secuencia se ejecutan en CPU, mientras que el banco de expertos permanece residente en CUDA. Según la model card, durante la generación se suben cero bytes de pesos de expertos. El banco TQ3 ocupa 12,19 GiB en disco y 11,48 GiB en VRAM; el formato Q4 equivalente ocupa 16,88 GiB residentes. El paquete incluye un ejecutable Linux x86-64 (`eos-linux-amd64`) y un modo de preparación de caché con tabla n-gram (en disco u on-demand). No se documentan datos de entrenamiento, composición del dataset ni fases de RLHF/DPO, ya que no se ha reentrenado el modelo.

## Capacidades

- Generación de texto autoregresiva con decodificación en streaming vía API compatible con `/v1/completions`.
- Razonamiento y generación de código heredados del modelo base Qwen4-35B-A3B (no verificados de forma independiente en esta ficha).
- Soporte de tool calling y function calling: no confirmado en la información disponible para este empaquetado.
- Capacidades de agente y razonamiento multi-paso: no confirmadas en la información disponible.
- Capacidades multilingües: no disponibles (el campo de idiomas no está poblado).
- Capacidades especiales (thinking mode, visión, audio): no disponibles en la información proporcionada.
- Servido local con todo el banco de expertos residente en GPU y cero subidas de pesos de expertos durante la inferencia.

## Casos de uso

- Despliegue de un MoE de 35B en una GPU de consumo de 16 GB: el banco TQ3 de 11,48 GiB cabe en una RTX 5070 Ti con espacio para workspace CUDA, según la comprobación de instalación publicada. Adecuado para prototipado e investigación en estaciones de trabajo modestas.
- Inferencia offline en entornos sin red: la caché completamente preparada permite inferencia offline, útil en laboratorios con políticas de aislamiento o en field deployments sin conectividad.
- Servicio local de generación de texto con API OpenAI-like: el binario Eos expone `/v1/completions` y `/v1/info`, lo que permite integrarlo en herramientas que ya hablan ese protocolo sin reescribir clientes.
- Evaluación de cuantización en MoE: el par TQ3/Q4 con métricas pareadas (tinyARC, perplejidad WikiText) permite estudiar el compromiso entre memoria y calidad en un mismo hardware, útil para investigadores de compresión.
- Reproducción de benchmarks de serving: los ficheros `benchmarks/protocol.json` y `comparison.json` documentan el protocolo, lo que facilita replicar las mediciones en A100 o en GPUs consumer.
- Escenarios de baja concurrencia con contexto corto: con 4,1 tokens/s de decodificación en A100, encaja en tareas batch o interactivas no sensibles a latencia, como generación de borradores o anotación asistida.
- Investigación sobre serving híbrido CPU/GPU: el reparto entre CPU (densas, atención, routing) y GPU (expertos) sirve como banco de pruebas para estudiar cuellos de botella en pipelines MoE.

## Benchmarks y rendimiento

Mediciones pareadas publicadas por el autor en una NVIDIA A100-SXM4-80GB, con pesos densos Q4 y todos los expertos residentes, cero subidas durante inferencia. Velocidades como medianas de 9 peticiones en caliente de 24 tokens cada una.

| Expertos | Residentes (GiB) | VRAM pico (GiB) | Primer token (s) | Decodificación (tok/s) | tinyARC | Perplejidad WikiText |
|---|---:|---:|---:|---:|---:|---:|
| Q4 | 16,88 | 17,29 | 6,41 | 4,13 | 92/100 | 17,318 |
| TQ3 con normas compactas | 11,48 | 11,90 | 6,38 | 4,11 | 93/100 | 18,165 |

tinyARC usa ranking zero-shot del siguiente token sobre letras de respuesta; la perplejidad cubre 1.398 tokens en 12 extractos de test. El autor indica que la ejecución en A100 registró los mismos digests SHA-256 que esta release para los 80 ficheros TQ3. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 11,48 GiB de banco de expertos residentes más workspace CUDA; pico muestreado de 11,90 GiB en la configuración TQ3.
- GPU validadas por el autor: RTX 5070 Ti (16 GB) para el banco TQ3 completo con las 40 capas; A100-SXM4-80GB para la comparativa pareada Q4/TQ3.
- Cabe en GPU consumer: sí, al menos en RTX 5070 Ti de 16 GB según la comprobación de instalación publicada.
- Almacenamiento: el banco TQ3 ocupa 12,19 GiB en disco; el repo completo pesa 13,2 GB. Con la tabla n-gram completa, la caché preparada requiere unos 56 GiB más espacio de scratch durante la preparación.
- Opciones de despliegue: runtime Eos propietario (`eos-linux-amd64`) para Linux x86-64, con subcomandos `qwen4 prepare` y `serve`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: primer token ~6,4 s y decodificación ~4,1 tok/s en A100 con 24 tokens por petición; no se publican cifras para RTX 5070 Ti más allá de la verificación de instalación.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (base) | 35B totales / ~3B activos | no disponible | safetensors (presumible) | Apache-2.0 | Hugging Face (Qwen) |
| Qwen4-35B-A3B-Eos-TQ3 | 35B totales / ~3B activos | no disponible | TQ3 propietario + runtime Eos | Apache-2.0 | Hugging Face (M31-Labs), 0 descargas |
| Qwen4-35B-A3B en Q4 (referencia del autor) | 35B totales / ~3B activos | no disponible | Q4 en el mismo stack Eos | Apache-2.0 | No publicado como release independiente en la información disponible |

La comparativa con otras familias (Llama, Mistral, DeepSeek) no está disponible en la información proporcionada. La única comparación cuantitativa publicada es la pareada Q4 frente a TQ3 dentro del mismo stack Eos.

## Limitaciones y advertencias

- Empaquetado de cuantización, no modelo nuevo: la calidad final depende del checkpoint Qwen4-35B-A3B subyacente y del esquema TurboQuant TQ3; el autor reporta una subida de perplejidad de 17,318 a 18,165 frente a Q4 en su extracto de WikiText.
- Throughput bajo: ~4,1 tok/s en A100 con la configuración medida; no apto para aplicaciones interactivas sensibles a latencia ni para alta concurrencia.
- Dependencia de un runtime propietario: el serving requiere el binario Eos para Linux x86-64; no hay soporte documentado para vLLM, llama.cpp, Ollama o TGI, lo que limita la portabilidad y la integración en stacks existentes.
- Requisito de espacio en disco: la caché con tabla n-gram completa ronda los 56 GiB, además del scratch de preparación.
- Idiomas y contexto no documentados: el campo de idiomas está vacío y no se especifica la longitud de contexto, lo que impide garantizar cobertura multilingüe o conversaciones largas.
- Riesgo de alucinación: inherente al modelo base; no se han publicado evaluaciones de fidelidad ni de sesgos para este empaquetado.
- Madurez: 0 descargas y 0 likes en el momento de la ficha; release reciente (creada el 2026-12-04). No hay evidencia de uso en producción.
- Licencia: Apache-2.0 heredada del checkpoint de Qwen, con atribución en `LICENSE` y `NOTICE`; las licencias del runtime y sus dependencias están en `runtime/` y deben revisarse antes de uso comercial.
- Verificación de integridad: el autor publica `SHA256SUMS` y `manifest.json`; conviene comprobarlos antes de servir, ya que los pesos no están en formatos estándar auditables por herramientas convencionales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/M31-Labs/Qwen4-35B-A3B-Eos-TQ3
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio del runtime Eos: https://github.com/odvcencio/eos
- Comprobación de instalación en RTX 5070 Ti: https://huggingface.co/M31-Labs/Qwen4-35B-A3B-Eos-TQ3/blob/main/benchmarks/rtx-5070-ti-install.json
- Comparativa pareada Q4/TQ3: https://huggingface.co/M31-Labs/Qwen4-35B-A3B-Eos-TQ3/blob/main/benchmarks/comparison.json
- Protocolo de benchmark: https://huggingface.co/M31-Labs/Qwen4-35B-A3B-Eos-TQ3/blob/main/benchmarks/protocol.json
- Formato de expertos: https://huggingface.co/M31-Labs/Qwen4-35B-A3B-Eos-TQ3/blob/main/FORMAT.md
- Parámetros del cuantizador: https://huggingface.co/M31-Labs/Qwen4-35B-A3B-Eos-TQ3/blob/main/quantizer.json
- Manifiesto de ficheros: https://huggingface.co/M31-Labs/Qwen4-35B-A3B-Eos-TQ3/blob/main/manifest.json
