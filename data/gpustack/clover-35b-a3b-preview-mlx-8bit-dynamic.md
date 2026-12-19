# gpustack/Clover-35B-A3B-Preview-MLX-8bit-dynamic

## Resumen

Clover-35B-A3B-Preview-MLX-8bit-dynamic es una cuantización dinámica de precisión mixta en 8 bits del modelo Diffuspace/Clover-35B-A3B-Preview, publicada por gpustack. El checkpoint está empaquetado en formato MLX nativo (safetensors con cabeceras alineadas a 64 bytes) y está pensado para ejecutarse en Apple Silicon mediante el motor de inferencia Genie, también de gpustack.

El modelo base emplea una arquitectura MoE denominada `clover_moe`, con un total de 35B parámetros y aproximadamente 3B activos por token (según la nomenclatura A3B). La cuantización reduce el peso total a unos 35,21 GiB distribuidos en 28 shards, aplicando `affine` con `group_size = 64` y método RTN sobre las proyecciones, mientras preserva en BF16 las capas críticas para la estabilidad numérica: `lm_head`, `embed_tokens`, normas, routers MoE, parámetros de `BD-GDN` y `A_log`/`dt_bias`.

Es relevante porque permite ejecutar un modelo MoE de 35B en Macs con memoria unificada (UMA) sin salida a la nube, manteniendo calidad numérica en las capas sensibles gracias a la cuantización selectiva. La licencia Apache 2.0 facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (`clover_moe`), con capas `BD-GDN` (atención/gating lineal) |
| Parametros totales | ~35B (según nomenclatura del ID; recuento sin verificar) |
| Parametros activos | ~3B por token (nomenclatura A3B; sin verificar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX affine 8-bit dinámico (`Q8G64`, `group_size=64`, método RTN), con overrides por módulo en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX, 28 shards, ~35,21 GiB) |

## Arquitectura y entrenamiento

El modelo base `Diffuspace/Clover-35B-A3B-Preview` es un transformer con mezcla de expertos (`clover_moe`). El checkpoint cuantizado conserva la topología original y aplica cuantización affine de 8 bits con `group_size = 64` y método round-to-nearest (RTN) sobre las proyecciones lineales. Los tensores cuantizados se empaquetan en safetensors alineados a cabeceras de 64 bytes, sin claves de padding virtual. Las capas consideradas sensibles —`lm_head`, `embed_tokens`, normas, routers (`mlp.gate`, `shared_expert_gate`), `conv_right_weight`, `bd_softmax_*`, `A_log`, `dt_bias`, `conv1d`, `in_proj_a` e `in_proj_b`— permanecen en BF16 para reducir la degradación de calidad.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base utilizó RLHF/DPO. Tampoco se documentan innovaciones de decodificación especulativa ni detalles de atención lineal más allá de la mención a `BD-GDN` en los overrides de precisión.

## Capacidades

- Generación de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Razonamiento y generación de código (ejemplo oficial: función Fibonacci en Python).
- Arquitectura MoE con activación dispersa (~3B activos de ~35B), lo que reduce el coste por token frente a un denso de 35B.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (idiomas no declarados).
- Capacidades especiales (modo thinking, visión, audio): no disponibles.
- Ejecución nativa en Apple Silicon vía MLX y Genie, con prefix caching radix y kernels Metal/Metal 4.

## Casos de uso

- Asistente de programación local en Mac: el modelo puede generar funciones, explicar código y completar tareas de scripting ejecutándose íntegramente en Apple Silicon con Genie, sin enviar prompts a servicios externos.
- Chat conversacional privado en portátil: con ~35,21 GiB de pesos en 8 bits, cabe en Macs con memoria unificada alta (64 GB o más), permitiendo conversaciones multi-turno con datos sensibles que no salen del dispositivo.
- Prototipado de agentes en desarrollo: la naturaleza MoE (~3B activos) ofrece latencia más baja que un denso de 35B, adecuada para bucles de razonamiento y llamadas a herramientas durante pruebas locales.
- Evaluación de calidad de cuantización: investigadores pueden comparar este checkpoint `q8-dynamic` frente al modelo base en BF16 para medir la pérdida de calidad introducida por la cuantización selectiva.
- Despliegue edge en flotas de Macs: al ser un único binario (Genie) con servicio HTTP (`genie serve`/`genie start`), encaja en entornos corporativos con Macs gestionadas y sin GPUs NVIDIA.
- Generación de documentación técnica y resúmenes: el modelo puede redactar y resumir textos largos en local, útil en pipelines de documentación donde la confidencialidad es requisito.
- Base para fine-tuning ligero: al estar bajo Apache 2.0 y en formato MLX, sirve como punto de partida para adaptaciones con LoRA en Apple Silicon.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: ~35,21 GiB solo para pesos en 8 bits; con overhead de contexto y KV cache se recomienda al menos 48-64 GB de memoria unificada en Apple Silicon.
- GPU recomendadas: Apple Silicon (M-series) con memoria unificada alta; macOS 14.0+ compatible, macOS 26.0+ recomendado.
- Compatibilidad con GPU consumer NVIDIA: no aplica; el checkpoint es MLX y está orientado a Metal. Para CUDA sería necesario usar el modelo base en otro formato.
- Opciones de despliegue: Genie (`npm install -g @gpustack/genie`, `genie serve`, `genie start`, `genie generate`). Otras herramientas MLX (mlx-lm) no están confirmadas en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / plataforma |
|---|---|---|---|---|
| gpustack/Clover-35B-A3B-Preview-MLX-8bit-dynamic | ~35B totales, ~3B activos | no disponible | Apache 2.0 | MLX safetensors, Apple Silicon |
| Diffuspace/Clover-35B-A3B-Preview (base) | ~35B totales, ~3B activos | no disponible | Apache 2.0 | safetensors, multiplataforma |
| Alternativas MoE de tamaño similar | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento ni de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- La cuantización a 8 bits introduce pérdida de precisión frente al modelo base en BF16; aunque se preservan capas sensibles, no se han publicado métricas de degradación.
- El recuento de parámetros (~35B/~3B activos) proviene de la nomenclatura del ID y está marcado como "sin verificar" por Hugging Face.
- No se declaran idiomas soportados ni longitud de contexto, lo que impide garantizar cobertura multilingüe o ventanas largas.
- Riesgo de alucinación no evaluado: no hay benchmarks publicados.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar los términos del modelo base por si existieran condiciones adicionales no reflejadas aquí.
- Dependencia de Apple Silicon y de Genie: no es directamente desplegable en CUDA/ROCm sin reconversión.
- El checkpoint tiene 0 descargas y 0 likes en el momento de la consulta; es un artefacto reciente y poco validado por la comunidad.
- Tamaño del repo de 37,8 GB: requiere espacio en disco y memoria unificada considerable.

## Enlaces

- Hugging Face: https://huggingface.co/gpustack/Clover-35B-A3B-Preview-MLX-8bit-dynamic
- Modelo base: https://huggingface.co/Diffuspace/Clover-35B-A3B-Preview
- Motor de inferencia Genie: https://github.com/gpustack/genie
