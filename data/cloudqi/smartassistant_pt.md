# cloudqi/smartassistant_pt

## Resumen

SmartAssistant PT-BR es un ajuste fino (LoRA) del modelo multimodal Qwen/Qwen3.5-2B, desarrollado por CloudQI, orientado a actuar como cerebro de un asistente de automatización del hogar, IoT y atención conversacional en portugués de Brasil. Su rasgo diferencial es que responde siempre en un esquema JSON propietario (`{"queryType": ...}`) y realiza llamadas a funciones manuales dentro de la propia respuesta (`runDeviceCommand`, `getDevicesData`, `memoryManager`, `searchWeb` y funciones HTTP declaradas en el prompt), lo que permite funcionar sin depender de un modelo grande entrenado específicamente para tool calling.

El modelo está pensado para ejecutarse localmente en GPU modesta: la model card indica que corre íntegramente en una GTX 1050 de 3 GB con cuantización Q4_K_M. Mantiene las capacidades de visión del modelo base (análisis de imágenes de cámara, gestos y preguntas visuales) y declara un contexto probado de hasta 64 000 tokens. La revisión publicada (tag `sabr1r`, 21/12/2026) se entrenó con 13 186 ejemplos sintéticos y reescritos, en 1 época sobre una H100.

Su relevancia radica en el enfoque: un adaptador ligero (LoRA r=32) sobre un modelo de 2B con licencia Apache 2.0, distribuido en GGUF Q4_K_M más un proyector de visión BF16, listo para Ollama y llama.cpp, y con un formato de salida estricto pensado para integrarse en un sistema de automatización real (varios canales: WhatsApp, Telegram y panel embarcado).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (visión-lenguaje) del modelo base Qwen/Qwen3.5-2B, con adaptador LoRA (r=32, alpha=32) |
| Parametros totales | No disponible (el recuento de parámetros del repo figura como no verificado; no se infiere tamaño de pesos) |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | Hasta 64 000 tokens (contexto probado según la model card) |
| Tipos de cuantizacion | Q4_K_M (GGUF); adaptador LoRA en PEFT; proyector de visión en BF16 |
| Idiomas soportados | Portugués de Brasil (pt-BR) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`smartassistant_pt.Q4_K_M.gguf`, 1,32 GB), proyector de visión GGUF BF16 (671 MB), adaptador LoRA PEFT en safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B (pesos tomados vía `unsloth/Qwen3.5-2B`), un modelo multimodal de texto e imagen. Sobre él se aplica un ajuste fino con LoRA de rango 32 y alpha 32 usando Unsloth y TRL SFT, con la pérdida calculada únicamente sobre las intervenciones del asistente. El entrenamiento es continuo a partir de versiones anteriores de la línea (v1 → v3 → esta revisión), con 1 época, tasa de aprendizaje 5e-5 y `max_len` de 2560. La model card reporta 1478 segundos (unos 25 minutos) de entrenamiento en una H100 y una pérdida media de 0,422.

Los datos de entrenamiento suman 13 186 ejemplos distribuidos en bloques: funciones y memorias en formato SmartAssistant (4 833), conversación social y persona (1 500), conversación general de GigaVerbo (1 500), visión —cámara 800, gestos 400, GQA 300— (1 500), contexto de sensores (1 338), anti-loop (900), acogimiento (667), razonamiento (400), herramientas (288) y conversaciones escritas a mano (260). Los textos de respuesta fueron reescritos en portugués natural con Claude (subagentes) y Qwen3.5-27B como reescritor y juez, con una comprobación automática de números, identificadores, persona y forma de tratamiento. Los contextos dinámicos (como la lectura actual de sensores) se inyectan en el prompt y no forman parte del entrenamiento.

## Capacidades

- Generación de texto conversacional en portugués de Brasil, con tono cordial y conciso y un leve toque mineiro por defecto.
- Llamada a funciones manual dentro de la respuesta JSON: `runDeviceCommand` (con `source` y `setexpout=PUERTO:1/0`), `getDevicesData`, `memoryManager` (`add`, `search`, `delete`), `searchWeb` y funciones HTTP declaradas en el prompt.
- Lectura e interpretación de resultados JSON devueltos por las funciones (datos de sensores, estados, memorias) y respuesta en lenguaje natural sin repetir el JSON.
- Gestión de memoria (alta, búsqueda y borrado) integrada en el flujo conversacional.
- Razonamiento multi-paso con llamadas a función encadenadas, con comportamiento anti-loop (no repite la misma llamada).
- Manejo de contexto en vivo: alertas, lecturas de sensores, dispositivos encendidos/apagados, estado de conexión (uplink, VPN, ping) y conceptos técnicos.
- Capacidades de visión: análisis de escenas de cámara, reconocimiento de gestos y preguntas visuales (pipeline `image-text-to-text`).
- Capacidad de acogimiento en situaciones sensibles (ansiedad, duelo, soledad, insomnio, finanzas, riesgo) con derivación a recursos reales (CVV 188, SAMU 192, 190, Ligue 180, CAPS/UBS).
- Comportamiento ante ambigüedad o datos ausentes: pregunta en lugar de inventar; cuando una función falla, lo comunica.
- Seguimiento de persona e identidad definidas por el system prompt (no grabadas en los pesos).

