# infosave/Embryo-340M-cmf

## Resumen

Embryo-340M es un modelo de lenguaje de 340 millones de parámetros (170 millones activos por token) desarrollado por infosave, construido desde cero sobre 37.500 millones de tokens sin reutilizar pesos de otros modelos. Se presenta como el núcleo de comandos de un agente: llama a herramientas en formato OpenAI, recupera tarjetas de referencia y delega la aritmética exacta al motor de ejecución. Emplea una arquitectura propia (denominada cmf, con atención tipo o1-attention y enrutamiento por resonancia) y un formato de fichero propietario del runtime cortiq.

Su propuesta diferencial es la memoria constante: 20,1 MB de estado por secuencia independientemente de la longitud de contexto, desde 512 hasta 131.072 tokens, con un crecimiento del proceso de solo 6 MB. En una MacBook Air M4 sin ventilador mantiene 195-227 tok/s en decodificación. El modelo prioriza el uso de herramientas y el seguimiento de instrucciones estructuradas sobre el conocimiento factual y el razonamiento largo, que son sus puntos débiles declarados.

Se distribuye en versión alpha de prueba bajo licencia Apache 2.0, únicamente en inglés, y está pensado para integrarse en pipelines de agentes donde la precisión numérica y el formato de las llamadas a herramientas importan más que la fluidez conversacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Propietaria cmf (o1-attention, resonance-routing); transformer con enrutamiento |
| Parametros totales | 340 M |
| Parametros activos | 170 M por token |
| Longitud de contexto | 512 a 131.072 tokens (memoria constante) |
| Tipos de cuantizacion | q8_2f (348 MB) y f16 (685 MB) |
| Idiomas soportados | Ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | cmf (formato propietario del runtime cortiq) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura propia bautizada como cmf, con mecanismos de atención tipo o1-attention y enrutamiento por resonancia (resonance-routing), que activa 170 de los 340 millones de parámetros por token. El estado por secuencia se mantiene en 20,1 MB sea cual sea la longitud del contexto, lo que permite pasar de 512 a 131.072 tokens con un crecimiento total del proceso de solo 6 MB. El formato de pesos es propietario (cmf) y requiere el runtime cortiq (versión 0.9.27 o superior) para su ejecución.

El entrenamiento se realizó desde cero sobre 37.500 millones de tokens, sin pesos heredados de otros modelos. El autor indica que el modelo fue entrenado específicamente como núcleo de comandos de un agente, con entrenamiento en llamadas a herramientas (tool training) que elevó el rendimiento en BFCL v4 del 25,7 % al 33,7 %. No se detalla la composición del dataset ni si hubo fases de RLHF o DPO. El fichero incorpora su propia plantilla de chat y decodificación greedy por defecto. Antes de responder, el modelo suele emitir un bloque con etiquetas think que el servidor devuelve por separado como `reasoning_content`.

## Capacidades

- Generación de texto en inglés, con fluidez conversacional limitada (el propio autor la califica como su punto más débil).
- Llamada a funciones en formato OpenAI: devuelve `tool_calls` estructurados con nombre y argumentos en JSON.
- Uso de herramientas de motor (`calc` y `table`) para aritmética exacta con racionales: operaciones de count, sum, min, max, mean, get, argmax, argmin y diff sobre columnas y filas de salidas pegadas.
- Recuperación de tarjetas de referencia mediante `lookup`: rellena la plantilla de la tarjeta y ejecuta el comando con `terminal`; responde `NONE` cuando ninguna tarjeta encaja, en lugar de inventar un comando.
- Razonamiento multi-paso con hasta cuatro rondas de herramientas consecutivas en el servidor.
- Seguimiento de instrucciones estructuradas (IFEval prompt-level strict: 25,3 %).
- Capacidad de abstención: responde en texto plano en el 35,8 % de las peticiones en las que ninguna herramienta encaja.
- Modo de razonamiento previo mediante etiquetas think, expuesto como `reasoning_content` en la API.
- No dispone de visión, audio ni capacidades multimodales.

## Casos de uso

- Automatización de operaciones sobre salidas de shell: el usuario pega la salida de `df -h`, `ls -l` o `wc -l` y pregunta por totales o recuentos; el modelo emite una llamada `table` y el motor devuelve el número exacto (por ejemplo, 611 líneas o 110 GB usados).
- Agentes de línea de comandos con tarjetas de referencia: ante una petición operativa, el modelo recupera la tarjeta adecuada con `lookup`, rellena su plantilla y ejecuta el comando con `terminal`, evitando comandos inventados gracias a la respuesta `NONE`.
- Integración en asistentes de voz o domótica: con herramientas como `set_volume`, el modelo devuelve la llamada estructurada con los argumentos correctos, adecuado por su bajo coste de memoria y su latencia en hardware consumer.
- Backend de function calling en aplicaciones web: el servidor compatible con OpenAI (`/v1/chat/completions`) permite sustituir el modelo por Embryo-340M en flujos existentes que ya consuman `tool_calls`.
- Procesamiento de logs y auditoría de sistemas: con contexto de hasta 131.072 tokens y memoria constante, puede analizar salidas extensas de comandos sin que el consumo de estado crezca con la longitud.
- Enrutamiento de peticiones en pipelines de agentes: su capacidad de decidir cuándo no llamar a una herramienta (35,8 % de acierto en abstención) lo hace útil como primera etapa que clasifica si una petición requiere acción o respuesta directa.
- Prototipado en hardware de bajo consumo: 195-227 tok/s en una MacBook Air M4 sin ventilador y 348 MB en disco permiten desplegarlo en portátiles o dispositivos edge para pruebas de agentes.

