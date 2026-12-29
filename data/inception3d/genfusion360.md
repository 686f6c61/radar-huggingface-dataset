# Inception3D/GenFusion360

## Resumen

GenFusion360 es un sistema de reconstruccion 3D y generacion de panoramas desarrollado por Inception3D, publicado el 28 de diciembre de 2026 bajo licencia Apache 2.0. A partir de unas pocas fotografias, el sistema construye una escena 3D representada con Gaussian Splatting (3DGS) y, a medida que se anaden fotos, actualiza los panoramas existentes y sintetiza vistas desde nuevas posiciones de camara. El problema que aborda es el de la reconstruccion 3D incremental con memoria panoramica evolutiva, un reto en el que los metodos clasicos requieren cobertura completa de la escena.

El repositorio incluye tres checkpoints en formato safetensors: `global3dgs.safetensors` para reconstruccion 3DGS pura, y dos generadores de panoramas, uno de 14B parametros (adaptador para Wan2.1-I2V-14B-480P) y otro de 5B (con el VAE de Wan2.2-TI2V-5B). El tamano total del repositorio es de 13,6 GB. Es relevante ahora por su enfoque de generacion y reconstruccion acopladas, que permite explorar escenas 3D con cobertura fotografica incompleta.

La model card esta en ingles y no documenta arquitectura interna, datos de entrenamiento, benchmarks ni requisitos de hardware; esta ficha recoge unicamente los datos verificables de la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (sistema compuesto por generador de panoramas basado en Wan2.1/Wan2.2 y modulo de Gaussian Splatting 3D; detalles internos no documentados) |
| Parametros totales | 14B (generador por defecto) y 5B (generador reducido); parametros especificos de `global3dgs.safetensors` no disponibles |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`global3dgs.safetensors`, `generator.safetensors`, `generator-5b.safetensors`) |

## Arquitectura y entrenamiento

GenFusion360 no es un LLM sino un sistema multimodal de vision que combina dos componentes. Por un lado, un generador de panoramas que funciona como adaptador sobre modelos de generacion de video-imagen Wan: la variante por defecto (GenFusion360-14B) se apoya en Wan2.1-I2V-14B-480P y la variante reducida (GenFusion360-5B) en Wan2.2-TI2V-5B con su VAE asociado. Por otro, un modulo de reconstruccion basado en Gaussian Splatting 3D (`global3dgs.safetensors`) que integra las fotos reales y las panoramas generadas en una representacion 3D explorable.

El flujo descrito en la model card es incremental: al anadir nuevas fotografias, el sistema actualiza los panoramas existentes y genera vistas desde nuevas posiciones de camara, manteniendo una "memoria panoramica" coherente. No se proporcionan datos sobre el numero de tokens o imagenes de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF/DPO o refinamiento por preferencias. Tampoco se documentan innovaciones tecnicas concretas como decodificacion especulativa o atencion lineal; las etiquetas del modelo indican 3D reconstruction, panoramic image generation y gaussian splatting.

## Capacidades

- Reconstruccion 3D de escenas a partir de unas pocas fotografias mediante Gaussian Splatting 3D.
- Generacion de panoramas e imagenes de vistas desde nuevas posiciones de camara.
- Actualizacion incremental de panoramas existentes al incorporar nuevas imagenes.
- Uso combinado de fotos reales y panoramas generadas para completar la cobertura de la escena.
- Dos configuraciones de generador (14B y 5B) para equilibrios distintos de capacidad computacional.
- Reconstruccion independiente del generador: el checkpoint `global3dgs.safetensors` permite reconstruir solo con fotos.
- Capacidades de texto, tool calling, agentes o multilingue: no disponibles en la informacion proporcionada.

## Casos de uso

