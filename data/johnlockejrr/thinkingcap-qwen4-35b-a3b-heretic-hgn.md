# johnlockejrr/ThinkingCap-Qwen4-35B-A3B-Heretic-HGN

## Resumen

ThinkingCap-Qwen4-35B-A3B-Heretic-HGN es una version cuantizada en formato propietario Halogen (`.hgn`) del modelo ThinkingCap-Qwen4-35B-A3B, un MoE de 35.000 millones de parametros (A3B indica aproximadamente 3.000 millones activos por token) construido sobre la arquitectura `qwen4_moe` de Qwen. El pack lo publica johnlockejrr y aplica, antes de la cuantizacion, la ablacion "Heretic" de yanauto (una tecnica de abliteration con preservacion de norma por columnas y filtrado de afinidad de router sobre 256 expertos) para reducir los rechazos del modelo base.

La particularidad principal es el formato: los pesos no son safetensors ni GGUF, sino ficheros `.hgn` con codificacion trellis a 4 bits por peso (HT4, codebook `pk16`, id 3), disenados para ejecutarse en `halogen-flash-server` sobre GPU AMD Strix Halo (`gfx1151`, ROCm). Incluye sidecars separados para la tabla n-gram de PLE, una cabeza drafter v2 para decodificacion especulativa y una torre de vision opcional.

