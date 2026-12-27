# litert-community/North-Mini-Code-1.0

## Resumen
North Mini Code 1.0 (LiteRT-LM) es la conversión al runtime LiteRT-LM de Google del modelo CohereLabs/North-Mini-Code-1.0, desarrollado por Cohere y Cohere Labs y optimizado para generación de código. Se trata de un modelo de arquitectura Mixture of Experts (MoE) con 30.000 millones de parámetros totales, de los cuales 3.000 millones se activan por token, empaquetado en un formato `.litertlm` con cuantización mixta int4 y un contexto efectivo limitado a 4.096 tokens.

La relevancia de esta versión radica en su portabilidad: LiteRT-LM es el runtime de Google AI Edge para ejecutar modelos de lenguaje en dispositivos locales (GPU de Apple Silicon, CPU x86-64, y en el futuro móviles), lo que permite desplegar un modelo de 30B en un portátil con 64 GB de memoria unificada sin infraestructura de servidores. El repositorio ocupa 35,0 GB y contiene dos variantes de 17,5 GB cada una (una general y otra específica para macOS).

El modelo conserva la capacidad de razonamiento declarada en su configuración (campo `thinking.declared: true`), con las etiquetas think activadas por defecto, aunque no tiene capacidades de visión ni audio: es un modelo exclusivamente de texto, y no se declaran idiomas soportados en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), heredada de CohereLabs/North-Mini-Code-1.0 |
| Parametros totales | 30.000 millones |
| Parametros activos | 3.000 millones por token |
| Longitud de contexto | 4.096 tokens (límite del runtime; el modelo original permite 256K) |
| Tipos de cuantizacion | Mixta int4 (sufijo `mixed_int4_ekv4096`) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.litertlm` (LiteRT-LM, 2 archivos de 17,5 GB) |
| Backends soportados | GPU (Metal en macOS), CPU (x86-64 Linux) |
| Runtime mínimo | LiteRT-LM 0.21.0 |
| Librería | litert-lm (Python ≥ 3.11) |
| Capacidades multimodales | No (solo texto: `vision: false`, `audio: false`) |
| Modo de razonamiento | Sí (`thinking.declared: true`, activo por defecto) |
| Límites de muestreo en el archivo | `top_k: 64`, `top_p: 0.95`, `temperature: 1.0` |

## Arquitectura y entrenamiento
El modelo base es CohereLabs/North-Mini-Code-1.0, un Mixture of Experts con 30B de parámetros totales y 3B activos por token, diseñado específicamente para generación de código. Esta versión no re-entrena el modelo sino que lo convierte y cuantiza (`base_model_relation: quantized`) al formato `.litertlm` de LiteRT-LM, el runtime de Google AI Edge para inferencia local. La cuantización es de tipo mixto int4, con una clave de caché KV (`ekv4096`) que refleja el límite de contexto de 4.096 tokens.

No se dispone de información sobre el número de tokens de entrenamiento, composición del dataset, uso de RLHF o DPO, ni innovaciones técnicas específicas del entrenamiento del modelo original en la información proporcionada. La model card indica únicamente que el modelo incorpora un texto de sistema integrado (instrucciones de seguridad y nombre del modelo, algo más de 100 tokens) que se antepone a cada prompt y consume parte de la ventana de 4.096 tokens, así como una capacidad de pensar declarada mediante etiquetas think, que se computa dentro de ese mismo límite.

## Capacidades
- Generación de texto y código: modelo optimizado explícitamente para generación de código según la model card ("optimized for code generation").
- Razonamiento en modo "thinking": las etiquetas think están activas por defecto; el contenido de razonamiento se emite en un canal separado (`thought`) y se computa dentro del presupuesto de 4.096 tokens.
- Modo sin razonamiento: se puede desactivar con `--no-think` (o `ThinkingConfig(enable_thinking=False)`), vaciando el presupuesto íntegro para la respuesta.
- Capacidad de código genérica: el ejemplo oficial muestra la generación de un programa en Python para comprobar palíndromos.
- API de streaming por canales: el runtime separa pensamiento y respuesta en canales distintos (`part.channels.get("thought")` frente al texto de la parte).
- Control de parada: el runtime expone `finish_reason == "max_tokens"` cuando se agota el presupuesto de tokens.
- Sin capacidades multimodales: no hay visión (`vision: false`) ni audio (`audio: false`).
- Sin capacidades declaradas de tool calling, function calling ni uso de agentes en la información disponible.
- Multilingüe: no disponible (no se declaran idiomas soportados).

## Casos de uso
- Asistente de código local en un portátil Apple Silicon: con 18,7 GB de RAM en un M4 Max y 110,7 tokens/s en un M5 Max, el modelo puede utilizarse offline para autocompletar y explicar código sin depender de API en la nube.
- Generación de scripts puntuales en línea de comandos: el script `run.py` incluido permite lanzar preguntas de programación de una sola interacción (por ejemplo, escribir un programa Python para comprobar palíndromos) ideal para tareas de conversión o escritura rápida.
- Prototipado en entornos con restricciones de conectividad: el despliegue mediante LiteRT-LM no requiere servidor ni internet una vez descargado el archivo de 17,5 GB, útil en entornos aislados o auditorías de privacidad.
- Banco de pruebas para desarrolladores de runtimes edge: la disponibilidad de variantes GPU general y específica para macOS, junto con la API de canales y el control de pensamiento, convierte al modelo en un caso de estudio para medir rendimiento (prefill/decode) en Apple Silicon.
- Educación en inferencia de MoE cuantizado: con 30B totales y 3B activos por token en int4, sirve para ilustrar el equilibrio entre memoria y velocidad de decodificación en hardware de consumo de gama alta.
- Evaluación comparativa de cuantizaciones en hardware de escritorio: permite contrastar el archivo general frente al específico de macOS (que resultó 1,11 veces más rápido en M5 Max a 4.096 tokens de contexto) para decidir qué variante desplegar.
- Tareas de generación de texto acotadas en CPU Linux: aunque la única prueba en CPU x86-64 se interrumpió por un límite de tiempo a mitad de respuesta, el backend CPU es funcional para pruebas sin GPU.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. La model card únicamente proporciona mediciones de rendimiento del runtime:

| Metrica | Valor | Entorno |
|---|---|---|
| Throughput de decodificacion | 110,7 tokens/s | M5 Max, prompt 1.024 tokens, respuesta 256, contexto 2.048, greedy (`top_k: 1`) |
| Ventaja del archivo macOS frente al general | 1,11x | M5 Max, contexto 4.096, LiteRT-LM 0.21.0 |
| Memoria de proceso (run.py) | 18,7 GB | M4 Max, archivo general |
| Prueba en CPU Linux x86-64 | Interrumpida por tiempo | `--cpu --no-think`, única ejecución |

## Requisitos de hardware
- VRAM/memoria estimada: alrededor de 17,5 GB para el archivo de pesos y 18,7 GB de memoria de proceso medidos en un M4 Max con el script `run.py`; se recomienda al menos 32 GB de memoria unificada y 64 GB para margen.
- GPU verificadas: Apple M4 Max (128 GB) con macOS 27.0 y Python 3.14.6; Apple M5 Max (64 GB) con macOS 27.3.1 y Python 3.14.11.
- GPU no verificadas: GPU bajo Linux (no probada); CPU de Mac (no probada); móviles (no probados).
- CPU: un único intento en Linux x86-64 con `--cpu --no-think`, interrumpido por límite de tiempo; no hay datos de estabilidad ni rendimiento en CPU.
- Consumo de GPU de escritorio: no disponible.
- Opciones de despliegue: LiteRT-LM 0.21.0 o superior como único runtime declarado (`litert-lm`, Python ≥ 3.11, `huggingface_hub` para descarga). No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Variantes de archivo: `North-Mini-Code-1.0_mixed_int4_ekv4096.litertlm` (backend GPU general y CPU x86-64 Linux x86-64) y `North-Mini-Code-1.0_mixed_int4_ekv4096_mac_gpu.litertlm` (recomendada en macOS, específica para GPU de Apple Silicon).
- Latencia y throughput: 110,7 tokens/s en M5 Max con el archivo general; 1,11 veces más rápido con el archivo macOS a contexto 4.096. Sin datos de latencia de prefill.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Runtime | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| litert-community/North-Mini-Code-1.0 (esta ficha) | 30B totales, 3B activos | 4.096 tokens en LiteRT-LM | LiteRT-LM 0.21.0+ | Apache 2.0 | Hugging Face (880 descargas) |
| CohereLabs/North-Mini-Code-1.0 (modelo base) | 30B totales, 3B activos | 256K tokens | No disponible | Apache 2.0 (según tag del repositorio) | Hugging Face |
| North Mini Code 1.0 cuantizado en otros formatos | No disponible | No disponible | No disponible | No disponible | No disponible |

La información disponible no permite construir una comparativa más amplia con alternativas de la misma categoría (otros MoE de código o modelos para edge), por lo que se indica "no disponible" para esos casos.

## Limitaciones y advertencias
- Ventana de contexto truncada: aunque el modelo base admite 256K tokens, esta conversión limita la conversación a 4.096 tokens; al agotarlos, la respuesta se detiene sin error (`finish_reason == "max_tokens"`).
- El pensamiento consume presupuesto: las etiquetas think están activas por defecto y cada token de pensamiento cuenta contra los 4.096 tokens, al igual que el texto de sistema integrado (algo más de 100 tokens), reduciendo el espacio real para el contexto de usuario.
- Solo texto: no hay visión ni audio; cualquier caso de uso multimodal queda excluido.
- Idiomas: no se declaran idiomas soportados, por lo que el rendimiento multilingüe es incierto.
- Estado de verificación limitado: el archivo macOS solo se probó en un M5 Max; el archivo general no se probó en GPU bajo Linux, ni en CPU de Mac, ni en móviles; la prueba en CPU x86-64 Linux fue única y se interrumpió por tiempo.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar los términos del modelo base (CohereLabs/North-Mini-Code-1.0) al integrarlo en productos.
- Riesgo de alucinación, sesgos y calidad de código: no disponible en la información proporcionada.
- Compatibilidad de versiones: requiere LiteRT-LM 0.21.0 o superior; no se ha ejecutado con versiones anteriores.
- Muestreo: los parámetros por defecto están embebidos en el archivo (`top_k: 64`, `top_p: 0.95`, `temperature: 1.0`); si no se pasa `sampler_config` explícito en la API, esos valores son los que aplica el runtime.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/litert-community/North-Mini-Code-1.0
- Modelo base: https://huggingface.co/CohereLabs/North-Mini-Code-1.0
- Runtime LiteRT-LM (GitHub): https://github.com/google-ai-edge/LiteRT-LM
- Documentación de Google AI Edge: https://ai.google.dev/edge
- Papers, blogs, demos y repos adicionales: no disponible
