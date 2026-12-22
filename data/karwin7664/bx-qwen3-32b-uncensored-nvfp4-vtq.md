# karwin7664/BX-Qwen3-32B-Uncensored-NVFP4-VTQ

## Resumen

BX-Qwen3-32B-Uncensored-NVFP4-VTQ es una conversión cuantizada en formato GGUF nativo para el motor BlackwellXceed-Dense (`bxd`), derivada del modelo roslein/Qwen3-32B-abliterated, que a su vez es una variante "abliterated" (sin mecanismos de rechazo) de Qwen3-32B de Alibaba. El autor, karwin7664, publica pesos en precisión NVFP4 (FP4 E2M1) y una variante híbrida Win16G que combina atención/cabeza en NVFP4 con FFN en VTQ_T3 para reducir el tamaño hasta 13,14 GiB.

La relevancia del repositorio radica en su enfoque de despliegue: incluye un drafter de decodificación especulativa (DFlash NVFP4, 5 capas, B=16) y un modelo compañero Qwen3-0.6B, lo que permite ejecutar un modelo denso de 32B en GPUs Blackwell de consumo (RTX 5070 Ti 16 GB, RTX 5080 16 GB y RTX 5090 32 GB) con aceleración por decodificación especulativa. El repositorio ocupa 34,3 GB e incluye sumas de verificación SHA256.

