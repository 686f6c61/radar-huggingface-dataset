# distil-labs/Qwen3.8-27B-flexible-chat-template

## Resumen

Qwen3.8-27B-flexible-chat-template es una variante del modelo Qwen/Qwen3.8-27B publicada por distil-labs que modifica unicamente la plantilla de chat (chat template) del modelo original. El cambio consiste en permitir mensajes de sistema (`system`) que no ocupan la primera posicion de la conversacion: en lugar de lanzar la excepcion `System message must be at the beginning.`, la plantilla renderiza el mensaje en su posicion con las etiquetas `<|im_start|>system ... <|im_end|>`. Los pesos, el tokenizador y el resto de la plantilla son identicos a los del modelo base.

El modelo es multimodal (pipeline `image-text-to-text`) y cuenta con 27.781.427.952 parametros segun los pesos en safetensors, con un repositorio de 55,6 GB. La relevancia de esta variante es practica: permite entrenar por ajuste fino (fine-tuning) a modelos estudiantes sobre conversaciones de agente en las que se insertan mensajes de sistema a mitad de la conversacion, un escenario que la plantilla original bloqueaba explicitamente.

La licencia es Apache 2.0, heredada del modelo base, y el modo de razonamiento (`enable_thinking`) funciona igual que en el original. No se dispone de informacion sobre idiomas soportados ni de resultados de benchmarks propios en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | transformer multimodal (heredada de Qwen/Qwen3.8-27B; detalles no disponibles) |
| Parametros totales | 27.781.427.952 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

La ficha del autor no describe la arquitectura interna del modelo base Qwen/Qwen3.8-27B; esta variante conserva integramente los pesos, el tokenizador y la plantilla de chat original, con una unica modificacion en `chat_template.jinja`. El cambio sustituye la excepcion que se lanzaba ante un mensaje de sistema no inicial por una representacion explicita del bloque `system` en la posicion en la que aparece. No se ha realizado ningun entrenamiento adicional sobre los pesos: el repositorio es un ajuste de plantilla, no un ajuste fino de parametros.

El proposito declarado por distil-labs es usar esta plantilla para ajustar modelos estudiantes sobre conversaciones de agente que anaden mensajes de sistema durante la conversacion. El modo de razonamiento se controla con el parametro `enable_thinking`, con el mismo comportamiento que en el modelo original. No se dispone de informacion sobre el volumen de datos de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto y conversacion multi-turno, heredadas del modelo base Qwen3.8-27B.
- Procesamiento de imagen y texto (pipeline `image-text-to-text`), lo que permite entrada multimodal.
- Modo de razonamiento activable mediante `enable_thinking`, con el mismo funcionamiento que el original.
- Soporte de mensajes de sistema en cualquier posicion de la conversacion, incluida la insercion a mitad de un dialogo.
- Compatibilidad con endpoints (`endpoints_compatible` segun las etiquetas del repositorio).
- Capacidades de tool calling, agentes y multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Ajuste fino de modelos estudiantes sobre conversaciones de agente: la plantilla permite insertar mensajes de sistema en mitad del dialogo, lo que facilita generar datos de entrenamiento con instrucciones de sistema cambiantes sin que la plantilla lance una excepcion.
- Investigacion sobre destilacion de modelos: al mantener los pesos originales y solo modificar la plantilla, sirve como punto de partida reproducible para experimentos de destilacion con conversaciones de agente.
- Evaluacion de plantillas de chat: permite comparar el comportamiento del modelo con mensajes de sistema intercalados frente al modelo base, aislando el efecto de la plantilla.
- Construccion de pipelines de agentes con instrucciones dinamicas: util cuando el orquestador necesita inyectar directrices de sistema a mitad de una conversacion (por ejemplo, cambio de herramienta o de politica) sin reiniciar el contexto.
- Prototipado de asistentes multimodales: al ser `image-text-to-text`, admite entradas de imagen y texto en el mismo flujo conversacional.
- Despliegue en entornos con transformers y endpoints compatibles: el formato safetensors y la libreria transformers permiten integrarlo en infraestructura existente sin conversiones adicionales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; con 27.781.427.952 parametros, los pesos en precision completa requieren del orden de 55,6 GB (tamano del repositorio), por lo que la inferencia en FP16/BF16 necesita al menos esa cantidad de memoria, sin contar cache de contexto.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no disponible; por el tamano de los pesos, no cabe en GPUs de consumo de 24 GB sin cuantizacion, y no se documentan formatos cuantizados en esta variante.
- Opciones de despliegue: transformers (libreria declarada) y endpoints compatibles segun las etiquetas del repositorio; vLLM, llama.cpp, Ollama o TGI no estan confirmados en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Diferencia clave |
|---|---|---|---|---|
| distil-labs/Qwen3.8-27B-flexible-chat-template | 27.781.427.952 | no disponible | apache-2.0 | Permite mensajes de sistema no iniciales |
| Qwen/Qwen3.8-27B | no disponible | no disponible | apache-2.0 | Modelo base; lanza excepcion si el mensaje de sistema no es el primero |
| Otras variantes de plantilla de Qwen | no disponible | no disponible | no disponible | No disponible en la informacion proporcionada |

## Limitaciones y advertencias

- La unica diferencia respecto al modelo base es la plantilla de chat; no se ha realizado ningun ajuste fino de pesos, por lo que las capacidades y limitaciones del modelo son las del original.
- Permitir mensajes de sistema intercalados puede alterar el comportamiento esperado del modelo, ya que la plantilla original asumia un unico mensaje de sistema inicial; no se documenta una evaluacion del impacto.
- No se dispone de informacion sobre sesgos conocidos, riesgo de alucinacion ni limitaciones de idioma.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar la licencia del modelo base enlazada por el autor.
- No se documentan formatos cuantizados ni requisitos de hardware, lo que dificulta planificar el despliegue en produccion.
- El repositorio tiene 0 likes y 4390 descargas en el momento de la consulta; es una publicacion reciente (creada el 2026-11-25) sin validacion comunitaria amplia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/distil-labs/Qwen3.8-27B-flexible-chat-template
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.8-27B/blob/main/LICENSE
