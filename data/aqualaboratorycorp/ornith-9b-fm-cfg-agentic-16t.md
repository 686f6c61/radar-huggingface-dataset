# AquaLaboratoryCorp/ornith-9b-fm-cfg-agentic-16t

## Resumen

Ornith-9b-fm-cfg-agentic-16t es un repositorio publicado por AquaLaboratoryCorp que contiene codigo para inicializar y reentrenar por completo una variante hibrida de tipo Flow Matching (Rectified Flow) construida sobre los pesos de `ornith-ai/Ornith-1.5-9B`, un modelo de arquitectura Qwen3.5 de 9.000 millones de parametros y 32 capas. La propuesta tecnica sustituye la cabeza autorregresiva clasica por un denoiser de velocidad (`flow_velocity`) que opera en el espacio latente de un autoencoder CALM congelado (`K=4`, `d=128`) siguiendo la trayectoria lineal `x_t = (1-t)x_0 + t x_1` con `t` en `[0.001, 0.999]`, muestreo Logit-Normal(0, 1) y un solucionador ODE RK2 de Heun.

El interés del repositorio es experimental: documenta un hibrido entre capas recurrentes lineales (`GatedDeltaNet`, 24 bloques) y capas de atencion con compuerta (`GatedAttention`, 8 bloques) dentro de un esquema de Flow Matching, algo poco habitual frente a los transformers autorregresivos convencionales. No obstante, la ficha publica en Hugging Face no aporta pesos finales, licencia, idiomas, pipeline ni resultados de evaluacion, por lo que debe tratarse como material de investigacion reproducible y no como un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrido Qwen3.5 con 32 capas: 24 x `GatedDeltaNet` + 8 x `GatedAttention`; denoiser Rectified Flow (`flow_velocity`) sobre latente CALM |
| Parametros totales | 9B (perfil `9b`, segun `ornith-ai/Ornith-1.5-9B`) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (cargador con mmap sobre `ornith-ai/Ornith-1.5-9B`); conversion de `RMSNormGated` |

Dimensiones adicionales declaradas: `hidden_size=4096`, `intermediate_size=12288`, latente CALM con `K=4` y `d=128`.

## Arquitectura y entrenamiento

El modelo se apoya en los pesos de `ornith-ai/Ornith-1.5-9B` (familia Qwen3.5) y anade un modulo de Rectified Flow / Flow Matching implementado en `hybrid.py`. El denoiser predice la velocidad del flujo en un espacio latente generado por un autoencoder CALM congelado (`K=4`, `d=128`), entrenado el proceso con una trayectoria lineal entre `x_0` y `x_1`, un muestreo de `t` Logit-Normal(0, 1) acotado en `[0.001, 0.999]` y un integrador ODE RK2 (`heun`), con alternativa `euler` para evaluacion.

El entrenamiento se gestiona via `train_hybrid.py` con esquema `schema=6` y `PackedCache`, soportando inicializacion (`count`), sondeo (`probe`), entrenamiento y validacion (`train`/`validate`), muestreo (`sample`) y evaluacion ODE. Existe soporte opcional de destilacion de conocimiento con `--kd > 0`, recogiendo estados ocultos de un profesor NemoChonk mediante `kd_teacher.py`, y codificacion de imagenes a traves de `distill.py`. El cargador `ornith_init.py` valida los tensores originales y convierte `RMSNormGated`. No se informa del numero de tokens de entrenamiento ni de la composicion del dataset en la informacion disponible.

## Capacidades

- Generacion de texto mediante muestreo de tipo flow matching (ODE `heun` o `euler`) en el espacio latente CALM.
- Razonamiento multi-paso orientado a agentes, segun el sufijo `agentic` del nombre del repositorio (sin documentacion detallada en la model card).
- Entrenamiento reproducible de la cabeza Rectified Flow desde cero, con utilidades de inicializacion y validacion de configuracion.
- Soporte experimental de destilacion de conocimiento desde un modelo profesor (`NemoChonk`).
- Codificacion de imagenes al espacio latente CALM (modulo `distill.py`).
- Capacidad multilingue: no disponible.
- Tool calling / function calling: no documentado.
- Vision, audio o modo de razonamiento explicito: no documentado.

## Casos de uso

