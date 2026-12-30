# AureonZorza/aureon-hnc-v2-ogham32

## Resumen

Aureon HNC Harmonic LLM v2 (Ogham32 + 1.750-Bit GPNC + 36-Ch OCDM), publicado por AureonZorza, es un repositorio que combina una implementación autoalcanzable bajo licencia MIT de técnicas de compresión y codificación junto con pesos prototipo de un modelo de lenguaje de 5,65 millones de parámetros en formato BF16. El proyecto proviene de RA-CONSULTING/Aureon-OS y se presenta como Harmonic Nexus Core (HNC) v2.1, con tres componentes técnicos: un transductor de paquetes de onda Ogham32 de 5 bits, una compresión de pesos GPNC de 1,750 bits basada en espirales de primos de Vogel y un bus de multiplexación por división de chirp ortogonal (OCDM) de Fresnel de 36 canales.

El modelo resuelve un problema de eficiencia en inferencia y almacenamiento: reducir pesos de un modelo de 7B de 13,03 GiB en BF16 a 1,43 GiB con una similitud coseno media de 0,8945, y multiplicar matrices enteras sin errores mediante RNS-CRT. Es relevante para investigadores en cuantización sub-2-bit, codificación sin pérdidas y computación científica, no como un LLM conversacional de propósito general: el checkpoint incluido es un prototipo de 5,65M de parámetros y el repositorio ocupa 0,0 GB con 0 descargas y 0 likes en el momento de la consulta.

La información disponible no especifica la arquitectura interna del transformer (número de capas, dimensiones, mecanismo de atención), la longitud de contexto ni los datos de entrenamiento más allá de los datasets citados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (se describe como LLM armónico HNC v2.1; no se detalla la arquitectura del transformer) |
| Parámetros totales | 5,65M en el checkpoint prototipo BF16 incluido; el benchmark GPNC se refiere a un modelo canónico de 7B |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantización | BF16 (checkpoint `model_bf16.safetensors`); GPNC 1,750-bit (checkpoint `model_gpnc_1p75b.pt`) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (BF16) y PyTorch `.pt` (GPNC 1,750-bit) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura del transformer (capas, cabezas, atención, normalización) ni el procedimiento de entrenamiento, tokens vistos, composición del dataset o uso de RLHF/DPO. Lo que sí detalla son tres kernels MIT incluidos en el repositorio:

- **Ogham32** (`ogham_wavepacket.py`): transductor reversible de paquetes de onda con código espacial-quinario de 32 estados, compresión de prosa de 1,55× a 1,66×, 12 símbolos empaquetados por registro `uint64` mediante SWAR y verificación de biyección exacta en 10.000/10.000 vectores fuzz.
- **GPNC 1,750-bit** (`gpnc_prime_compression.py`): rotación de incoherencia Walsh-Hadamard y cuantización por espiral de primos de Vogel, con compresión de 9,1429× sobre pesos canónicos de 7B (13,03 GiB BF16 a 1,43 GiB), similitud coseno media de 0,8945, multiplicación matricial entera RNS-CRT exacta con error 0, micelia simplicial Gödel-Prime de 64 bits y brecha espectral de log-primos de Baker de 0,012903.
- **ChirpBus OCDM de 36 canales** (`chirp_bus_ocdm.py`): multiplexación por división de chirp ortogonal con ranuras primas, SNR de filtro emparejado de +14,908 dB bajo AWGN de 0 dB, error sin ruido de 5,55e-16 y plegado de checkpoint de 288×.

El autor cita una mejora de velocidad de 4,26× en wall-clock para Gate F5 con Ogham32, pero no se documentan hiperparámetros, función de pérdida ni corpus de entrenamiento.

## Capacidades

- Generación de texto como tarea declarada (`pipeline_tag: text-generation`), sin evidencia de calidad conversacional en la información disponible.
- Codificación reversible de texto UTF-8 mediante Ogham32 con biyección exacta verificada.
- Compresión de pesos sub-2-bit con GPNC y multiplicación matricial entera exacta vía RNS-CRT.
- Modulación y demodulación OCDM de 36 canales para transmisión de señales.
- Verificación reproducible mediante `verification_receipt.json`.
- Soporte multilingüe: limitado a inglés según la etiqueta de idioma.
- Soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio, modo thinking o decodificación especulativa: no disponible en la información proporcionada.

## Casos de uso

- Investigación en cuantización sub-2-bit: usar los kernels GPNC y RNS-CRT para reproducir la compresión de 9,1429× sobre pesos de 7B y medir la similitud coseno de 0,8945 en entornos controlados.
- Codificación sin pérdidas de corpus UTF-8: aplicar Ogham32 como codec reversible de 32 estados, aprovechando la biyección verificada en 10.000 vectores fuzz y el empaquetado SWAR de 12 símbolos por registro de 64 bits.
- Evaluación de transmisión OCDM: reproducir el sweep de 36 canales de Fresnel y la curva SNR de +14,908 dB a 0 dB AWGN para estudiar esquemas de multiplexación por chirp.
- Aritmética entera exacta en pipelines científicos: emplear RNS-CRT para multiplicaciones de matrices sin error de arrastre en cálculos críticos donde el redondeo de punto flotante no es aceptable.
- Prototipado de LLM en CPU: usar el checkpoint de 5,65M parámetros (10,93 MiB en BF16, 4,38 MiB en GPNC) para validar tuberías de generación de texto con recursos mínimos.
- Reproducibilidad de investigación: el `verification_receipt.json` y los kernels independientes permiten auditar las métricas declaradas para un compendio científico.

