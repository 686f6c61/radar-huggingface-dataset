# biofold-jl/boltz2

## Resumen

Boltz-2 (repositorio `biofold-jl/boltz2`) es una conversion a formato safetensors de los pesos oficiales de Boltz-2, un modelo de prediccion de estructura biomolecular y afinidad de union desarrollado por Jeremy Wohlwend, Gabriele Corso y Saro Passaro (MIT). El repositorio no introduce un modelo nuevo: replica el state dict de los checkpoints oficiales de Lightning (`boltz2_conf.ckpt` y `boltz2_aff.ckpt`) en dos ficheros safetensors para su uso desde BioFold.jl (`LuxBoltz2`), manteniendo nombres y layout de tensores.

El modelo resuelve dos tareas complementarias: prediccion de estructura de complejos biomoleculares (fichero `boltz2_conf.safetensors`) y prediccion de afinidad de union (fichero `boltz2_aff.safetensors`). Es relevante porque permite a la comunidad de Julia y a entornos que solo consumen safetensors acceder a los parametros de Boltz-2 sin depender de checkpoints de PyTorch Lightning.

El tamano total del repositorio es de 4,2 GB. No se dispone de datos publicados en la informacion proporcionada sobre arquitectura interna, numero de parametros, contexto, cuantizaciones ni benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de prediccion de estructura biomolecular; los pesos se distribuyen en dos modulos: estructura/confianza y afinidad) |
| Parametros totales | no disponible |
| Parametros activos | no aplica / no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (ficheros safetensors en precision de los checkpoints originales) |
| Idiomas soportados | no disponible (modelo biomolecular, no linguistico) |
| Licencia | MIT |
| Formato de pesos | safetensors (`boltz2_conf.safetensors`, `boltz2_aff.safetensors`) |

## Arquitectura y entrenamiento

No se proporciona en la informacion disponible la arquitectura interna (tipo de backbone, capas de atencion, modulos de pair representation, etc.), ni el numero de parametros, ni el volumen o composicion de los datos de entrenamiento. El repositorio indica que los ficheros corresponden al state dict de los checkpoints oficiales `boltz2_conf.ckpt` y `boltz2_aff.ckpt` de `boltz-community/boltz-2`, convertidos a safetensors sin modificar los tensores ni su layout. No se copiaron estados de optimizador ni metadatos de entrenamiento.

La innovacion relevante de Boltz-2, segun la cita de la model card, es la prediccion de afinidad de union de forma eficiente junto con la prediccion de estructura (Passaro et al., 2025). La conversion se genera y verifica mediante `scripts/convert_weights.jl --verify boltz2` de BioFold.jl, comprobando el sha256 de los ficheros oficiales y del resultado convertido. Los sha256 de origen son `090e82ac8c92f5e943fa1b39e7410a44027bea7243c0bbb3caa67a77fc1428e1` (conf) y `dcc5cd3722b1c9eaa34267e4ae32f55cbbf1963f4c19319381ccfa30fdd2ca9e` (aff).

## Capacidades

- Prediccion de estructura de complejos biomoleculares (proteina-ligando, interacciones biomoleculares) mediante `boltz2_conf.safetensors`.
- Prediccion de afinidad de union mediante `boltz2_aff.safetensors`.
- Estimacion de confianza de la prediccion estructural (el modulo `conf` incluye modelo de estructura y confianza).
- Uso desde Julia mediante BioFold.jl (`LuxBoltz2`), y potencialmente desde otros runtimes compatibles con safetensors.
- Generacion de texto: no disponible / no aplica.
- Codigo, matematicas, vision general, audio: no disponible / no aplica.
- Tool calling / function calling: no disponible / no aplica.
- Soporte de agentes y razonamiento multi-paso: no disponible / no aplica.
- Capacidades multilingues: no disponible / no aplica.

## Casos de uso

