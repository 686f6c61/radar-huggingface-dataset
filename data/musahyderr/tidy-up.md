# musahyderr/tidy-up

## Resumen

Tidy Up es un modelo de lenguaje especializado en la limpieza de texto dictado, desarrollado por el usuario musahyderr como componente del proyecto Quiet Type, una aplicación gratuita de dictado por voz que funciona sin conexión. El modelo recibe transcripciones de habla informal con muletillas, repeticiones y cambios de opinión, y las reescribe como el mensaje que el hablante pretendía escribir, preservando nombres, números y matices.

Se trata de un ajuste fino mediante LoRA (rango 32, dos rondas) sobre Qwen3.5 0.8B, el modelo base de Alibaba Cloud, con unos 671 millones de parámetros y una ventana de contexto de 8192 tokens. Se distribuye como un único archivo GGUF cuantizado en Q5_K_M de 510 MB, pensado para ejecutarse localmente en hardware modesto con llama.cpp y sin acceso a internet.

Su relevancia actual radica en la combinación de tamaño reducido, licencia Apache 2.0 y uso completamente offline, lo que permite integrar un componente de limpieza de dictado en aplicaciones de escritorio o en pipelines de entrada de voz sin depender de APIs de terceros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3.5 0.8B), ajuste fino con LoRA |
| Parametros totales | 671.080.256 |
| Parametros activos | no disponible |
| Longitud de contexto | 8192 tokens (configuracion recomendada con llama-server) |
| Tipos de cuantizacion | GGUF Q5_K_M (510 MB), con imatrix |
| Idiomas soportados | Ingles (ingles de entrada, ingles de salida) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`tidy-up-5.gguf`) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de Qwen3.5 0.8B, un transformer decoder-only de aproximadamente 671 millones de parámetros. El ajuste se realizó con LoRA de rango 32 en dos rondas sobre unos 10.000 ejemplos, y el resultado se fusionó en los pesos del modelo base. Posteriormente se eliminaron piezas de vocabulario poco utilizadas y se comprimió con las herramientas de llama.cpp, añadiendo una matriz de importancia (imatrix) para preservar la calidad en la cuantización Q5_K_M.

Los datos de entrenamiento proceden de dos fuentes: mensajes sintéticos generados por Qwen3.5 4B y preguntas reales del conjunto Disfl-QA de Google. Un programa añadió a los ejemplos la mayoría de las muletillas ("um"), repeticiones y cambios de opinión, simulando el patrón de habla espontánea. El programa de generación de datos y las instrucciones al modelo generador se elaboraron con ayuda de un asistente de IA (Claude, de Anthropic). No se documenta el uso de RLHF ni DPO en la model card. El entrenamiento se limita al inglés, y el modelo está preparado para ejecutarse con el modo de razonamiento desactivado mediante etiquetas think deshabilitadas.

## Capacidades

- Reescritura de texto dictado: elimina muletillas, repeticiones y cambios de opinión, y produce un mensaje coherente que refleja la intención final del hablante.
- Preservación de entidades: mantiene nombres propios, números y contenidos relevantes cuando la instrucción lo requiere.
- Flujo de un solo turno: recibe el texto dictado como mensaje de usuario y devuelve el texto limpio con temperatura 0.
- Soporte de conversación conforme al formato de chat del modelo base (tag conversacional), aunque no está entrenado como asistente.
- Capacidad multilingüe: solo inglés (entrada y salida).
- Sin soporte documentado de tool calling, agentes, visión ni audio.
- Admite control de razonamiento mediante etiquetas think desactivables (`enable_thinking: false`).
- Compatible con endpoints y despliegue local mediante llama.cpp.

## Casos de uso