## Benchmarks y rendimiento

| Benchmark | Resultado | Referencia previa (antes de entrenamiento en herramientas) |
|---|---|---|
| BFCL v4 (1.298 llamadas) | 33,7 % | 25,7 % |
| Abstención correcta sin herramienta adecuada | 35,8 % | 2,1 % |
| IFEval prompt-level strict | 25,3 % | 8,0 % |
| Perplejidad (4.096 tokens de texto técnico en inglés) | 21,94 | no disponible |
| Decodificación q8_2f, GPU M4 | 324 tok/s | no disponible |
| Decodificación q8_2f, CPU M4 | 192 tok/s | no disponible |
| Decodificación f16, GPU M4 | 234 tok/s | no disponible |
| Decodificación f16, CPU M4 | 137 tok/s | no disponible |
| Preguntas sobre salida de comandos (respuesta exacta) | 39 de 40 | no disponible |

No se han publicado resultados en MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 0,35 GB para q8_2f y 0,7 GB para f16, más el estado de 20,1 MB por secuencia.
- Cabe holgadamente en cualquier GPU consumer: RTX 3060, RTX 4090, Apple M4 y similares; también funciona en CPU.
- Despliegue mediante el runtime propietario cortiq (versión 0.9.27 o superior), instalable con `cargo install cortiq-cli --features gpu` o desde los binarios de GitHub releases.
- Servidor con API compatible con OpenAI en `/v1/chat/completions`, `/v1/completions`, `/v1/models` y `/healthz`.
- Variables de entorno relevantes: `CMF_EMBRYO_RESIDENT=1` para modo GPU residente y `CMF_GPU=0` para forzar CPU.
- Throughput medido en MacBook Air 15" (M4, 24 GB, sin ventilador): 324 tok/s en GPU con q8_2f y 192 tok/s en CPU; 234 tok/s en GPU con f16 y 137 tok/s en CPU.
- No se soportan vLLM, llama.cpp, Ollama ni TGI: el formato cmf es exclusivo de cortiq.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Embryo-340M-cmf | 340 M (170 M activos) | 131.072 | cmf (cortiq) | Apache 2.0 | Memoria constante, BFCL v4 33,7 %, solo inglés |
| Qwen2.5-0.5B | 500 M | 32.768 | safetensors, GGUF | Apache 2.0 | Multilingüe, amplio ecosistema, sin formato propietario |
| SmolLM2-360M | 360 M | 8.192 | safetensors, GGUF | Apache 2.0 | Multilingüe, compatible con llama.cpp y transformers |
| TinyLlama-1.1B | 1.100 M | 2.048 | safetensors, GGUF | Apache 2.0 | Mayor tamaño, contexto corto, ecosistema estándar |

No se dispone de datos de benchmarks comparativos directos entre Embryo-340M y estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Versión alpha de prueba: el autor la describe como pequeña y en aprendizaje, fuerte en formatos y llamadas a herramientas pero débil en hechos y razonamiento largo.
- Solo soporta inglés; no hay capacidades multilingües declaradas.
- Riesgo elevado de alucinación en conocimiento factual y en conversación libre.
- El formato de pesos cmf es propietario y requiere el runtime cortiq; no es compatible con el ecosistema estándar (transformers, llama.cpp, vLLM, Ollama, TGI).
- La licencia Apache 2.0 permite uso comercial, pero el modelo se distribuye como alpha sin garantías de calidad en producción.
- La plantilla de herramientas debe incluirse en el mensaje de sistema con un formato específico (un objeto JSON por línea dentro de etiquetas `tools`); desviarse de ese formato degrada la precisión de las llamadas.
- El modelo emite bloques con etiquetas think antes de responder, lo que consume tokens adicionales y requiere gestionar `reasoning_content` en el cliente.
- No hay resultados publicados en benchmarks estándar (MMLU, HumanEval, GSM8K), lo que dificulta la comparación objetiva con alternativas.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/infosave/Embryo-340M-cmf
- Demo (Space): https://huggingface.co/spaces/infosave/embryo-340m
- Fichero q8_2f: https://huggingface.co/infosave/Embryo-340M-cmf/resolve/main/embryo-340m-alpha-q8_2f.cmf
- Fichero f16: https://huggingface.co/infosave/Embryo-340M-cmf/resolve/main/embryo-340m-alpha-f16.cmf
- Imagen explicativa de herramientas: https://huggingface.co/infosave/Embryo-340M-cmf/resolve/main/assets/tools_en.png
