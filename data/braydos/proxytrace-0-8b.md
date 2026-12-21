# braydos/ProxyTrace-0.8B

## Resumen

ProxyTrace-0.8B es un modelo de lenguaje de 0,8B parametros publicado por el usuario braydos en Hugging Face, presentado como parte de una plataforma de investigacion reproducible para la deteccion pasiva de trafico Xray VLESS + REALITY + XTLS Vision y para medir hasta que punto un modelo de lenguaje pequeno puede emplearse como clasificador calibrado de "System 1" (una sola pasada forward). El modelo se obtiene mediante fine-tuning de Qwen3.5-0.8B y se integra en un pipeline que incluye captura de trafico en laboratorio, extraccion de caracteristicas sin descifrado, entrenamiento de baselines clasicos y neuronales, calibracion de confianza y evaluacion con metricas conscientes de la tasa base.

El proyecto aborda un problema concreto: REALITY hace que una conexion proxy se parezca a TLS 1.3 legitimo hacia un sitio real, de modo que las reglas DPI clasicas basadas en valores magicos o handshakes conocidos no tienen nada que comparar. La pregunta de investigacion no es si existe una firma de REALITY, sino que propiedades observables del flujo (forma del handshake TLS, secuencias de tamano y temporizacion de paquetes, estructura de rafagas, comportamiento a nivel de conexion) portan informacion sobre si el flujo es un tunel proxificado, y como de bien calibrado puede estar un clasificador ligero cuando el trafico HTTPS legitimo es deliberadamente similar.

El modelo es relevante ahora como caso de estudio de clasificadores ligeros calibrados con abstencion en tareas de analisis de trafico, y por su enfasis en evaluacion cruzada (cross-session, cross-workload, cross-fingerprint y cross-version) y en metricas de tasa base. El estado del proyecto es "investigacion activa" con resultados preliminares y explicitamente etiquetados como tales; el autor declara que no es un sistema de censura en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (fine-tuning de Qwen3.5-0.8B); detalles de capas y atencion no disponibles |
| Parametros totales | 0,8B (segun el nombre del modelo y la model card) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible (la model card no especifica licencia del modelo; el componente AnyJev vendorizado mantiene Apache-2.0) |
| Formato de pesos | no disponible (el repo aparece con tamano 0,0 GB y no se listan artefactos de pesos) |

## Arquitectura y entrenamiento

La model card indica que el modelo parte de Qwen3.5-0.8B y se somete a fine-tuning como clasificador "System 1": una unica pasada forward que produce una probabilidad calibrada con opcion de abstencion. El pipeline de entrenamiento descrito incluye baselines clasicos (gradient boosting) y neuronales (CNN), y el modelo se evalua frente a ellos "a igual latencia". No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon RLHF, DPO u otras tecnicas de alineamiento.

Las innovaciones tecnicas destacadas por el proyecto son de proceso mas que de arquitectura del modelo: extraccion de caracteristicas pasivas que no requieren descifrado (forma del handshake TLS, secuencias de tamano y temporizacion, estructura de rafagas, comportamiento de conexion) con eliminacion de identidad de destino, direcciones IP, puertos y artefactos de laboratorio; calibracion de confianza; abstencion; y evaluacion con metricas conscientes de la tasa base. El laboratorio se describe como una LAN autorizada de 1 GbE con un servidor Xray REALITY en un equipo x86_64 y un cliente Xray en un Raspberry Pi 5 dentro de un network namespace aislado, con `tc netem` para introducir latencia, jitter y perdida controlados.

## Capacidades

- Clasificacion binaria de flujos de red: distingue trafico REALITY/VLESS/XTLS Vision de trafico TLS legitimo emparejado, a partir de caracteristicas pasivas.
- Clasificacion en una sola pasada forward ("System 1") con probabilidad calibrada y mecanismo de abstencion.
- Extraccion y uso de caracteristicas de red: forma del handshake TLS, secuencias de tamano y temporizacion de paquetes, estructura de rafagas y comportamiento a nivel de conexion.
- Evaluacion bajo condiciones degradadas: jitter, perdida y variacion de carga.
- Analisis de supresion de firma: el proyecto investiga si el padding y la ruta de copia directa de XTLS Vision suprimen la firma de rafagas de TLS anidado reportada en proxies TLS-in-TLS anteriores.
- Capacidades generales de generacion de texto, razonamiento, codigo o matematicas: no disponibles en la informacion proporcionada; el modelo se presenta como clasificador, no como asistente general.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible; el diseno es de una sola pasada.
- Capacidades multilingues: no disponibles.
- Capacidades especiales: calibracion de confianza y abstencion; evaluacion cross-session, cross-workload, cross-fingerprint y cross-version.

## Casos de uso

