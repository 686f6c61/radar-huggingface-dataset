# experimentalmachines/Qwen3.5-2B-MobileAgent-Dev-AndroidControlOnly-GGUF

## Resumen

Qwen3.5-2B-MobileAgent-Dev-AndroidControlOnly-GGUF es una compilación en formato GGUF del modelo experimental Qwen3.5-2B-MobileAgent-Dev-AndroidControlOnly, desarrollado por experimentalmachines. Se trata de un agente de interfaz gráfica (GUI agent) especializado en el control de dispositivos Android a partir de capturas de pantalla y objetivos en lenguaje natural. El modelo parte del Qwen3.5-2B de Alibaba y ha sido afinado específicamente para la tarea de interpretar pantallas de teléfono y emitir acciones de control.

El modelo tiene 1.881.825.088 parámetros totales (aproximadamente 1,9 mil millones) y una ventana de contexto operativa de 8192 tokens según la configuración de servicio recomendada. Es un modelo multimodal de tipo image-text-to-text: recibe una captura de pantalla y un objetivo en inglés, y produce la siguiente acción a ejecutar sobre el dispositivo.

La relevancia de esta ficha es doble. Por un lado, documenta un modelo de investigación publicado explícitamente como "no recomendado" por su propio autor, que insta a usar LFM3-VL-2B-MobileAgent en su lugar. Por otro, sirve como referencia reproducible de las evaluaciones realizadas en el proyecto lfm3-mobile-agent. Es, por tanto, un artefacto de reproducibilidad más que un modelo listo para producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) basado en Qwen3.5-2B; proyector de visión separado |
| Parámetros totales | 1.881.825.088 (aproximadamente 1,9 mil millones) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 8192 tokens (configuración de servicio recomendada con `-c 8192`) |
| Tipos de cuantización | Q4_K_M para el modelo de lenguaje; F16 para el proyector de visión (mmproj) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 (heredada de Qwen/Qwen3.5-2B) |
| Formato de pesos | GGUF (dos ficheros: modelo de lenguaje Q4_K_M y proyector de visión F16) |

## Arquitectura y entrenamiento

El modelo es un transformer multimodal construido sobre Qwen3.5-2B. La arquitectura separa el modelo de lenguaje del proyector de visión: en el despliegue con llama.cpp se cargan dos ficheros GGUF, uno con el modelo de lenguaje cuantizado a Q4_K_M y otro con el proyector de visión en F16 (`mmproj-...-F16.gguf`). Esta separación es la habitual en el ecosistema llama.cpp para modelos visión-lenguaje.

El entrenamiento se realizó exclusivamente sobre demostraciones grabadas de interacción con Android; según la model card, el modelo "nunca ha interactuado con un teléfono en vivo durante el entrenamiento". El formato de entrada es un objetivo en inglés junto con una captura de pantalla por paso, y el modelo mantiene un historial de texto de hasta 8 pasos, sin memoria más allá de esa ventana. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO.

La compilación GGUF se generó con llama.cpp en el commit `cd959bae9`. El autor indica que estos son los ficheros exactos sobre los que se ejecutaron las evaluaciones del proyecto, lo que convierte esta variante en el artefacto de referencia para reproducir resultados.

## Capacidades

- Comprensión de capturas de pantalla de Android (image-text-to-text) para identificar elementos de interfaz.
- Generación de acciones de control sobre el dispositivo a partir de un objetivo en lenguaje natural y la pantalla actual.
- Razonamiento de un solo paso: una captura por paso, sin planificación multi-paso más allá del historial de texto de 8 pasos.
- Seguimiento de instrucciones en inglés exclusivamente.
- Integración con llama.cpp mediante `llama-server` con soporte de proyector de visión.
- No se documentan capacidades de tool calling, function calling, generación de código, matemáticas avanzadas, audio ni modo de razonamiento extendido (thinking mode) en la información disponible.

## Casos de uso

