# hoilai-ltd/Adhara3-EM-4B-Qwen3.5-BrainPack

## Resumen
Adhara3-EM-4B-Qwen3.5-BrainPack es un paquete ligero de memoria episodica ("Brain Pack") y un adaptador LoRA de identidad de etapa 1, distribuidos por hoilai-ltd (HoiLai / StarLife AI) como complemento del modelo base Qwen/Qwen3.5-4B. No es un modelo completo: el repositorio ocupa unos 0.1 GB e incluye un fichero `brain.pt` de 33,86 MiB (35.505.033 bytes) con 9,84 millones de parametros registrados, la configuracion `EMConfig`, el script deterministico `merge4.py` y el paquete de ejecucion `adhara_em`.

Su proposito es anadir a Qwen3.5-4B una capa de memoria episodica continua y un mecanismo de "residual bifurcation" sin reentrenar el modelo base. Esta pensado para usuarios que ya dispongan localmente de Qwen/Qwen3.5-4B (revision `851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a`) y quieran reproducir el modelo completo Adhara3-EM-4B-Qwen3.5 en pocos minutos.

Es relevante ahora por su enfoque de actualizacion continua (continual learning) con huella de disco minima (33,86 MiB frente a los ~8 GB en BF16 de un modelo de 4B) y porque se publica con licencia Apache-2.0, aunque su adopcion en el momento de la ficha es nula (0 descargas, 0 likes).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo base transformer Qwen/Qwen3.5-4B (denso) + adaptador Brain Pack con memoria episodica ("residual bifurcation") |
| Parametros totales | No disponible para el modelo completo; el Brain Pack registra 9,84M parametros |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada de Qwen3.5-4B, no especificada en la informacion disponible) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | zh, en |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador LoRA) + brain.pt (Brain Pack) + script de fusion BF16 |

## Arquitectura y entrenamiento
El sistema consta de un modelo base Qwen/Qwen3.5-4B (Alibaba Qwen Team, Apache-2.0) sobre el que se aplica un adaptador LoRA de identidad de etapa 1 (`lora_identity/`, 81,0 MiB en `adapter_model.safetensors`) que se fusiona de forma determinista en CPU en unos 95 segundos mediante `merge4.py`, con verificacion SHA-256 y sin modificar los 297 tensores de la torre visual (preservados bit a bit). Sobre ese base fusionado se "engancha" el Brain Pack (`brain.pt`, V4.3 `release_brain`, entrenado con `Q0_s42` y `lr=1e-4`).

El Brain Pack implementa una memoria episodica con `2.048` slots de los cuales `1.024` son escribibles, dimension `d_k = 512` y una configuracion hibrida de `K_cand = 16` y `alpha = 0.25`. El paquete `adhara_em/` (commit `231a4db`) contiene los modulos `config`, `memory`, `bifurcation`, `graft` y `backbones`. El autor aplica el termino "residual bifurcation" y "brain-pack" en las etiquetas; no se proporcionan detalles sobre el dataset de entrenamiento, numero de tokens, composicion ni si hubo RLHF o DPO.

## Capacidades
- Generacion de texto en chino e ingles, heredada de Qwen/Qwen3.5-4B.
- Memoria episodica persistente con 1.024 slots escribibles y 2.048 totales, para retener informacion entre turnos o sesiones.
- Actualizacion continua (continual learning) sin reentrenar el modelo base completo.
- Compatibilidad con `transformers` y con la API de `from_pretrained` (etiquetado como `endpoints_compatible`).
- Capacidad multimodal heredada del base (se menciona explicitamente una "torre visual" preservada bit a bit), aunque la model card no detalla la interfaz.
- No se declara soporte explicito de tool calling, agentes o modo de razonamiento.

