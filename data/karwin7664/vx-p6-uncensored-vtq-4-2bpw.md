# karwin7664/VX-P6-Uncensored-VTQ-4.2bpw

## Resumen

VX-P6-Uncensored-VTQ-4.2bpw es una cuantización GGUF v3 de tipo VTQ 1.0 (Volta Tensor-Core Lattice Quantization) del modelo orcarouter/Qwen3.8-Flash-Next-Uncensored, una variante sin censura del Qwen3.8-Flash-Next de Qwen (arquitectura qwen4exp, 48 capas, MoE). La publica el usuario karwin7664 y está diseñada específicamente para GPU NVIDIA Volta (sm_70: Tesla V100 y Titan V) mediante el motor de inferencia propio VoltaXceed.

El build emplea cuantización sin calibración (zero-imatrix) con receta VTQ_T4 en los expertos MoE enrutados (gate/up y down, SQNR de 22,31 dB), proyecciones densas en Q8_0 sin pérdida y router en BF16. Ocupa 67,63 GB de shards de núcleo en GPU a 4,30 bpw, más 28,80 GB de PLE (embeddings posicionales/léxicos) residentes en RAM con cuantización IQ4_NL, e incluye un drafter universal mtp.vxd de 1,89 GB para decodificación especulativa.

Su relevancia es acotada pero técnica: no es un modelo nuevo, sino una cuantización de nicho para hardware Volta, que no dispone de soporte nativo de los tipos de tensor VTQ en llama.cpp estándar. Existe una escalera de siete niveles de la misma familia (desde 2,2 bpw hasta 5,1 bpw) que permite ajustar el compromiso entre precisión y VRAM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4exp, 48 capas) |
| Parametros totales | 176.943.899.520 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | VTQ_T4 (expertos MoE gate/up y down), Q8_0 (proyecciones densas), BF16 (router), IQ4_NL (PLE en RAM) |
| Idiomas soportados | en, ko, zh |
| Licencia | qwen-community-license-1.0 (etiqueta "other") |
| Formato de pesos | GGUF v3 (shards VTQ, 5 ficheros de núcleo + PLE + mtp.vxd) |

## Arquitectura y entrenamiento

No se dispone de información sobre el entrenamiento del modelo base Qwen3.8-Flash-Next ni de la variante Uncensored: la model card solo describe el proceso de cuantización. El modelo base es un MoE de 48 capas con 176.943.899.520 parámetros totales según los metadatos del Hub; los parámetros activos no se indican.

La innovación técnica del build reside en la cuantización VTQ 1.0 y en el motor VoltaXceed. Los bloques GGUF estándar de 128 elementos (Layer 1) se reordenan al cargar mediante memcpy O(1) en super-tiles Volta mma.sync.aligned.m8n8k4 Quadpair de [M=8 × K=128] (Layer 2), lo que elimina el staging en memoria compartida (0 B de SMEM), las barreras de warp, las multiplicaciones IMUL de 32 bits y los planos residuales xsum. El residual central exacto de Direct-HMMA es 0.0f con el marcador 0x6000. La receta VTQ_T4 en los expertos MoE enrutados reporta SQNR de 22,31 dB tanto en gate/up como en down.

El repositorio incluye además un drafter universal mtp.vxd de 1,89 GB y un vocabulario de borrador de 64K (qwen38fn_vocab64k_ids.txt, qwen38fn_popularity.txt) para decodificación especulativa, compatible con drafters auxiliares 4+1 (karwin7664/vx-p6-ko-dmtp y karwin7664/vx-p6-ko-dflash2-gen3) a través de la ruta Q8_0 de embedding/head de VoltaXceed.

## Capacidades

- Generación de texto conversacional en inglés, coreano y chino.
- Razonamiento y generación de código: heredadas del modelo base Qwen3.8-Flash-Next, aunque la model card no detalla capacidades específicas.
- Decodificación especulativa nativa mediante mtp.vxd y drafters auxiliares compatibles.
- Modo sin censura (variante Uncensored de orcarouter): el autor no documenta qué filtros se han retirado ni con qué método.
- Servidor HTTP compatible con OpenAI y Ollama mediante el subcomando serve de VoltaXceed.
- Soporte de tool calling y agentes: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponibles; el pipeline es text-generation.