- Dictado por voz en aplicaciones de escritorio: integración en Quiet Type o en utilidades similares para convertir transcripciones espontáneas en mensajes listos para enviar. El modelo corre en local con 510 MB y sin conexión, lo que es adecuado para herramientas de privacidad estricta.
- Mensajería y correo electrónico: limpiar notas de voz antes de enviarlas como correo o mensaje. El modelo elimina dudas y reinicios manteniendo la intención final.
- Creación de recordatorios y tareas: transformar dictados como "recuérdame llamar al dentista mañana no, el jueves por la tarde" en una tarea clara con fecha y acción. La preservación de números y nombres es clave en este contexto.
- Notas rápidas para equipos: convertir actas informales dictadas en reuniones en resúmenes legibles con acciones y plazos.
- Preprocesamiento de entradas para pipelines de clientes: normalizar transcripciones de atención al cliente antes de enviarlas a un sistema de ticket, reduciendo la ambigüedad del texto original.
- Aplicaciones médicas o jurídicas con privacidad estricta: extraer la esencia de dictados sin salir del entorno local, cumpliendo requisitos de no envío de datos a servicios en la nube.
- Formación y accesibilidad: apoyar a personas con movilidad reducida que dependen del dictado por voz, generando texto limpio sin requerir conexión permanente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandarizados en la información disponible. La model card reporta una evaluación propia sobre 33 frases deliberadamente difíciles: 28 correctas, 2 con pérdida de información menor y 3 con el significado alterado.

## Requisitos de hardware

- Memoria: el archivo GGUF Q5_K_M ocupa 510 MB; la inferencia requiere aproximadamente 1 GB de VRAM/RAM cuando la ventana de contexto es reducida y crece con el número de tokens.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM puede ejecutar el modelo; no se requiere GPU dedicada para uso puntual, ya que puede ejecutarse en CPU.
- Cabida en GPU de consumo: sí, cabe en tarjetas como NVIDIA GTX 1650, RTX 3050, RTX 4060 o superiores, así como en Apple Silicon con suficiente memoria unificada.
- Despliegue: llama.cpp (`llama-server`) es la vía documentada; también puede ejecutarse con Ollama u otros servidores que acepten GGUF. No se menciona soporte oficial para vLLM o TGI en la información disponible.
- Latencia y throughput: no disponibles. Con 510 MB y 671 millones de parámetros, el throughput será alto en CPU y GPU de gama media, pero no se publican cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Enfoque |
|---|---|---|---|---|---|
| Tidy Up (musahyderr) | 671 M | 8192 | Ingles | Apache 2.0 | Limpieza de dictado |
| Qwen3.5 0.8B (base) | 671 M | no disponible | Multiple | Apache 2.0 | Chat general |
| Modelos de limpieza de texto de pequeñas dimensiones | no disponible | no disponible | no disponible | no disponible | no disponible |

Como referencia, Qwen3.5 0.8B es el modelo base del mismo tamaño y sirve como alternativa generalista para chat, aunque no está optimizado para dictado ni conserva las restricciones específicas de este ajuste. No se dispone de otras alternativas directamente comparables en la información proporcionada.

## Limitaciones y advertencias

- Es un modelo pequeño y comete errores: en la evaluación propia de 33 frases difíciles falló en 3 cambiando el significado y perdió detalles en 2.
- Riesgo de pérdida de información: los cambios de opinión pueden eliminar contenido que sí debía conservarse (por ejemplo, perder la reserva de una mesa al modificar el número de comensales).
- En mensajes largos puede detenerse antes de terminar.
- Solo inglés: no es un traductor y no ha sido entrenado más que en inglés.
- No es un asistente conversacional: reescribe lo dicho, no responde preguntas ni sigue instrucciones generales.
- Al usarse fuera de la aplicación Quiet Type, se recomienda añadir comprobaciones propias (números, nombres, negaciones y finales perdidos), ya que la aplicación original implementa validaciones por reglas.
- Aunque la licencia es Apache 2.0 y permite uso comercial, conviene revisar el archivo NOTICE para conocer los cambios respecto al modelo base y las contribuciones de terceros (Disfl-QA CC BY 4.0, llama.cpp MIT).
- Puede presentar sesgos heredados del modelo base y de los datos sintéticos generados por Qwen3.5 4B.
- En producción conviene revisar el texto antes de enviarlo, especialmente en comunicaciones sensibles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/musahyderr/tidy-up
- Repositorio Quiet Type: https://github.com/musahyderr/quiettype
- Modelo base Qwen3.5 0.8B: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Disfl-QA (Google Research): https://github.com/google-research-datasets/Disfl-QA
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Licencia CC BY 4.0 (Disfl-QA): https://creativecommons.org/licenses/by/4.0/
