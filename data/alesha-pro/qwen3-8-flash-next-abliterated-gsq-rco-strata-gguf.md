# alesha-pro/Qwen3.8-Flash-Next-abliterated-GSQ-RCO-Strata-GGUF

## Resumen
Este repositorio contiene las cuantizaciones GSQ-RCO de Qwen3.8-Flash-Next en formato GGUF (Q2_0, IQ2_XS, IQ3_XXS e IQ3_S) publicadas originalmente por ISTA-DASLab, junto con una dirección de rechazo de 480 KB extraída del checkpoint abliterated de huihui-ai. El resultado es un modelo multimodal (image-text-to-text) con las capacidades de rehusarse desactivadas mediante una bandera de arranque en el motor Tundra, sin modificar los pesos originales.

Los pesos corresponden al modelo Qwen3.8-Flash-Next desarrollado por el equipo Qwen, cuantizados con las técnicas GSQ y RCO del Deep Algorithms and Systems Lab del ISTA. El repositorio se distribuye con licencia qwen-community-license-1.0 y ocupa 208,4 GB, repartidos entre las cuatro variantes de cuantización y el proyector de visión.

La relevancia práctica del repositorio está en combinar cuantizaciones de baja precisión (2,40 a 3,50 bits por peso) con una dirección de control aplicada en tiempo de ejecución, lo que permite ejecutar el modelo en una GPU de consumo Ampere (RTX 3090) con el motor Strata/Tundra y desactivar el comportamiento de rechazo con un único flag (`--cvec`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformador multimodal con proyector de visión, tabla de n-gramas y decodificación especulativa MTP (arquitectura base inferida del repositorio ISTA-DASLab y del pipeline image-text-to-text; número de capas no disponible) |
| Parametros totales | No disponible (el recuento de parámetros del repo indica "sin verificar") |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible de forma explícita; las mediciones de rendimiento indican prompts de hasta 131K tokens |
| Tipos de cuantizacion | GSQ-RCO en cuatro niveles: Q2_0 (2,40 bpw), IQ2_XS (2,50 bpw), IQ3_XXS (3,00 bpw) e IQ3_S (3,50 bpw); el repositorio principal emplea formato GGUF |
| Idiomas soportados | No disponibles |
| Licencia | qwen-community-license-1.0 |
| Formato de pesos | GGUF en dos shards por variante (shard 2 = tabla de n-gramas, idéntico en las cuatro carpetas) |

## Arquitectura y entrenamiento
La arquitectura de base corresponde a Qwen3.8-Flash-Next, un modelo de visión-lenguaje de la familia Qwen 3.8 con proyector de visión incluido en el repositorio. El modelo soporta decodificación especulativa mediante borradores MTP ("MTP drafts on" en las mediciones) y dispone de una tabla de n-gramas empaquetada en el segundo shard de cada cuantización.

El proceso de cuantización combina dos técnicas del ISTA-DASLab: GSQ (Grupo de Escalado y Cuantización, paper arXiv:2604.18556) y RCO (paper arXiv:2605.00649). Los detalles de datos de entrenamiento originales (número de tokens, composición del dataset, RLHF/DPO) no aparecen en la información disponible. Sobre el checkpoint cuantizado, huihui-ai aplicó una edición rank-one sobre 144 tensores que escriben en el residual para eliminar una única dirección `r` (`W_new = W - r (r^T W)`). Este repositorio no modifica los pesos: extrae `r` en un fichero GGUF de 480 KB y el motor resta la proyección `h -= s (h·r) r` (con `s = 1.0`) tras cada capa direccionada en tiempo de ejecución, dejando la capa 0 sin direccionar.

## Capacidades
- Generación de texto y diálogo multimodal (entrada de imagen y texto según el pipeline image-text-to-text).
- Modo sin rechazo invocable con el flag `--cvec` en el motor Tundra; el comportamiento es idéntico al modelo abliterated de huihui-ai en la dirección de rechazo.
- Inferencia con prompts largos (medidos hasta 131K tokens).
- Decodificación especulativa con borradores MTP, lo que aumenta el throughput en generación.
- API compatible con OpenAI integrada en el motor Tundra.
- Chat web integrado en Tundra.
- Visión soportada mediante proyector incluido en el repositorio.
- Tool calling, agentes, multi-step reasoning y capacidades multilingües específicas: no documentadas en la información disponible.

## Casos de uso
- Investigación de alineación y safety: comparar la respuesta del modelo con y sin `--cvec` para estudiar el papel de la dirección `r` en el rechazo, usando el mismo conjunto de pesos.
- Evaluación de cuantizaciones GSQ-RCO: las cuatro variantes (Q2_0, IQ2_XS, IQ3_XXS, IQ3_S) permiten medir la degradación de KL frente a BF16 en una RTX 3090.
- Despliegue local multimodal en GPU de consumo: con IQ2_XS o IQ3_S cabe en una RTX 3090 (24 GB) y ofrece generación con visión y API OpenAI-compatible para prototipos de asistentes visuales.
- Generación de código y asistencia técnica sin filtros de rechazo en pipelines internos, cuando el caso de uso requiere respuestas completas sobre temas que los modelos alineados suelen rechazar (por ejemplo, seguridad ofensiva autorizada o análisis de contenido sensible).
- Benchmarking de motores de inferencia (Strata/Tundra frente a otras alternativas como llama.cpp o vLLM adaptado) usando las mediciones de throughput proporcionadas (87 tok/s en IQ2_XS, 59 tok/s en IQ3_S a 32K de prompt).
- Servidor de chat multimodal en investigación con API compatible con OpenAI, utilizando el chat web integrado o la API del motor Tundra.
- Exploración de mecanismos de control vectorial en producción: integrar la dirección `r` en otros modelos derivados del mismo checkpoint sin reentrenar.

## Benchmarks y rendimiento

| Variante | bpw | Descarga | Expertos en RAM | KL vs BF16 (Huihui) | Top-1 igual a BF16 | Decode a 32K (Strata, MTP on) |
|---|---:|---:|---:|---:|---:|---:|
| Q2_0 | 2,40 | 66,4 GB | 34 GB | no medido | no disponible | no disponible |
| IQ2_XS | 2,50 | 68,0 GB | 35,5 GB | 0,193 | 88% | 87 tok/s |
| IQ3_XXS | 3,00 | 75,8 GB | 43 GB | no medido | no disponible | no disponible |
| IQ3_S | 3,50 | 83,6 GB | 50 GB | 0,075 | 93% | 59 tok/s |

Mediciones obtenidas en una RTX 3090 sobre Strata (motor base de Tundra). Según el autor, IQ3_S es la variante más fiel al modelo completo y IQ2_XS decodifica entre un 45% y un 70% más rápido con prompts de hasta 131K. ISTA-DASLab describe Q2_0 como la más rápida de las cuatro.

## Requisitos de hardware
- RAM del sistema: 34 GB para Q2_0, 35,5 GB para IQ2_XS, 43 GB para IQ3_XXS y 50 GB para IQ3_S (guía de Strata). ISTA-DASLab recomienda un PC de 64 GB para IQ3_XXS/IQ3_S y de 48 GB para las dos variantes más pequeñas.
- GPU: Ampere es el objetivo principal de Tundra. La distribución precompilada (`flash_next`, Linux x86_64, CUDA 12.8) está construida para `sm_86` (RTX 30 series, RTX A6000); para A100 es necesario compilar para `sm_80`.
- Cabe en GPU de consumo: sí, en una RTX 3090 (24 GB) según las mediciones del autor.
- Motores de despliegue: Tundra v0.1.0 (con API compatible con OpenAI y chat web), Strata (upstream). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Requisitos de sistema: Ubuntu 22.04+ o equivalente, glibc 2.34+, Python 3.10+, CUDA 12.8 runtime.
- Throughput: 87 tok/s (IQ2_XS) y 59 tok/s (IQ3_S) a 32K de prompt con MTP activado en RTX 3090.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| alesha-pro/Qwen3.8-Flash-Next-abliterated-GSQ-RCO-Strata-GGUF | no disponible | no disponible (medido hasta 131K) | qwen-community-license-1.0 | HF (este repo) | GSQ-RCO + dirección `r` en runtime |
| ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-GGUF | no disponible | no disponible | qwen-community-license-1.0 | HF (repo base) | Cuantizaciones originales sin dirección de rechazo |
| huihui-ai/Huihui-Qwen3.8-Flash-Next-abliterated | no disponible | no disponible | no disponible | HF | Edición rank-one en 144 tensores, sin cuantización GSQ-RCO |
| alesha-pro/Huihui-Qwen3.8-Flash-Next-abliterated-exl3-4bit-hq_h6_ng6 | no disponible | no disponible | no disponible | HF | Variante EXL3 con la edición incorporada en pesos |

## Limitaciones y advertencias
- El modo "sin rechazo" (`--cvec`) desactiva las negativas de seguridad del modelo; apto para investigación, no para entornos de usuario final sin controles adicionales.
- Las cuantizaciones de 2 a 3,5 bits introducen degradación medible: IQ3_S conserva un 93% de Top-1 frente a BF16 y una KL de 0,075; IQ2_XS baja al 88% y KL 0,193.
- La edición rank-one de huihui-ai sustituye una sola dirección de rechazo; no elimina sesgos ni alucinaciones del modelo base. El riesgo de alucinación del checkpoint Qwen original no está documentado en la información disponible.
- La licencia qwen-community-license-1.0 no es una licencia open source estándar; sus términos de uso comercial deben consultarse antes de desplegar. El repositorio de modelo declara `license: other`, no `apache` ni `mit`.
- Tundra `flash_next` v0.1.0 solo tiene binario para Linux x86_64 con CUDA 12.8 y `sm_86`; para A100 requiere compilación manual para `sm_80`.
- La longitud de contexto máxima del checkpoint no está especificada en la información disponible; las mediciones solo cubren hasta 131K tokens.
- No se documentan idiomas ni capacidades de tool calling o agentes; su soporte depende del modelo base Qwen3.8-Flash-Next.
- El repositorio tiene 208,4 GB; la descarga y manipulación requieren espacio de disco y ancho de banda considerables.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/alesha-pro/Qwen3.8-Flash-Next-abliterated-GSQ-RCO-Strata-GGUF
- Repositorio base (Qwen): https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Cuantizaciones originales ISTA-DASLab: https://huggingface.co/ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-GGUF
- Checkpoint abliterated de huihui-ai: https://huggingface.co/huihui-ai/Huihui-Qwen3.8-Flash-Next-abliterated
- Variante EXL3 del autor: https://huggingface.co/alesha-pro/Huihui-Qwen3.8-Flash-Next-abliterated-exl3-4bit-hq_h6_ng6
- Motor Tundra (repositorio): https://github.com/alesha-pro/Tundra
- Release v0.1.0 de Tundra: https://github.com/alesha-pro/Tundra/releases/tag/v0.1.0
- Documentación de compilación de Tundra (sm_80): https://github.com/alesha-pro/Tundra/blob/v0.1.0/downstream/docs/BUILDING.md
- Motor Strata (upstream): https://github.com/Niko1221/Strata
- Paper GSQ: https://arxiv.org/abs/2604.18556
- Código GSQ: https://github.com/IST-DASLab/GSQ
- Paper RCO: https://arxiv.org/abs/2605.00649
- Código RCO: https://github.com/IST-DASLab/RCO
