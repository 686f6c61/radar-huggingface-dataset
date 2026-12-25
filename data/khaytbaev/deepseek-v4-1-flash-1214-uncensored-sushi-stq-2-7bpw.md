# khaytbaev/DeepSeek-V4.1-Flash-1214-Uncensored-Sushi-STQ-2.7bpw

## Resumen

DeepSeek-V4.1-Flash-1214-Uncensored-Sushi-STQ-2.7bpw es una cuantizacion de un modelo derivado de la familia DeepSeek V4.1 Flash, publicada por el usuario khaytbaev bajo licencia MIT. El modelo base es OpenUncensored/DeepSeek-V4.1-Flash-1214-Uncensored, una variante "abliterated" (con las capas de rechazo eliminadas) del modelo DeepSeek-V4.1-Flash de 1214, orientada a conversacion y tareas image-text-to-text. La cuantizacion emplea el formato STQ (Sushi) a 2.7 bits por peso (bpw), con pesos en safetensors y un repositorio de 399.6 GB.

El modelo está pensado para ejecucion en Apple Silicon y se presenta como una alternativa decensurada para desarrolladores que necesitan un asistente conversacional multimodal sin filtros de contenido, con soporte de tool calling y razonamiento multi-paso. La arquitectura es MoE (Mixture of Experts) segun las etiquetas del repositorio, aunque no se publican detalles del numero de parametros totales ni activos.

Al ser un modelo recien publicado (creado y actualizado el 24 de diciembre de 2026), cuenta con 0 descargas y 0 likes, y su acceso está restringido (gated): requiere aceptar las condiciones en Hugging Face antes de poder descargarlo. La informacion disponible es escasa, por lo que muchos parametros se indican como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), variante de DeepSeek V4.1 Flash |
| Parametros totales | no disponible (etiqueta 1214 sin verificar) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | STQ 2.7 bpw (Sushi), fp8 |
| Idiomas soportados | no disponibles |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Tamano del repositorio | 399.6 GB |
| Modelo base | OpenUncensored/DeepSeek-V4.1-Flash-1214-Uncensored |
| Pipeline | image-text-to-text |
| Acceso | gated (restringido) |
| Fecha de creacion | 2026-12-24 |
| Fecha de actualizacion | 2026-12-24 |

## Arquitectura y entrenamiento

La arquitectura es un transformer MoE (Mixture of Experts) segun las etiquetas del repositorio. El modelo parte de una version "abliterated" del DeepSeek-V4.1-Flash publicada por OpenUncensored, en la que se han eliminado o atenuado las capas de rechazo (refusal layers) para producir respuestas sin censura. Sobre esa base se aplica una cuantizacion STQ (Sushi) a 2.7 bits por peso, orientada a reducir el tamano del modelo para ejecucion en hardware con memoria limitada, en particular Apple Silicon.

No se dispone de informacion publica sobre el numero de tokens de entrenamiento, la composicion del dataset, la existencia de RLHF o DPO, ni innovaciones tecnicas especificas del modelo. El modelo base es multimodal (image-text-to-text), por lo que cabe esperar capacidades de vision, pero no se detallan los componentes del codificador de vision ni los datos multimodales utilizados.

## Capacidades

- Generacion de texto en modo conversacional.
- Razonamiento multi-paso y soporte de agentes.
- Soporte de tool calling / function calling (inferido de la familia DeepSeek, no confirmado en la ficha).
- Capacidades multimodales (imagen-texto a texto) segun el pipeline declarado.
- Modelo decensurado (abliterated): no aplica filtros de rechazo por defecto.
- Capacidades multilingues: no detalladas en la informacion disponible.
- Modo de pensamiento (thinking): no confirmado en la informacion disponible.

## Casos de uso

- Asistente conversacional sin filtros: adecuado para entornos de investigacion donde se necesita explorar respuestas sin las restricciones por defecto de seguridad, con contexto multi-turno.
- Analisis de imagenes con descripcion textual: el pipeline image-text-to-text permite procesar imagenes y generar descripciones o extraer informacion.
- Generacion de codigo con eliminacion de rechazos: en pipelines de desarrollo donde el modelo debe producir codigo sin negativas ante peticiones legitimas.
- Prototipos de agentes en Apple Silicon: la cuantizacion STQ a 2.7 bpw y la orientacion a Apple Silicon facilitan la ejecucion local en Mac con memoria unificada.
- Investigacion sobre alineacion y sesgos: util para estudiar el comportamiento de modelos abliterated frente a sus versiones originales.
- Despliegue en entornos con memoria limitada: la cuantizacion reduce el requisito de VRAM/RAM respecto al modelo base en fp8.
- Evaluacion de herramientas de cuantizacion: el modelo sirve como caso de prueba para medir la degradacion de calidad de STQ a 2.7 bpw.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: no disponible de forma verificada. Con la cuantizacion STQ a 2.7 bpw y un repositorio de 399.6 GB, el modelo requiere un entorno con memoria unificada o VRAM sustancial; el dato exacto no esta confirmado.
- GPU recomendadas: no disponibles en la informacion proporcionada. La orientacion declarada es Apple Silicon (Mac con memoria unificada).
- Cabe en GPU consumer: no confirmado; el tamano del repositorio sugiere que no cabe en GPUs consumer con 24 GB.
- Opciones de despliegue: no disponibles; el formato safetensors y la orientacion a Apple Silicon sugieren herramientas especificas para Mac, pero no se listan en la ficha.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-Uncensored-Sushi-STQ-2.7bpw | no disponible (etiqueta 1214 sin verificar) | no disponible | MIT | gated en HF |
| OpenUncensored/DeepSeek-V4.1-Flash-1214-Uncensored (base) | no disponible | no disponible | no disponible | HF |
| DeepSeek-V4.1-Flash (original) | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo decensurado (abliterated): puede generar contenido que otros modelos rechazarian; apropiado solo para entornos controlados y bajo responsabilidad del usuario.
- Riesgo de alucinacion no evaluado en la informacion disponible.
- Idiomas soportados no declarados: no se puede garantizar el rendimiento multilingue.
- Licencia MIT: permite uso comercial, pero el modelo es una modificacion de un base model con sus propias condiciones; revisar la licencia del modelo base antes de uso comercial.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face.
- Repositorio de 399.6 GB: el despliegue requiere infraestructura de almacenamiento y memoria considerable.
- Cuantizacion a 2.7 bpw: puede implicar degradacion de calidad frente al modelo base en fp8; no hay benchmarks que lo cuantifiquen.
- El tamaño etiquetado como "1214" no esta verificado y no debe usarse para inferir requisitos de VRAM.

## Enlaces

- Hugging Face: https://huggingface.co/khaytbaev/DeepSeek-V4.1-Flash-1214-Uncensored-Sushi-STQ-2.7bpw
- Modelo base: https://huggingface.co/OpenUncensored/DeepSeek-V4.1-Flash-1214-Uncensored
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
