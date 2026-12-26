# hoilai-ltd/Adhara3-EM-35B-A3B-Qwen4-BrainPack

## Resumen

Adhara3-EM-35B-A3B-Qwen4-BrainPack es un paquete de adaptadores de tipo "Brain Pack" de 22,1 MiB publicado por hoilai-ltd (Xi'an Hoilai Technology Co., Ltd.) que se acopla sobre el modelo base Qwen/Qwen4-35B-A3B-FP8. No es un modelo completo, sino un complemento que registra 6,56 millones de parametros de adaptador y anade memoria episodica y aprendizaje continuo al modelo congelado.

El paquete esta pensado para usuarios que ya tienen descargado localmente el checkpoint Qwen4-35B-A3B-FP8 (revision `96ea0a8503cae69ab63ba4710bce595e50d2998e`) y quieren incorporar la capa Adhara-EM sin volver a descargar los pesos completos. La integracion se realiza mediante los modulos del paquete `adhara_em` (config, memory, bifurcation y graft), bajo el esquema "V3.5-ACL B42" y con una arquitectura de "residual bifurcation" aplicada sobre el transformer MoE del modelo base.

Su relevancia es metodologica mas que de rendimiento: demuestra un mecanismo de actualizacion ligero (update-only) sobre un MoE congelado de grandes dimensiones, con un consumo de almacenamiento minimo y despliegue rapido. El repositorio no incluye tablas de benchmarks propias y remite al repositorio principal para resultados y limitaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador de memoria episodica y aprendizaje continuo (residual bifurcation, V3.5-ACL B42) sobre MoE Qwen4-35B-A3B |
| Parametros totales | 6,56 M de parametros de adaptador registrados (el base, Qwen4-35B-A3B-FP8, es un MoE de 35B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el paquete se distribuye en `brain.pt` de 22,09 MiB; el base en FP8) |
| Idiomas soportados | zh, en |
| Licencia | Apache-2.0 |
| Formato de pesos | brain.pt (Update-Only) + config.json + paquete Python `adhara_em/` (no safetensors) |

## Arquitectura y entrenamiento

El mecanismo se describe como "residual bifurcation" integrada en el modelo base mediante un modulo de graft (`AdharaEMGraft`). El paquete anade 6,56 M de parametros de adaptador sobre un transformer MoE congelado, con una direccion de actualizacion de tipo "Update-Only", esto es, orientada a la incorporacion incremental de memoria episodica sin reentrenar el modelo de base. El runtime se compone de cuatro modulos Apache-2.0 (`config`, `memory`, `bifurcation`, `graft`) correspondientes al commit `b8d9aba` del repositorio `github.com/umr-xiaomai/Adhara`.

No se ha publicado informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO ni sobre la metodologia exacta de entrenamiento del adaptador. Tampoco hay datos sobre tasa de acierto, ablations o comparaciones controladas frente al base sin adaptador en esta ficha.

## Capacidades

- Generacion de texto sobre el modelo base Qwen4-35B-A3B-FP8, con sesgo hacia chino e ingles.
- Memoria episodica y aprendizaje continuo: registro de informacion entre sesiones mediante el adaptador Adhara-EM.
- Integracion como adaptador externo: permite cargar y descargar el Brain Pack sobre un checkpoint local sin reescribir los pesos del base.
- Compatibilidad con `transformers`, pipeline `text-generation`, y con endpoints compatibles (tag `endpoints_compatible`).
- Modulos separados de configuracion, memoria, bifurcacion y graft, lo que permite intervenir la memoria sin modificar el transformer.
- Tool calling, function calling, capacidades de agente, thinking mode, vision y audio: no disponibles en la informacion.

## Casos de uso

- Memoria persistente en asistentes conversacionales: el adaptador registra estados de conversacion y permite que el modelo recupere informacion de turnos anteriores sin reentrenar el base, apropiado porque el coste de almacenamiento es de 22,1 MiB por instancia.
- Investigacion en aprendizaje continuo: permite experimentar con actualizaciones incrementales de un MoE de 35B sin recomputar el modelo completo, reduciendo el ciclo de iteracion.
- Despliegue con pesos locales: usuarios con Qwen4-35B-A3B-FP8 ya descargado pueden incorporar Adhara-EM mediante un script de arranque (`examples/attach_to_local_qwen4.py`) en lugar de descargar un checkpoint nuevo.
- Personalizacion por dominio con huella minima: el Brain Pack ocupa 22,1 MiB, de modo que es viable mantener varias instancias por caso de uso o por cliente sin multiplicar el almacenamiento.
- Entorno de laboratorio para estudiar residual bifurcation: los modulos `bifurcation` y `graft` permiten inspeccionar el impacto de cada capa de adaptacion sobre el modelo congelado.
- Evaluacion de pipelines en `transformers`: la interfaz `AdharaEMGraft`, `EMConfig`, `load_hf_base` y `load_brain_pack` permite montar el adaptador sobre un pipeline existente con cambios minimos en el codigo de inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio remite al repositorio principal (hoilai-ltd/Adhara3-EM-35B-A3B-Qwen4) para tablas de benchmark, limitaciones y citacion.

## Requisitos de hardware

- VRAM del adaptador: 22,1 MiB adicionales sobre el modelo base; el requisito dominante es el de Qwen4-35B-A3B-FP8 en precision FP8 (aproximadamente decenas de GB dependiendo de cuantizacion y de la configuracion del servidor).
- El ejemplo de quickstart usa `load_hf_base(cfg, max_gpu_gb=36, max_cpu_gb=80)`, lo que indica que el autor contempla un presupuesto de hasta 36 GB de GPU y 80 GB de CPU.
- GPU recomendadas: no disponible; con 36 GB de GPU encajan modelos de la clase A40, L40S, A100 40GB o dos RTX 4090 en reparto.
- Consumer GPU: no disponible. El adaptador en si cabe en cualquier GPU, pero el base FP8 de 35B no entra en una consumer GPU de 24 GB sin cuantizacion adicional.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` y el paquete `adhara_em`; el tag `endpoints_compatible` sugiere compatibilidad con endpoints gestionados. No hay informacion sobre soporte en vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tamano | Contexto | Rendimiento | Licencia | Notas |
|---|---|---|---|---|---|
| Adhara3-EM-35B-A3B-Qwen4-BrainPack | 6,56 M de adaptador sobre MoE de 35B | no disponible | no disponible | Apache-2.0 | Brain Pack, requiere base local |
| Adhara3-EM-35B-A3B-Qwen4 | Modelo completo con adaptador montado | no disponible | no disponible | Apache-2.0 | Version turnkey del mismo autor |
| Qwen/Qwen4-35B-A3B-FP8 | MoE de 35B en FP8 | no disponible | no disponible | Apache-2.0 | Base sin memoria episodica |
| LoRA + vLLM (enfoque generico) | 1 a 200 M de adaptadores | depende del base | depende del base | Apache-2.0 | Alternativa estandar al esquema Adhara-EM |

## Limitaciones y advertencias

- No es un modelo autonomo: requiere Qwen4-35B-A3B-FP8 en una revision concreta (`96ea0a8503cae69ab63ba4710bce595e50d2998e`); otras revisiones pueden no ser compatibles.
- Idiomas limitados a chino e ingles; sin datos sobre calidad en castellano.
- No hay tabla de benchmarks ni evaluacion publica de alucinacion en esta ficha; la efectividad del adaptador depende del repositorio principal.
- El adaptador es "Update-Only"; no esta documentado si soporta olvido selectivo, correccion ni reversion de memoria.
- Riesgo de contaminacion de memoria entre sesiones si se reutiliza el mismo `brain.pt` para usuarios distintos; conviene aislar una instancia por consumidor.
- Sesgos: no disponibles.
- Para uso comercial, la licencia es Apache-2.0, pero el uso de Qwen4-35B-A3B-FP8 debe cumplir tambien la licencia y los terminos del modelo base (Alibaba Qwen Team).
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y un tamano de repo reportado de 0,0 GB pese a los 22,09 MiB del archivo `brain.pt`; verificar integridad con el SHA-256 indicado (`82798643bcc8d835113b6e8aac9b64b3785e1f224cd85d73ef62d996c1692e85`).
- Requiere ejecutar codigo remoto (`adhara_em`) mediante `trust_remote_code=True`; conviene auditar el paquete antes de usar en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/hoilai-ltd/Adhara3-EM-35B-A3B-Qwen4-BrainPack
- Modelo principal con auto-mount: https://huggingface.co/hoilai-ltd/Adhara3-EM-35B-A3B-Qwen4
- Mirror en ModelScope: https://modelscope.cn/models/Hoilai/Adhara3-EM-35B-A3B-Qwen4-BrainPack
- Repositorio de codigo: https://github.com/umr-xiaomai/Adhara (commit `b8d9aba`, Apache-2.0)
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
