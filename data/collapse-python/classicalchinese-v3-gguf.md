# collapse-python/ClassicalChinese-v3-GGUF

## Resumen

ClassicalChinese-v3-GGUF es la distribucion en formato GGUF del modelo ClassicalChinese-V3, un modelo conversacional de pequeno tamano especializado en chino clasico (wenyanwen, 文言文), desarrollado por el usuario collapse-python. El modelo resuelve la tarea de responder preguntas, explicar textos clasicos y mantener conversaciones breves en chino clasico, con entrada en chino tradicional o simplificado y salida en chino clasico tradicional. Los pesos completos en safetensors y el codigo de modelo personalizado para Transformers se publican en un repositorio separado.

Segun los metadatos del Hub, el modelo cuenta con 247.790.592 parametros y el repositorio GGUF ocupa 1,5 GB, repartido en cuatro ficheros de cuantizacion: NVFP4 (207,64 MiB), Q4_K_M (173,81 MiB), Q8_0 (251,87 MiB) y F32 (843,02 MiB). La ficha interna etiqueta el modelo con Muse-Glimmer y nvfp4, aunque no se detalla la arquitectura subyacente.

Su relevancia practica es acotada pero concreta: es un modelo pequeno, desplegable en CPU o GPU de consumo, orientado a un nicho linguistico especifico y con plantilla de chat embebida en el GGUF (formato `問：...` / `答：`). El repositorio no registra descargas ni likes en el momento de la consulta y fue creado el 1 de enero de 2027.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (el autor indica un modelo de caracteres de pequeno tamano; no se detalla transformer, MoE ni SSM) |
| Parametros totales | 247.790.592 |
| Parametros activos | No aplica (no se declara MoE) |
| Longitud de contexto | No disponible (el ejemplo de despliegue usa `-c 512`) |
| Tipos de cuantizacion | NVFP4 (QAT, 207,64 MiB), Q4_K_M (173,81 MiB), Q8_0 (251,87 MiB), F32 (843,02 MiB) |
| Idiomas soportados | zh (chino clasico; entrada en chino tradicional o simplificado, salida en chino clasico tradicional) |
| Licencia | AGPL-3.0 |
| Formato de pesos | GGUF (y safetensors en el repositorio `collapse-python/ClassicalChinese-V3`) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna ni el proceso de entrenamiento. La model card solo indica que se trata de un modelo de caracteres de pequeno tamano (small character-level model) y que la variante QNVFP4 corresponde a una version de despliegue con cuantizacion NVFP4 entrenada con QAT (quantization-aware training). El fichero F32 se presenta como referencia y fuente de las cuantizaciones.

La plantilla de chat esta embebida en el GGUF: formatea el mensaje del usuario como `問：{ contenido }\n` y anade `答：` al generar. El ejemplo de despliegue incluido en la model card recomienda `--temp 0.10 --top-p 0.90 --top-k 40 --repeat-penalty 1.10 --repeat-last-n 128 -ngl 99 -c 512 --jinja`. No se publican datos sobre numero de tokens de entrenamiento, composicion del dataset, ni si hubo RLHF/DPO.

## Capacidades

- Generacion de texto en chino clasico (wenyanwen) en caracteres tradicionales.
- Acepta entrada en chino clasico tradicional y simplificado.
- Preguntas y respuestas en chino clasico con formato conversacional `問：`/`答：`.
- Explicacion de textos clasicos y discusion de ideas (la model card menciona "義理", interpretacion del sentido de pasajes).
- Conversacion breve en chino clasico (dialogos cortos).
- Compatibilidad con la API conversacional del Hub (`endpoints_compatible` en las etiquetas).
- No se declara soporte de tool calling, function calling, agentes, vision, audio, matematica avanzada ni capacidades multilingues fuera del chino.

## Casos de uso

- Practica de chino clasico para estudiantes: el modelo responde preguntas cortas con formato `問：`/`答：`, lo que facilita integrarlo en ejercicios de lectura guiada y correccion de interpretacion de pasajes.
- Explicacion de fragmentos de textos clasicos: pregunta directa sobre el sentido de una frase; el modelo devuelve respuesta en chino clasico tradicional. Util en herramientas de consulta rapida con presupuesto de hardware minimo.
- Chat conversacional de nicho en un portal educativo: el GGUF embebido con plantilla `問：`/`答：` permite desplegar un servicio conversacional en chino clasico con `llama-server` en una unica instancia y `-c 512`.
- Pruebas de calidad y evaluation de modelos en chino clasico: al ocupar 173,81 MiB en Q4_K_M, sirve como sistema de referencia ligero para comparar distintas cuantizaciones (Q4_K_M, Q8_0, NVFP4) o para experimentos de destilacion.
- Prototipado de asistentes tematicos en ensenanza de la literatura china: integrable en aplicaciones locales con llama.cpp u Ollama en equipos sin GPU dedicada, dado su tamano inferior a 250 MiB por fichero.
- Investigacion en modelado de chino clasico: el repositorio safetensors con codigo de modelo personalizado en `collapse-python/ClassicalChinese-V3` permite reentrenar o ajustar el modelo para tareas especificas de procesamiento de textos clasicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: la model card no la indica; por tamano de fichero, la variante Q4_K_M ocupa 173,81 MiB, Q8_0 251,87 MiB, NVFP4 207,64 MiB y F32 843,02 MiB.
- GPU recomendadas: no disponibles en la informacion; el ejemplo de despliegue usa `-ngl 99`, lo que sugiere cargar todas las capas en GPU, pero no se especifica modelo de GPU.
- Cabida en GPU de consumo: previsiblemente si en cualquier GPU de consumo (incluidas integradas) por el tamano inferior a 1 GiB, aunque el dato no se declara.
- Opciones de despliegue: `llama-server` (llama.cpp), con plantilla Jinja (`--jinja`); tambien es compatible con el ecosistema GGUF habitual (Ollama, llama.cpp) y con los endpoints conversacionales del Hub.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de modelos comparables identificados en la informacion proporcionada.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| ClassicalChinese-v3-GGUF | 247.790.592 | No disponible (ejemplo con 512) | AGPL-3.0 | GGUF en Hub, repositorio creado en 2027 |
| Alternativas de chino clasico | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Modelo de caracteres de pequeno tamano: no garantiza conocimiento moderno, razonamiento largo ni exactitud historica, segun la propia model card.
- Las entradas en chino vernaculo (baihua) o no clasicas pueden producir respuestas inestables.
- La salida esperada es en chino clasico tradicional, lo que puede no ajustarse a usuarios que esperen chino moderno o simplificado.
- La licencia AGPL-3.0 impone obligaciones de copyleft sobre el codigo que distribuya el modelo modificado; conviene revisar las implicaciones para uso comercial y para servicios en red.
- El modelo se publica con fecha de creacion 1 de enero de 2027 y sin descargas ni likes registrados en el momento de la consulta; no hay evidencia publica de evaluacion independiente.
- No se declara soporte de tool calling, agentes ni vision; no debe asumirse para integrarlo en pipelines automatizados.
- No se dispone de informacion sobre sesgos, toxicidad ni alineacion del modelo.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/collapse-python/ClassicalChinese-v3-GGUF
- Hugging Face (safetensors y codigo de modelo): https://huggingface.co/collapse-python/ClassicalChinese-V3
