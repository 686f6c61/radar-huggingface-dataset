# kjarni-ai/toxic-bert

## Resumen

`kjarni-ai/toxic-bert` es un empaquetado del modelo `unitary/toxic-bert` (familia Detoxify) preparado para ejecutarse localmente con la librería Kjarni, sin runtime de Python ni servicio en la nube. Realiza clasificación multi-etiqueta de toxicidad en inglés: para cada comentario devuelve seis puntuaciones independientes entre 0 y 1 correspondientes a `toxic`, `severe_toxic`, `obscene`, `threat`, `insult` e `identity_hate`.

Los pesos son idénticos bit a bit a los del modelo original; solo cambia el empaquetado (se elimina el buffer `position_ids` no usado, se añade `tokenizer.json` generado a partir de `vocab.txt` y se re-guardan configuración y tokenizador con una versión más reciente de transformers). El repositorio ocupa unos 0,4 GB y el modelo pesa aproximadamente 440 MB.

Es relevante para desarrolladores que necesitan moderación de contenido en producción con despliegue nativo (C#, Rust, C++, Go, Python o CLI) y sin dependencias de Python, manteniendo compatibilidad con transformers para validación y pipelines existentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (encoder transformer, clasificación multi-etiqueta) |
| Parametros totales | 109.486.854 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors de precisión completa) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (compatible con transformers) |

## Arquitectura y entrenamiento

El modelo es un BERT base con cabeza de clasificación multi-etiqueta sobre seis categorías de toxicidad. No se ha reentrenado: los pesos proceden de `unitary/toxic-bert`, el modelo `original` de Detoxify desarrollado por Laura Hanu y el equipo de Unitary. El entrenamiento original se realizó sobre comentarios de Wikipedia en inglés del Jigsaw Toxic Comment Classification Challenge de 2018.

No se dispone en la información proporcionada de detalles sobre número de tokens de entrenamiento, composición exacta del dataset, ni si se aplicaron técnicas de RLHF o DPO. La innovación de este repositorio es exclusivamente de empaquetado: distribución como librería nativa Kjarni (una única librería nativa, sin Python, servidor ni servicio cloud), con bindings para Python, Rust, C#, C++ y Go, además de interfaz de línea de comandos. En cuatro frases de prueba, las puntuaciones de Kjarni coinciden con las de transformers ejecutando el modelo original hasta seis decimales.

## Capacidades

- Clasificación multi-etiqueta de toxicidad en inglés con seis etiquetas independientes: `toxic`, `severe_toxic`, `obscene`, `threat`, `insult` e `identity_hate`.
- Puntuación continua 0-1 por etiqueta, con umbral configurable (el ejemplo de la model card usa 0,5).
- Ejecución local en CPU sin runtime de Python ni servicio en la nube.
- Integración mediante CLI (`kjarni classify`), Python (`kjarni.Classifier`), Rust (`kjarni::Classifier`), C# (`Kjarni.Classifier`), C++ (cabecera `kjarni.hpp` + `libkjarni_ffi`) y Go (`kjarni.NewClassifier`).
- Compatibilidad con la librería `transformers` de Hugging Face para carga directa de los pesos.
- No soporta generación de texto, tool calling, agentes, visión ni audio: es un clasificador puro.

## Casos de uso

- Moderación de comentarios en foros y plataformas UGC: el modelo puntúa cada comentario en las seis etiquetas y permite aplicar umbrales por categoría (por ejemplo, bloquear automáticamente `threat` por encima de 0,8 y enviar a revisión humana `insult` por encima de 0,5).
- Filtrado previo de reseñas y soporte al cliente: clasificar tickets o mensajes entrantes para enrutar los que contienen insultos o `identity_hate` a un flujo de escalado antes de que los vea un agente.
- Pipeline de moderación en servicios .NET, Rust o Go: al distribuirse como librería nativa con bindings, se integra en backends sin añadir un microservicio Python, reduciendo latencia y superficie operativa.
- Detección de discurso de odio en investigación social: análisis por lotes de corpus en inglés con puntuaciones por etiqueta que permiten estudiar prevalencia y evolución de distintas formas de toxicidad.
- Pre-filtrado en datasets de entrenamiento: marcar ejemplos potencialmente tóxicos antes de incluirlos en datasets de fine-tuning de modelos generativos, usando las puntuaciones como señal de revisión.
- Sistemas de alerta en comunidades (chat, Discord, foros): ejecutar el clasificador en el servidor local con CPU y disparar notificaciones cuando `threat` o `severe_toxic` superan un umbral definido, sin enviar contenido a terceros.
- Validación y auditoría de contenido generado: comprobar salidas de chatbots o resúmenes automáticos antes de publicarlos, aprovechando la ejecución local y la licencia Apache 2.0.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo menciona una comprobación de equivalencia numérica: en cuatro frases de prueba, las puntuaciones de Kjarni coinciden con las de transformers ejecutando el modelo original hasta seis decimales.

