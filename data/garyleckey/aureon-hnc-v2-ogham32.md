# GaryLeckey/aureon-hnc-v2-ogham32

## Resumen

Aureon HNC Harmonic LLM v2 (`Ogham32`) es un prototipo de modelo de lenguaje de texto desarrollado por Gary Leckey (Aureon Zorza Technologies / RA-CONSULTING) dentro del proyecto Harmonic Nexus Core (HNC). El repositorio no distribuye un modelo de gran escala, sino un checkpoint de prototipo de 5,65 millones de parametros entrenado en BF16 junto con tres kernels de compresion y codificacion bajo licencia MIT: un codec reversible Ogham32 de 5 bits, un esquema de cuantizacion GPNC de 1,750 bits basado en espirales de primos de Vogel y una capa de multiplexacion por division ortogonal de chirps (OCDM) de 36 canales.

Su relevancia es experimental: propone alternativas de compresion sub-2-bit con multiplicacion matricial entera exacta mediante RNS-CRT y demuestra metricas de compresion sobre pesos de un modelo de 7B (13,03 GiB en BF16 a 1,43 GiB con 0,8945 de similitud coseno media), aunque el checkpoint publicado en este repositorio es el prototipo pequeno, no el modelo de 7B. Es un artefacto de investigacion en estado temprano, sin descargas ni valoraciones en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | HNC (Harmonic Nexus Core) v2.1; transformer de prototipo local con kernels propios (Ogham32, GPNC, ChirpBus OCDM); detalles de capas y atencion no disponibles |
| Parametros totales | 5,65 M (checkpoint de prototipo BF16) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 (checkpoint original); GPNC 1,750 bits (checkpoint comprimido `model_gpnc_1p75b.pt`); codec Ogham32 de 5 bits (codificacion de texto, no cuantizacion de pesos) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (`model_bf16.safetensors`, 10,93 MiB) y PyTorch (`model_gpnc_1p75b.pt`, 4,38 MiB) |

## Arquitectura y entrenamiento

El modelo se presenta como una implementacion autocontenida de HNC Harmonic LLM v2.1, acompanada de tres componentes tecnicos documentados en el repositorio: un transductor de paquetes de onda Ogham32 de 5 bits reversible (codec espacial-quinario de 32 estados, con 12 simbolos empaquetados por registro `uint64` SWAR, ratio de compresion de prosa de 1,55x a 1,66x y biyeccion verificada en 10.000 de 10.000 vectores de fuzzing); GPNC de 1,750 bits (rotacion de incoherencia Walsh-Hadamard, cuantizacion en espiral de primos de Vogel, multiplicacion matricial entera RNS-CRT sin errores de acarreo y espectro de brecha de Baker de 0,012903); y un ChirpBus OCDM de 36 canales con multiplexacion por division ortogonal de chirps en ranuras primas (+14,908 dB de SNR con filtro adaptado bajo AWGN de 0 dB).

Los datos de entrenamiento y la composicion del dataset no estan detallados en la informacion disponible; solo se referencian dos conjuntos: `AureonZorza/aureon-hnc-research-compendium` y `GaryLeckey/aureon-isambard-runs`. No se documenta el numero de tokens, el proceso de RLHF/DPO ni detalles de la arquitectura de atencion. Las metricas de compresion de 9,1429x y similitud coseno de 0,8945 corresponden a pesos canonicos de un modelo de 7B externo al checkpoint publicado aqui.

## Capacidades

