# karwin7664/VX-P6-Uncensored-VTQ-3.4bpw

## Resumen

VX-P6-Uncensored-VTQ-3.4bpw es una cuantización GGUF v3 de tipo VTQ 1.0 (Volta Tensor-Core Lattice Quantization) del modelo base Qwen/Qwen3.8-Flash-Next, en su variante sin censura (orcarouter/Qwen3.8-Flash-Next-Uncensored). Lo publica el usuario karwin7664 y está diseñado específicamente para ejecutarse en GPUs NVIDIA Volta (sm_70, es decir, Tesla V100 y Titan V) mediante el motor de inferencia VoltaXceed, también del mismo autor.

El modelo conserva la arquitectura MoE de 48 capas del original (aproximadamente 177.000 millones de parámetros en los pesos completos) y se distribuye en un formato de cuantización propio, sin calibración (zero-imatrix), con bloques de 128 elementos que se reordenan en tiempo de carga en supertiles de 8x128 compatibles con las instrucciones MMA de Volta. El peso del núcleo ocupa 55,05 GB a 3,50 bits por peso, más 28,80 GB de PLE (embeddings posicionales o de capa) en RAM en formato IQ4_NL, y un drafter universal mtp.vxd de 1,89 GB para decodificación especulativa.

Su relevancia radica en que permite ejecutar un modelo MoE de gran tamaño en hardware Volta de segunda mano (por ejemplo, cuatro V100 de 16 GB o dos V100 de 32 GB) con una ventana de contexto de 128K en KV f16, algo que normalmente exigiría GPUs mucho más modernas. La contrapartida es que depende de un motor no estándar (VoltaXceed) y de tipos de tensor GGUF propietarios (VTQ_T2 a VTQ_T5, IDs 64-69) que llama.cpp estándar no sabe decodificar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) de 48 capas, tipo transformer, con decodificación especulativa MTP |
| Parametros totales | 176.943.899.520 (metadatos Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | 128K tokens (KV en f16, según la model card) |
| Tipos de cuantizacion | VTQ_T3 (gate/up) y VTQ_T3P5 (down) en expertos MoE enrutados; Q8_0 sin pérdida en proyecciones densas; BF16 en router; IQ4_NL en PLE; mtp.vxd en drafter |
| Idiomas soportados | en, ko, zh |
| Licencia | qwen-community-license-1.0 (etiquetada como "other") |
| Formato de pesos | GGUF v3 (shards de 55,05 GB en 4 archivos) + mtp.vxd (1,89 GB) |

## Arquitectura y entrenamiento

El modelo es una cuantización del MoE Qwen3.8-Flash-Next (identificado como "qwen4exp", 48 capas) en su versión sin censura publicada por orcarouter. No se ha vuelto a entrenar: el proceso es exclusivamente de cuantización. La receta VTQ 1.0 aplica VTQ_T3 a las proyecciones gate y up de los expertos MoE enrutados, VTQ_T3P5 a la proyección down, Q8_0 sin pérdida a las proyecciones densas y BF16 al router. Las métricas de calidad de cuantización reportadas son SQNR de 16,17 dB para gate/up y 18,93 dB para down.

La innovación técnica principal es el diseño para Volta sm_70: los bloques GGUF de 128 elementos se reordenan en tiempo de carga mediante memcpy O(1) en supertiles [M=8 x K=128] compatibles con mma.sync.aligned.m8n8k4, lo que elimina el staging en memoria compartida (0 B SMEM), las barreras de warp, las multiplicaciones IMUL de 32 bits y los planos residuales xsum. La cuantización es calibration-free (sin imatrix). El paquete incluye un drafter universal mtp.vxd y un vocabulario de borrador de 64K (qwen38fn_vocab64k_ids.txt, qwen38fn_popularity.txt), además de compatibilidad con drafters auxiliares "4+1" (vx-p6-ko-dmtp y vx-p6-ko-dflash2-gen3).

## Capacidades

- Generación de texto conversacional multi-turno (pipeline text-generation, tag "conversational").
- Razonamiento y matemáticas: capacidades heredadas del modelo base Qwen3.8-Flash-Next, no detalladas en la model card.
- Generación de código: heredada del base, no documentada explícitamente.
- Decodificación especulativa nativa mediante el drafter mtp.vxd incluido y vocabulario de borrador de 64K.
- Compatibilidad con endpoints OpenAI/Ollama mediante `vx serve`.
- Multilingüe limitado a inglés, coreano y chino.
- Modo "uncensored": sin las restricciones de alineamiento del modelo original (advertencia: implica mayor riesgo de contenido dañino).
- No se documentan capacidades de visión, audio, tool calling ni function calling en la información disponible.

## Casos de uso

- Inferencia en clústeres Volta heredados: el modelo está optimizado para cuatro V100 de 16 GB o dos V100 de 32 GB, lo que permite aprovechar GPUs de segunda mano en entornos de investigación sin acceso a A100/H100.
- Servidor local compatible con API OpenAI: mediante `vx serve` se expone un endpoint HTTP en 127.0.0.1:8080 que puede integrarse en aplicaciones existentes que ya consuman la API de OpenAI.
- Investigación sobre cuantización de MoE: el formato VTQ y las métricas SQNR publicadas (16,17 / 18,93 dB) sirven como referencia reproducible para estudiar el impacto de la cuantización en modelos de 177B parámetros.
- Despliegue con contexto largo (128K tokens en KV f16): adecuado para tareas de resumen de documentos extensos o análisis de repositorios completos en inglés, coreano o chino.
- Decodificación especulativa de alto rendimiento: el drafter mtp.vxd incluido permite acelerar la generación en modo estricto sin relajación (`--no-relax`), útil en entornos donde la latencia es crítica.
- Experimentación con modelos sin censura: para estudios de seguridad, red-teaming o evaluación de alineamiento, el modelo ofrece una variante sin las restricciones del Qwen original.
- Benchmarking de kernels HMMA en sm_70: el diseño Direct-HMMA sin SMEM ni barreras de warp es un caso de estudio para desarrolladores de kernels CUDA en arquitecturas Volta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

La model card únicamente reporta métricas de calidad de cuantización (SQNR) para los expertos MoE:

| Tier | Core Size (bpw) | Receta MoE (gate,up / down) | SQNR (gu / dn) | VRAM recomendada |
|---|---|---|---|---|
| 2.2bpw | 37,43 GB (2,38) | VTQ_T2 / VTQ_T2 | 10,22 / 10,21 dB | 48 GB |
| 2.8bpw | 47,49 GB (3,02) | VTQ_T2P5 / VTQ_T3 | 12,81 / 16,17 dB | 64 GB |
| **3.4bpw (este)** | **55,05 GB (3,50)** | **VTQ_T3 / VTQ_T3P5** | **16,17 / 18,93 dB** | **64 GB** |
| 3.7bpw | 60,08 GB (3,82) | VTQ_T3P5 / VTQ_T3P5 | 18,93 / 18,93 dB | 64-80 GB |
| 4.2bpw | 67,63 GB (4,30) | VTQ_T4 / VTQ_T4 | 22,31 / 22,31 dB | 80 GB |
| 4.5bpw | 72,66 GB (4,62) | VTQ_T4 / VTQ_T5 | 22,31 / 28,37 dB | 80-96 GB |
| 5.1bpw | 82,73 GB (5,26) | VTQ_T5 / VTQ_T5 | 28,37 / 28,37 dB | 96 GB |
| Q8_0 (ref.) | 133,6 GB (8,50) | Q8_0 / Q8_0 | Referencia | Multi-nodo / RAM |

## Requisitos de hardware

- VRAM estimada: 64 GB para el núcleo GPU (55,05 GB de shards VTQ) más 128K de KV en f16; se requieren además 28,80 GB de RAM del host para el PLE en IQ4_NL.
- GPU recomendadas: 4x Tesla V100 de 16 GB o 2x Tesla V100 de 32 GB; también Titan V (sm_70). No es compatible con GPUs no Volta sin adaptación del motor.
- Consumer GPU: no cabe en GPUs de consumo convencionales; el requisito mínimo es de 48 GB (tier 2.2bpw) y este tier exige 64 GB.
- Opciones de despliegue: exclusivamente VoltaXceed (`./build-volta/vx chat` o `./build-volta/vx serve`). llama.cpp estándar no soporta los tipos de tensor VTQ (IDs 64-69); para una alternativa compatible con llama.cpp existe el tier VX-P6-Uncensored-T4-IQ4XS-IQ4NL.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Motor compatible |
|---|---|---|---|---|---|
| **VX-P6-Uncensored-VTQ-3.4bpw** | ~177B (MoE) | 128K | VTQ 1.0 (3,50 bpw) | Qwen Community 1.0 | VoltaXceed |
| VX-P6-Uncensored-VTQ-2.2bpw | ~177B (MoE) | 128K | VTQ 1.0 (2,38 bpw) | Qwen Community 1.0 | VoltaXceed |
| VX-P6-Uncensored-VTQ-5.1bpw | ~177B (MoE) | 128K | VTQ 1.0 (5,26 bpw) | Qwen Community 1.0 | VoltaXceed |
| VX-P6-Uncensored-T4-IQ4XS-IQ4NL | ~177B (MoE) | no disponible | IQ4_XS / IQ4_NL | Qwen Community 1.0 | llama.cpp estándar |
| VX-P6-Uncensored-Q8_0 | ~177B (MoE) | no disponible | Q8_0 (8,50 bpw) | Qwen Community 1.0 | VoltaXceed / multi-nodo |

Todas las alternativas pertenecen a la misma familia de cuantizaciones del autor sobre el mismo modelo base; no se dispone de comparativas con modelos de otros autores en la información proporcionada.

## Limitaciones y advertencias

- Dependencia de un motor propietario: los tipos de tensor VTQ_T2..VTQ_T5 (IDs 64-69) solo los decodifica VoltaXceed; llama.cpp estándar no puede cargar estos archivos.
- Hardware restringido: requiere GPUs NVIDIA Volta (sm_70); no funciona en Ampere, Ada ni Hopper sin adaptación del motor.
- Variante "uncensored": el alineamiento del modelo original está eliminado, lo que aumenta el riesgo de generar contenido dañino, sesgado o inapropiado; no es apto para producción orientada al usuario final sin filtros adicionales.
- Riesgo de alucinación: inherente a los modelos de lenguaje de gran tamaño; no se han publicado evaluaciones de fidelidad en la información disponible.
- Idiomas limitados: solo inglés, coreano y chino; no hay soporte declarado de castellano.
- Licencia: Qwen Community License 1.0, con restricciones de uso comercial que deben revisarse antes de desplegar en producción.
- Cuantización con pérdida: SQNR de 16,17 / 18,93 dB en los expertos MoE implica degradación medible frente al Q8_0 de referencia (133,6 GB).
- Requisito de RAM del host: 28,80 GB adicionales para el PLE, lo que exige servidores con memoria suficiente aunque la GPU esté dimensionada.
- Sin benchmarks publicados: no hay datos de MMLU, HumanEval, GSM8K ni similares para validar el rendimiento real.
- Repositorio con pocas descargas (114) y sin likes: ecosistema limitado y menor probabilidad de soporte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/karwin7664/VX-P6-Uncensored-VTQ-3.4bpw
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Variante sin censura: https://huggingface.co/orcarouter/Qwen3.8-Flash-Next-Uncensored
- Cuantización GGUF intermedia: https://huggingface.co/mradermacher/Qwen3.8-Flash-Next-Uncensored-GGUF
- Motor de inferencia VoltaXceed: https://github.com/wjsghk7664/VoltaXceed
- Especificación del formato VTQ: https://github.com/wjsghk7664/VTQ
- Tier compatible con llama.cpp: https://huggingface.co/karwin7664/VX-P6-Uncensored-T4-IQ4XS-IQ4NL
- Drafter auxiliar vx-p6-ko-dmtp: https://huggingface.co/karwin7664/vx-p6-ko-dmtp
- Drafter auxiliar vx-p6-ko-dflash2-gen3: https://huggingface.co/karwin7664/vx-p6-ko-dflash2-gen3
- Referencia Q8_0: https://huggingface.co/karwin7664/VX-P6-Uncensored-Q8_0
