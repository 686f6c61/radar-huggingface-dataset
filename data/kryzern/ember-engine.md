# Kryzern/ember-engine

## Resumen
Ember Engine (Kryzern/ember-engine) es un motor de inferencia local para Windows con aceleración CUDA, distribuido como repositorio alojado en Hugging Face que contiene ejecutables, scripts auxiliares y pesos cuantizados en formato GGUF/EXL3. El proyecto está desarrollado por el usuario Kryzern y se orienta a ejecutar modelos densos y MoE de gran tamaño (en el rango de 30B a 35B-A3B) en GPU de consumo con 16 GB de VRAM, empleando cuantización de bajo bitrate y decodificación especulativa.

El repositorio no contiene un modelo único en sentido estricto, sino el código y los artefactos necesarios para ejecutar checkpoints de terceros como `Muse-Glimmer-1.5-30B`, `Qwen4-35B-A3B` e `Inkling-2-Mini`. Los metadatos del Hub reportan 494.983.424 parámetros de pesos y un tamaño de repositorio de 0,5 GB, lo que corresponde a los componentes ligeros del motor y a pesos parciales, no al modelo de 30B en sí.

Su relevancia actual radica en que propone una alternativa cerrada a soluciones como llama.cpp o vLLM para el caso concreto de GPU NVIDIA de gama alta de consumo (RTX 5070 Ti, 16 GB) en Windows, con kernels EXL3, prefill masivo y soporte de visión con VRAM cero en demanda. La licencia se declara como "other", sin más detalle en la información disponible.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | No aplica: motor de inferencia. Soporta transformers densos y MoE (p. ej. 52 capas SWA/global NoPE, GDN) |
| Parametros totales | 494.983.424 (pesos del repositorio del motor, no del modelo objetivo) |
| Parametros activos | No disponible (los modelos soportados son densos 30B y MoE 35B-A3B) |
| Longitud de contexto | Hasta 262K en `Ember-Glimmer-1.5-30B` con SWA híbrida + KV Q4; 128K en `Ember-4-35B-A3B` |
| Tipos de cuantizacion | EXL3 (sensibilidad-mixta, 4,06 / 3,35 / 5,10 bpw), GGUF `IQ4_NL`, INT8 para drafter y prefill |
| Idiomas soportados | No disponible |
| Licencia | Other (términos no especificados en la información disponible) |
| Formato de pesos | GGUF, EXL3 (safetensors para visión) |

## Arquitectura y entrenamiento
El repositorio no describe un modelo entrenado por el autor, sino un stack de inferencia con kernels propios: `glimmer_worker.exe` (binario nativo CUDA para Windows 10/11), `ember_glimmer_serve.py` (servidor OpenAI-compatible en Python 3.10+ stdlib-only) y scripts `.bat` de arranque. Los kernels cubren EXL3 densos, EXL3 MoE de precisión mixta, decodificación especulativa con árbol DFlash-2 de 16 nodos, rechazo estocástico `top_p` sin pérdida y prefill ancho en INT8 (1024 tokens) con tensor cores `m16n8k32`.

Se incluyen innovaciones técnicas concretas: `lm_head` de borrador con filtro de bloques de 1 bit, KV cache cuantizada a Q4 con indexado disperso QSA, borrador MTP de respaldo (`M_VER=3`, override `mtp6`) y visión EXL3 de 6 bpw que no retiene VRAM tras la inferencia. No se proporcionan datos sobre el entrenamiento de los modelos subyacentes (tokens, dataset, RLHF/DPO), ya que esos modelos son de terceros (Meta, Qwen y otros) y se referencian como dependencias externas.

