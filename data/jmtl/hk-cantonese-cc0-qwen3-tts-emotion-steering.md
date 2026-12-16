# jmtl/hk-cantonese-cc0-qwen3-tts-emotion-steering

## Resumen

`hk-cantonese-cc0-qwen3-tts-emotion-steering` es un paquete de direccionamiento emocional (steering) para el modelo de sintesis de voz `jmtl/hk-cantonese-cc0-qwen3-tts` v0.0.5, un TTS de cantonés de Hong Kong derivado de Qwen3-TTS Base. No es un modelo nuevo: es un conjunto de vectores de intervencion que se aplican dentro del modelo durante la inferencia para modular la prosodia sin modificar los pesos originales.

El problema que resuelve es concreto: Qwen3-TTS Base no permite controlar la emocion, mientras que su variante CustomVoice si. Este paquete transfiere parte de ese control a la voz cantonesa mediante tres presets (angry, fear, sad), aplicados como un pequeno empuje en las activaciones internas. La motivacion del autor es de licencias: no existen datasets de voz cantonesa etiquetados por emocion con licencia comercial, y este enfoque no necesita ninguno, por lo que conserva la licencia Apache-2.0 del codigo y los pesos y datos de entrenamiento CC-0.

La version actual es la 0.1.1 y solo es compatible con la version v0.0.5 del modelo base. El autor la describe como un primer corte: en una escucha a ciegas la emocion se percibe en todos los presets y la identidad de la voz se mantiene, pero el resultado aun no alcanza la naturalidad de una interpretacion humana.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el paquete es un conjunto de vectores de steering sobre Qwen3-TTS Base) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (existe una variante GGUF del modelo base) |
| Idiomas soportados | yue (cantonés), zh |
| Licencia | Apache-2.0 |
| Formato de pesos | no disponible (tamano del repo: 0.0 GB) |

## Arquitectura y entrenamiento

El paquete no entrena un modelo nuevo ni fine-tunea el existente. Segun la model card, aplica un "preset" que consiste en un pequeno empuje anadido dentro del modelo mientras habla, de modo que los pesos del modelo base permanecen intactos. El mecanismo concreto de extraccion de los vectores de steering desde Qwen3-TTS CustomVoice se documenta en el archivo `METHOD.md` del repositorio, no incluido en la informacion disponible.

El punto tecnico destacable es que el metodo no utiliza ninguna grabacion etiquetada por emocion. Esto evita la dependencia de corpus emocionales cantoneses con licencias restrictivas y permite mantener la compatibilidad comercial de toda la cadena: codigo y pesos bajo Apache-2.0 y datos de entrenamiento del modelo base bajo CC-0. La model card indica que las mediciones y limitaciones detalladas estan en `docs/MODEL_CARD.md`, y que las muestras se generan con `samples/make_samples.py` usando la semilla 20261220.

## Capacidades

- Sintesis de voz en cantonés de Hong Kong (yue) y chino (zh).
- Control de emocion mediante tres presets: angry, fear y sad.
- Ajuste de intensidad: cada preset tiene una fuerza por defecto y, segun la card, es configurable.
- Preservacion de la identidad de la voz al aplicar los presets: el autor reporta en escucha a ciegas que la voz sigue siendo la misma persona.
- Compatibilidad con el modelo base `hk-cantonese-cc0-qwen3-tts` v0.0.5 y con su variante GGUF.
- Renderizado de lineas neutras y de lineas cuyo contenido ya sugiere emocion, donde el preset se suma a la carga semantica.
- Transcripcion fonetica de referencia mediante ToJyutping 3.2.0 en las muestras de ejemplo.
- No dispone de control de emocion arbitrario ni de etiquetas libres: solo los tres presets definidos.

## Casos de uso

