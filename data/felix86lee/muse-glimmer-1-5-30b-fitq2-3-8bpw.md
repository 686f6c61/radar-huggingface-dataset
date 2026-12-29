# felix86lee/Muse-Glimmer-1.5-30B-FITQ2-3.8bpw

## Resumen
Muse-Glimmer-1.5-30B-FITQ2-3.8bpw es una version cuantizada en formato FITQ 2.0 del modelo multimodal meta-models/Muse-Glimmer-1.5-30B, publicada por el usuario felix86lee (Felix-lee86). El checkpoint reduce los pesos a unos 15,03 GiB repartidos en seis shards de safetensors, con cuantizacion sensible a la sensibilidad de 3,8 bits por peso (bpw) y bloque A8 de 128. El objetivo es ejecutar un modelo denso de 30B con vision y ventanas de contexto muy largas en una unica GPU de consumo sm_86, en concreto una RTX 3090 de 24 GB o una tarjeta de 16 GB en modo extendido.

El checkpoint esta pensado para el motor propietario Dolsoe Engine (DS_SM86 v3.0.0), no para runtimes CUDA genericos, e incluye el archivo lmhead_svd512.bin para decodificacion especulativa con el drafter Muse-Glimmer-1.5-30B-DFlash2-FITQ-t2. Segun las mediciones publicadas por el autor, el modelo mantiene una concordancia top-1 del 96,83% frente a la version BF16 y logra 21,58 GiB de VRAM total en la configuracion de 24 GB con contexto de 1M. La relevancia inmediata esta en ofrecer inferencia multimodal de contexto largo en una sola GPU de consumo dentro de un ecosistema de cuantizacion experimental (FITQ 2.0).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Densa, base muse_glimmer con vision (image-text-to-text); arquitectura interna detallada no disponible |
| Parametros totales | Nominal de 30B; metadatos del Hub declaran 6.046.930.064 parametros en pesos (discrepancia no explicada) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1M en tier de 24 GB; 128K en tier extendido de 16 GB |
| Tipos de cuantizacion | FITQ 2.0 mixta por sensibilidad: fq3, fq3p5, fq4, fq4p5, fq5, fq5p5 (3,8 bpw, bloque A8 de 128); head int8; embedding int8; vision fq6 |
| Idiomas soportados | No disponibles de forma explicita; la evaluacion publicada menciona un dominio multilingue con 96,31% de concordancia top-1 |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (6 shards, 15,03 GiB) + fitq_manifest.json + lmhead_svd512.bin (SVD de cabeza, 93,2 MiB) |

## Arquitectura y entrenamiento
El modelo base pertenece a la familia Muse-Glimmer (arquitectura densa, etiqueta muse_glimmer) y admite entrada de texto e imagen con salida de texto. Sobre ese modelo el autor aplica la cuantizacion FITQ 2.0 con tile_order=input_major, bloque A8 de 128 y ancho mixto asignado por sensibilidad: la mayor parte de capas caen entre fq3 y fq5p5, la cabeza y los embeddings pasan a int8 y el torre de vision a fq6. El resultado se almacena en safe tensors acompañado de un manifiesto fitq_manifest.json que describe el formato.

No hay informacion publicada sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron RLHF, DPO u otra alineacion. Como innovacion tecnica destacada, el repositorio incorpora lmhead_svd512.bin, un shortlist hibrido basado en SVD de la cabeza de salida que se combina con decodificacion especulativa DFlash2 (drafter Muse-Glimmer-1.5-30B-DFlash2-FITQ-t2); el autor indica una coincidencia exacta AR == Spec en 4 de 4 pruebas y un top-1 del 100% en el modo de shortlist de 768 candidatos. Tambien se carga el torre de vision bajo demanda con fq6, con 0 bytes persistentes de VRAM en reposo.

