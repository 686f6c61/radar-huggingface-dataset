# ghorbelhamdi/gemma-4-E4B-buddy-GGUF

## Resumen

Gemma 4 E4B Buddy es un ajuste fino del modelo Gemma 4 E4B orientado a la actuación autónoma sobre teléfonos Android: interpreta instrucciones en lenguaje natural y las traduce en llamadas a herramientas (tool calling) para controlar la interfaz del dispositivo. Lo desarrolla Hamdi Ghorbel (@ghorbelhamdi) como participación en la competición White Circle Halo y se entrena con el framework Halo 1.3.0 sobre el conjunto de datos `halo-phone-agent-data`. La ficha que nos ocupa es la cuantización GGUF Q6_K del modelo base, generada con llama.cpp `b12800`, la misma versión del motor que emplea la aplicación Android del autor (Buddy).

El modelo base cuenta con 7.463.013.674 parámetros reales (aproximadamente 7,5 mil millones) según los pesos en safetensors, aunque la nomenclatura "E4B" sugiere una variante de la familia Gemma 4; la información disponible no aclara si se trata de una arquitectura densa o con mezcla de expertos. El repositorio GGUF ocupa 6,2 GB y contiene un único fichero de 6.172.080.192 bytes. Está pensado para ejecutarse en el propio teléfono, si bien el autor advierte que ese tamaño supera la memoria disponible en la mayoría de dispositivos junto con sus aplicaciones.