- Investigacion en modelos generativos no autorregresivos: el repositorio permite reproducir el entrenamiento de un denoiser Rectified Flow sobre un transformer hibrido de 9B, comparando `heun` frente a `euler` en el banco de evaluacion incluido.
- Estudio de hibridos recurrentes y atencion: la combinacion 24 `GatedDeltaNet` + 8 `GatedAttention` sirve para medir el efecto de cambiar la proporcion de capas lineales sobre calidad y coste de inferencia en tareas de lenguaje.
- Experimentos de destilacion con profesor: con `kd_teacher.py` y `--kd > 0` se pueden evaluar tecnicas de Knowledge Distillation sobre una cabeza de flow matching, recogiendo estados ocultos de NemoChonk.
- Prototipado de agentes en investigacion: el perfil `agentic` del checkpoint base apunta a experimentos de razonamiento multi-paso, siempre que el equipo valide autonomamente calidad y alineacion antes de cualquier uso real.
- Docencia y formacion tecnica: el notebook autonomo `hybrid_notebook.py` y los comandos `bootstrap_hybrid.py --fla`, `count --profile 9b` y `unittest -v test_hybrid` facilitan demostraciones reproducibles de Flow Matching en un modelo de 9B.
- Investigacion multimodal incipiente: `distill.py` incluye la codificacion de imagenes con el autoencoder CALM, util para explorar extensiones de generacion conjunta texto-imagen en el mismo espacio latente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Como referencia general para un transformer de 9B, se necesitarian aproximadamente 18 GB en FP16/BF16, unos 10 GB en cuantizacion de 8 bits y unos 6 GB en 4 bits; la model card no confirma estas cifras, y la cabeza de flow matching anade trabajo adicional de muestreo ODE en latente CALM.
- GPU recomendadas: no disponible. La model card no declara minimos ni marcas concretas.
- Encaje en GPU de consumo: no disponible.
- Opciones de despliegue: no disponible. El repo propone ejecucion via script Python (`bootstrap_hybrid.py`, `train_hybrid.py`, `sample`) y un notebook en Molab, sin integracion documentada con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Paradigma | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `AquaLaboratoryCorp/ornith-9b-fm-cfg-agentic-16t` | 9B | no disponible | Hibrido GatedDeltaNet+GatedAttention + Rectified Flow | no disponible | Repo en Hugging Face, pesos finales no publicados |
| `ornith-ai/Ornith-1.5-9B` | 9B | no disponible | Qwen3.5 autorregresivo | no disponible | Checkpoint base referenciado en la model card |
| `cccczshao/CALM-Autoencoder` | no disponible | no disponible | Autoencoder latente (K=4, d=128) | no disponible | Repositorio en Hugging Face referenciado |

No se dispone de mas modelos comparables documentados en la informacion proporcionada.

## Limitaciones y advertencias

- Estado experimental: el repositorio contiene codigo de entrenamiento e inicializacion, no un modelo con pesos y pipeline listos para usar.
- Licencia no declarada en la ficha de Hugging Face: no puede asumirse uso comercial ni redistribucion; conviene consultar tambien la licencia de `ornith-ai/Ornith-1.5-9B` y del autoencoder CALM.
- Ausencia total de evaluaciones: sin benchmarks, sin metricas de calidad ni de alucinacion, cualquier despliegue en produccion requiere una validacion propia.
- Idiomas no declarados: no se puede asumir cobertura multilingue ni rendimiento en castellano.
- Longitud de contexto no documentada: no debe planificarse su uso en conversaciones largas sin medir previamente la ventana efectiva.
- Documentacion mayoritariamente en ruso y con cambios de nombre inconsistente (Ornith-1.5-9B frente a `ornith-9b-fm-cfg-agentic-16t`), lo que complica la trazabilidad de versiones.
- Dependencia de componentes externos (pesos base, autoencoder CALM, profesor NemoChonk) cuyas licencias y estabilidad no se especifican.

## Enlaces

- Hugging Face: https://huggingface.co/AquaLaboratoryCorp/ornith-9b-fm-cfg-agentic-16t
- Checkpoint base Ornith-1.5-9B: https://huggingface.co/ornith-ai/Ornith-1.5-9B
- Autoencoder CALM: https://huggingface.co/cccczshao/CALM-Autoencoder
- Archivos del repositorio citados en la model card: `hybrid.py`, `ornith_init.py`, `train_hybrid.py`, `distill.py`, `kd_teacher.py`, `test_hybrid.py`, `hybrid_notebook.py`, `HYBRID.md`