## Capacidades
- Generacion de texto conversacional y multimodal imagen-texto.
- Razonamiento y matemeticas, con modo thinking activable (ON/OFF en las pruebas de velocidad).
- Generacion de codigo y salida estructurada JSON.
- Llamada a herramientas: 4 de 4 pruebas de tools superadas en la suite oficial del motor.
- Razonamiento multi-paso y escenarios agenticos (concordancia top-1 del 97,34% en ese dominio frente a BF16).
- Ventanas de contexto largas: 128K y hasta 1M en el tier de 24 GB; NIAH 3/3 en 32K y 64K.
- Capacidades multilingues (dominio multilingue evaluado con 96,31% de concordancia top-1).
- Vision bajo demanda sin VRAM permanente.
- Compatibilidad con API estilo OpenAI en el servidor ds-server y UI web integrada.

## Casos de uso
- Atencion al cliente automatizada: conversaciones multi-turno con historial prolongado apoyandose en el contexto de 128K-1M sin truncar laresenha de clientes.
- Procesamiento documental multimodal: OCR y extraccion estructurada de facturas o formularios combinando la torre de vision fq6 y salida JSON validada (5/5 en la suite de calidad).
- Generacion de codigo asistida en local: 469 tok/s en modo thinking OFF y 413 tok/s en ON sobre una RTX 3090, suficiente para completado interactivo en IDE.
- Analisis de repositorios y logs largos: 136 tok/s de decodificacion en una prueba de 130.816 tokens permite resumir o preguntar sobre ficheros extensos sin trocear.
- Agentes con uso de herramientas: 4/4 en tool calling y 97,34% de concordancia en el dominio agentico habilitan pipelines de varios pasos con la API compatible OpenAI.
- Analisis de imagen bajo demanda: la vision se carga solo cuando llega una peticion de imagen, util en servidores monousuario que comparten VRAM con otras tareas.
- Inferencia privada en estacion de trabajo: con 21,58 GiB totales cabe en una RTX 3090 24GB y evita enviar datos sensibles a APIs externas.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor publica metricas propias de retencion frente a BF16 y de velocidad con Dolsoe Engine v3.0.0 en RTX 3090 24GB a 290 W con drafter DFlash2:

| Metrica (held-out, 86.025 tokens) | Resultado |
|---|---|
| KL mean | 0,011664 (p95 0,045587, p99 0,137742) |
| Concordancia top-1 | 96,83% |
| Concordancia top-5 | 99,96% |
| PPL | 2,37795 → 2,39024 (ΔPPL +0,517%) |
| HC flip | 0,074% |

| Dominio (concordancia top-1) | Valor |
|---|---|
| Code | 98,80% |
| Structured | 98,69% |
| STEM | 98,29% |
| Agentic | 97,34% |
| Long context | 97,10% (8K-16K: 98,06%) |
| Multilingual | 96,31% |

| Carga de trabajo (tok/s) | Thinking ON | Thinking OFF | Prefill |
|---|---|---|---|
| Prose | 487,59 | 151,25 | 2.852,5 |
| Code | 413,29 | 469,16 | 2.864,5 |
| JSON | 460,84 | 312,88 | 2.858,6 |
| Random | 467,89 | 142,70 | 2.854,4 |
| Literature | 466,62 | 135,46 | 2.840,1 |
| Pattern | 282,82 | 506,72 | 2.859,4 |
| Math | 405,83 | 213,16 | 2.860,1 |
| Reasoning | 498,53 | 236,32 | 2.855,2 |

Otras mediciones: 136,15 tok/s de decodificacion en 130.816 tokens; 45,88 tok/s en modo autorregresivo fijo a T=0 (21,79 ms por token); ronda especulativa de 28,23-28,60 ms con 101,1 tok/s en coreano, 178,9 en Python, 203,4 en matematicas y 117,1 en ingles. La suite de 7 ejes pasa 7/7: salud, integridad, calidad (0 caracteres hanja, 0 repeticiones, JSON 5/5), NIAH 3/3 en 32K y 64K, tools 4/4, tokenizer coincidente con el de Hugging Face y SpeedBench 12/12.