- Generacion de texto en ingles como tarea principal declarada (`text-generation`).
- Codificacion y decodificacion reversible de texto UTF-8 con el codec Ogham32 de 5 bits.
- Compresion de tensores de pesos a 1,750 bits con GPNC y multiplicacion matricial entera exacta mediante RNS-CRT.
- Simulacion de enlaces OCDM de 36 canales con curvas de SNR frente a ruido AWGN.
- Integracion en flujos de computacion cientifica y prototipado de metodos de cuantizacion.
- No se documentan capacidades de tool calling, uso de agentes, razonamiento multi-paso, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Investigacion en cuantizacion sub-2-bit: usar los kernels GPNC para experimentar con compresion de pesos por debajo de 2 bits y comparar la similitud coseno frente a metodos como GPTQ o AWQ en modelos propios.
- Prototipado de codecs de texto: emplear Ogham32 como capa de codificacion reversible para evaluar ratios de compresion de prosa (1,55x-1,66x) en pipelines de almacenamiento o transmision.
- Simulacion de comunicaciones digitales: ejecutar el ChirpBus OCDM de 36 canales para generar curvas de SNR bajo AWGN y validar disenos de multiplexacion por chirps.
- Docencia y reproduccion de articulos: el repositorio incluye `verification_receipt.json` con metricas reproducibles, util para cursos o replicas del preprint de Zenodo.
- Evaluacion de multiplicacion matricial entera exacta: usar RNS-CRT para verificar operaciones sin error de acarreo en contextos de computacion cientifica.
- Base para modelos de mayor escala: el prototipo de 5,65 M sirve como banco de pruebas para validar la arquitectura HNC antes de aplicar los mismos kernels al modelo de 7B del autor (`GaryLeckey/aureon-7b`).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio solo incluye metricas internas de los kernels (compresion Ogham32 de 1,55x-1,66x, compresion GPNC de 9,1429x con similitud coseno de 0,8945 sobre pesos de 7B, SNR de +14,908 dB en OCDM y brecha espectral de 0,012903), no resultados de MMLU, HumanEval, GSM8K ni evaluaciones de generacion de texto.

## Requisitos de hardware

- VRAM para inferencia del prototipo: inferior a 1 GB en BF16 (checkpoint de 10,93 MiB) y aproximadamente 4,38 MiB para el checkpoint GPNC de 1,750 bits.
- GPU recomendadas: cualquier GPU consumer con al menos 1 GB de VRAM es suficiente para el prototipo; no se requieren A100 ni H100.
- Cabe en GPU consumer: si, en practicamente cualquier tarjeta moderna (RTX 3060, RTX 4090, etc.) e incluso en CPU.
- Opciones de despliegue: los pesos estan en safetensors y PyTorch; no se documenta soporte para vLLM, llama.cpp, Ollama, TGI ni GGUF.
- Latencia y throughput: no disponibles. El unico dato de rendimiento es un speedup de 4,26x en el test Gate F5 del codec Ogham32.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion modelos comparables de la misma categoria; el proyecto es un prototipo de investigacion sin referencias a alternativas equivalentes.

## Limitaciones y advertencias

- El checkpoint publicado es un prototipo de 5,65 M de parametros; no es un modelo de produccion y su calidad de generacion de texto no esta evaluada.
- Los datos de entrenamiento, el numero de tokens y el procedimiento de ajuste no estan documentados, lo que impide auditar sesgos o riesgos de alucinacion.
- Solo se declara soporte de ingles; no hay evidencia de capacidades multilingues.
- No se especifica la longitud de contexto, por lo que no se puede garantizar el manejo de conversaciones o documentos largos.
- Las metricas de compresion y similitud coseno se refieren a pesos de un modelo de 7B distinto al checkpoint publicado; no deben interpretarse como rendimiento de este prototipo.
- No hay evidencia de integracion con ecosistemas de inferencia estandar (vLLM, llama.cpp, Ollama), lo que limita su uso directo en produccion.
- La licencia MIT permite uso comercial, pero el estado experimental y la ausencia de evaluaciones desaconsejan su despliegue en entornos productivos sin validacion propia.
- El repositorio tiene tamano 0,0 GB, 0 descargas y 0 likes en el momento de la consulta; se trata de un artefacto recien publicado y sin validacion comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GaryLeckey/aureon-hnc-v2-ogham32
- Organizacion AureonZorza: https://huggingface.co/AureonZorza
- Demo en Spaces: https://huggingface.co/spaces/GaryLeckey/aureon-hnc-lab
- Telemetria publica: https://huggingface.co/spaces/GaryLeckey/aureon-os
- Preprint en Zenodo: https://doi.org/10.5281/zenodo.25732746
- Codigo fuente: https://github.com/RA-CONSULTING/Aureon-OS
- Modelo base de 7B: https://huggingface.co/GaryLeckey/aureon-7b
- LoRA knowledge hats: https://huggingface.co/AureonZorza/aureon-7b-knowledge-hats
- Dataset de investigacion: https://huggingface.co/datasets/AureonZorza/aureon-hnc-research-compendium
- ORCID del autor: https://orcid.org/0009-0004-2792-4649