## Casos de uso

- Inferencia en clústeres Volta heredados: el build está optimizado para Tesla V100 (16 GB o 32 GB) y Titan V mediante instrucciones HMMA de sm_70. Un despliegue de 5× V100-16GB o 3× V100-32GB permite servir el modelo con 80 GB de VRAM más 28,80 GB de RAM para el PLE, aprovechando hardware que de otro modo quedaría fuera de los formatos modernos.
- Investigación sobre cuantización de MoE: los SQNR publicados por nivel (de 10,22 dB en 2,2 bpw a 28,37 dB en 5,1 bpw) permiten estudiar la relación entre bits por peso y fidelidad en expertos enrutados sin necesidad de imatrix.
- Evaluación de decodificación especulativa: el mtp.vxd incluido y los drafters auxiliares permiten medir la aceleración de la decodificación especulativa en modo estricto (--no-relax) sobre Volta.
- Generación de texto multilingüe en inglés, coreano y chino: útil para prototipos de asistentes conversacionales en esos tres idiomas, aunque sin garantías de calidad fuera de ellos.
- Despliegue de API compatible con OpenAI: el subcomando serve expone un endpoint HTTP en localhost:8080 que puede integrarse en aplicaciones existentes que ya consuman la API de OpenAI u Ollama.
- Estudio de modelos sin censura: como variante Uncensored, puede emplearse en investigación sobre comportamiento de modelos sin filtros de seguridad, con las advertencias de la sección de limitaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta métricas de fidelidad de cuantización (SQNR) por nivel de la escalera VTQ, no evaluaciones de tareas:

| Nivel VTQ | Tamano núcleo (bpw) | Receta MoE (gate,up / down) | SQNR (gu / dn) | VRAM recomendada |
|---|---:|---|---:|---|
| 2.2bpw | 37,43 GB (2,38) | VTQ_T2 / VTQ_T2 | 10,22 / 10,21 dB | 48 GB |
| 2.8bpw | 47,49 GB (3,02) | VTQ_T2P5 / VTQ_T3 | 12,81 / 16,17 dB | 64 GB |
| 3.4bpw | 55,05 GB (3,50) | VTQ_T3 / VTQ_T3P5 | 16,17 / 18,93 dB | 64 GB |
| 3.7bpw | 60,08 GB (3,82) | VTQ_T3P5 / VTQ_T3P5 | 18,93 / 18,93 dB | 64–80 GB |
| 4.2bpw (este) | 67,63 GB (4,30) | VTQ_T4 / VTQ_T4 | 22,31 / 22,31 dB | 80 GB |
| 4.5bpw | 72,66 GB (4,62) | VTQ_T4 / VTQ_T5 | 22,31 / 28,37 dB | 80–96 GB |
| 5.1bpw | 82,73 GB (5,26) | VTQ_T5 / VTQ_T5 | 28,37 / 28,37 dB | 96 GB |
| Referencia Q8_0 | 133,6 GB (8,50) | Q8_0 / Q8_0 | referencia | Multi-nodo / offload RAM |

## Requisitos de hardware