- Doblaje y locucion de contenido en cantonés: aplicar el preset sad o angry a lineas de guion para obtener variacion expresiva sin grabar actores, manteniendo la misma voz en toda la pieza.
- Asistentes de voz para atencion al cliente en Hong Kong: usar el preset angry o fear en mensajes de alerta o incidencia y dejar el modo Plain para respuestas informativas, con una sola voz coherente en todo el flujo.
- Audiolibros y narracion: alternar presets segun el tono del pasaje (tristeza en dialogos dramaticos, miedo en escenas de tension) sobre el mismo narrador.
- Prototipado de experiencias interactivas: generar variantes emocionales de una misma frase para pruebas A/B de percepcion con oyentes, usando la semilla fija para comparar de forma controlada.
- Contenido educativo de idiomas: producir pares de una misma frase en modo neutro y emocional para ensenar prosodia cantonesa a estudiantes.
- Investigacion sobre control de emocion en TTS: el paquete sirve como referencia reproducible de steering sin datos etiquetados, util para comparar con metodos basados en fine-tuning supervisado.
- Generacion de avisos y notificaciones de voz: usar fear o angry en mensajes de seguridad o emergencia para aumentar la saliencia perceptual del aviso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica evaluacion mencionada es cualitativa: una escucha a ciegas en la que la emocion se percibe en los tres presets y la identidad de la voz se conserva, sin alcanzar la naturalidad de una actuacion humana.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no disponible de forma explicita; existe una variante GGUF del modelo base (`jmtl/hk-cantonese-cc0-qwen3-tts-GGUF`), lo que sugiere soporte mediante runtimes de cuantizacion GGUF.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Control de emocion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hk-cantonese-cc0-qwen3-tts-emotion-steering (este) | Paquete de steering sobre TTS | yue, zh | Presets angry, fear, sad | Apache-2.0 | Hugging Face |
| jmtl/hk-cantonese-cc0-qwen3-tts v0.0.5 | Modelo TTS base | yue, zh | No | Apache-2.0 | Hugging Face |
| jmtl/hk-cantonese-cc0-qwen3-tts-GGUF | Variante cuantizada del base | yue, zh | No | Apache-2.0 | Hugging Face |
| Qwen3-TTS CustomVoice | TTS con control de emocion | no disponible | Si, mediante instrucciones | no disponible | no disponible |

## Limitaciones y advertencias

- Version 0.1.1, compatible unicamente con el modelo base v0.0.5; no se garantiza funcionamiento con otras versiones.
- La naturalidad emocional es inferior a la de una interpretacion humana, segun el propio autor.
- Solo hay tres emociones disponibles (angry, fear, sad); no hay control continuo ni intensidad arbitraria documentada.
- El tamano del repositorio aparece como 0.0 GB, lo que impide estimar el coste de almacenamiento y despliegue a partir de los metadatos.
- No se publican mediciones cuantitativas de calidad, MOS ni comparativas con otros TTS.
- La evaluacion se limita a una escucha a ciegas del autor; no hay validacion independiente.
- El modelo base se entrena con datos CC-0 y se distribuye bajo Apache-2.0, pero conviene verificar las condiciones de Qwen3-TTS del que deriva antes de un uso comercial en produccion.
- No hay informacion sobre sesgos, comportamiento con entradas fuera de dominio ni estabilidad con textos largos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jmtl/hk-cantonese-cc0-qwen3-tts-emotion-steering
- Modelo base (Qwen3-TTS Cantonese v0.0.5): https://huggingface.co/jmtl/hk-cantonese-cc0-qwen3-tts
- Variante GGUF del modelo base: https://huggingface.co/jmtl/hk-cantonese-cc0-qwen3-tts-GGUF
- Documentacion de mediciones y limitaciones: `docs/MODEL_CARD.md` (en el repositorio)
- Metodologia: `METHOD.md` (en el repositorio)
- Script de generacion de muestras: `samples/make_samples.py` (en el repositorio)
- ToJyutping (transcripcion Jyutping): https://pypi.org/project/ToJyutping/