La ficha se basa únicamente en la información pública del repositorio; muchos datos de entrenamiento y benchmarks no están disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3-32B) con cuantización NVFP4 y VTQ_T3 en FFN |
| Parametros totales | 32B (según nombre del modelo base; recuento sin verificar) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens (según el ejemplo de `bxd serve --ctx 32768`) |
| Tipos de cuantizacion | NVFP4 (FP4 E2M1) nativo; híbrido Win16G NVFP4 + VTQ_T3; GGUF cuantizado |
| Idiomas soportados | No disponible (la model card menciona generación coherente en inglés y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (blackwellxceed-dense) |

## Arquitectura y entrenamiento

El modelo base es Qwen3-32B, un transformer denso de 32.000 millones de parámetros. Sobre él se aplicó un proceso de "abliteration" (roslein/Qwen3-32B-abliterated) que elimina o reduce las direcciones de activación asociadas al rechazo, dando lugar a una variante sin censura. Posteriormente, karwin7664 convirtió los pesos a NVFP4 (FP4 E2M1) para el motor BlackwellXceed-Dense, generando dos variantes: una NVFP4 completa (17,17 GiB) y una híbrida Win16G (13,14 GiB) que mantiene atención y cabeza en NVFP4 mientras cuantiza las capas FFN con VTQ_T3.

El repositorio incluye además un drafter de decodificación especulativa DFlash (5 capas, B=16, NVFP4, 1,35 GiB) y un modelo compañero Qwen3-0.6B (326 MiB) para acelerar la generación. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto en inglés y coreano (verificado en la model card).
- Razonamiento y generación de código (el benchmark menciona E[τ]=9,44 en código).
- Generación estructurada (E[τ]=8,79 en tareas estructuradas).
- Decodificación especulativa sin pérdida con el drafter DFlash incluido.
- Modo sin censura (abliterated) para contenido que el Qwen3 base rechazaría.
- Compatible con endpoints (tag `endpoints_compatible`).
- No se documenta soporte explícito de tool calling, agentes o visión en la información disponible.

## Casos de uso

- Inferencia local en GPU de consumo: el archivo Win16G (13,14 GiB) cabe en RTX 5070 Ti 16 GB o RTX 5080 16 GB, permitiendo ejecutar un modelo de 32B en local con decodificación especulativa.
- Generación de código en estación de trabajo: con contexto de 32.768 tokens y el drafter DFlash, adecuado para autocompletado y refactorización en entornos de desarrollo con GPU Blackwell.
- Investigación sobre modelos sin censura: útil para estudiar el efecto de la abliteration en calidad y seguridad, comparando con Qwen3-32B original.
- Evaluación de cuantización NVFP4: el repositorio sirve como referencia para medir la pérdida de calidad de FP4 E2M1 frente a BF16 en un modelo denso de 32B.
- Despliegue con servidor `bxd serve`: el comando documentado levanta un endpoint en el puerto 8080 con contexto de 32.768 tokens, apto para prototipos de API interna.
- Generación multilingüe inglés-coreano: la model card verifica coherencia en ambos idiomas, útil para aplicaciones bilingües en esos idiomas.
- Benchmarking de decodificación especulativa: los drafter DFlash y Qwen3-0.6B permiten medir E[τ] y throughput en hardware Blackwell.

## Benchmarks y rendimiento

| Configuracion | Suite | Temp | Throughput | Notas |
|---|---|---|---|---|
| Blackwell sm_120a (NVFP4 + Win16G NVFP4-VTQ + DFlash) | sparkDash EN / sparkDash-KO | 0,0 / 0,7 | No disponible (solo se indica "Full-VRAM Native FP4 + VTQ") | E[τ]=9,44 (Code) / 8,79 (Struct) verificado en V100 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Los únicos datos son las métricas de aceptación de decodificación especulativa (E[τ]) y la verificación de coherencia en inglés y coreano.

## Requisitos de hardware

- VRAM estimada: 17,17 GiB para la variante NVFP4 completa; 13,14 GiB para la variante Win16G híbrida; 1,35 GiB para el drafter DFlash; 326 MiB para el compañero Qwen3-0.6B.
- GPU recomendadas: RTX 5090 32 GB (variante completa + DFlash), RTX 5070 Ti 16 GB y RTX 5080 16 GB (variante Win16G + DFlash), arquitectura Blackwell sm_120a.
- Cabe en GPU de consumo: sí, en RTX 5070 Ti/5080 16 GB con la variante Win16G.
- Opciones de despliegue: motor `bxd` (BlackwellXceed-Dense) con `bxd serve`; el formato GGUF es compatible con otras herramientas GGUF, aunque la cuantización NVFP4/VTQ es específica de Blackwell.
- Latencia y throughput: no disponibles (la model card no publica cifras de tok/s).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| BX-Qwen3-32B-Uncensored-NVFP4-VTQ | 32B (sin verificar) | 32.768 | Apache 2.0 | Hugging Face (1.356 descargas) | NVFP4/VTQ, drafter DFlash incluido, sin censura |
| roslein/Qwen3-32B-abliterated | 32B | No disponible | No disponible | Hugging Face | Modelo base sin cuantizar, abliterated |
| Qwen/Qwen3-32B | 32B | No disponible | Apache 2.0 | Hugging Face | Modelo original con censura |
| Qwen/Qwen3-0.6B | 0,6B | No disponible | Apache 2.0 | Hugging Face | Compañero drafter incluido en el repo |

## Limitaciones y advertencias

- La variante abliterated elimina mecanismos de rechazo, lo que aumenta el riesgo de generar contenido dañino o inapropiado; no es apta para aplicaciones orientadas al público sin filtros adicionales.
- La cuantización NVFP4 (FP4 E2M1) introduce pérdida de precisión frente a BF16; no se han publicado evaluaciones de calidad (perplejidad, benchmarks) que cuantifiquen el impacto.
- El motor `bxd` y la cuantización NVFP4/VTQ son específicos de GPU Blackwell (sm_120a); no funcionan en GPUs anteriores (Ampere, Hopper) sin reconversión.
- El recuento de parámetros de 32B proviene del nombre del modelo base y no está verificado por el autor.
- No hay información sobre sesgos, idiomas soportados más allá de inglés y coreano, ni sobre alucinación.
- La licencia Apache 2.0 permite uso comercial, pero el contenido generado por un modelo sin censura puede tener implicaciones legales y éticas.
- El repositorio se creó y actualizó el 21 de diciembre de 2026; es un proyecto reciente con 0 likes y 1.356 descargas, sin validación comunitaria amplia.

## Enlaces

- Hugging Face: https://huggingface.co/karwin7664/BX-Qwen3-32B-Uncensored-NVFP4-VTQ
- Modelo base: https://huggingface.co/roslein/Qwen3-32B-abliterated
- Motor BlackwellXceed-Dense: https://github.com/wjsghk7664/BlackwellXceed-Dense
- Drafter DFlash: https://huggingface.co/AICP-Labs/qwen3-32b-dflash-en-zh
- Compañero Qwen3-0.6B: https://huggingface.co/Qwen/Qwen3-0.6B
