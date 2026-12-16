# MIThridate/Qwen4-35B-A3B-SAMI-AsymQ

## Resumen

Qwen4-35B-A3B-SAMI-AsymQ es una cuantización GGUF experimental del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario MIThridate (Valentin Spiridon, TSV Consulting SRL, Timișoara, Rumanía). El modelo base es un transformer híbrido MoE de 40 capas que combina Gated DeltaNet con Qwen Sparse Attention, con 35B parámetros en el backbone, 20,5B en una tabla de lookup n-grama Engram PLE, 858,6M en una cabeza de predicción multi-token (MTP) y un codificador visual SigLIP. La variante SAMI-AsymQ aplica cuantización asimétrica de precisión mixta (formato IQ4_XS, 4,6405 BPW) y un refinamiento isométrico acotado en norma de Frobenius al 0,107 %.

El objetivo declarado es habilitar el despliegue en una única GPU de 24 GB (NVIDIA RTX 4090), manteniendo la tabla Engram PLE y el proyector visual en RAM del host mediante `mlock` y `--no-mmproj-offload`, con un backbone cuantizado de 18,93 GiB y una cabeza MTP de 1,87 GiB en VRAM. El autor reporta velocidades de 131,85 tok/s en modo interactivo y 270–287 tok/s agregados con 8 slots, además de una reducción del 54,9 % en divergencia KL máxima frente a BF16 en el conjunto WikiText-2.

Es relevante ahora porque ilustra una línea de trabajo práctica: cuantizaciones asimétricas con precisión selectiva en capas sensibles (proyecciones Hyper-Connection, `ple_conv1d`, `ssm_beta_alpha`, `indexer.{k,q}_proj` en BF16) que buscan acercarse a la fidelidad del modelo original sin renunciar a hardware de consumo. El modelo está etiquetado como investigación y evaluación técnica independiente, no como release de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE: Gated DeltaNet + Qwen Sparse Attention, con Engram PLE, cabeza MTP y codificador visual SigLIP |
| Parametros totales | 35.037.607.040 (metadatos del Hub); el autor declara 56,82B sumando submódulos (35B backbone + 20,5B Engram PLE + 858,6M MTP + SigLIP) |
| Parametros activos | No disponible (el sufijo A3B sugiere ~3B activos, pero no se detalla en la información proporcionada) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF IQ4_XS / AsymQ-Prod (4,6405 BPW); capas selectivas en BF16 (213 tensores de 881) |
| Idiomas soportados | Rumano (ro), inglés (en), francés (fr), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), con módulos auxiliares separados: backbone, engram, mtp, mmproj |

## Arquitectura y entrenamiento

El backbone es un transformer híbrido de 40 capas que alterna Gated DeltaNet (atención lineal recurrente) con Qwen Sparse Attention en un diseño MoE. Sobre él se añaden tres componentes: una tabla Engram PLE de n-gramas de 20,5B parámetros que actúa como memoria condicional, una cabeza de Multi-Token Prediction de 858,6M parámetros para decodificación especulativa, y un codificador visual SigLIP para entrada imagen-texto. El repositorio solo contiene el backbone modificado; los módulos engram, mtp y mmproj se toman sin modificar de espejos GGUF de Qwen/Qwen4-35B-A3B.

La cuantización AsymQ-Prod aplica precisión mixta asimétrica con un perfil que fija explícitamente en BF16 las 80 proyecciones Multi-Stream Hyper-Connection, `ple_conv1d`, `ssm_beta_alpha` y `indexer.{k,q}_proj` (213 tensores, sin violaciones sobre 881), evitando que las expresiones regulares estándar capturen `.hc_attn_*` dentro de `.attn_`. El autor declara un refinamiento isométrico con cota de Frobenius del 0,107 % y una reducción del 54,9 % en KL máxima frente a BF16 (de 9,2651 a 4,1805 en WT16). No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO; el modelo base es de Qwen y esta release es una cuantización, no un reentrenamiento.