## Requisitos de hardware

- VRAM estimada para inferencia: unos 440 MB en pesos de precisión completa (safetensors); el modelo está pensado para ejecutarse en CPU según los ejemplos de la model card (`Device: Cpu`).
- GPU recomendadas: no se especifican; por tamaño, cualquier GPU consumer con al menos 1 GB de VRAM libre es suficiente, aunque el caso de uso principal es CPU.
- Cabe en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) y en equipos sin GPU.
- Opciones de despliegue: librería nativa Kjarni (CLI, Python, Rust, C#, C++, Go) y `transformers` de Hugging Face. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un clasificador BERT de este tamaño.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kjarni-ai/toxic-bert | 109.486.854 | no disponible | Clasificación multi-etiqueta de toxicidad (6 etiquetas, inglés) | apache-2.0 | Hugging Face + librería Kjarni nativa |
| unitary/toxic-bert | 109.486.854 (mismos pesos) | no disponible | Igual | apache-2.0 | Hugging Face + Detoxify (Python) |
| Otros modelos de la familia Detoxify (unitary) | no disponible | no disponible | Clasificación de toxicidad | no disponible en esta ficha | Hugging Face + Detoxify |

La única diferencia relevante frente a `unitary/toxic-bert` es el empaquetado: pesos idénticos, pero con distribución nativa multiplataforma vía Kjarni y `tokenizer.json` añadido. No se dispone de datos de benchmarks para comparar rendimiento con otras alternativas.

## Limitaciones y advertencias

- Los comentarios con tacos, insultos o blasfemias tienden a marcarse como tóxicos independientemente del tono o la intención, incluidos casos humorísticos o autodespreciativos.
- Puede sesgarse contra grupos ya vulnerables, según advierte la model card original.
- Entrenado solo con comentarios de Wikipedia en inglés de 2018: el dominio y el idioma están acotados y puede generalizar mal a otros contextos o variedades del inglés.
- Las puntuaciones deben tratarse como señal para revisión humana, no como decisión final.
- Licencia Apache 2.0: permite uso comercial con atribución y sin restricciones copyleft, pero se recomienda conservar la atribución a Unitary y al equipo de Detoxify.
- No es un modelo generativo: no debe usarse para tareas de generación, razonamiento o agentes.
- La librería Kjarni se ha probado con la versión 0.8.9; versiones distintas pueden requerir ajustes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kjarni-ai/toxic-bert
- Modelo original: https://huggingface.co/unitary/toxic-bert
- Repositorio Detoxify: https://github.com/unitaryai/detoxify
- Documentación de Kjarni: https://kjarni.ai
- Guía de análisis de sentimiento en C#: https://kjarni.ai/blog/sentimentanalysis/
- Instalación de Kjarni (script): https://kjarni.ai/install.sh
- Instalación en Windows: https://kjarni.ai/install.ps1
- Releases de Kjarni: https://github.com/kjarni-ai/kjarni/releases/latest
- README de Kjarni: https://github.com/kjarni-ai/kjarni#install
- Cliente Go: https://github.com/kjarni-ai/kjarni-go
- Librería transformers: https://github.com/huggingface/transformers
- Jigsaw Toxic Comment Classification Challenge: https://www.kaggle.com/c/jigsaw-toxic-comment-classification-challenge
