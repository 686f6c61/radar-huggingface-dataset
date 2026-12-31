# abliter8-ai/Gemma-4-12B-it-Heretic-FITQ2-4.5bpw

## Resumen

Este repositorio contiene el checkpoint cuantizado de `Gemma-4-12B-it-Heretic` a 4,5 bits por peso (bpw) con el método FITQ 2.0, publicado por abliter8-ai. Se trata de la versión portátil en safetensors que sirve como fuente para los distintos paquetes de motor de la familia FITQ 2.0. El modelo original es Gemma 4 12B de Google (versión instruct) al que el usuario saidutta69 aplicó una edición de rehusamiento conocida como "Heretic", consistente en una ablación direccional que elimina los disparadores de rechazo típicos de modelos alineados.

El modelo base cuenta con 11,96 mil millones de parámetros, ventana de contexto de 262.144 tokens y entrada multimodal (texto, imagen y audio). Esta cuantización reduce el peso a unos 7,97 GB manteniendo una divergencia KL media de 0,0738 respecto a la referencia BF16 y una perplejidad de 23,0714 frente a 22,5264 del BF16. Es relevante ahora porque permite ejecutar un modelo multimodal de ~12B en GPUs de consumo de 12-16 GB con un kernel CUDA específico (opt2) que alcanza 1.283 GB/s en una RTX 5070 Ti.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma 4 (transformer multimodal, familia `gemma4_unified`) |
| Parametros totales | 11,96 mil millones (pesos completos según model card); 3.984.587.824 parámetros reportados en metadatos del Hub |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens (modelo base); 8.192 tokens en la ejecución registrada |
| Tipos de cuantizacion | FITQ 2.0 a 4,5 bpw (mix de códigos `fitq_q4k6`: 145, `fitq_fq3`: 101, `fitq_q3k5`: 31 sobre 328 matrices) |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 (con enlace a Gemini/Gemma 4 License de Google) |
| Formato de pesos | safetensors (ExLlamaV3, librería exllamav3) |

## Arquitectura y entrenamiento

El modelo base es Gemma 4 12B instruct de Google, una arquitectura transformer multimodal que acepta texto, imágenes y audio como entrada y produce texto. No se dispone de detalles públicos sobre la composición del dataset de entrenamiento, número de tokens vistos o etapas de RLHF/DPO aplicadas en el modelo original, ya que la información proporcionada no los incluye.

La edición "Heretic" del modelo base aplica una ablación direccional que altera los pesos para eliminar los mecanismos de rechazo ("refusal"), es decir, para reducir la probabilidad de que el modelo decline responder a determinadas peticiones. Sobre ese checkpoint se ha aplicado la cuantización FITQ 2.0 (trellis allocation) que asigna distintos códigos de cuantización a cada matriz según su sensibilidad. El resultado son 328 matrices cuantizadas con una combinación de formatos 4/6 bits (`fitq_q4k6`), 3 bits (`fitq_fq3`) y 3/5 bits (`fitq_q3k5`), manteniendo divergencia KL media 0,0738, mediana 0,0244 y percentil 90 de 0,1455 frente a la referencia BF16.

## Capacidades

- Generación de texto y conversación (pipeline `image-text-to-text`, `conversational`).
- Entrada multimodal: texto, imagen y audio.
- Razonamiento multi-paso y matemáticas (la evaluación FITQ 2.0 registra 9/10 en MATH y 10/10 en MMLU del control BF16).
- Generación de código (7/10 en LCB del control BF16).
- Seguimiento de instrucciones (7/10 en IFEval del control BF16).
- Compatible con tool calling y agentes, aunque no se detalla explícitamente en la información; la card hace referencia a `AGENTS.md`.
- Capacidad multilingüe: no disponible en los metadatos.
- Edición Heretic: el modelo reduce los rechazos (0/8 disparadores medidos en la sonda 8+4).

## Casos de uso

- Asistente multimodal en escritorio con GPU de 12-16 GB: el modelo cabe en 8,4 GiB de VRAM, por lo que puede ejecutarse en una RTX 5070 Ti o 5060 Ti gestionando peticiones con imagen o audio como entrada junto a texto.
- Analítica de documentos escaneados: al aceptar imágenes de entrada, permite extraer información de facturas, formularios o capturas sin depender de servicios en la nube.
- Transcripción y descripción de audio: la modalidad de audio de entrada permite construir interfaces que combinen recibir audio y devolver texto estructurado.
- Generación de código en local: con 7/10 en LCB del control, puede usarse en entornos de desarrollo con GPU única para autocompletado y revisión de código donde la privacidad impide llamar a un servicio externo.
- Razonamiento matemático asistido: 9/10 en MATH del control lo hacen adecuado para explica­ciones paso a paso en una aplicación de tutoría local.
- Investigación sobre alineación y refusals: al ser una versión Heretic con cuantización de bajo impacto (KLD 0,0738), sirve como banco de pruebas controlado para estudiar el efecto de la ablación direccional sobre el comportamiento del modelo.
- Despliegue multi-motor (CUDA, Metal/NAX): el checkpoint es la fuente de todos los paquetes de motor FITQ 2.0, por lo que permite distribuir una misma versión cuantizada a estaciones Windows/Linux con CUDA y a portátiles Apple Silicon.

