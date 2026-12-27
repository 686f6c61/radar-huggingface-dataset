# hoilai-ltd/Adhara3-EM-4B-Qwen3.5

## Resumen
Adhara3-EM-4B-Qwen3.5 es la version de escala de consumo (4B en BF16, unos 8 GiB de pico en inferencia con PyTorch) de Adhara-EM ("External MoE"), desarrollada por Xi'an Hoilai Technology Co., Ltd. (HoiLai y StarLife AI). No es un modelo entrenado desde cero: se construye en dos fases sobre el backbone congelado Qwen/Qwen3.5-4B, al que se le han fusionado LoRAs de identidad (2.112 muestras bilingues) y se le ha injertado un "Brain Pack" de 33,86 MiB (9,84 millones de parametros de adaptador) que anade memoria episodica de 2.048 ranuras y cuatro ramas condicionales de residuo.

Servira para desarrolladores que necesiten un asistente con memoria persistente y aprendizaje continuo ligero sin reentrenar ni tocar los pesos base: es posible escribir y recuperar recuerdos, corregirlos y consolidarlos en un fichero de 33,86 MiB que se recarga en otra sesion. Esta etiquetado como multimodal (image-text-to-text) porque preserva intacto el codificador visual de 24 capas del modelo base (297/297 tensores sin cambios), aunque la mayor parte de la ingenieria se centra en el comportamiento conversacional y en la memoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido: 32 capas de Gated DeltaNet y atencion completa, con vision encoder de 24 capas; backbone congelado sobre Qwen3.5-4B |
| Parametros totales | 4.659.865.088 (metadatos del Hub); Brain Pack adicional de 35.505.033 bytes con 9.841.546 parametros registrados (7,88M de memoria episodica y 1,97M de skill) mas 18.436 buffers |
| Parametros activos | No aplica (el Brain Pack actua como MoE externo, pero el backbone no es sparse) |
| Longitud de contexto | No disponible en la documentacion proporcionada |
| Tipos de cuantizacion | BF16 (pesos publicados en BF16); no se detallan otras cuantizaciones nativas |
| Idiomas soportados | Chino (zh) e ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (shards `model.safetensors-00001..00002.safetensors`), con `brain_pack/brain.pt` en PyTorch y `trust_remote_code=True` para el runtime |

## Arquitectura y entrenamiento
El modelo parte del backbone congelado Qwen/Qwen3.5-4B, que combina 32 capas hibridas de Gated DeltaNet con atencion completa. En la fase 1 se fusiona sobre la torre de lenguaje (128 capas de proyeccion) una LoRA de identidad entrenada con 2.112 muestras bilingues: 256 de identidad y 1.856 de replay generico, en 264 pasos y sin solapamiento con los conjuntos de evaluacion. Los 297 tensores de la torre visual se conservan bit a bit (`max_abs_diff = 0.0`). Tras la fusion, el backbone se congela de forma permanente.

La fase 2 monta el Brain Pack V4.3 ("release_brain"), un modulo de aprendizaje continuo de 33,86 MiB (hash SHA-256 publicado) que combina una memoria episodica de 2.048 ranuras (1.024 escribibles y 1.024 bloqueadas), con dimension d_k = 512, cabezas de puerta duales de escritura/actualizacion, un selector neuronal grueso y un reranking lexico basado en IDF de tokens y bigramas. Ademas anade cuatro ramas condicionales de residuo ("residual bifurcation") en las capas 9, 13, 17 y 21 con lr = 1e-4. El modelo expone API de memoria (`remember`, `chat_with_memory`, `consolidate_to_locked`, `save_brain_pack`) y admite dos modos de carga: `AutoModelForCausalLM` (solo texto) y `AutoModelForImageTextToText` (con el encoder visual intacto). No se proporciona informacion sobre datos de RLHF o DPO en la documentacion disponible.

## Capacidades
- Generacion de texto conversacional en chino e ingles.
- Memoria episodica de largo plazo: escritura online de recuerdos, recuperacion sin historial previo, correccion in situ (con umbral de sobreescritura) y consolidacion en un fichero persistente.
- Recuperacion hibrida: selector neuronal grueso mas reranking lexico IDF de tokens y bigramas.
- Mecanismo de abstick "Null sink" para no alucinar recuerdos inexistentes.
- Capacidad visual heredada del modelo base: `AutoModelForImageTextToText` mantiene intacto el vision encoder de 24 capas.
- Razonamiento por ramas condicionales de residuo en las capas 9, 13, 17 y 21.
- Carga compatible con endpoints de Hugging Face (`endpoints_compatible`).
- No se documentan tool calling ni uso de agentes multi-paso en la informacion disponible.

