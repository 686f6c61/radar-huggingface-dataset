# manateelazycat/BLIP-Runtime

## Resumen

BLIP-Runtime es un repositorio de artefactos de despliegue publicado por el desarrollador independiente manateelazycat bajo el paraguas del proyecto BLIP. No contiene pesos de un modelo nuevo, sino imagenes Docker nativas para arquitectura ARM64 que empaquetan un runtime de inferencia basado en vLLM 0.20.0 junto con Python, PyTorch, bibliotecas CUDA y Transformers, todo ello orientado a ejecutar el modelo Salesforce/blip-image-captioning-large en dispositivos NVIDIA Jetson AGX Orin y AGX Thor.

El problema que resuelve es la friccion de desplegar un modelo de captioning de imagenes en hardware embebido ARM64, donde las distribuciones estandar de vLLM no estan disponibles de forma nativa. El autor publica archivos tar.gz cargables con `docker load` y verifica su integridad mediante checksums SHA-256, ademas de proporcionar el codigo fuente del adaptador nativo y los parches del framework en un bundle separado.

Es relevante para equipos que trabajan con Jetson en produccion y necesitan una ruta reproducible de despliegue para BLIP, pero conviene subrayar que el repositorio no incluye los pesos del modelo (se descargan por separado y se montan en solo lectura) ni documenta capacidades, benchmarks o idiomas del modelo subyacente. El tamano del repositorio es de 19,6 GB, coherente con las imagenes de runtime completas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Runtime de inferencia (vLLM 0.20.0 nativo) para el modelo Salesforce/blip-image-captioning-large; arquitectura del modelo no detallada en la informacion disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | other (cada componente conserva su propia licencia, incluidas las notas de runtime de NVIDIA) |
| Formato de pesos | Pesos del modelo no incluidos; runtime empaquetado como imagenes Docker tar.gz para `docker load` |

## Arquitectura y entrenamiento

El repositorio no documenta el entrenamiento del modelo. Lo que describe es la capa de ejecucion: un runtime nativo ARM64 basado en vLLM 0.20.0 sobre el runtime CUDA 13 de NVIDIA Orin (JetPack 7.2.1), con un adaptador BLIP propio y parches de framework cuyos fuentes se distribuyen en `blip-native-source-0.2.0.tar.gz`. La imagen completa para Orin JP7 ocupa 9.176.903.837 bytes y su SHA-256 es `54241509d03bfed4c98236a916576f3511419c3a373e2a486d7e8a570f597f99`; el bundle de fuentes ocupa 26.955 bytes con SHA-256 `a2e0e85dbfe52e30bc0737a0321f75fd80719573b4ce5599e24f6b723912023d`.

El bundle de fuentes se genera a partir del commit `7118c69` del repositorio BLIP e incluye Dockerfile, fuentes del adaptador, overrides especificos de dispositivo, perfil de despliegue y manifiesto fijado. Los archivos son especificos por dispositivo y plataforma (Orin JP7, Orin JP6 y Thor 0.2.0) y el autor advierte explicitamente que no son intercambiables entre si. No se aportan datos sobre tokens de entrenamiento, composicion del dataset ni tecnicas de alineacion como RLHF o DPO, porque el objeto publicado es el runtime y no el modelo.

## Capacidades

- Ejecucion de inferencia del modelo Salesforce/blip-image-captioning-large sobre Jetson AGX Orin y AGX Thor mediante vLLM nativo.
- Generacion de descripciones de imagenes (captioning) como tarea principal del modelo subyacente, segun la referencia al modelo de Salesforce.
- Despliegue reproducible con verificacion de integridad por tamano y SHA-256 antes de `docker load`.
- Separacion entre runtime y pesos: los pesos se montan en solo lectura desde un volumen externo.
- Auditoria y personalizacion del runtime gracias al bundle de fuentes con Dockerfile, adaptador y manifiesto fijado.
- No se documentan en la informacion disponible capacidades de tool calling, agentes, vision adicional, audio, modo thinking ni cobertura multilingue explicita.

## Casos de uso

