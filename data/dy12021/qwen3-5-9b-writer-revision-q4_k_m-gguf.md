# dy12021/Qwen3.5-9B-Writer-Revision-Q4_K_M-GGUF

## Resumen

Qwen3.5-9B-Writer-Revision-Q4_K_M-GGUF es un modelo de generacion de texto en chino especializado en edicion y revision de textos completos ("整篇改稿"). Lo publica el usuario dy12021 en Hugging Face como una adaptacion del modelo base Qwen/Qwen3.5-9B-Base, afinada mediante QLoRA por segmentos y posteriormente cuantizada a Q4_K_M para su distribucion en formato GGUF.

El modelo resuelve una tarea muy concreta: reordenar grupos de frases en torno al significado original, eliminar explicaciones redundantes, descripciones irrelevantes y cierres forzados, respetando el tono y los elementos factuales del texto. Su proposito es servir como editor chino de articulos completos, con instrucciones que se pasan en un JSON interno con campos como `text`, `context`, `style_guidance`, `strength_guidance` y `reference_style`.

El checkpoint publicado se denomina `polish-warm320` y corresponde al checkpoint de entrenamiento supervisado. El repositorio contiene unicamente el modelo de texto (sin capacidades multimodales) y esta pensado para ejecutarse localmente con llama.cpp, que soporta Qwen3.5 a partir de la version de prueba b13141.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivada de Qwen3.5-9B-Base, afinada con QLoRA por segmentos |
| Parametros totales | no disponible (el recuento de parametros del repo no esta verificado; no se infiere del tamano de pesos) |
| Parametros activos | no disponible (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | no disponible de forma explicita; el ejemplo de despliegue usa `-c 4096` |
| Tipos de cuantizacion | Q4_K_M (unica publicada en este repo) |
| Idiomas soportados | chino (`zh`) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (archivo `Qwen3.5-9B-Writer-Revision-Q4_K_M.gguf`, 5.681.010.560 bytes) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B-Base, un transformer de la familia Qwen3.5, y se somete a un ajuste fino con QLoRA por segmentos. Tras el ajuste, los pesos se fusionan con la base y se cuantizan a Q4_K_M para su publicacion en GGUF. El checkpoint liberado es `polish-warm320`, correspondiente a la variante supervisada.

La model card indica que la eleccion entre checkpoints se baso en una prueba de desarrollo de generacion de frases: la version supervisada aprobo 13 de 20 casos frente a 7 de 20 de la ultima version adversarial, motivo por el cual se selecciono la supervisada. El autor advierte que esa prueba es una muestra con decodificacion greedy y no permite estimar la tasa de exito real. La model card tambien menciona que el servicio experimental empleado durante el desarrollo incluye procesamiento adicional y que cargar el GGUF directamente no ofrece el endpoint `/v1/express` que utiliza el proyecto Skill asociado.

## Capacidades

- Generacion y edicion de texto en chino: reescritura de grupos de frases, fusion y eliminacion de parrafos, y reorganizacion de contenido segun el proposito expresado en las instrucciones.
- Respeto de restricciones explicitas: proteccion de citas textuales, cifras, negaciones, condiciones, incertidumbre, nombres de secciones y `protected_spans` indicados por el usuario.
- Conservacion del estilo y el ritmo del autor cuando se le indica, incluyendo detalles sensoriales, pausas y anticipaciones con funcion sustantiva.
- Capacidad de devolver el texto sin cambios cuando el original ya es conciso y natural.
- Modo de razonamiento desactivable mediante `chat_template_kwargs.enable_thinking: false` en la peticion.
- Interfaz conversacional compatible con el endpoint `/v1/chat/completions` de llama-server.
- No se documentan capacidades de tool calling, agentes, vision, audio ni matematica avanzada.

## Casos de uso

- Edicion integral de articulos en chino: el modelo recibe el texto completo en el campo `text` del JSON de usuario y devuelve una version revisada que elimina repeticiones y cierres forzados; es adecuado porque su entrenamiento se centra precisamente en esa tarea de revision por segmentos.
- Revision editorial de columnas y ensayos: con `context` indicando el publico y el proposito, el modelo ajusta la densidad y el orden de los argumentos sin anadir transiciones artificiales.
- Limpieza de traducciones o borradores generados por IA: elimina frases de relleno, aperturas vacias y explicaciones redundantes que suelen aparecer en textos sinteticos.
- Verificacion de integridad factual tras una reescritura: gracias a la instruccion de comprobar citas, cifras, negaciones y condiciones, sirve como paso de control en un pipeline editorial antes de publicar.
- Integracion en un flujo local con llama.cpp: el ejemplo de la model card levanta `llama-server` en el puerto 18798 y envia peticiones con `curl`, lo que permite incorporar la revision a un script o editor sin depender de servicios en la nube.
- Prototipado de asistentes de escritura para redaccion en chino: al ser un GGUF cuantizado a Q4_K_M, puede ejecutarse en equipos modestos y servir como base para experimentar con plantillas de edicion.
- Revision de guiones o relatos cortos: el modelo puede conservar giros, pausas y anticipaciones mientras recorta descripciones que solo explican emociones de acciones o dialogos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La unica metrica reportada es interna: en una prueba de desarrollo de generacion de frases, el checkpoint supervisado aprobo 13 de 20 casos y la ultima version adversarial 7 de 20. El autor aclara que se trata de una muestra con decodificacion greedy y que no permite estimar la tasa de exito.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo GGUF ocupa 5.681.010.560 bytes (aproximadamente 5,68 GB); la model card indica que la inferencia requiere memoria adicional mas alla del peso.
- GPU recomendadas: no disponibles en la informacion proporcionada. El ejemplo de despliegue usa `-ngl 99`, lo que descarga todas las capas en GPU, pero no se especifica un modelo concreto de GPU.
- Compatibilidad con GPU de consumo: no confirmada de forma explicita; con un peso de unos 5,68 GB en Q4_K_M es plausible en GPU de consumo con al menos 8 GB de VRAM, pero el dato no esta verificado en la informacion disponible.
- Opciones de despliegue: llama.cpp (probado con la version b13141) mediante `llama-server`; la model card tambien menciona que se puede usar en CPU pura con `-ngl 0`.
- Latencia y throughput: no disponibles. En el ejemplo de la model card se usa `-c 4096`, `temperature: 0` y `max_tokens: 320`, pero no se reportan tiempos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-9B-Writer-Revision-Q4_K_M-GGUF | no disponible | no disponible (ejemplo con `-c 4096`) | Edicion de texto en chino (QLoRA sobre Qwen3.5-9B-Base) | apache-2.0 | Hugging Face, GGUF |
| Qwen/Qwen3.5-9B-Base | no disponible | no disponible | Modelo base generalista en el que se basa este ajuste | apache-2.0 (segun el repo derivado) | Hugging Face |
| Otros modelos de edicion de texto en chino | no disponible | no disponible | Revision y reescritura | no disponible | no disponible |

No se dispone de datos suficientes para comparar rendimiento con alternativas equivalentes; la informacion proporcionada solo identifica el modelo base Qwen/Qwen3.5-9B-Base.

## Limitaciones y advertencias

- El modelo esta especializado en chino (`zh`); no se documenta soporte para otros idiomas.
- El alcance es exclusivamente edicion de texto: no se documentan capacidades de codigo, matematicas, vision, audio ni tool calling.
- El recuento de parametros del repositorio no esta verificado y no debe inferirse del tamano de pesos.
- La model card advierte de que el servicio experimental usado en el desarrollo incluye procesamiento adicional; cargar el GGUF directamente no ofrece el endpoint `/v1/express` del proyecto Skill.
- El resultado de la prueba interna (13/20 en el checkpoint supervisado) es una muestra con decodificacion greedy y no permite estimar la tasa de exito en produccion.
- El autor indica que la seleccion de candidatos y las comprobaciones de proteccion del servidor influyen en el resultado, por lo que el comportamiento puede variar segun el entorno de despliegue.
- La licencia apache-2.0 permite uso comercial, pero deben revisarse los archivos LICENSE y NOTICE del repositorio para las condiciones de modificacion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica una validacion comunitaria muy limitada.

## Enlaces

- Hugging Face: https://huggingface.co/dy12021/Qwen3.5-9B-Writer-Revision-Q4_K_M-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B-Base
- Proyecto chinese-writer-skill (resultados y entrenamiento): https://github.com/dy12021/chinese-writer-skill/blob/main/RESULTS.md
- Proyecto chinese-writer-skill (repositorio): https://github.com/dy12021/chinese-writer-skill
- llama.cpp (releases, version de prueba b13141): https://github.com/ggml-org/llama.cpp/releases