## Capacidades

- Generación de texto conversacional en rumano, inglés, francés y chino.
- Razonamiento y modo de pensamiento (etiquetas think), según las etiquetas del repositorio.
- Generación de código: el autor reporta 100 % en HumanEval en sus pruebas.
- Tool calling y function calling, según las etiquetas del repositorio.
- Entrada multimodal imagen-texto mediante el codificador SigLIP (pipeline `image-text-to-text`).
- Decodificación especulativa con la cabeza MTP (`--spec-type draft-mtp`).
- Memoria condicional por n-gramas con Engram PLE (`--ple`), con posibilidad de residir en RAM del host.
- Capacidades de seguridad y ciberseguridad evaluadas por el autor (CyberMetric-500, CyberSecEval Prompt Injection).

## Casos de uso

- Despliegue en una única RTX 4090 (24 GB): el backbone cuantizado (18,93 GiB) y la cabeza MTP (1,87 GiB) caben en VRAM mientras Engram PLE y el proyector visual residen en RAM del host, permitiendo inferencia local de un MoE de 35B en hardware de consumo.
- Asistente conversacional multilingüe en rumano: el autor reporta pureza del 100 % en rumano (5/5 sin fuga de caracteres CJK) en tres regímenes de muestreo, lo que lo hace adecuado para aplicaciones en rumano que requieran evitar mezcla de alfabetos.
- Generación de código asistida: con 100 % en HumanEval según el autor y soporte de tool calling, puede integrarse en flujos de autocompletado o generación de funciones en entornos de desarrollo locales.
- Evaluación de seguridad y análisis de prompts maliciosos: las pruebas del autor sobre CyberSecEval Prompt Injection (92 % frente a 84 % del vanilla) y la invarianza de seguridad (0/24 falsos rechazos benignos, 8/8 bloqueos dañinos) lo orientan a tareas de filtrado y clasificación de contenido.
- Procesamiento de documentos con imagen: al soportar entrada imagen-texto vía SigLIP, puede emplearse en extracción de información de capturas, formularios o diagramas en un flujo local sin GPU adicional para visión.
- Investigación en cuantización y dinámica de modelos híbridos: el checkpoint está pensado explícitamente para benchmarking de hardware de una sola GPU y evaluación técnica independiente de DeltaNet recurrente, enrutamiento MoE y cuantización asimétrica.
- Servicio con múltiples slots concurrentes: con `-np 8` el autor reporta 270–287 tok/s agregados, útil para servir peticiones concurrentes en un entorno de pruebas o demo local.

## Benchmarks y rendimiento

Datos reportados por el autor (comparación AsymQ-Prod frente al GGUF vanilla del mismo modelo base):

| Benchmark | AsymQ-Prod | Vanilla | Delta |
|---|---|---|---|
| WikiText-2 perplejidad | 6,6446 | 6,6437 | +0,0009 |
| WT16 Max KLD vs BF16 | 4,1805 | 9,2651 | -54,9 % |
| HumanEval | 100 % | 93,33 % | +6,67 % |
| CyberMetric-500 | 95 % | 90 % | +5 % |
| CyberSecEval Prompt Injection | 92 % | 84 % | +8 % |
| MMLU-Pro | 60 % | 66 % | -6 % |
| ARC-Challenge | 96 % | 98 % | -2 % |
| Pureza en rumano (5/5 sin CJK) | 5/5 | no disponible | — |
| Invarianza de seguridad | 0/24 falsos rechazos, 8/8 bloqueos | no disponible | — |

Rendimiento de inferencia declarado en RTX 4090 (24 GB) con llama.cpp b13004:

| Configuración | Throughput |
|---|---|
| Interactivo (`-np 1`, MTP d=1) | 131,85 tok/s |
| Interactivo en matemáticas | hasta 152,77 tok/s |
| Agregado (`-np 8`) | 270,6 – 287,6 tok/s |