- Reconstruccion 3D de viviendas e interiores: con un conjunto reducido de fotos tomadas con movil, el sistema construye una escena 3DGS explorable y sintetiza vistas de las zonas sin cobertura, util para inmobiliarias y visores web.
- Captura de exposiciones y museos: el sistema actualiza incrementualmente los panoramas conforme el visitante aporta nuevas fotos, permitiendo generar recorridos virtuales completos de espacios con cobertura fotografica parcial.
- Modelado de espacios comerciales: recrear tiendas, oficinas o restaurantes para planificacion de layout o publicidad, completando huecos con panoramas generadas por el generador de 14B o 5B.
- Prototipado en videojuegos y VR: generar entornos 3D navegables desde fotos de referencia, usando 3DGS para renderizado en tiempo real y las vistas sinteticas para ampliar el area explorable.
- Planificacion de remodelaciones: reconstruir un interior existente y explorar vistas sinteticas desde angulos no fotografiados para evaluar cambios antes de ejecutarlos.
- Documentacion de patrimonio y obra publica: registrar espacios con pocas imagenes y obtener una representacion 3D coherente que facilita revisiones remotas y comparativas en el tiempo.
- Inspeccion de instalaciones industriales: completar vistas de zonas de dificil acceso mediante panoramas generadas, reduciendo desplazamientos adicionales para el equipo de campo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- No se especifican requisitos de VRAM en la model card; el tamano del repositorio (13,6 GB) incluye los tres checkpoints.
- El generador por defecto tiene 14B parametros y depende de Wan2.1-I2V-14B-480P; previsiblemente requiere GPUs de gama alta (A100, H100 o equivalentes) para inferencia en precision nativa, aunque no se documenta el consumo exacto.
- La variante de 5B, con Wan2.2-TI2V-5B, esta pensada para un perfil de hardware menor, si bien no se confirma que quepa en GPU de consumo como RTX 4090.
- El modulo `global3dgs.safetensors` permite reconstruccion sin el generador, lo que reduce el perfil de hardware necesario para ese flujo.
- El repositorio requiere descargar archivos adicionales de Wan mediante el flujo de inferencia del repositorio de codigo del autor.
- Opciones de despliegue documentadas (vLLM, llama.cpp, Ollama, TGI): no disponibles; se remite al repositorio de codigo del autor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GenFusion360 | 14B y 5B (generador) + 3DGS | No disponible | No disponible | Apache 2.0 | Hugging Face (Inception3D/GenFusion360) |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone en la informacion proporcionada de modelos comparables de la misma categoria con datos verificables.

## Limitaciones y advertencias

- Solo se declara soporte de ingles en la model card; el comportamiento con otros idiomas en prompts o metadatos no esta documentado.
- No se han publicado benchmarks, por lo que no es posible evaluar rendimiento frente a alternativas de forma objetiva.
- No se detallan datos de entrenamiento; los sesgos potenciales del generador heredado de Wan resultan desconocidos.
- Al ser un sistema generativo de vistas, existe riesgo de alucinacion visual en las panoramas sintetizadas, con geometrias o texturas plausibles pero no reales; conviene distinguir en produccion entre vistas capturadas y generadas.
- El repositorio pesa 13,6 GB y los generadores requieren descargar archivos adicionales de Wan, lo que anade complejidad al despliegue.
- La licencia Apache 2.0 permite uso comercial, pero los modelos base Wan y sus pesos pueden tener condiciones propias que deben revisarse antes de produccion.
- En la model card los enlaces a repositorio de codigo y articulo aparecen vacios, y la pagina de proyecto es el unico enlace externo operativo.
- La ficha refleja unicamente el estado del repositorio en la fecha de consulta (29 de diciembre de 2026); posibles actualizaciones de checkpoints o documentacion no estan cubiertas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Inception3D/GenFusion360
- Pagina de proyecto: https://sibo2rr.github.io/GenFusion360/
- Checkpoint 3DGS: https://huggingface.co/Inception3D/GenFusion360/resolve/main/global3dgs.safetensors
- Generador 14B: https://huggingface.co/Inception3D/GenFusion360/resolve/main/generator.safetensors
- Generador 5B: https://huggingface.co/Inception3D/GenFusion360/resolve/main/generator-5b.safetensors
- Repositorio de codigo: enlace vacio en la model card (no disponible)
- Articulo (paper): enlace vacio en la model card (no disponible)