- VRAM estimada: 80 GB para los shards de núcleo (67,63 GB a 4,30 bpw) más 28,80 GB de RAM del sistema para el PLE en IQ4_NL. El repositorio completo ocupa 98,3 GB.
- GPU recomendadas: 5× Tesla V100-16GB o 3× Tesla V100-32GB; también Titan V (sm_70) en configuraciones equivalentes.
- No cabe en GPU de consumo: el requisito mínimo de 80 GB de VRAM excede cualquier tarjeta consumer actual; el nivel más bajo de la escalera (2,2 bpw) requiere 48 GB.
- Opciones de despliegue: exclusivamente VoltaXceed (./build-volta/vx chat y ./build-volta/vx serve con --stages auto). llama.cpp estándar no soporta los tipos de tensor VTQ (64..69); para una alternativa compatible con llama.cpp existe karwin7664/VX-P6-Uncensored-T4-IQ4XS-IQ4NL.
- Latencia y throughput: no disponibles. La model card menciona decodificación especulativa con mtp.vxd y drafters auxiliares, pero no publica cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / motor | Licencia | Notas |
|---|---|---|---|---|---|
| VX-P6-Uncensored-VTQ-4.2bpw (este) | 176,9 B totales (MoE) | no disponible | GGUF VTQ, VoltaXceed | qwen-community-license-1.0 | 67,63 GB, 80 GB VRAM, SQNR 22,31 dB |
| VX-P6-Uncensored-VTQ-3.4bpw | 176,9 B totales (MoE) | no disponible | GGUF VTQ, VoltaXceed | qwen-community-license-1.0 | 55,05 GB, 64 GB VRAM, SQNR 16,17/18,93 dB |
| VX-P6-Uncensored-T4-IQ4XS-IQ4NL | 176,9 B totales (MoE) | no disponible | GGUF estándar, llama.cpp | qwen-community-license-1.0 | Compatible con llama.cpp, sin VTQ |
| VX-P6-Uncensored-Q8_0 | 176,9 B totales (MoE) | no disponible | GGUF Q8_0 | qwen-community-license-1.0 | 133,6 GB, referencia de calidad, multi-nodo |

No se dispone de datos de benchmarks que permitan comparar el rendimiento en tareas con modelos de otros autores.

## Limitaciones y advertencias

- Compatibilidad restringida: los tipos de tensor VTQ_T2..VTQ_T5 (64..69) solo los decodifica VoltaXceed; llama.cpp estándar no los soporta, lo que limita el despliegue a hardware Volta y a un motor propio.
- Requisito de hardware elevado: 80 GB de VRAM en V100 más 28,80 GB de RAM; no viable en GPU de consumo.
- Variante sin censura: el autor no documenta el método de eliminación de filtros ni los riesgos asociados; el uso en producción exige controles de seguridad externos.
- Riesgo de alucinación: no evaluado en la información disponible; el SQNR de 22,31 dB indica fidelidad de cuantización, no calidad de generación.
- Idiomas limitados a inglés, coreano y chino; no hay datos de rendimiento en castellano.
- Licencia qwen-community-license-1.0: es necesario revisar el fichero LICENSE del repositorio para conocer las restricciones de uso comercial.
- Longitud de contexto no documentada; no se puede planificar el despliegue en tareas de contexto largo sin verificarla.
- Parámetros activos del MoE no disponibles, lo que impide estimar el coste computacional real por token.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/karwin7664/VX-P6-Uncensored-VTQ-4.2bpw
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Variante Uncensored: https://huggingface.co/orcarouter/Qwen3.8-Flash-Next-Uncensored
- GGUF de referencia: https://huggingface.co/mradermacher/Qwen3.8-Flash-Next-Uncensored-GGUF
- Motor de inferencia VoltaXceed: https://github.com/wjsghk7664/VoltaXceed
- Especificación VTQ: https://github.com/wjsghk7664/VTQ
- Tier compatible con llama.cpp: https://huggingface.co/karwin7664/VX-P6-Uncensored-T4-IQ4XS-IQ4NL
- Drafter auxiliar 1: https://huggingface.co/karwin7664/vx-p6-ko-dmtp
- Drafter auxiliar 2: https://huggingface.co/karwin7664/vx-p6-ko-dflash2-gen3
- Nivel 2.2bpw: https://huggingface.co/karwin7664/VX-P6-Uncensored-VTQ-2.2bpw
- Nivel 2.8bpw: https://huggingface.co/karwin7664/VX-P6-Uncensored-VTQ-2.8bpw
- Nivel 3.4bpw: https://huggingface.co/karwin7664/VX-P6-Uncensored-VTQ-3.4bpw
- Nivel 3.7bpw: https://huggingface.co/karwin7664/VX-P6-Uncensored-VTQ-3.7bpw
- Nivel 4.5bpw: https://huggingface.co/karwin7664/VX-P6-Uncensored-VTQ-4.5bpw
- Nivel 5.1bpw: https://huggingface.co/karwin7664/VX-P6-Uncensored-VTQ-5.1bpw
- Referencia Q8_0: https://huggingface.co/karwin7664/VX-P6-Uncensored-Q8_0