## Requisitos de hardware
- VRAM: 15,79 GiB solo de pesos en el tier de 24 GB; 21,58 GiB totales con KV cache y drafter. El tier extendido de 16 GB usa 14,96 GiB con embedding en host, prefill de 1024 filas y DS_KV_RESIDENT=65536.
- GPU recomendada: RTX 3090 de 24 GB (unica plataforma sm_86 validada por el autor, 290 W). Cualquier GPU sm_86 (RTX 30xx) con 16-24 GB es objetivo del motor.
- No cabe en GPUs sm_86 de menos de 16 GB; el tier de 16 GB requiere las variables de entorno de reparto indicadas en la model card.
- Despliegue: exclusivamente Dolsoe Engine DS_SM86 v3.0.0 (ds-server, binario Rust) con kernels CUDA sm_86 compilados mediante scripts/build_sm86_cubins.sh. vLLM, llama.cpp, Ollama o TGI no soportan el formato FITQ 2.0.
- API: servidor en el puerto 8096 con endpoint /health y /v1 compatible OpenAI, mas UI web integrada.
- Throughput: 135-506 tok/s en decodificacion segun carga y modo thinking; prefill alrededor de 2.855 tok/s; 136 tok/s a 130K de contexto.

## Comparativa con modelos similares
No hay informacion publicada que compare este checkpoint con otros modelos equivalentes en el material disponible. Como referencias de la misma categoria solo puede citarse la propia version BF16 sin cuantizar de meta-models/Muse-Glimmer-1.5-30B, que seria el punto de partida del que este checkpoint deriva.

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-FITQ2-3.8bpw | 30B nominales | 1M (24GB) / 128K (16GB) | Apache-2.0 | safetensors + FITQ 2.0 | Cuantizado a 3,8 bpw para RTX 3090 |
| meta-models/Muse-Glimmer-1.5-30B (BF16) | 30B | No disponible | No disponible en la informacion | No disponible | Referencia de calidad; necesita bastante mas VRAM |
| Otras alternativas de 30B multimodal | No disponible | No disponible | No disponible | No disponible | Sin datos en la informacion proporcionada |

## Limitaciones y advertencias
- El formato FITQ 2.0 solo es soportado por Dolsoe Engine DS_SM86; no funciona en vLLM, llama.cpp, Ollama ni TGI, lo que limita la portabilidad.
- El motor esta restringido a GPUs sm_86 (RTX 30xx); no hay kernels para Ada, Hopper u otras generaciones.
- La cuantizacion a 3,8 bpw introduce una degradacion medible aunque pequena: ΔPPL +0,517%, top-1 96,83% y un 3,17% de tokens con cambio de prediccion top-1, con mayor impacto en multilingue (96,31%).
- El tier de 16 GB requiere configuraciones manuales (embedding en host, prefill reducido, KV parcialmente residente) que degradan la latencia y limitan el contexto a 128K.
- La incompatibilidad entre el nombre del modelo (30B) y los 6.046.930.064 parametros declarados en los metadatos del Hub no esta explicada en la model card.
- No se detallan sesgos conocidos, datos de entrenamiento ni evaluaciones de seguridad; el riesgo de alucinacion es el propio del modelo base.
- Licencia Apache-2.0 permite uso comercial del checkpoint, pero el motor Dolsoe Engine y el formato FITQ tienen licencias propias que conviene revisar.
- Repositorio con 78 descargas y 1 like: poca validacion de terceros; conviene reproducir las pruebas de calidad en el caso de uso concreto antes de produccion.
- La model card esta parcialmente en coreano y en ingles, y la informacion sobre idiomas soportados no esta declarada de forma explicita.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/felix86lee/Muse-Glimmer-1.5-30B-FITQ2-3.8bpw
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Motor Dolsoe Engine (DS_SM86): https://github.com/Felix-lee86/DS_SM86
- Formato FITQ (Morrowmake): https://github.com/Morrowmake/fitq
- Guia en coreano del repositorio: ./README_KO.md (referida en la model card)
- Drafter para decodificacion especulativa: Muse-Glimmer-1.5-30B-DFlash2-FITQ-t2 (referido en la model card; no se proporciona URL directa en la informacion disponible)