## Capacidades
- Generación de texto y código a velocidades reportadas superiores a 300 tok/s en decodificación y 260-4.000 tok/s en prefill sobre RTX 5070 Ti.
- Soporte de contexto largo: hasta 262K con SWA híbrida y decodificación con recall del 100% en pruebas needle a 120K y 250K.
- Razonamiento multi-turno y agentes a través de la API OpenAI-compatible en `http://127.0.0.1:19125/v1`, compatible con clientes como Open WebUI, Continue, Cline y curl.
- Decodificación especulativa con árbol DFlash-2 y drafter MTP integrado.
- Visión en demanda con pesos EXL3 de 6 bpw y retención de 0 GiB de VRAM tras el procesamiento (1,18 s para 4.000 parches / 1.000 tokens de imagen).
- Soporte de cuantización mixta por capas según sensibilidad.
- Compatibilidad con modelos MoE (Qwen4-35B-A3B) y densos (Muse-Glimmer-1.5-30B).

## Casos de uso
- Asistente de código local en IDE: el motor expone una API OpenAI-compatible que Connect, Cline y Continue pueden consumir, y los benchmarks muestran 395 / 371 tok/s en ejecuciones de coding (Three.js, Python RB-Tree) sobre una GPU de 16 GB, lo que permite autocompletado y generación de funciones en tiempo real sin salir del equipo.
- Automatización de agentes multietapa: con contexto de 128K-262K y rechazo `top_p` sin pérdida, el modelo puede mantener historiales largos de herramienta-observación-acción y gestionar cadenas de llamadas a funciones dentro de una misma ventana sin truncados.
- Análisis de documentos extensos con recuperación exacta: las pruebas needle a 120K y 250K con 100% de recall lo hacen adecuado para resumir contratos, informes técnicos o logs de 100K+ tokens en una sola pasada.
- Procesamiento de imágenes en flujo multimodal: la visión con 0 GiB de retención permite insertar análisis de capturas o diagramas en un pipeline conversacional sin penalizar el presupuesto de VRAM del modelo principal.
- Servidor local multi-cliente para equipos pequeños: la API OpenAI en `127.0.0.1:19125` permite compartir una única GPU RTX 5070 Ti entre varias herramientas (Open WebUI, scripts, curl) sin depender de la nube.
- Prototipado de investigación en cuantización: al incluir drafter, kernels EXL3 y utilidades de evaluación KLD frente a BF16, el repositorio sirve para experimentar con precisión mixta y decodificación especulativa en entornos Windows.
- Despliegue en estaciones de trabajo con A100/H100 (sm_80/sm_89) para validar compatibilidad de kernels antes de escalar a un servidor Linux, aunque el autor advierte que solo se ha probado en RTX 5070 Ti.

## Benchmarks y rendimiento
Los benchmarks publicados son de rendimiento del motor (no de capacidad del modelo) sobre RTX 5070 Ti (16 GB, Windows, PCIe Gen3 x16):

| Benchmark | Ember-Glimmer-1.5-30B (4,06 bpw) | kfc-3.35 Turbo (3,35 bpw) |
|---|---:|---:|
| Decode código (768t greedy) | 304,5 tok/s | 310,5 tok/s |
| Decode global | 275,4 / 267,2 tok/s | 283,7 tok/s |
| Decode `top_p=0.95` sin pérdida | 250,3-255,7 tok/s | No disponible |
| Prefill (256 / 2K / 32K / 120K) | 4.082 / 3.804 / 3.310 / 2.606 tok/s | 3.478 / 3.273 / 2.580 tok/s |
| Decode contexto largo (120K / 250K) | 166,8-168,4 / 61,2 tok/s | 363,4 / 230,0 tok/s (VRAM pura) |
| Visión 6 bpw (1.000 img tok) | 1,18 s / 0,00 GiB VRAM | 1,18 s / 0,00 GiB VRAM |