- Prediccion de estructura de complejos proteina-ligando: usar `boltz2_conf.safetensors` sobre conformaciones candidatas para obtener coordenadas del complejo y puntuaciones de confianza, util en pipelines de drug discovery.
- Priorizacion de compuestos por afinidad: usar `boltz2_aff.safetensors` para ordenar una biblioteca de ligando-proteina antes de validacion experimental, reduciendo el numero de ensayos.
- Integracion en flujos BioFold.jl: cargar los safetensors con `LuxBoltz2` y ejecutar la inferencia en entornos Julia existentes sin conversion adicional.
- Reproducibilidad y auditoria: verificar sha256 de los safetensors frente a los checkpoints oficiales mediante `convert_weights.jl --verify`, para validar que los pesos son identicos a los publicados.
- Despliegue en infraestructura limitada a safetensors: entornos que no cargan `.ckpt` de Lightning pueden servir los pesos directamente al ser safetensors.
- Investigacion comparativa de modelos de bioestructura: usar los parametros convertidos como base para experimentos de fine-tuning o evaluacion en BioFold.jl manteniendo trazabilidad al modelo original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card cita dos articulos (Passaro et al., 2025 y Wohlwend et al., 2024) donde podrian aparecer metricas, pero no se incluyen valores en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repo ocupa 4,2 GB en disco; la VRAM real depende del cargador, precision y batch, datos no proporcionados.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible (debe comprobarse segun el runtime BioFold.jl/LuxBoltz2 y la precision de carga).
- Despliegue: los pesos son safetensors, por lo que pueden cargarse desde BioFold.jl (`LuxBoltz2`). Opciones como vLLM, llama.cpp u Ollama no aplican a este tipo de modelo. El soporte desde PyTorch/JAX requiere implementar la arquitectura de Boltz-2 (disponible en el repositorio oficial `jwohlwend/boltz`).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Categoria | Formato | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| biofold-jl/boltz2 | Estructura + afinidad biomolecular | safetensors | MIT | Hugging Face (repo actual) | Conversion de Boltz-2 para BioFold.jl |
| boltz-community/boltz-2 | Estructura + afinidad biomolecular | ckpt (Lightning) | MIT | Hugging Face | Fuente oficial de los pesos |
| Boltz-1 | Estructura biomolecular | no disponible en la informacion | MIT (segun model card) | bioRxiv / Hugging Face | Trabajo previo citado; sin afinidad |

No se dispone de datos suficientes en la informacion proporcionada para comparar parametros, contexto ni rendimiento con otras alternativas.

## Limitaciones y advertencias

- El repositorio es una conversion, no un modelo nuevo: solo contiene los state dict; no incluye codigo de inferencia, verosimilmente necesite BioFold.jl o el codigo oficial `jwohlwend/boltz`.
- No se copiaron estados de optimizador ni metadatos de entrenamiento, por lo que no sirve para reanudar entrenamiento desde estos ficheros.
- No hay datos publicados en la informacion disponible sobre sesgos, alcance de dominios (que tipos de biomoleculas cubre) ni fiabilidad limite.
- Riesgo de uso indebido de predicciones como sustituto de resultados experimentales: no consta ninguna advertencia oficial en la informacion, pero no se dispone de validaciones.
- La licencia MIT permite uso comercial y modificacion siempre que se conserve el aviso de copyright; el titular es Jeremy Wohlwend, Gabriele Corso y Saro Passaro.
- Descargas y likes a 0 en la fecha de la informacion: repositorio reciente (creado 2026-08-27, actualizado 2026-12-22) y poco validado por la comunidad.
- Requiere verificar la integridad de los ficheros frente a los sha256 oficiales antes de produccion (metodo de verificacion disponible en la model card).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/biofold-jl/boltz2
- Fuente oficial de los pesos: https://huggingface.co/boltz-community/boltz-2
- Codigo oficial Boltz: https://github.com/jwohlwend/boltz
- BioFold.jl: https://github.com/Janssena/BioFold.jl
- Articulo Boltz-2 (afinidad de union): https://doi.org/10.1101/2025.06.14.659707
- Articulo Boltz-1: https://doi.org/10.1101/2024.11.19.624167
- Checkpoint conf (commit 6fdef46d): https://huggingface.co/boltz-community/boltz-2/resolve/6fdef46d763fee7fbb83ca5501ccceff43b85607/boltz2_conf.ckpt
- Checkpoint aff (commit 6fdef46d): https://huggingface.co/boltz-community/boltz-2/resolve/6fdef46d763fee7fbb83ca5501ccceff43b85607/boltz2_aff.ckpt