La relevancia de esta ficha es doble: por un lado, documenta un caso de uso muy concreto (agentes telefónicos con tool calling) y, por otro, sirve como referencia de despliegue de un modelo de ~7,5 B en formato GGUF con llama.cpp. El modelo solo declara inglés como idioma soportado y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (familia Gemma 4; densa o MoE sin confirmar) |
| Parametros totales | 7.463.013.674 (pesos safetensors del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | 49.152 tokens (configurado en el comando de llama-server de la model card) |
| Tipos de cuantizacion | Q6_K (6 bits, fichero GGUF de 6,2 GB) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (Q6_K); el modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo base es un ajuste fino de Gemma 4 E4B entrenado con el framework Halo 1.3.0 sobre el dataset `halo-phone-agent-data`, orientado a la actuación sobre teléfonos Android (phone-agent). La model card indica que se trata de "los mismos datos y receta" que la entrada Gemma 4 E2B Buddy aplicados a otro modelo base, en una sola ejecución y sin ajuste posterior. No se detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO; esa información no está disponible en la documentación proporcionada.

La ficha que nos ocupa es una cuantización Q6_K generada con llama.cpp `b12800`, la versión del motor que la aplicación Buddy para Android utiliza en el dispositivo. El autor advierte que este fichero no fue evaluado por sí mismo: las puntuaciones publicadas corresponden a los pesos en precisión completa. No se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional en inglés, con formato de chat compatible con plantillas Jinja (`--jinja`).
- Tool calling / function calling orientado a la automatización de la interfaz de Android.
- Actuación como agente de teléfono: interpretación de instrucciones de usuario y traducción a acciones sobre el dispositivo.
- Modo de razonamiento desactivable mediante el argumento `--reasoning off` del servidor llama.cpp (etiquetas think gestionadas por el motor).
- Soporte multilingüe limitado al inglés.
- No se documentan capacidades de visión, audio, matemáticas avanzadas ni generación de código más allá de lo que herede del modelo base.

## Casos de uso

- Automatización de tareas en Android: el modelo recibe una instrucción en lenguaje natural ("abre el correo y responde al último mensaje") y emite las llamadas a herramientas necesarias para manipular la interfaz; está entrenado específicamente para este escenario con el dataset `halo-phone-agent-data`.
- Asistente de accesibilidad en el teléfono: usuarios con dificultades motrices pueden dictar acciones que el modelo traduce en pulsaciones y gestos sobre la pantalla, aprovechando el soporte de tool calling.
- Agente conversacional multi-turno en el dispositivo: con una ventana de 49.152 tokens configurada en llama-server, puede mantener contexto de conversaciones largas y recordar pasos previos de una tarea.
- Pruebas de agentes telefónicos en competiciones: sirve como referencia reproducible para la competición White Circle Halo, ya que el autor publica el script de conversión a GGUF y las instrucciones de entrenamiento.
- Despliegue local en escritorio para desarrollo: mediante llama.cpp `b12800` con `-np 1`, útil para depurar prompts y herramientas antes de trasladar el modelo al teléfono.
- Integración en pipelines de CI para evaluar tool calling: el formato GGUF y el servidor compatible con la API de endpoints permiten automatizar pruebas de llamadas a funciones sin depender de servicios en la nube.
- Prototipado de asistentes de voz sobre Android: combinado con un motor de reconocimiento de voz externo, el modelo puede encadenar la transcripción con la ejecución de acciones en el dispositivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que el fichero GGUF no fue puntuado por sí mismo y que las puntuaciones del modelo base corresponden a los pesos en precisión completa, sin que se incluyan dichos valores en la información proporcionada.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: el fichero Q6_K ocupa 6,2 GB, por lo que se necesita al menos esa cantidad de memoria más el espacio para el contexto (49.152 tokens configurados incrementan notablemente el consumo de KV cache).
- El autor advierte que 6,2 GB "es más de lo que la mayoría de los teléfonos pueden mantener en memoria junto con sus aplicaciones", lo que limita el despliegue en dispositivos móviles de gama media.
- GPU de escritorio recomendadas: no disponible en la información; por tamaño, cabría esperar GPUs con 8-12 GB de VRAM o más, pero no se confirma.
- Cabe en GPU de consumo con al menos 8 GB de VRAM si se reduce el contexto, aunque este dato no está verificado en la documentación.
- Opciones de despliegue: llama.cpp `b12800` con `llama-server`, usando los argumentos `--jinja -c 49152 -np 1 --alias gemma-4-e4b --reasoning off`. El tag `endpoints_compatible` sugiere compatibilidad con la API de endpoints de Hugging Face.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Gemma 4 E4B Buddy (GGUF Q6_K) | 7.463.013.674 | 49.152 tokens (configurado) | Apache 2.0 | GGUF | Ajuste fino para agente telefónico Android |
| Gemma 4 E2B Buddy | no disponible | no disponible | Apache 2.0 | no disponible | Misma receta y datos sobre un modelo base menor; entrada principal del autor |
| Gemma 4 E4B (base) | no disponible | no disponible | no disponible | safetensors | Modelo base sin ajuste fino para agentes |

No se dispone de datos de rendimiento comparativos entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- El modelo solo declara soporte de inglés; no se garantiza un comportamiento correcto en castellano u otros idiomas.
- El fichero GGUF no ha sido evaluado de forma independiente: las métricas publicadas corresponden a los pesos en precisión completa, no a esta cuantización.
- El tamaño de 6,2 GB impide su uso en la mayoría de teléfonos junto con las aplicaciones del sistema, según advierte el propio autor.
- Es un resultado secundario de otra entrada (Gemma 4 E2B Buddy), entrenado en una sola ejecución y sin ajuste posterior, lo que puede limitar su robustez frente a variaciones de prompt.
- Riesgo de alucinación inherente a los modelos generativos, especialmente al mapear instrucciones ambiguas a llamadas de herramientas sobre la interfaz del teléfono.
- No se documentan sesgos conocidos ni evaluaciones de seguridad; al ser un agente que controla el dispositivo, los errores pueden tener consecuencias directas sobre el usuario.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Gemma tiene sus propios términos que conviene verificar antes de redistribuir.
- No se especifican requisitos de memoria para el contexto completo de 49.152 tokens, lo que puede provocar fallos por falta de memoria en dispositivos ajustados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ghorbelhamdi/gemma-4-E4B-buddy-GGUF
- Modelo base: https://huggingface.co/ghorbelhamdi/gemma-4-E4B-buddy
- Entrada relacionada (E2B Buddy): https://huggingface.co/ghorbelhamdi/gemma-4-E2B-buddy
- Dataset de entrenamiento: https://huggingface.co/datasets/ghorbelhamdi/halo-phone-agent-data
- Aplicación Android Buddy: https://github.com/ghorbelhamdi/buddy-android
- Framework Halo: https://github.com/whitecircle/halo
- Código de entrenamiento y conversión a GGUF: https://github.com/ghorbelhamdi/halo/tree/work/competition/phone_agent