## Casos de uso
- Memoria conversacional a largo plazo: el modelo puede registrar informacion del usuario en los slots escribibles del Brain Pack y recuperarla en sesiones posteriores, sin necesidad de reentrenar el modelo base.
- Asistentes personales con contexto acumulado: la memoria episodica permite recordar preferencias, historial o decisiones pasadas aprovechando los 2.048 slots frente a un simple ventana de contexto limitada.
- Actualizacion de conocimiento en dominios concretos: el Brain Pack puede actualizarse con nuevos contenidos sin tocar los pesos de Qwen3.5-4B, reduciendo el coste operativo frente a un fine-tuning completo de un modelo de 4B.
- Despliegue en entornos con recursos limitados: como el Brain Pack ocupa solo 33,86 MiB, puede enviarse o versionarse como una unidad discreta sobre el modelo base ya desplegado en produccion.
- Reproduccion reproducible de un modelo completo: investigadores que ya tienen Qwen3.5-4B pueden reconstruir Adhara3-EM-4B-Qwen3.5 desde cero con `merge4.py` (95 segundos en CPU, SHA-256 verificado) para auditoria o experimentos.
- Investigacion en continual learning y memoria episodica: el paquete `adhara_em/` (Apache-2.0) expone los modulos `memory` y `bifurcation` para experimentar con componentes de memoria sobre otros backbones.
- Evaluacion comparativa de memoria sobre modelos de 4B: al ser un adaptador ligero, se puede aplicar a un base fijo para aislar el efecto de la memoria episodica.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card remite al repositorio principal `hoilai-ltd/Adhara3-EM-4B-Qwen3.5` para tablas de benchmark completas y citation.

## Requisitos de hardware
- VRAM para inferencia del modelo base Qwen3.5-4B: no especificada; aproximadamente 8-9 GB en BF16 y 4-5 GB en cuantizacion de 4 bits (estimacion orientativa no publicada en la ficha).
- El Brain Pack ocupa 33,86 MiB en disco y registra 9,84M parametros, por lo que ninguno de los dos componentes del adaptador domina el consumo de memoria.
- Fusion de la etapa 1: se ejecuta en CPU en unos 95 segundos, sin necesidad de GPU.
- GPU recomendadas: no disponible en la informacion aportada.
- Cabe en GPU de consumo? No disponible explicitamente; el base Qwen3.5-4B en cuantizaciones bajas seria viable en tarjetas de 8-12 GB (estimacion, no confirmada por el autor).
- Despliegue: el autor proporciona ejemplos con `transformers` y el script `examples/attach_to_local_qwen35.py`. No se menciona soporte verificado con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Notas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Adhara3-EM-4B-Qwen3.5-BrainPack (este) | Base 4B + 9,84M adaptador | No disponible | Adaptador de memoria episodica y continual learning | Apache-2.0 | Hugging Face y ModelScope |
| hoilai-ltd/Adhara3-EM-4B-Qwen3.5 | 4B completo | No disponible | Version turnkey con auto-montaje `trust_remote_code=True` | Apache-2.0 | Hugging Face |
| Qwen/Qwen3.5-4B | 4B | No disponible en esta ficha | Modelo base del proyecto, sin memoria episodica | Apache-2.0 | Hugging Face |
| Modelos comparables de memoria episodica en 4B | No disponible | No disponible | No identificados en la informacion aportada | No disponible | No disponible |

## Limitaciones y advertencias
- Requiere descargar por separado Qwen/Qwen3.5-4B (revision exacta `851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a`) y ejecutar `merge4.py`; no es un modelo autonomo.
- Solo declara idiomas zh y en; el rendimiento en castellano o en otros idiomas no se documenta.
- La calidad de la memoria episodica depende del mecanismo de recuperacion por similitud en `d_k = 512` con `K_cand = 16`; no hay evaluacion publica de tasa de olvido, precision de recuperacion ni riesgo de contaminacion entre slots.
- Riesgo de alucinacion heredado del modelo base Qwen3.5-4B; no se documentan mitigaciones especificas.
- No se hace referencia a filtrado de sesgos ni a evaluacion de seguridad por parte del autor.
- Aunque la licencia es Apache-2.0, la model card remite al repositorio principal para las limitaciones detalladas; conviene revisarlas antes de uso en produccion.
- En el momento de esta ficha el repositorio no registra descargas ni likes y fue publicado en diciembre de 2026, por lo que el ecosistema de terceros y el soporte de herramientas (vLLM, llama.cpp, Ollama) no estan verificados.
- El modelo etiqueta `endpoints_compatible`, pero no se documenta si la fusion BF16 y el enganche del Brain Pack son compatibles con despliegues tipicos sin `trust_remote_code`.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/hoilai-ltd/Adhara3-EM-4B-Qwen3.5-BrainPack
- Modelo completo (turnkey): https://huggingface.co/hoilai-ltd/Adhara3-EM-4B-Qwen3.5
- Mirror en ModelScope: https://modelscope.cn/models/Hoilai/Adhara3-EM-4B-Qwen3.5-BrainPack
- Codigo en GitHub: https://github.com/umr-xiaomai/Adhara
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