- Despliegue de captioning en flotas de Jetson AGX Orin: el runtime permite cargar una imagen verificada con `docker load` y montar los pesos de BLIP en solo lectura, lo que simplifica la actualizacion controlada en dispositivos de borde.
- Pipelines de vision en fabrica o campo: al ejecutarse en hardware embebido ARM64 con CUDA 13, el modelo puede generar descripciones de imagenes capturadas por camaras locales sin depender de la nube.
- Reproducibilidad y auditoria de despliegues: el checksum SHA-256 y el bundle de fuentes con el commit `7118c69` permiten reconstruir y verificar exactamente que se ejecuta en produccion.
- Laboratorios de investigacion en robotica con Jetson Thor: la imagen especifica para Thor 0.2.0 ofrece una base para experimentar con captioning en plataformas moviles.
- Formacion y prototipado: el bundle de fuentes y el Dockerfile sirven como referencia para construir runtimes vLLM personalizados en ARM64.
- Integracion en orquestadores de contenedores: al ser archivos tar.gz cargables, encajan en flujos de CI/CD que distribuyen imagenes a nodos de borde con verificacion previa de integridad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: NVIDIA Jetson AGX Orin (JetPack 7.2.1 / JP6) y NVIDIA Jetson AGX Thor (runtime 0.2.0).
- Arquitectura: ARM64 nativa; las imagenes no son intercambiables entre dispositivos ni plataformas.
- Almacenamiento: la imagen de Orin JP7 ocupa aproximadamente 9,18 GB comprimida; el repositorio completo suma 19,6 GB.
- VRAM estimada para inferencia: no disponible.
- GPU de escritorio (A100, H100, RTX 4090): no soportadas por estos artefactos, que son especificos de Jetson ARM64.
- Opciones de despliegue: `docker load -i runtime-orin-jp7-0.2.2.tar.gz` seguido de montaje de los pesos en solo lectura; runtime interno vLLM 0.20.0 sobre CUDA 13.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Aspecto | BLIP-Runtime (este repo) | Salesforce/blip-image-captioning-large | vLLM upstream |
|---|---|---|---|
| Naturaleza | Artefactos de despliegue ARM64 para Jetson | Modelo de captioning de imagenes | Motor de inferencia |
| Parametros | no disponible (no incluye pesos) | no disponible en la informacion proporcionada | no aplica |
| Contexto | no disponible | no disponible en la informacion proporcionada | no aplica |
| Licencia | other (componentes con licencias propias) | no disponible en la informacion proporcionada | licencia de vLLM upstream |
| Disponibilidad | Hugging Face, 0 descargas y 0 likes en el momento de la consulta | Hugging Face | Repositorio upstream |
| Soporte ARM64/Jetson | Si, nativo y verificado por checksum | No aplica | No de forma nativa segun la informacion disponible |

## Limitaciones y advertencias

- El repositorio no contiene pesos del modelo; sin el montaje externo de Salesforce/blip-image-captioning-large el runtime no es funcional por si solo.
- Las imagenes son especificas por dispositivo y plataforma; sustituir la de JP7 por la de JP6 o Thor no es valido segun el autor.
- La licencia figura como "other" y cada componente conserva su propia licencia, incluidas las notas de runtime de NVIDIA; es imprescindible revisarlas antes de uso comercial.
- No se documentan sesgos, riesgos de alucinacion, cobertura idiomatica ni limitaciones de contexto del modelo subyacente en la informacion disponible.
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia publica de adopcion ni de validacion por terceros.
- El repo pesa 19,6 GB, lo que exige planificacion de almacenamiento y ancho de banda en entornos de borde.
- El contenido del bundle de fuentes corresponde al commit `7118c69`; cambios posteriores en BLIP upstream no estan reflejados necesariamente.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/manateelazycat/BLIP-Runtime
- Modelo subyacente referenciado: https://huggingface.co/Salesforce/blip-image-captioning-large
- vLLM upstream: https://github.com/vllm-project/vllm
- No se han encontrado en la informacion proporcionada enlaces adicionales a papers, blogs, demos o repositorios del autor.
