# dryson/redmask-1.0-chat

## Resumen

redmask-1.0-chat es un modelo de lenguaje conversacional de tipo GPT-2 desarrollado por el usuario dryson, entrenado desde cero (from scratch) sobre inicialización aleatoria, sin partir de ningún modelo base de terceros. Se trata de la variante orientada a chat y agentes de redmask-1.0, ajustada sobre 40.000 conversaciones multiturno y trayectorias de herramientas en 8 idiomas, y que aprende un formato estilo ChatML con marcadores textuales de análisis, invocación de herramientas y verificación.

Con 42,5 millones de parámetros totales y un repositorio de 0,2 GB, el modelo es deliberadamente pequeño: se entrenó en una única GPU T4 con 600 pasos, partiendo de una pérdida de 2,53 y terminando en 0,02, lo que el propio autor atribuye a una memorización intensa de la plantilla. No se publican datos sobre longitud de contexto, tokenizador, composición del corpus ni resultados de evaluación.

Su relevancia es limitada y de carácter experimental: sirve como ejemplo de ajuste conversacional y de formato de agentes sobre un modelo diminuto, pero el propio autor lo describe como un prototipo que mezcla idiomas, repite plantillas aprendidas y no implementa function calling real. No debe confundirse con un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT-2 (transformer decoder-only, según la librería transformers y el tag gpt2) |
| Parametros totales | 42.521.600 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF ni cuantizadas) |
| Idiomas soportados | 8 idiomas según la model card, sin especificar cuáles |
| Licencia | MIT (según la model card; el campo de licencia del repositorio figura como no disponible) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only de tipo GPT-2, con 42,5 millones de parámetros, gestionado mediante la librería transformers. Los pesos provienen de un entrenamiento desde inicialización aleatoria, sin modelo base de terceros. La variante chat se ajustó sobre 40.000 conversaciones multiturno y trayectorias de herramientas en 8 idiomas, con un formato ChatML que incluye etiquetas de sistema, usuario, asistente y herramienta, además de marcadores textuales como [ANALYSE], [TOOL], [VERIFY] y [DONE].

El ajuste consistió en 600 pasos sobre una única GPU T4, con una pérdida que descendió de 2,53 a 0,02. Esa caída tan pronunciada indica, según el propio autor, una memorización fuerte de la plantilla de conversación más que una mejora general de capacidades. No se documentan datos sobre volumen de tokens de entrenamiento, composición del corpus, técnicas de alineación (RLHF, DPO) ni innovaciones arquitectónicas como atención lineal o decodificación especulativa.

## Capacidades

- Generación de texto conversacional en formato ChatML con roles de sistema, usuario, asistente y herramienta.
- Seguimiento de un formato de agente con marcadores textuales de análisis, invocación de herramienta y verificación.
- Soporte declarado de 8 idiomas, aunque sin especificar cuáles ni con qué calidad por idioma.
- Capacidad de mantener conversaciones multiturno dentro de los límites del ajuste recibido.
- No implementa tool calling ni function calling reales: las herramientas son únicamente marcadores de texto, sin ejecución ni sandbox.
- No dispone de modo de razonamiento extendido, visión, audio ni otras capacidades multimodales.
- No está alineado ni ajustado a instrucciones más allá del pequeño conjunto sintético de conversaciones.

## Casos de uso

- Experimentación educativa sobre ajuste conversacional: sirve para estudiar cómo un modelo diminuto aprende una plantilla ChatML y qué efectos tiene la memorización de plantilla en la generación, gracias a su tamaño reducido y a su entrenamiento reproducible en una T4.
- Pruebas de formato de agentes en pipelines de investigación: permite validar parsers y formateadores que esperan marcadores [TOOL], [VERIFY] y [DONE] antes de integrarlos con modelos mayores, ya que el modelo emite esos marcadores de forma consistente.
- Docencia sobre entrenamiento from scratch: su licencia MIT y sus 42,5 millones de parámetros lo hacen adecuado para demostraciones en aula sobre inicialización aleatoria, pérdida y sobreajuste.
- Generación de texto de relleno o sintético en entornos de prueba: puede producir respuestas con estructura conversacional para pruebas de interfaz o de sistemas de mensajería, sin coste de inferencia relevante.
- Evaluación de robustez multilingüe en prototipos: permite observar cómo un modelo pequeño mezcla idiomas y repite plantillas, útil para diseñar detectores de deriva lingüística en sistemas mayores.
- Base para experimentos de destilación o comparación de arquitecturas: al ser un GPT-2 pequeño entrenado desde cero, sirve como línea base de referencia en estudios comparativos de arquitecturas decoder-only.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precisión completa (42,5 millones de parámetros en fp32 ocupan aproximadamente 170 MB de pesos); en fp16, alrededor de 85 MB.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el propio autor entrenó en una NVIDIA T4.
- Cabe holgadamente en GPU consumer: RTX 3060, RTX 4060, RTX 4090, e incluso en CPU para inferencia interactiva.
- Opciones de despliegue: transformers (vía AutoModelForCausalLM), text-generation-inference según los tags del repositorio, y endpoints compatibles. No se documentan pesos GGUF para llama.cpp u Ollama.
- Latencia y throughput estimados: no disponibles; por el tamaño del modelo, la latencia debería ser de milisegundos en GPU, pero no se han publicado medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| redmask-1.0-chat | 42,5 M | no disponible | MIT | Hugging Face | GPT-2 from scratch, prototipo conversacional |
| GPT-2 small (OpenAI) | 124 M | 1024 tokens | MIT | Hugging Face, OpenAI | Modelo base generalista, sin ajuste conversacional específico |
| DistilGPT-2 | 82 M | 1024 tokens | Apache 2.0 | Hugging Face | Destilado de GPT-2, orientado a generación de texto |
| TinyLlama-1.1B-Chat | 1,1 B | 2048 tokens | Apache 2.0 | Hugging Face | Ajustado a chat, mucho mayor y con mejor calidad conversacional |

La comparación es aproximada: no se dispone de datos de rendimiento de redmask-1.0-chat que permitan una comparación cuantitativa con estas alternativas.

## Limitaciones y advertencias

- Prototipo declarado por el propio autor: mezcla idiomas y repite plantillas aprendidas durante el entrenamiento.
- Las herramientas son marcadores de texto únicamente: no hay function calling real ni sandbox de ejecución.
- No está alineado ni ajustado a instrucciones más allá del conjunto sintético pequeño, por lo que la calidad de respuesta fuera de la plantilla es muy limitada.
- Riesgo elevado de alucinación y de respuestas incoherentes fuera de los patrones memorizados.
- Sesgos conocidos: no disponibles; no se documenta ninguna evaluación de sesgos.
- Limitaciones de contexto e idioma: no se especifica la longitud de contexto ni los 8 idiomas concretos soportados.
- Licencia MIT según la model card, aunque el campo de licencia del repositorio figura como no disponible; conviene verificar antes de un uso comercial.
- El propio autor advierte de que escalar el corpus a 180.000 millones de tokens y el modelo a unos 5.000 millones de parámetros es un elemento de hoja de ruta, no una característica de este checkpoint.

## Enlaces

- Hugging Face: https://huggingface.co/dryson/redmask-1.0-chat
