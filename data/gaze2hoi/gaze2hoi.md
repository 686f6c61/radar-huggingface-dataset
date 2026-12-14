# gaze2hoi/Gaze2HOI

## Resumen

Gaze2HOI es un sistema de investigacion para la prediccion de interacciones mano-objeto en vision egocentrica, presentado en el paper "Gaze2HOI: Gaze-Aware Intention Disambiguation for Egocentric Hand-Object Interaction Forecasting" (arXiv:2610.27877). No se trata de un modelo de lenguaje al uso, sino de un paquete de checkpoints de inferencia compuesto por tres componentes: un adaptador de intencion (LoRA sobre el modelo vision-lenguaje Qwen3-VL-8B-Instruct, con un modulo de modulacion de mirada TGSM), un modulo de anclaje de contacto (acg.pt) y un generador de movimiento basado en difusion (motion.pt).

El problema que aborda es la desambiguacion de intenciones en primera persona: a partir de observaciones RGB y senal de mirada, el sistema predice intenciones estructuradas, las ancla en geometria de contacto y genera movimiento acoplado de mano y objeto. Para el pipeline completo se requieren ademas estados 3D observados de mano y objeto y geometria de escena, por lo que no es un sistema de reconstruccion a partir solo de video crudo.

Es relevante para investigadores en vision egocentrica, robonica de asistencia y modelado de intencion humana. El repositorio (0,4 GB) contiene unicamente tensores de inferencia y configuracion de arquitectura, sin pesos del modelo base, estados de optimizador ni ficheros MANO, que se obtienen por separado. El modelo base Qwen3-VL-8B-Instruct se carga de forma independiente desde su repositorio de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline hibrido: VLM Qwen3-VL-8B-Instruct con adaptador LoRA y modulo TGSM de modulacion de mirada; campos de contacto anticipatorio (acg.pt); difusion EMA para generacion de movimiento (motion.pt) |
| Parametros totales | no disponible (el paquete contiene solo adaptadores y modulos; el modelo base Qwen3-VL-8B-Instruct tiene 8B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los pesos del modelo base se distribuyen en BF16, ~16,3 GiB) |
| Idiomas soportados | en |
| Licencia | gaze2hoi-component-licenses (terminos por componente en LICENSE.md y NOTICE.md; no sustituye las licencias de terceros) |
| Formato de pesos | safetensors (adaptador de intencion), PyTorch state dicts (.pt para acg y motion), assets fijos en assets/ |

## Arquitectura y entrenamiento

El sistema se estructura en tres etapas encadenadas. Primero, un adaptador LoRA sobre Qwen3-VL-8B-Instruct, junto con el modulo TGSM (gaze modulation) aprendido, infiere intenciones estructuradas a partir de RGB y mirada. Segundo, el modulo acg.pt proporciona campos anticipatorios de contacto, soporte y colocacion que anclan la intencion en geometria de contacto. Tercero, motion.pt implementa un modelo de difusion con pesos EMA que genera movimiento acoplado de mano y objeto. La inferencia de contacto y movimiento se ejecuta despues de liberar el VLM de la memoria de dispositivo.

El VLM utiliza decodificacion greedy restringida. El muestreo de movimiento emplea por defecto 50 pasos DDIM, escala de guia 1,5, eta 0 y semilla base 999; los numeros de sorteo y perfiles de ruido por ejemplo se almacenan en el paquete de ejemplos. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se empleo RLHF o DPO. El adaptador incluye un modulo de mirada personalizado y debe cargarse mediante la implementacion liberada de Gaze2HOI.

## Capacidades

- Prediccion de intenciones estructuradas a partir de observaciones RGB egocentricas y senal de mirada.
- Anclaje de intenciones en geometria de contacto mediante campos anticipatorios de contacto, soporte y colocacion.
- Generacion de movimiento acoplado de mano y objeto mediante difusion.
- Desambiguacion de intencion guiada por mirada (modulo TGSM).
- Soporte de colocacion multi-GPU para el modelo base.
- Verificacion de reproducibilidad con semillas fijas y comprobacion de hashes SHA-256 via manifest.json.
- Capacidades generales de vision-lenguaje heredadas de Qwen3-VL-8B-Instruct (no detalladas en la informacion disponible).
- No soporta inferencia a partir solo de video crudo: requiere estados 3D observados de mano y objeto y geometria de escena.

## Casos de uso