## Casos de uso

- Automatización del hogar: el modelo recibe el estado de sensores y dispositivos en el prompt, decide la acción y emite `runDeviceCommand` con `setexpout=PUERTO:1/0`, interpretando después el resultado para responder en portugués natural. Es adecuado porque el formato JSON y la semántica de funciones están entrenados específicamente.
- Asistente de domótica multi-canal: integrado como cerebro de un bot que atiende WhatsApp, Telegram y un panel embarcado, manteniendo memoria de conversación mediante `memoryManager` y respondiendo en el mismo idioma y tono.
- Vigilancia visual con cámara: gracias al proyector de visión BF16, puede describir escenas de cámara, interpretar gestos y responder preguntas visuales sobre lo que ve, con el modelo ejecutándose localmente.
- Atención al cliente y conversación social: gestiona conversaciones multi-turno con contexto de hasta 64 000 tokens, con estilo cordial y conciso, y deriva a recursos de ayuda en situaciones de riesgo.
- Automatización de vehículos y flotas (carreta): el contexto de conexión (uplink, VPN, ping) y la distinción entre dispositivos en línea y fuera de línea permiten responder con fiabilidad cuando un grupo está desconectado.
- Búsqueda web asistida: mediante `searchWeb` y funciones HTTP declaradas en el prompt, el modelo puede consultar información externa y resumirla en la respuesta, sin necesidad de un modelo mayor con tool calling nativo.
- Despliegue en hardware de bajo coste: al caber en una GTX 1050 de 3 GB en Q4_K_M, es apto para dispositivos embebidos o equipos de gama baja donde no se puede ejecutar un modelo de mayor tamaño.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona una evaluación automática interna (`eval/avaliacao.json`) y pruebas del GGUF en Ollama, pero no se incluyen cifras de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: la model card indica que funciona en una GTX 1050 de 3 GB con cuantización Q4_K_M; el archivo GGUF Q4_K_M ocupa 1,32 GB y el proyector de visión BF16 ocupa 671 MB.
- GPU recomendadas: GTX 1050 3 GB (mínimo declarado por el autor); el entrenamiento se realizó en una H100, pero la inferencia está pensada para GPU modesta.
- Cabe en GPU de consumo: sí, según el autor, en una GTX 1050 de 3 GB en Q4_K_M.
- Opciones de despliegue: Ollama (se incluye `Modelfile`), llama.cpp (GGUF), y el adaptador LoRA en PEFT para cargar sobre el modelo base.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SmartAssistant PT-BR | No disponible (base Qwen3.5-2B + LoRA r=32) | 64 000 tokens (probado) | Asistente IoT/funciones en pt-BR, multimodal | Apache 2.0 | Hugging Face (GGUF + LoRA) |
| Qwen/Qwen3.5-2B (base) | No disponible | No disponible | Modelo multimodal generalista | Apache 2.0 | Hugging Face |
| Alternativas de asistente IoT en pt-BR | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes en la información proporcionada para comparar con modelos alternativos concretos de la misma categoría.

## Limitaciones y advertencias

- El modelo está especializado en portugués de Brasil; su rendimiento en otros idiomas no está documentado.
- El formato de salida JSON (`{"queryType": ...}`) y las funciones (`runDeviceCommand`, `getDevicesData`, `memoryManager`, `searchWeb`) son específicos del sistema SmartAssistant de CloudQI; fuera de ese ecosistema el modelo puede no ser directamente reutilizable.
- Riesgo de alucinación mitigado por entrenamiento anti-loop y por la instrucción de preguntar ante ambigüedad, pero no eliminado; la model card no reporta tasas de error cuantificadas.
- Los datos de entrenamiento son mayoritariamente sintéticos y reescritos por modelos (Claude y Qwen3.5-27B), lo que puede introducir sesgos de estilo o de contenido de esos modelos.
- La model card advierte de una descripción desactualizada en `eval/avaliacao.json` respecto al reescritor de datos; conviene verificar la documentación de evaluación antes de usar esas cifras.
- Licencia Apache 2.0: permite uso comercial con las obligaciones de atribución y avisos correspondientes; no se documentan restricciones adicionales.
- El recuento de parámetros del repositorio figura como no verificado; no se debe inferir el tamaño de pesos ni la VRAM a partir de él.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es un modelo reciente y poco validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/cloudqi/smartassistant_pt
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Pesos del modelo base usados: https://huggingface.co/unsloth/Qwen3.5-2B