- Deteccion pasiva de tuneles proxificados en redes autorizadas: el modelo clasifica flujos a partir de metadatos no cifrados (forma del handshake, tamanos, temporizacion) sin descifrar el payload, lo que permite monitorizar una LAN propia o un entorno de laboratorio sin acceso a claves.
- Investigacion academica en analisis de trafico cifrado: sirve como baseline reproducible de clasificador neuronal ligero frente a gradient boosting y CNN a igual latencia, con metricas conscientes de la tasa base.
- Evaluacion de robustez de clasificadores: el pipeline permite medir la degradacion bajo jitter, perdida y variacion de carga, y en evaluacion cruzada entre sesiones, cargas de trabajo, huellas y versiones de Xray/uTLS.
- Estudio de la eficacia del padding de XTLS Vision: el modelo se usa para comprobar si la ruta de copia directa y el padding suprimen la firma de rafagas de TLS anidado, comparando contra trafico TLS legitimo emparejado.
- Calibracion y abstencion en sistemas de decision: el modelo puede operar como componente de bajo coste que solo emite decision cuando su probabilidad calibrada supera un umbral, derivando el resto a analisis humano o a un clasificador mas costoso.
- Validacion de pipelines de captura y extraccion de flujos: el proyecto incluye comandos de extraccion desde pcaps (`proxytrace extract`) y evaluacion (`training/evaluate.py`) que permiten reproducir experimentos y auditar resultados con hashes y artefactos saneados.
- Docencia y formacion en seguridad de redes: el laboratorio descrito (LAN aislada, netns, `tc netem`) sirve como entorno controlado para ensenar medicion pasiva de trafico y evaluacion de modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks numericos en la informacion disponible. La model card remite a `docs/RESULTS.md` y a `docs/FINDINGS.md` para los resultados medidos, pero no incluye cifras en el texto proporcionado. El proyecto menciona comparaciones planificadas frente a baselines de gradient boosting y CNN a igual latencia, asi como evaluacion cross-session, cross-workload, cross-fingerprint y cross-version, sin valores publicados en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia general para un modelo de 0,8B, la inferencia en fp16 requeriria del orden de 1,6-2 GB de pesos mas overhead de contexto y activaciones; en cuantizacion de 8 bits o 4 bits seria inferior, pero el proyecto no publica cifras ni formatos de cuantizacion.
- GPU recomendadas: no disponible. El proyecto no especifica GPU para inferencia; el laboratorio descrito usa un equipo x86_64 como servidor Xray y un Raspberry Pi 5 como cliente, no como plataformas de inferencia del modelo.
- Compatibilidad con GPU de consumo: no disponible; por tamano (0,8B) seria plausible en GPU de consumo, pero no hay datos publicados que lo confirmen.
- Opciones de despliegue: no disponible. El proyecto menciona un pipeline Python (`proxytrace`, `training/train_baselines.py`, `training/evaluate.py`) y benchmarks de latencia y throughput en `benchmarks/`, pero no detalla servidores de inferencia como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles; el proyecto afirma comparar el modelo con baselines "a igual latencia", pero no publica los valores en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ProxyTrace-0.8B (braydos) | 0,8B | no disponible | Clasificacion pasiva de trafico REALITY/VLESS/XTLS Vision | no disponible | Hugging Face (repo con 0 descargas y 0 likes en la informacion disponible) |
| Qwen3.5-0.8B (modelo base) | 0,8B | no disponible | Modelo de lenguaje general | no disponible en la informacion proporcionada | Hugging Face |
| Baselines gradient boosting / CNN del proyecto | no disponible | no aplica | Clasificacion de trafico | no disponible | Incluidos en el repositorio del proyecto |
| AnyJev (v0.3.0, vendorizado) | no disponible | no disponible | Proyecto de referencia separado | Apache-2.0 | Vendorizado en `AnyJev/` en el commit `35311c5` |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada; la comparativa se limita a categoria, licencia y disponibilidad.

## Limitaciones y advertencias

- Estado de investigacion activa: los resultados son preliminares y estan etiquetados como tales; no es un sistema de censura en produccion.
- El autor declara explicitamente que no afirma deteccion perfecta ni invariante al protocolo de REALITY.
- No se afirma que un modelo entrenado con una version de Xray/uTLS generalice a versiones futuras sin revalidacion.
- El clasificador pasivo no usa descifrado de payload, acceso a claves, compromiso de endpoints ni explotacion activa.
- No se entrena con trafico de usuarios no relacionados (la model card se corta en ese punto en la informacion disponible).
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no disponible; el modelo se presenta como clasificador, no como generador conversacional, pero no hay evaluacion publicada de fiabilidad.
- Limitaciones de contexto o idioma: no disponibles.
- Restricciones de licencia para uso comercial: la licencia del modelo no esta indicada en la informacion disponible; el componente AnyJev vendorizado mantiene Apache-2.0 y es un proyecto separado cuyos resultados no son los del proyecto ProxyTrace. Antes de cualquier uso comercial debe verificarse la licencia del modelo y del codigo.
- Caveats para produccion: el proyecto exige leer `SECURITY.md` y `docs/THREAT_MODEL.md` antes de usar codigo; el proxy del laboratorio esta ligado solo a la LAN y nunca expuesto a Internet; el repo aparece con tamano 0,0 GB y sin pesos publicados en la informacion disponible, por lo que la disponibilidad real de artefactos debe verificarse.
- Dependencia de condiciones de laboratorio: la extraccion elimina identidad de destino, IPs, puertos y artefactos de laboratorio, pero el rendimiento bajo trafico real de produccion no esta cuantificado en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/braydos/ProxyTrace-0.8B
- Pagina del proyecto (Space): https://huggingface.co/spaces/braydos/proxytrace
- Resultados medidos: `docs/RESULTS.md` (referenciado en la model card, sin URL directa en la informacion disponible)
- Model card del proyecto: `docs/MODEL_CARD.md` (referenciado en la model card)
- Articulo de investigacion: `docs/RESEARCH_PAPER.md` (referenciado en la model card)
- Modelo de amenazas: `docs/THREAT_MODEL.md` (referenciado en la model card)
- Seguridad: `SECURITY.md` (referenciado en la model card)
- Plan de entrenamiento: `docs/TRAINING_PLAN.md` (referenciado en la model card)
- Configuracion del laboratorio: `docs/LAB_SETUP.md` (referenciado en la model card)
- Registro de hallazgos: `docs/FINDINGS.md` (referenciado en la model card)
- Lista de tareas: `TODO.md` (referenciado en la model card)
- AnyJev (proyecto de referencia vendorizado, Apache-2.0, commit `35311c5`, v0.3.0): sin URL directa en la informacion disponible