- Investigacion en vision egocentrica: analisis de como la mirada desambigua intenciones de interaccion en primera persona, usando el pipeline completo con datos EgoAIM-Demo.
- Prediccion anticipada de contacto en robonica asistencial: el modulo acg.pt genera campos de contacto y colocacion que pueden informar a un planificador de agarre antes de que se produzca el contacto fisico.
- Modelado de intencion humana en entornos de realidad aumentada: inferir que objeto y con que proposito va a interactuar el usuario a partir de RGB y mirada para anticipar asistencia contextual.
- Generacion de movimiento mano-objeto para sintesis de datos: producir trayectorias acopladas con difusion EMA para aumentar datasets de interaccion.
- Evaluacion comparativa de metodos de forecasting: usar los ejemplos liberados (incluidos casos de fallo) como referencia cualitativa para comparar nuevos modelos de prediccion de interaccion.
- Reproduccion de resultados cientificos: regenerar los 11 ejemplos liberados con semillas fijas y verificar coincidencia de intenciones y trayectorias (diferencia maxima de traslacion inferior a 1,20 x 10^-7 metros en el entorno verificado).
- Estudio de errores de desambiguacion: analizar los casos de fallo publicados en los que el sistema confunde proposito, parte de contacto o mano activa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente reporta la verificacion de reproducibilidad de los 11 ejemplos liberados: las intenciones estructuradas coincidieron con las referencias y la mayor diferencia de traslacion de trayectoria fue inferior a 1,20 x 10^-7 metros en el entorno verificado. Los ejemplos liberados no constituyen el benchmark EgoAIM completo.

## Requisitos de hardware

- VRAM para el modelo base: los pesos BF16 de Qwen3-VL-8B-Instruct ocupan aproximadamente 16,3 GiB, sin contar el overhead de runtime.
- VRAM adicional para adaptadores y modulos: el repositorio completo ocupa 0,4 GB; el consumo en ejecucion no esta detallado en la informacion disponible.
- GPU recomendadas: no disponible de forma explicita; el soporte de colocacion multi-GPU sugiere entornos con varias GPU para el VLM.
- Cabe en GPU de consumo: no confirmado; 16,3 GiB en BF16 excede la VRAM de la mayoria de GPU de consumo, aunque la cuantizacion del modelo base no se documenta.
- Despliegue: la inferencia se realiza mediante la CLI propia `gaze2hoi` (comandos check, intention, forecast, render) desde el repositorio de codigo; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Nota de memoria: la inferencia de contacto y movimiento se ejecuta tras liberar el VLM de la memoria de dispositivo, lo que reduce el pico de VRAM conjunto.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (forecasting de interaccion mano-objeto egocentrica con desambiguacion por mirada) ni datos de rendimiento que permitan una comparacion cuantitativa.

## Limitaciones y advertencias

- No es un sistema de reconstruccion a partir solo de video: requiere estados 3D observados de mano y objeto y geometria de escena.
- Los pronosticos pueden confundir el proposito, la parte de contacto o la mano activa, como ilustran los casos de fallo de la pagina del proyecto.
- Los ejemplos liberados incluyen casos de exito y de fallo y no constituyen el benchmark EgoAIM completo; no deben usarse como evaluacion exhaustiva.
- Las salidas se generan sin suavizado temporal ni refinamiento de movimiento.
- Solo soporta ingles segun los metadatos del repositorio.
- Licencia compuesta por componentes (gaze2hoi-component-licenses): es necesario revisar LICENSE.md y NOTICE.md; la licencia del codigo no sustituye los terminos de datos o modelos de terceros.
- Los ficheros MANO se obtienen por separado bajo su propia licencia y no se incluyen en el paquete.
- Los pesos del modelo base no se incluyen; deben descargarse de Qwen/Qwen3-VL-8B-Instruct.
- El adaptador incorpora un modulo de mirada personalizado y no puede cargarse con implementaciones genericas de LoRA.
- La reproducibilidad numerica depende de hardware, precision, versiones de software y flujos de ruido dependientes del dispositivo; las semillas fijas solo garantizan coincidencia en un entorno equivalente.
- No se deben modificar los ficheros empaquetados sin regenerar manifest.json.
- Uso previsto limitado a investigacion; no se documenta validacion para produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gaze2hoi/Gaze2HOI
- Paper (arXiv): https://arxiv.org/abs/2610.27877
- Pagina del proyecto: https://gaze2hoi.github.io/
- Codigo: https://github.com/gaze2hoi/Gaze2HOI
- Datos de ejemplo: https://huggingface.co/datasets/gaze2hoi/EgoAIM-Demo
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