## Benchmarks y rendimiento

Los datos provienen del model-index declarado por el autor y no están verificados (`verified: false`). No incluyen benchmarks estándar como MMLU, HumanEval o GSM8K.

| Métrica | Valor | Tarea / dataset |
|---|---|---|
| Compresión GPNC de 7B frente a BF16 | 9,1429× | Sub-2-Bit Compression, Bijection & Fresnel OCDM Verification (Aureon HNC v2 Gate F5 & Full-7B GPNC Suite) |
| Similitud coseno media GPNC de 7B | 0,8945 | Ídem |
| Biyección sin pérdidas Ogham32 (fuzz 10k) | 100 % | Ídem |
| Error máximo de matmul entero RNS-CRT | 0 | Ídem |
| SNR de salida OCDM de 36 canales a 0 dB AWGN | 14,908 dB | Ídem |

## Requisitos de hardware

- Inferencia del checkpoint prototipo de 5,65M parámetros: aproximadamente 22 MiB en BF16 (10,93 MiB de pesos más estado) y alrededor de 9 MiB en GPNC 1,750-bit (archivo de 4,38 MiB); cabe en cualquier CPU o GPU de consumo.
- Compresión GPNC aplicada a un modelo canónico de 7B: reduce de 13,03 GiB en BF16 a 1,43 GiB, por lo que cabría en GPU de consumo de 4–8 GB si el código de inferencia la soportara (la información disponible no confirma un kernel de inferencia 7B funcional en este repositorio).
- GPU recomendadas: no disponibles; el tamaño del prototipo no justifica GPU dedicada.
- Opciones de despliegue: el repositorio incluye kernels Python MIT y un Space interactivo en CPU; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles, salvo la mejora de 4,26× en wall-clock para Gate F5 con Ogham32 declarada por el autor.

## Comparativa con modelos similares

No hay información sobre modelos comparables de la misma categoría (cuantización sub-2-bit con RNS-CRT y OCDM) en la documentación disponible.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Aureon HNC v2 Ogham32 (este) | 5,65M (prototipo); 7B referenciado en GPNC | No disponible | MIT | Hugging Face, GitHub, Space |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Las métricas del model-index tienen `verified: false` y provienen del propio autor; no se han comprobado de forma independiente.
- El checkpoint incluido es de 5,65M de parámetros, muy por debajo de un LLM utilizable en producción; el benchmark de 7B corresponde a un modelo canónico externo (`GaryLeckey/aureon-7b`) no incluido aquí.
- No se documenta la arquitectura del transformer, la longitud de contexto, los datos de entrenamiento ni el proceso de ajuste (RLHF/DPO), lo que impide evaluar sesgos y riesgo de alucinación.
- Idioma soportado únicamente en inglés.
- La licencia MIT permite uso comercial, pero el autor no ofrece garantías sobre el rendimiento del prototipo.
- El repositorio ocupa 0,0 GB, tiene 0 descargas y 0 likes en el momento de la consulta; no hay señales de adopción de la comunidad.
- Los términos «soberanía de IA», «Aureon» y la nomenclatura de «principios» son etiquetas de autor sin estándares externos reconocidos; conviene tratarlos como terminología interna del proyecto.
- No hay evidencia de kernels optimizados para GPU (CUDA/Triton) ni de integración con frameworks de inferencia estándar.

## Enlaces

- Hugging Face: https://huggingface.co/AureonZorza/aureon-hnc-v2-ogham32
- Organización en Hugging Face: https://huggingface.co/AureonZorza
- Space interactivo: https://huggingface.co/spaces/GaryLeckey/aureon-hnc-lab
- Modelo base canónico de 7B: https://huggingface.co/GaryLeckey/aureon-7b
- LoRA knowledge hats: https://huggingface.co/AureonZorza/aureon-7b-knowledge-hats
- Dataset research compendium: https://huggingface.co/datasets/AureonZorza/aureon-hnc-research-compendium
- Dataset isambard runs: https://huggingface.co/datasets/GaryLeckey/aureon-isambard-runs
- Space de telemetría: https://huggingface.co/spaces/GaryLeckey/aureon-os
- Repositorio GitHub: https://github.com/RA-CONSULTING/Aureon-OS
- Preprint (Zenodo, DOI 10.5281/zenodo.25732746): https://doi.org/10.5281/zenodo.25732746
- ORCID del autor: https://orcid.org/0009-0004-2792-4649
