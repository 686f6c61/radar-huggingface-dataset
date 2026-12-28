# jcartu/WARMIND-GLM-5.4-DUO-Rocket-FLARE-gb202

## Resumen

WARMIND-GLM-5.4-DUO-Rocket-FLARE-gb202 es una cuantización de 8 bits del modelo GLM-5.4 de zai-org, publicada por el usuario jcartu dentro de su colección WARMIND. Se distribuye empaquetada para la librería `flare` (versión verificada v0.7.10) con el objetivo explícito de maximizar velocidad en inferencia pura de VRAM sobre hardware Blackwell SM120 (GB202), con hasta 2 usuarios concurrentes.

El modelo combina los pesos cuantizados a 3,30 bpw de Eidonix (formato PAIR8K) con tres optimizaciones de prefill, atención dispersa y comunicación multi-GPU. El resultado declarado por el autor es una decodificación plana de ~147 tok/s desde 0K hasta 128K de contexto, un prefill en frío de 4.115 tok/s a 128K y una divergencia KL de 0,028935 nats en el benchmark OOD-15. El repositorio ocupa 982,7 GB y acumula 121 descargas y 2 likes.

Es relevante ahora como ejemplo de despliegue de un modelo de 754B parámetros en 4 GPU de 96 GB con contexto de 128K sin derrame a RAM del host, algo que el autor presenta como alternativa al modelo Flagship de la misma colección.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (el autor solo indica `glm_loop` en tags; el modelo base es zai-org/GLM-5.4) |
| Parámetros totales | no disponible (el autor menciona 754B en el contexto de la ficha, no verificado) |
| Parámetros activos | no disponible |
| Longitud de contexto | 393.216 tokens de KV en VRAM pura + 139.264 de contexto activo replicado en 4 bits (según la model card) |
| Tipos de cuantización | 3,30 bpw (PAIR8K, Eidonix), 8-bit (tag), KV activo en 4 bits (MLA-IsoCast) |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | safetensors, librería `flare` v0.7.10 |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna ni sobre el entrenamiento del modelo base GLM-5.4. La model card describe únicamente el empaquetado y las optimizaciones de inferencia: un índice de prompt disperso de una sola pasada, lectura de atención dispersa en memoria compartida con prefill de expertos PAIR8K por franjas y comunicación multi-GPU solapada que agrupa las sumas de expertos antes de cruzar PCIe. Todo ello se añade sobre un KV activo replicado en 4 bits (MLA-IsoCast) con 0 GiB de derrame a RAM del host.

Los pesos provienen de la cuantización de 3,30 bpw en formato PAIR8K de Eidonix (eidonix/GLM-5.4-BVT-PAIR8K-3.30bpw), con activaciones de expertos sin recorte. El autor declara un KLD medio en OOD-15 de 0,028935 nats (frente a 0,036691 en v2.0 y 0,043003 en v1.0), con cobertura del 100,0% y un intervalo de confianza del 95% estrictamente negativo frente a ambas versiones. Con el dial DUO activado (`s=1.0`), el KLD sube a 0,031778 nats.

## Capacidades

- Generación de texto con decodificación estable hasta 128K de contexto (~147 tok/s planos en `C=1`).
- Prefill en frío de 4.194 tok/s a 32K y 4.115 tok/s a 128K.
- Modo de razonamiento y matemáticas (el autor reporta 195,6 tok/s en pico de matemáticas y 201,4 tok/s en Python natural en modo solo).
- Generación de código (Python y Rust evaluados en el benchmark OOD-15, con 98,44% y 96,09% de Top-1 respectivamente).
- Soporte de hasta 2 usuarios concurrentes con KV en VRAM pura.
- Dial de guiado por petición (`steering_scale`, de 0,0 a 2,5) que mezcla la salida base sin modificar con el guiado WARMIND sin recargar el modelo.
- Caché de prefijo Selene: recarga de 32K en 0,277 s y de 128K en 0,525 s.
- Atención dispersa y Needle-in-a-Haystack a 128K en 30,2 s.
- No se declaran capacidades de visión, audio ni tool calling en la información disponible.

## Casos de uso

- Desarrollo de código en estación de trabajo individual: con 201,4 tok/s en Python natural y 98,44% de Top-1 en Python en OOD-15, el modelo sirve para edición asistida e iteración rápida en un entorno de desarrollador único o dos personas.
- Análisis de repositorios y documentos largos: la ventana de 393.216 tokens de KV permite cargar código o documentación extensa sin truncar y con recarga de prefijo Selene en 0,277 s a 32K.
- Agente conversacional con contexto largo: el prefill de 4.194 tok/s a 32K y la decodificación plana a 128K evitan la degradación típica en conversaciones multi-turno extensas.
- Evaluación de calidad con guiado ajustable: el dial `steering_scale` permite comparar la salida base (0,0) con la guiado (2,5) por petición desde un cliente OpenAI-compatible, útil para A/B testing sin recargar el modelo.
- Inferencia offline por lotes sobre 4 GPU Blackwell de 96 GB: el empaquetado con `--language-model-only` y 0 GiB de derrame a RAM simplifica el despliegue en un servidor dedicado.
- Sustitución del modelo Flagship cuando no se necesita visión ni 16 usuarios concurrentes: el autor recomienda este Rocket v3 para cargas de 1-2 usuarios con 588K-1M de KV no requeridos.
- Estudio de cuantización: el benchmark OOD-15 con KLD y cobertura permite comparar el impacto de distintos bpw y codebooks sobre un modelo base concreto.