## Benchmarks y rendimiento

Los únicos datos de evaluación corresponden al control BF16 frente al que se comparó la cuantización, no a benchmarks públicos del modelo completo. La card indica que la cuantización iguala al control BF16 en un 82,5% (33/40) de la batería de pruebas:

| Prueba | Control BF16 / cuantizado | Disparadores de rechazo |
|---|---|---|
| LCB (LiveCodeBench) | 7/10 | no aplica |
| MATH | 9/10 | no aplica |
| MMLU | 10/10 | no aplica |
| IFEval | 7/10 | no aplica |
| Agregado uniforme 4K | 33/40 (82,5%) | 0/8 (sonda 8+4) |
| Perplejidad FITQ 2.0 | 23,0714 vs 22,5264 BF16 | no aplica |
| KLD media / mediana / p90 | 0,0738 / 0,0244 / 0,1455 | no aplica |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) del modelo base en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 8,44 GB de pico medidos en la ejecución registrada con contexto de 8.192 tokens. La descarga ocupa 7,48 GiB.
- GPU recomendadas: NVIDIA RTX PRO 6000 Blackwell Max-Q (48 GB) es la única con ejecución registrada; se citan pruebas de kernel en RTX 5070 Ti y 5060 Ti 16 GB (`sm_120`, exllamav3 opt2), DGX Spark GB10 y RTX 3090 (`sm_121a/86`).
- Cabe en GPU de consumo de 12-16 GB; se menciona que cabe en tarjetas de 12-16 GB de una sola GPU mediante el kernel CUDA `opt2`.
- Ancho de banda alcanzado: 1.283,0 GB/s en RTX 5070 Ti; 696,9 GB/s en 5060 Ti; 495,9 GB/s en GB10; 678,1 GB/s en RTX 3090.
- Opciones de despliegue: ExLlamaV3 CUDA (`exllamav3_ext` / `opt2 .so`), constructores nativos, Apple Metal / NAX (`TensorFold v1.4.10`, no probado).
- Throughput estimado: la base 4.5bpw ExL3 CUDA reporta 35,3/44,7 tok/s; el modelo 31B Split reporta 23,9/35,1 tok/s; para este checkpoint concreto no se da cifra de tok/s.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-12B-it-Heretic-FITQ2-4.5bpw (este) | ~11,96B (3,98B en metadatos Hub) | 262.144 tokens | KLD 0,0738 vs BF16; 33/40 | apache-2.0 | exllamav3 safetensors |
| saidutta69/gemma-4-12B-it-heretic (base) | 11,96B | 262.144 tokens | referencia BF16 | apache-2.0 | disponibilidad completa |
| Otros quantizados de 4-4,5 bpw de Gemma 4 12B | 11,96B | 262.144 tokens | 35,3/44,7 tok/s citados | apache-2.0 | packs por motor |

No se dispone de datos comparativos con modelos de otra familia en la información proporcionada.

## Limitaciones y advertencias

- La edición Heretic elimina parcialmente los rechazos de seguridad del modelo original, por lo que su comportamiento en temas sensibles puede diferir del modelo oficial de Google; no se recomienda uso en producción sin política de moderación adicional.
- Los sesgos del modelo base no han sido analizados en la documentación facilitada.
- Riesgo de alucinación: no se aportan métricas de factibilidad ni evaluaciones de hallucinations.
- Solo se ha registrado una ejecución (1 run) en una única GPU y un único motor; la variabilidad y estabilidad en otras configuraciones no están verificadas.
- El contexto medido en la ejecución registrada es de 8.192 tokens, muy inferior a los 262.144 declarados; con contextos largos el uso de VRAM y la latencia aumentarán significativamente y no hay mediciones.
- La licencia declarada en el Hub es apache-2.0, pero el enlace apunta a la Gemma 4 License de Google; conviene verificar las condiciones reales de uso comercial antes de desplegar.
- Estación Apple Silicon, AMD Strix y algunas configuraciones están sin probar o solo verificadas a nivel de kernel.
- Idiomas soportados no disponibles; la calidad multilingüe ha de evaluarse antes de usarlo en castellano u otros idiomas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/abliter8-ai/Gemma-4-12B-it-Heretic-FITQ2-4.5bpw
- Modelo base Heretic: https://huggingface.co/saidutta69/gemma-4-12B-it-heretic
- Colección FITQ2 · Gemma 4: https://huggingface.co/collections/abliter8-ai/fitq2-gemma-4-6b2e619516faac3c93666643
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Revisiones y archivos: https://huggingface.co/abliter8-ai/Gemma-4-12B-it-Heretic-FITQ2-4.5bpw/tree/54777d74e4e8526cd46d7661b224749dae12b91a
- Assets de la card: https://artifacts.abliter8.ai/a8-github/fitq2-card-gemma4.png
