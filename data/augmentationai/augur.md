# AugmentationAI/augur

## Resumen

Augur Public Runtime v0.2.1 es una suite de inferencia local desarrollada por Augmentation AI que empaqueta cinco binarios escritos en Rust puro (sin dependencias de Python ni de crates de terceros) para ejecutar modelos Mixture-of-Experts de entre 26B y 120B parametros sobre hardware exclusivamente CPU con un consumo aproximado de 6 GB de RAM. El paquete incluye kernels preparados para AVX-512F/AVX2, decodificacion incremental con cache KV en O(1) y un servidor SSE compatible con la API de OpenAI.

El repositorio distribuye 4.608 "Liquid Cubes" preempaquetados a partir del checkpoint `openai/gpt-oss-120b` (Apache-2.0), junto con herramientas para empaquetar checkpoints locales de Hugging Face de `gpt-oss-120b`/`gpt-oss-20b`, `Gemma-4-26B-A4B` y la familia NVIDIA Nemotron-3 (`Nano-30B`, `Super-120B`, `Ultra-550B`). Los formatos de cuantizacion soportados son MXFP4 (para los modelos de OpenAI) y NVFP4 (para los de NVIDIA), con rutas SIMD especificas para AVX-512 VNNI e `i8mm` en ARM.

Es relevante porque propone un modelo de despliegue alternativo al stack Python habitual (vLLM, TGI): inferencia MoE de gran escala en CPU sin GPU, con un router multi-peso (`augur-liquid-core`) que enruta peticiones entre backends con failover automatico. La contrapartida es que los binarios son de codigo cerrado y la licencia EULA restringe el uso comercial sin licencia escrita.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture-of-Experts) con runtime Rust puro; soporta tambien Mamba-2 hibrido (Nemotron-3) |
| Parametros totales | 26B–120B en los modelos empaquetados (gpt-oss-120b, gpt-oss-20b, Gemma-4-26B-A4B, Nemotron-3 Nano-30B / Super-120B / Ultra-550B) |
| Parametros activos | No disponible (los modelos subyacentes son MoE, pero la model card no detalla el numero de parametros activos) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | MXFP4 (OpenAI gpt-oss), NVFP4 (NVIDIA Nemotron-3); formato propietario "Liquid Cubes" |
| Idiomas soportados | No disponible |
| Licencia | `augur-proprietary-binary-eula` (runtime); Apache-2.0 para los pesos empaquetados de gpt-oss-120b |
| Formato de pesos | Liquid Cubes (formato propietario empaquetado a partir de checkpoints HF); binarios ELF fat-LTO |

## Arquitectura y entrenamiento

Augur no es un modelo entrenado por Augmentation AI, sino un runtime de inferencia que ejecuta checkpoints de terceros. La arquitectura subyacente depende del modelo empaquetado: `gpt-oss-120b` y `gpt-20b` son MoE de OpenAI en MXFP4; `Gemma-4-26B-A4B` es un MoE de Google; la familia Nemotron-3 de NVIDIA combina Mamba-2 con capas MoE y cuantizacion NVFP4. No se dispone de informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni procesos de RLHF/DPO, ya que el repositorio no documenta el entrenamiento de los modelos base.

Las innovaciones tecnicas del runtime incluyen kernels SIMD preparados para AVX-512F, AVX2, AVX-512 VNNI e `i8mm` en ARM, decodificacion incremental con cache KV en O(1), prefill multi-token por tiles, cache de prefijo KV con `Arc` sin copia y snapshot persistente (`--prefix-snapshot`), y un router SSE (`augur-liquid-core`) con failover automatico entre backends y aborto instantaneo en desconexion. El empaquetado de checkpoints (`pack-hf`) es atomico y produce "Liquid Cubes" verificables con firmas Ed25519 (RFC 8032) y SHA-256 mediante `augur-public-cli`.

## Capacidades

- Generacion de texto en streaming via SSE con API compatible con OpenAI (`/v1/chat/completions`).
- Inferencia local de modelos MoE de 26B a 120B en CPU sin GPU, con ~6 GB de RAM.
- Soporte de multiples backends: `gpt-oss-120b`, `gpt-oss-20b`, `Gemma-4-26B-A4B`, `Nemotron-3` (Nano-30B, Super-120B, Ultra-550B).
- Router multi-peso con seleccion automatica de backend y failover.
- Empaquetado de checkpoints HF locales a formato Liquid Cubes con verificacion criptografica.
- Verificacion e inspeccion de paquetes (`--verify-pack`, `--inspect-pack`, `--infer`).
- Capacidades de razonamiento, codigo y matematicas: no documentadas explicitamente en la model card; dependen del modelo base empaquetado.
- Tool calling / function calling: no disponible en la documentacion.
- Soporte de agentes y razonamiento multi-paso: no disponible en la documentacion.
- Capacidades multilingues: no disponible.
- Capacidades especiales: decodificacion especulativa no mencionada; si se documenta cache de prefijo KV y streaming incremental.