## Casos de uso
- **Asistente personal con memoria persistente**: escribir recuerdos con `remember` y recuperarlos en sesiones posteriores mediante `chat_with_memory`; el Brain Pack de 33,86 MiB se persiste y recarga con `brain_pack_path`, lo que permite mantener un perfil de usuario sin reentrenar.
- **Atencion al cliente multi-sesion**: con 2.048 ranuras y correcciones in situ, el asistente puede recordar preferencias o incidencias de cliente y sobrescribir datos obsoletos con el umbral de actualizacion (0,80 con `update_beta >= 0.5`).
- **Asistentes on-device en GPU de 12–16 GB**: su pico de inferencia de 7,96 GiB en BF16 con PyTorch permite desplegar el modelo con memoria episodica en una RTX 4080 o RTX 4090 sin cuantizar.
- **Aplicaciones con entrada mixta texto-imagen**: usando `AutoModelForImageTextToText` se conserva el encoder visual completo y se puede combinar descripcion de imagenes con recuperacion de recuerdos del usuario.
- **Prototipos de investigacion sobre memoria episodica y aprendizaje continuo**: el repo publica el codigo `adhara_em/` (commit `231a4db`, Apache-2.0) y el paper de referencia, lo que facilita reproducir experimentos con la memoria y las ramas condicionales.
- **Evaluacion y auditoria de alucinacion en memoria**: gracias al "Null sink" para consultas sin recuerdo asociado, es util para medir fidelidad de recordado en tareas de QA con base de conocimiento dinamica.
- **Sistemas conversacionales en entornos regulados**: la licencia Apache-2.0 permite uso comercial sin restricciones de comparticion de mejoras.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona evaluaciones controladas V4.3 en BF16 con decodificacion greedy y thinking deshabilitado, ademas de una auditoria ciega semantica post-hoc, pero la tabla de resultados no aparece en el contenido proporcionado.

## Requisitos de hardware
- VRAM estimada para inferencia: en BF16, unos 7,96 GiB de pico con PyTorch (`AutoModelForCausalLM`, ~8,0 GiB), sobre un repo de 9,4 GB (8,8 GiB de pesos consolidados mas el Brain Pack de 33,86 MiB).
- GPU recomendadas: cualquier GPU con 12–16 GB de VRAM para BF16 (RTX 4080, RTX 4090, L4, A10G). No se documentan requisitos para A100 u H100, pero encajaran por capacidad.
- Cabe en GPU de consumo: si, en las de 12–16 GB en BF16, segun la propia model card.
- Opciones de despliegue: `transformers >= 5.x` con `trust_remote_code=True` (necesario para que se injerte el Brain Pack). Advertencia importante: motores que ignoran `auto_map` o usan `trust_remote_code=False`, como vLLM o SGLang, cargaran solo los pesos BF16 congelados sin memoria episodica ni ramas condicionales.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Memoria / aprendizaje continuo | Licencia | Notas |
|---|---|---|---|---|---|
| Adhara3-EM-4B-Qwen3.5 | 4,66B (backbone congelado) + 9,84M Brain Pack | no disponible | Si (2.048 ranuras, Brain Pack de 33,86 MiB) | Apache-2.0 | Deriva de Qwen3.5-4B, multimodal con vision encoder de 24 capas |
| Qwen/Qwen3.5-4B | ~4B | no disponible | No | Apache-2.0 (segun model card del derivado) | Base congelada; sin memoria episodica ni ramas condicionales |
| hoilai-ltd/Adhara3-EM-35B-A3B-Qwen4 | 35B (A3B, MoE) | no disponible | Si (Brain Pack de 22,1 MiB) | Apache-2.0 | Hermano de 35B de la misma casa, fuera del rango de consumo |

## Limitaciones y advertencias
- Solo se declaran los idiomas chino e ingles; el castellano no aparece como idioma soportado.
- Riesgo de alucinacion: existe mecanismo de abstick ("Null sink") para consultas sin recuerdo, pero la documentacion no reporta metricas publicas de fidelidad ni de alucinacion mas alla de la auditoria mencionada.
- Sesgos: no se documentan; al heredar el backbone de Qwen3.5-4B, sufrira los sesgos del modelo base.
- Licencia Apache-2.0, permisiva para uso comercial, pero el runtime requiere `trust_remote_code=True`, lo que implica ejecutar codigo remoto del autor.
- Caveat importante en produccion: vLLM y SGLang, por defecto, no cargan el Brain Pack y el comportamiento cambia sustancialmente respecto al modelo evaluado.
- La longitud de contexto no se ha publicado en la informacion disponible.
- Repo recien creado (0 descargas y 0 likes al consultar), con validacion externa limitada.

## Enlaces
- Hugging Face del modelo: https://huggingface.co/hoilai-ltd/Adhara3-EM-4B-Qwen3.5
- Repo de Brain Pack companion: https://huggingface.co/hoilai-ltd/Adhara3-EM-4B-Qwen3.5-BrainPack
- Hermano 35B: https://huggingface.co/hoilai-ltd/Adhara3-EM-35B-A3B-Qwen4
- Codigo fuente: https://github.com/umr-xiaomai/Adhara
- Espejo en ModelScope: https://modelscope.cn/models/Hoilai/Adhara3-EM-4B-Qwen3.5
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Paper citado en la model card (sin URL directa): *Adhara-EM: A Plug-in Continual Brain Pack for Frozen Large Language Models* (HoiLai & StarLife AI Technical Report, 2026)
- Script de ejemplo incluido en el repo: `examples/quickstart_memory.py`