- Reproducción de evaluaciones de investigación: cargar los ficheros GGUF exactos con `llama-server -m ... --mmproj ... -c 8192` permite replicar los resultados publicados en el repositorio lfm3-mobile-agent, ya que el autor confirma que son los ficheros usados en las mediciones.
- Estudio de agentes GUI en Android: sirve como línea base de 2B parámetros para comparar estrategias de percepción de pantalla y selección de acciones frente a modelos mayores o a LFM3-VL-2B-MobileAgent.
- Docencia y experimentación con modelos multimodales pequeños: su tamaño de 1,9 GB en Q4_K_M permite desplegarlo en hardware modesto para ilustrar pipelines de visión-lenguaje con llama.cpp.
- Pruebas de integración de llama.cpp con proyectores de visión: el par de ficheros (modelo Q4_K_M + mmproj F16) es un caso práctico para validar el soporte multimodal del servidor.
- Evaluación de robustez en entornos controlados: al ser un modelo de investigación sin acceso a cuentas reales, permite medir tasas de acierto de acciones en emuladores sin riesgo operativo.
- Referencia para el desarrollo de datasets de demostraciones: el proyecto publica constructores de datos y arneses de benchmark, y este modelo sirve como consumidor de referencia de ese formato de datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card remite al documento de resultados del repositorio (`docs/results.md`) del proyecto lfm3-mobile-agent, pero no se incluyen cifras concretas en los datos proporcionados.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 1,9 GB; con Q4_K_M para el modelo de lenguaje y F16 para el proyector de visión, la inferencia cabe holgadamente en GPUs con 4 GB o más de VRAM.
- GPU recomendadas: cualquier GPU consumer moderna con al menos 4-6 GB de VRAM (por ejemplo, RTX 3060, RTX 4060, RTX 4090) es suficiente; en entornos de servidor, A100 o H100 funcionan pero están sobredimensionadas para este tamaño.
- Cabe en GPU consumer: sí, en la práctica totalidad de GPUs consumer con 4 GB o más; también puede ejecutarse en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp mediante `llama-server` con los parámetros `-m <modelo-Q4_K_M.gguf> --mmproj <mmproj-F16.gguf> -c 8192`. No se documentan otras opciones (vLLM, TGI, Ollama) en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| Qwen3.5-2B-MobileAgent-Dev-AndroidControlOnly-GGUF (este) | 1,9 B | 8192 tokens | Apache-2.0 | Modelo de desarrollo, no recomendado por el autor |
| LFM3-VL-2B-MobileAgent | no disponible | no disponible | no disponible | Recomendado por el autor como sustituto |
| Qwen3.5-2B (base) | no disponible | no disponible | Apache-2.0 | Modelo base generalista, sin afinado para control de Android |

El autor indica explícitamente que este modelo se conserva solo para reproducibilidad y que debe usarse LFM3-VL-2B-MobileAgent en su lugar. No se dispone de datos de rendimiento comparativo entre ambos en la información proporcionada.

## Limitaciones y advertencias

- Modelo de investigación: el autor advierte de que no debe dejarse actuar de forma desatendida en un teléfono con cuentas reales, mensajes o pagos.
- Solo admite objetivos en inglés; no hay soporte multilingüe declarado.
- Una captura de pantalla por paso y sin memoria más allá del historial de texto de 8 pasos.
- Entrenado únicamente con demostraciones grabadas; nunca interactuó con un teléfono en vivo durante el entrenamiento, lo que puede limitar la generalización a estados de pantalla no vistos.
- Estado explícitamente "no recomendado" por el autor: debe preferirse LFM3-VL-2B-MobileAgent para cualquier uso nuevo.
- Riesgo de alucinación en la identificación de elementos de interfaz y en la selección de acciones no documentado con métricas en la información disponible.
- Licencia Apache-2.0, que permite uso comercial, pero el estado de desarrollo y las advertencias del autor desaconsejan su uso en producción.
- No se documentan sesgos específicos ni evaluaciones de seguridad en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/experimentalmachines/Qwen3.5-2B-MobileAgent-Dev-AndroidControlOnly-GGUF
- Modelo base (no cuantizado): https://huggingface.co/experimentalmachines/Qwen3.5-2B-MobileAgent-Dev-AndroidControlOnly
- Modelo recomendado por el autor: https://huggingface.co/experimentalmachines/LFM3-VL-2B-MobileAgent
- Modelo base original: https://huggingface.co/Qwen/Qwen3.5-2B
- Repositorio del proyecto: https://github.com/experimentalmachines/lfm3-mobile-agent
- Guía de nomenclatura: https://github.com/ExperimentalMachines/lfm3-mobile-agent/blob/main/docs/naming.md
- Documentación de modelos: https://github.com/experimentalmachines/lfm3-mobile-agent/blob/main/docs/models.md
- Resultados: https://github.com/experimentalmachines/lfm3-mobile-agent/blob/main/docs/results.md