Fidelidad frente a `meta-models/Muse-Glimmer-1.5-30B` BF16 en holdout de 4.155 tokens y 11 dominios: KLD medio 0,0265, mediana 0,00059, 95,4% de acuerdo top-1, 2,45% de flips confiables y TV `top_p=0.95` de 0,0417. En código y matemáticas, KLD entre 0,0019 y 0,0113 con acuerdo top-1 de 97,7%-99,8%.

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware
- VRAM: 16 GB recomendados para el flujo principal; el checkpoint `Ember-Glimmer-1.5-30B` ocupa 12,85 GiB a 4,06 bpw y el `kfc-3.35` 10,79 GiB a 3,35 bpw.
- GPU soportadas por binarios nativos: RTX 30/40/50 y A100 (`sm_80`, `sm_86`, `sm_89`, `sm_120a`); solo probado en RTX 5070 Ti, el resto sin validar en hardware según el autor.
- Driver: CUDA 13; sistema: Windows 10/11; RAM del sistema: 16 GB+; Python 3.10+ (`pillow` y `numpy` para visión).
- No cabe en GPU de consumo con menos de 16 GB para los modelos 30B/35B-A3B descritos.
- Despliegue: cliente OpenAI-compatible contra `http://127.0.0.1:19125/v1` (Open WebUI, Continue, Cline, curl). No compatible con vLLM, llama.cpp ni TGI según la información disponible.
- Throughput y latencia: ver tabla de benchmarks (decodificación de 61 a 395 tok/s según contexto y tipo de tarea; prefill de 2.606 a 4.082 tok/s).

## Comparativa con modelos similares
| Aspecto | Ember Engine | llama.cpp | vLLM |
|---|---|---|---|
| Tipo | Motor de inferencia Windows/CUDA | Motor multiplataforma | Servidor de inferencia Linux |
| Contexto máximo anunciado | 262K (Glimmer) | Depende del modelo/cuantización | Depende del modelo/VRAM |
| Soportes de cuantización | EXL3, GGUF IQ4_NL, INT8 | GGUF (Q/IQ series) | FP16/BF16, AWQ, GPTQ, FP8 |
| Decodificación especulativa | DFlash-2 / MTP integrados | Draft models opcionales | Speculative decoding nativo |
| Licencia | Other | MIT (llama.cpp) | Apache 2.0 |
| Modelos soportados | Muse-Glimmer-1.5-30B, Qwen4-35B-A3B, Inkling-2-Mini | Amplio catálogo GGUF | Amplio catálogo Hugging Face |

No se dispone de comparativas publicadas por el autor frente a llama.cpp o vLLM; la tabla refleja únicamente diferencias de licencia, formato y soporte declaradas en la información disponible.

## Limitaciones y advertencias
- El repositorio no es un modelo entrenado: su valor depende de checkpoints de terceros que deben descargarse por separado (Ember-Glimmer-1.5-30B, DFlash-2 assistant, Qwen4-35B-A3B-Dflash2).
- Solo validado en RTX 5070 Ti con Windows 10/11; el autor indica que RTX 30/40 y A100 no han sido probados en hardware.
- Licencia "other" sin texto de términos publicados: uso comercial no confirmado.
- No es compatible con ecosistemas multiplataforma: un binario `.exe` y CUDA 13 lo restringen a Windows + NVIDIA.
- No se han publicado puntuaciones de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K) en la información disponible; los números reflejan rendimiento de inferencia y KLD frente a BF16.
- Riesgo de alucinación y sesgos del modelo subyacente: no evaluados por el autor en la información disponible.
- Idiomas soportados no declarados; el rendimiento multilingüe es desconocido.
- Dependencia de cuantizaciones EXL3 propietarias: reproducir los niveles de fidelidad anunciados (KLD 0,0265) requiere emplear exactamente los mismos pesos y kernels.

## Enlaces
- Repositorio principal: https://huggingface.co/Kryzern/ember-engine
- Modelo denso de 30B: https://huggingface.co/Kryzern/Ember-Glimmer-1.5-30B
- Modelo MoE de 35B-A3B: https://huggingface.co/Kryzern/Ember-4-35B-A3B
- Modelo Mini GGUF: https://huggingface.co/Kryzern/Ember-2-Mini-GGUF
- Checkpoint BF16 de referencia: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- EXL3-KFC de spiritbuun: https://huggingface.co/spiritbuun/Muse-Glimmer-1.5-30B-EXL3-KFC-4.35bpw
- Assistant DFlash-2: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-assistant-exl3-2.8bpw
- Drafter DFlash2 para Qwen4: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
