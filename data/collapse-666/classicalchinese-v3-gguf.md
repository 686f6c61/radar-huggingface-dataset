# collapse-666/ClassicalChinese-v3-GGUF

## Resumen

ClassicalChinese-v3-GGUF es la distribucion en formato GGUF del modelo ClassicalChinese-V3, un modelo conversacional de caracteres especializado en chino clasico (wenyanwen) desarrollado por el usuario collapse-666. El modelo resuelve un nicho concreto: mantener conversaciones de pregunta y respuesta en chino clasico, con entrada en chino tradicional o simplificado y respuesta generada en chino clasico tradicional mediante un formato fijo de turnos `問：` / `答：`.

Con 247.790.592 parametros y un contexto de 512 tokens documentado en el ejemplo de despliegue, se trata de un modelo pequeno de nivel caracter, disenado para ejecutarse en hardware muy modesto. El repositorio incluye cuatro variantes de cuantizacion: NVFP4 (con entrenamiento consciente de cuantizacion, QAT), Q4_K_M, Q8_0 y F32 como referencia. Es relevante para desarrolladores que quieran integrar un asistente de chino clasico en local, en entornos con poca VRAM o incluso en CPU, y para investigadores que necesiten una linea base compacta de generacion en literatura clasica china. Los pesos safetensors originales y el codigo de modelo personalizado para Transformers se publican en el repositorio `collapse-python/ClassicalChinese-V3`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de caracteres de tipo transformer, segun la libreria de origen personalizada para Transformers; detalles no publicados) |
| Parametros totales | 247.790.592 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (valor usado en el ejemplo de despliegue con `-c 512`; maximo documentado no disponible) |
| Tipos de cuantizacion | NVFP4 (QAT), Q4_K_M, Q8_0, F32 |
| Idiomas soportados | chino (zh): chino clasico en caracteres tradicionales y simplificados |
| Licencia | AGPL-3.0 |
| Formato de pesos | GGUF (tambien safetensors en el repositorio hermano `collapse-python/ClassicalChinese-V3`) |

## Arquitectura y entrenamiento

La model card no publica detalles de la arquitectura interna del modelo: no se especifica si es un transformer puro, el numero de capas, la dimension de oculto ni el mecanismo de atencion. Lo que si indica es que se trata de un modelo pequeno de nivel caracter, lo que implica que la tokenizacion se realiza por caracteres y explica el tamano de vocabulario reducido asociado a un modelo de 247,8 millones de parametros. Los pesos safetensors originales y el codigo de modelo personalizado para Transformers se encuentran en el repositorio `collapse-python/ClassicalChinese-V3`.

En cuanto al entrenamiento, la informacion disponible es minima: se menciona una variante NVFP4 con QAT (entrenamiento consciente de cuantizacion), lo que indica que al menos parte del proceso de entrenamiento o ajuste considero la precision de 4 bits para inferencia. No se documentan volumen de tokens de entrenamiento, composicion del dataset, tecnicas de alineacion como RLHF o DPO, ni innovaciones tecnicas adicionales. El unico dato operativo relevante es el formato conversacional embebido en la plantilla de chat de GGUF: el modelo espera `問：{contenido}\n` y completa con `答：`, con parametros de muestreo recomendados de temperatura 0,10, top-p 0,90, top-k 40 y penalizacion de repeticion 1,10 sobre los ultimos 128 tokens.

## Capacidades

- Generacion de texto en chino clasico: responde en wenyanwen en caracteres tradicionales ante entradas en chino clasico tradicional o simplificado.
- Conversacion en formato de pregunta y respuesta mediante la plantilla de chat embebida en el GGUF (`問：` / `答：`).
- Explicacion de textos clasicos (名篇释義), segun la propia model card.
- Razonamiento y comentario sobre principios clasicos (義理) en respuestas breves.
- Dialogo breve en chino clasico.
- Ejecucion local en entornos con recursos muy limitados gracias a su tamano (menos de 210 MiB en Q4_K_M).
- Compatibilidad con endpoints (tag `endpoints_compatible`) y despliegue mediante `llama-server` con soporte de plantilla `--jinja`.
- No soporta: tool calling, function calling, agentes, razonamiento multi-paso largo, vision, audio ni generacion de codigo, segun la informacion disponible.