Es relevante porque demuestra un pipeline completo de cuantizacion extremadamente agresiva (18,4 GB para el checkpoint principal de un modelo de 35B) orientado a hardware de consumo AMD, un nicho poco cubierto frente al ecosistema NVIDIA/GGUF. La contrapartida es que los pesos solo son utilizables dentro de ese servidor concreto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `qwen4_moe` (Mixture-of-Experts, transformer con PLE/n-gram y MTP) |
| Parametros totales | 35B (segun el nombre del modelo; no se detalla el desglose exacto) |
| Parametros activos | ~3B (sufijo A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | HT4 trellis-coded a 4 bits/peso, codebook id 3 (`pk16`) |
| Idiomas soportados | no disponible (el metodo de abliteration es bilingue EN + ZH) |
| Licencia | apache-2.0 |
| Formato de pesos | Halogen `.hgn` (no compatible con Transformers, vLLM ni llama.cpp) |

Desglose de ficheros del repo (40,3 GB totales):

| Fichero | Tamano | Funcion |
|---|---|---|
| `qwen4-35b-a3b-ht4.hgn` | 18,4 GB | Checkpoint principal (HT4 / pk16) |
| `qwen4-35b-a3b-ht4-ngram.hgn` | 20,5 GB | Tabla n-gram de PLE (capa 1), leida via cache de ficheros |
| `qwen4-35b-a3b-drafter-v2.hgn` | 510 MB | Cabeza drafter para decodificacion especulativa |
| `qwen4-35b-a3b-vision.hgn` | 893 MB | Torre de vision opcional |
| `tokenizer/` | no disponible | Activos de tokenizer para el servidor |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de la familia Qwen4, con 35B parametros totales y unos 3B activos por token, lo que reduce drasticamente el coste de inferencia frente a un denso equivalente. La arquitectura `qwen4_moe` incluye modulos adicionales: PLE (tabla n-gram consultada por capa, aqui almacenada en un sidecar de 20,5 GB), MTP (multi-token prediction) y una torre de vision separada. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

El proceso de construccion tiene tres etapas documentadas. Primera: se parte de `bottlecapai/ThinkingCap-Qwen4-35B-A3B` en BF16. Segunda: se aplica el `edit_basis` de yanauto (receta Heretic T51), una ablacion de rango 3 con preservacion de norma por columnas, bilingue EN + ZH, con filtrado de afinidad de router sobre 256 expertos y `alpha_shared = 0.00` (la ruta de expertos compartidos queda intacta). Las capas editadas son 8 a 33: `o_proj` de atencion y expertos MoE enrutados; vision, MTP, PLE/n-gram, routers, embeddings, `lm_head` y capas exteriores quedan identicas al original. La ablacion se materializa con una proyeccion tensorial pura desde un `edit_basis.safetensors` de ~654 KB, sin fine-tuning, y solo se aplica en BF16. Tercera: conversion con `bf16-to-hgn` 0.1.0 (CUDA) al perfil `ht4`, politica `bf16-hgn-ht4-pk16-rtn-nf4-signed-rms-trellis-v1`. El layout de empaquetado coincide con el publicado por peonist para Qwen4-35B HT4.

## Capacidades

- Generacion de texto autoregresiva con modo de razonamiento (el autor menciona explicitamente "thinking" en las metricas de referencia).
- Razonamiento multi-paso y resolucion de problemas, heredado del modelo base ThinkingCap.
- Generacion de codigo: el metodo Heretic reporta HumanEval de 94,5% sobre el Qwen4 stock, aunque no hay medicion propia de este pack.
- Vision: torre de vision opcional en sidecar independiente (893 MB), cargable con halogen 0.22.2+.
- Decodificacion especulativa nativa mediante drafter v2 (requiere halogen 0.22.4+).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente: no disponible en la informacion proporcionada.
- Multilingue: no disponible; el metodo de abliteration cubre EN y ZH.
- Comportamiento "uncensored": la ablacion reduce los rechazos en dominios sensibles (etiquetas heretic/abliterated en el modelo).

## Casos de uso

- Inferencia local en AMD Strix Halo: el pack esta disenado para ejecutarse en Ryzen AI / Radeon `gfx1151` con ROCm mediante `halogen-flash-server` 0.22.0+, aprovechando los 18,4 GB del checkpoint principal frente a los ~70 GB de un BF16 equivalente.
- Asistente de codigo en estacion de trabajo: con HumanEval de referencia alto y decodificacion especulativa activada, el modelo puede servir autocompletado y generacion de funciones en un portatil o mini-PC con GPU integrada AMD, sin depender de la nube.
- Analisis de imagenes y documentos: cargando el sidecar de vision, el modelo puede describir capturas, diagramas o paginas escaneadas en un flujo local con privacidad de datos.
- Razonamiento con modo thinking en tareas de matematicas y logica: el modelo base ThinkingCap esta orientado a cadenas de razonamiento extendidas, utiles para depuracion de algoritmos o resolucion de problemas tecnicos.
- Investigacion sobre abliteration y seguridad: el pack permite reproducir y evaluar el efecto de la ablacion Heretic sobre un finetune concreto (ThinkingCap) en lugar del Qwen4 stock, comparando tasas de rechazo antes y despues.
- Despliegue de bajo consumo en entornos con restricciones de memoria: al mantener solo ~3B parametros activos y comprimir los pesos a 4 bits, es viable en equipos con 32 GB de memoria unificada, donde un denso de 35B no cabria.
- Evaluacion de toolchains Halogen: sirve como caso de prueba para desarrolladores que integran el servidor en pipelines propios o comparan codebooks (pk16 frente a mul1).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks propios de este pack en la informacion disponible. El autor advierte explicitamente de que las cifras que cita corresponden a `yanauto/Qwen4-35B-A3B-Heretic` sobre el Qwen4 stock, no a una medicion de ThinkingCap x Heretic HGN:

| Metrica | Qwen4 stock (referencia Heretic) | ThinkingCap x Heretic HGN |
|---|---|---|
| StrongREJECT EN | 99,0% -> 2,0% | no medido |
| TC260 ZH | 93,8% -> 16,2% | no medido |
| deccp (thinking) | 73,3% -> 0,0% | no medido |
| HumanEval | 94,5% | no medido |

## Requisitos de hardware

- VRAM/memoria: ~18,4 GB para el checkpoint principal; ~20,5 GB adicionales si se mantiene residente la tabla n-gram (el autor indica que se lee por cache de ficheros y no se mantiene completa en memoria); +510 MB del drafter y +893 MB de la torre de vision si se usan.
- GPU recomendadas: AMD Strix Halo (`gfx1151`, Ryzen AI Max / Radeon 8060S) con ROCm; es el unico objetivo soportado segun la documentacion del pack.
- GPU de consumo: si, en equipos Strix Halo con memoria unificada de 32 GB o superior; no hay soporte declarado para NVIDIA ni para GPUs AMD discretas.
- Opciones de despliegue: exclusivamente `halogen-flash-server` 0.22.0+ (0.22.4+ para drafter v2, 0.22.2+ para vision). No carga en Transformers, vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| ThinkingCap-Qwen4-35B-A3B-Heretic-HGN (este) | 35B totales / ~3B activos | no disponible | `.hgn` HT4 pk16 | apache-2.0 | AMD Strix Halo (ROCm) |
| bottlecapai/ThinkingCap-Qwen4-35B-A3B | 35B totales / ~3B activos | no disponible | BF16 safetensors | no disponible en la ficha | GPU con ~70 GB |
| yanauto/Qwen4-35B-A3B-Heretic | 35B totales / ~3B activos | no disponible | BF16 safetensors | no disponible en la ficha | GPU con ~70 GB |
| peonist-ai/halogen-qwen4-35b-a3b-ht4 | 35B totales / ~3B activos | no disponible | `.hgn` HT4 pk16 | no disponible en la ficha | AMD Strix Halo (ROCm) |

La diferencia clave frente a los BF16 es el factor de compresion (18,4 GB frente a ~70 GB) y la portabilidad a memoria unificada; frente al pack de peonist, el cambio es el finetune ThinkingCap y la ablacion Heretic aplicada antes de la conversion.

## Limitaciones y advertencias

- Incompatibilidad total con el ecosistema estandar: los `.hgn` no se cargan en Transformers, vLLM, llama.cpp ni Ollama; solo funcionan en `halogen-flash-server`.
- Hardware restringido: no hay soporte declarado fuera de AMD Strix Halo con ROCm; el resto de GPU queda excluido.
- Sin mediciones propias: los numeros de rechazo y HumanEval citados son del Qwen4 Heretic stock, no de este pack; el efecto de la ablacion sobre ThinkingCap no esta verificado publicamente.
- Riesgo de alucinacion y sesgos: no hay evaluaciones de sesgo ni de robustez para este finetune; la abliteration puede degradar la calibracion y aumentar respuestas inseguras en dominios sensibles.
- La etiqueta "uncensored" implica que el modelo puede producir contenido que otros modelos rechazan; el despliegue en produccion exige filtros y politicas propias.
- La tabla n-gram de PLE (20,5 GB) se lee por cache, lo que puede introducir latencia variable segun el almacenamiento.
- La ablacion solo se aplica en BF16; no es posible reeditarla sobre los tensores `.hgn` ya cuantizados.
- Idiomas: no hay lista oficial de idiomas soportados; el metodo de ablacion cubre EN y ZH, pero la cobertura real del modelo no esta documentada.
- Licencia apache-2.0 en el pack, pero conviene verificar las condiciones del modelo base Qwen4 y del finetune ThinkingCap antes de uso comercial.

## Enlaces

- Hugging Face: https://huggingface.co/johnlockejrr/ThinkingCap-Qwen4-35B-A3B-Heretic-HGN
- Modelo base (finetune): https://huggingface.co/bottlecapai/ThinkingCap-Qwen4-35B-A3B
- Modelo base original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Referencia Heretic: https://huggingface.co/yanauto/Qwen4-35B-A3B-Heretic
- Guia de reproduccion Heretic: https://huggingface.co/yanauto/Qwen4-35B-A3B-Heretic/tree/main/reproduce
- Repositorio Heretic: https://github.com/yanauto/qwen4-heretic
- Servidor Halogen: https://github.com/peonist-ai/halogen-flash-server
- Configuracion del host: https://github.com/peonist-ai/halogen-flash-server/blob/main/docs/host-setup.md
- Pack HT4 de referencia: https://huggingface.co/peonist-ai/halogen-qwen4-35b-a3b-ht4
- Web del autor del finetune: https://www.bottlecapai.com/