## Casos de uso

- Despliegue en entornos sin GPU: el runtime permite ejecutar modelos MoE de 120B en servidores CPU-only con ~6 GB de RAM, adecuado para laboratorios, edge computing o maquinas virtuales sin acelerador.
- Evaluacion local de modelos open-weight: `augur-public-cli` permite verificar e inspeccionar paquetes Liquid Cubes firmados antes de ejecutarlos, util para pipelines de auditoria de modelos.
- Servicio de chat compatible con OpenAI: el servidor SSE en `127.0.0.1:18441` puede sustituir a un endpoint remoto en clientes que hablan el protocolo OpenAI, facilitando migraciones sin cambios de codigo.
- Enrutado multi-modelo: `augur-liquid-core` actua como frontend que despacha peticiones entre Gemma-4-26B, gpt-oss-120b y Nemotron-3, con failover automatico si un backend cae.
- Empaquetado y distribucion de checkpoints: el comando `pack-hf` convierte checkpoints HF locales en Liquid Cubes con firma Ed25519, util para distribuir modelos internos con integridad verificable.
- Investigacion no comercial: la licencia EULA permite uso personal, de evaluacion y de investigacion no comercial, lo que encaja con prototipado academico en entornos CPU.
- Integracion en pipelines CI/CD de validacion de modelos: la verificacion de checksums SHA-256 y firmas Ed25519 permite automatizar controles de integridad antes de desplegar un modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM: no aplica; el runtime esta disenado para inferencia CPU-only.
- RAM: aproximadamente 6 GB para ejecutar modelos MoE de 26B–120B segun la model card.
- CPU: se recomienda soporte AVX-512F, AVX2, AVX-512 VNNI; en ARM, `i8mm`.
- GPU: no requerida; no se documenta soporte GPU.
- Opciones de despliegue: binarios propios (`augur-gpt-oss-moe`, `augur-gemma4-moe-infer`, `augur-nemotron-moe`, `augur-liquid-core`, `augur-public-cli`), servidor SSE compatible con OpenAI, script `run-augur.sh`.
- Latencia y throughput: no disponibles.
- Tamano del repositorio: 34,0 GB (incluye binarios y 4.608 Liquid Cubes preempaquetados).

## Comparativa con modelos similares

| Runtime / modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Augur Public Runtime v0.2.1 | 26B–120B (MoE) | No disponible | EULA propietaria (runtime); Apache-2.0 (pesos gpt-oss) | Hugging Face, binarios cerrados |
| vLLM | Ejecuta modelos de terceros | Depende del modelo | Apache-2.0 | Codigo abierto, requiere GPU |
| llama.cpp | Ejecuta modelos de terceros (GGUF) | Depende del modelo | MIT | Codigo abierto, CPU/GPU |
| Ollama | Ejecuta modelos de terceros | Depende del modelo | MIT | Codigo abierto, CPU/GPU |

## Limitaciones y advertencias

- Los binarios del runtime son de codigo cerrado (zero source code included), lo que impide auditoria independiente del codigo de inferencia.
- La licencia EULA restringe el uso comercial en produccion, SaaS, redistribucion e ingenieria inversa sin licencia escrita de Augmentation AI.
- No se documentan sesgos conocidos, tasas de alucinacion ni evaluaciones de calidad; dependen del modelo base empaquetado.
- No se especifica la longitud de contexto soportada ni los idiomas cubiertos.
- El formato Liquid Cubes es propietario y no es interoperable con GGUF, safetensors ni otros formatos estandar.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado el mismo dia, lo que limita la evidencia de uso en produccion.
- La fecha de creacion (2026-12-15) y el copyright 2026 sugieren un artefacto muy reciente; conviene verificar la integridad de los checksums antes de ejecutar los binarios.
- El rendimiento real en CPU (latencia, throughput) no esta documentado; las afirmaciones de "~6 GB de RAM" no van acompanadas de mediciones publicadas.

## Enlaces

- Hugging Face: https://huggingface.co/AugmentationAI/augur
- Contacto publico: admin@augmentationai.com
- Licencia EULA: LICENSE / EULA.md en el repositorio
- Atribuciones upstream: NOTICE.md en el repositorio
- Changelog: CHANGELOG.md en el repositorio