## Casos de uso

- Asistente de estudio de chino clasico en local: un estudiante puede formular preguntas en chino tradicional o simplificado y recibir respuestas en wenyanwen con el formato `問：` / `答：`, ejecutando el modelo en un portatil con la cuantizacion Q4_K_M de 173,81 MiB.
- Explicacion de textos clasicos: dado un fragmento de una obra clasica, el modelo genera una glosa o comentario breve sobre su significado, tarea para la que el autor lo declara adecuado.
- Practica de conversacion en registro clasico: aplicaciones educativas pueden ofrecer un interlocutor que responde en chino clasico, con temperatura baja (0,10) para mantener la coherencia del registro.
- Integracion en pipelines de e-learning mediante API HTTP: el ejemplo de la model card muestra `llama-server` escuchando en `0.0.0.0:8080` con alias `ClassicalChinese`, lo que permite exponerlo como servicio compatible con OpenAI endpoints dentro de una plataforma educativa.
- Investigacion sobre generacion de texto en chino clasico: linea base compacta de 247,8 millones de parametros y nivel caracter para comparar tecnicas de cuantizacion (NVFP4 QAT frente a Q4_K_M y Q8_0) en un dominio linguistico especializado.
- Pruebas de despliegue en hardware sin GPU: al caber en CPU con cuantizaciones de 4 y 8 bits, sirve para validar infraestructura de inferencia (llama.cpp, llama-server) en entornos restringidos antes de escalar a modelos mayores.
- Demostraciones educativas de plantillas de chat: el GGUF incluye una plantilla Jinja que formatea la entrada y fuerza el prefijo de respuesta `答：`, util para ensenar como se controla el formato de salida mediante plantillas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 0,3 GB con Q4_K_M (archivo de 173,81 MiB), alrededor de 0,25 GB con Q8_0 (251,87 MiB) y 0,21 GB con NVFP4 (207,64 MiB); el archivo F32 de 843,02 MiB requiere menos de 1 GB.
- GPU recomendadas: no se especifican; cualquier GPU consumer con al menos 1 GB de VRAM es suficiente (por ejemplo, GTX 1650, RTX 3060, RTX 4090), y el modelo cabe tambien en iGPU.
- Cabe en GPU consumer: si, practicamente en cualquier GPU consumer actual, y tambien en CPU.
- Opciones de despliegue: llama.cpp y llama-server (documentado en la model card con `-ngl 99 -c 512 --jinja`); compatible con Ollama y otros frontends basados en GGUF no documentados por el autor.
- Latencia y throughput estimados: no disponibles; el autor no publica mediciones.

## Comparativa con modelos similares

No se han identificado modelos comparables directamente especializados en chino clasico de tamano similar en la informacion proporcionada.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| ClassicalChinese-v3-GGUF (collapse-666) | 247.790.592 | 512 tokens documentados | AGPL-3.0 | GGUF y safetensors publicados |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo pequeno de nivel caracter: el autor advierte explicitamente de que no garantiza conocimiento moderno, razonamiento extenso ni precision historica.
- Entradas en chino vernaculo (baihua) o en otros idiomas pueden producir respuestas inestables; el modelo esta pensado para entrada en chino clasico.
- Riesgo de alucinacion en datos historicos, fechas y atribuciones de obras; no debe usarse como fuente factual sin verificacion.
- Ventana de contexto muy corta en la configuracion documentada (512 tokens), lo que limita conversaciones largas y documentos extensos.
- Licencia AGPL-3.0: impone obligaciones de copyleft fuerte, incluyendo la publicacion del codigo fuente de obras derivadas y, en el caso de uso en red, del codigo del servicio; conviene revisar el cumplimiento antes de integrarlo en productos comerciales o servicios alojados.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta y fue creado el 1 de enero de 2027, sin historial de mantenimiento ni evaluaciones de terceros.
- La arquitectura interna y el proceso de entrenamiento no estan documentados, lo que dificulta auditar sesgos linguisticos o de contenido del corpus de entrenamiento.
- No dispone de soporte de tool calling, vision ni otras capacidades multimodales.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/collapse-666/ClassicalChinese-v3-GGUF
- Repositorio con safetensors y codigo Transformers: https://huggingface.co/collapse-python/ClassicalChinese-V3