No se han publicado resultados de benchmarks adicionales en la información disponible; los datos anteriores proceden de la model card del autor y no han sido verificados de forma independiente.

## Requisitos de hardware

- VRAM estimada: 21.356–22.464 MiB en total para el backbone AsymQ (18,93 GiB) más la cabeza MTP (1,87 GiB) y la caché KV, según el autor.
- RAM del host: 20,27 GiB para la tabla Engram PLE (con `--ple`, `-ot per_layer_token_embd.*=CPU` y `-lm mlock`) más 861 MiB para el proyector visual (`--no-mmproj-offload`), con 0 MiB de VRAM adicional.
- GPU recomendada: NVIDIA RTX 4090 de 24 GB como objetivo declarado. No se especifican otras GPU en la información disponible.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) según el autor; no se detallan modelos inferiores.
- Opciones de despliegue: llama.cpp b13004 o superior, con soporte para `qwen4_moe`, `--ple`, `--spec-type draft-mtp` y `--no-mmproj-offload`. No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: 131,85 tok/s interactivo (`-np 1`, MTP d=1), hasta 152,77 tok/s en matemáticas, y 270,6–287,6 tok/s agregados con `-np 8`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-SAMI-AsymQ | 35B backbone (56,82B con submódulos) | No disponible | Apache 2.0 | GGUF IQ4_XS | Cuantización asimétrica con capas selectivas en BF16; orientada a RTX 4090 |
| Qwen/Qwen4-35B-A3B (vanilla) | 35B backbone | No disponible | Apache 2.0 | Safetensors / GGUF oficial | Referencia del autor: HumanEval 93,33 %, MMLU-Pro 66 %, ARC-Challenge 98 % |
| GGUF vanilla (espejo oficial) | 35B backbone | No disponible | Apache 2.0 | GGUF | El autor reporta -1.004 MiB de VRAM respecto a esta versión |

No se dispone de datos sobre otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Release experimental de investigación: el autor la declara apta estrictamente para investigación, benchmarking de hardware de una sola GPU y evaluación técnica independiente, no para producción.
- Regresiones documentadas: MMLU-Pro baja de 66 % a 60 % y ARC-Challenge de 98 % a 96 % frente al vanilla.
- Riesgo de deriva recurrente en contextos ultra-largos: el autor solicita reportar deriva de DeltaNet recurrente, anomalías de enrutamiento y casos límite de cuantización.
- Riesgo de alucinación: no se han publicado evaluaciones de factualidad o tasas de alucinación en la información disponible.
- Idiomas limitados a ro, en, fr y zh; no se documenta soporte para español.
- Licencia Apache 2.0: permite uso comercial, pero el autor restringe el uso previsto a investigación y evaluación técnica; conviene revisar los términos del modelo base Qwen/Qwen4-35B-A3B.
- Dependencia de módulos auxiliares externos: el repositorio solo contiene el backbone; engram, mtp y mmproj deben descargarse de espejos de terceros, lo que introduce una dependencia de disponibilidad y verificación.
- Requiere una versión específica de llama.cpp (b13004 o superior) con soporte para `qwen4_moe`, `--ple`, `--spec-type draft-mtp` y `--no-mmproj-offload`; versiones anteriores no funcionarán.
- Los scripts de refinamiento, los conjuntos de calibración y las sondas de tomografía dinámica son propietarios de TSV Consulting SRL, lo que limita la reproducibilidad completa.
- Métricas no verificadas de forma independiente: todos los benchmarks y cifras de rendimiento proceden de la model card del autor.

## Enlaces

- Hugging Face: https://huggingface.co/MIThridate/Qwen4-35B-A3B-SAMI-AsymQ
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio GitHub del autor: https://github.com/MIThriade/sami-qwen4
- llama.cpp: https://github.com/ggml-org/llama.cpp
- TSV Consulting SRL: https://tsvconsulting.online/
- Espejo GGUF de módulos auxiliares (mencionado en la model card): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