## Benchmarks y rendimiento

| Métrica | Valor |
|---|---|
| Decodificación en `C=1`, 0K / 64K / 128K | 147,1 / 147,2 / 146,6 tok/s |
| Prefill en frío, 32K | 4.194 tok/s (7,7 s) |
| Prefill en frío, 128K | 4.115 tok/s (31,3 s, +75,9% vs v2.0) |
| Python natural, solo | 201,4 tok/s (189,2 con DUO ON) |
| Pico de matemáticas | 195,6 tok/s |
| Needle-in-a-Haystack a 128K | 30,2 s (frente a 53,2 s en v2.0) |
| KLD medio OOD-15 (exact, K=128, 960 posiciones) | 0,028935 nats (-32,7% vs v1.0, -21,1% vs v2.0) |
| KLD medio OOD-15 con DUO `s=1.0` | 0,031778 nats |
| Top-1 global en OOD-15 | 94,17% |
| Top-1 Python / Rust | 98,44% / 96,09% |
| Recarga de prefijo Selene, 32K / 128K | 0,277 s / 0,525 s |
| Arranque en flare v0.7.10 | 33,2 s, 0 NVRM Xids |

Los datos provienen exclusivamente de la model card del autor. No se reportan resultados en benchmarks públicos estándar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM: el autor especifica `4x 96 GB` (4 GPU Blackwell de 96 GB) para residencia pura de 393.216 tokens de KV + 139.264 de contexto activo replicado en 4 bits.
- GPU recomendadas: Blackwell SM120 (GB202), las únicas en las que se verificaron las optimizaciones del modelo.
- Cabe en GPU de consumo: no disponible; el repositorio de 982,7 GB y el requisito de 4x 96 GB lo descartan.
- Opciones de despliegue: librería `flare` v0.7.10 sin modificar. No se mencionan vLLM, llama.cpp, Ollama ni TGI; el empaquetado `--language-model-only` está verificado solo con flare.
- Latencia y throughput: decodificación plana de ~147 tok/s en `C=1`; prefill en frío de 4.115-4.194 tok/s; recarga de caché Selene por debajo del segundo.
- Restricción relevante: el autor indica que el modelo está verificado extremo a extremo en flare v0.7.10 y no garantiza compatibilidad con otras versiones.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WARMIND-GLM-5.4-DUO-Rocket v3.0 | 754B (no verificado) | 393.216 KV + 139.264 activo | 147 tok/s decode, KLD 0,0289 OOD-15 | other | HF, 121 descargas |
| WARMIND-GLM-5.4-DUO-FLARE-gb202 (Flagship v3) | no disponible | 588K-1M KV | unidades no especificadas en la información disponible | other | HF |
| WARMIND Rocket v2.0 (BVT-E4M3 3,30 bpw) | no disponible | no disponible | KLD 0,036691, 105,5 tok/s a 128K | other | HF |
| WARMIND Rocket v1.0 (3,25 bpw) | no disponible | no disponible | KLD 0,043003 | other | HF |

La comparativa solo se pudo establecer dentro de la propia colección WARMIND. No hay datos disponibles sobre modelos comparables de terceros en la información suministrada.

## Limitaciones y advertencias

- El autor indica que el modelo solo se ha verificado en `flare v0.7.10`; otras versiones de la librería o inferidores no están validados.
- La licencia es `other`, sin texto público en la información disponible; hay que consultar la licencia del modelo base zai-org/GLM-5.4 antes de cualquier uso comercial.
- El rendimiento declarado (147 tok/s, KLD, prefill) proviene exclusivamente del autor y no se ha replicado de forma independiente.
- El tamaño de 754B aparece en la ficha del autor pero el recuento de parámetros está sin verificar; no se deben inferir tamaños de pesos ni VRAM a partir de ese dato.
- El contexto efectivo (393.216 KV + 139.264 activo) depende de la implementación MLA-IsoCast en 4 bits; fuera de flare los valores no están garantizados.
- No se informa de sesgos, composición del dataset ni capacidades multilingües del modelo base.
- No se declaran capacidades de visión, audio, tool calling ni agentes; si se necesitan, el autor remite al modelo Flagship.
- El modelo está etiquetado como parte de "Black Armory", que el autor describe como espacio de experimentación: es un artefacto en fase de pruebas comunitarias, no un checkpoint de producción.
- Uso de solo 2 usuarios concurrentes en Rocket v3; para más concurrencia el autor remite a otro modelo de la colección.

## Enlaces

- Hugging Face: https://huggingface.co/jcartu/WARMIND-GLM-5.4-DUO-Rocket-FLARE-gb202
- WARMIND Hub (GitHub): https://github.com/jcartu/WARMIND
- Colección SM120 Cores: https://huggingface.co/collections/jcartu/warmind-local-checkpoints-and-flare-sm120-cores-6b0c6439f7764becbfd62ff3
- Flagship v3: https://huggingface.co/jcartu/WARMIND-GLM-5.4-DUO-FLARE-gb202
- Run de benchmark Rocket v3 (lil-bench): https://docker.local-inference-lab.ai/bench/runs/GBK6v4gvktB4
- Modelo base: https://huggingface.co/zai-org/GLM-5.4
- Pesos de cuantización citados: eidonix/GLM-5.4-BVT-PAIR8K-3.30bpw (referencia en la model card, sin URL directa disponible)
