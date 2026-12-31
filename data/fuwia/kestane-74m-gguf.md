# Fuwia/kestane-74m-GGUF

## Resumen

Kestane 74M es un modelo de lenguaje de 73,9 millones de parámetros desarrollado por Fuwia, orientado a diálogos cortos en turco. Se construye a partir de los pesos de Superintelligence-1 (plasmova), a los que se amplía el vocabulario turco y se aplica preentrenamiento adicional y ajuste fino con conversaciones, todo ejecutado en CPU. Su tamaño lo sitúa en la categoría de modelos "tiny", pensados para ejecutarse en hardware muy modesto.

Esta ficha corresponde concretamente a la distribución cuantizada en formato GGUF (Fuwia/kestane-74m-GGUF), que ofrece tres variantes (F16, Q8_0 y Q4_K_M) generadas a partir de los pesos FP32 del modelo base. El repositorio ocupa 0,3 GB e incluye el tokenizador turco y la plantilla de chat, lo que permite desplegarlo con llama.cpp de forma autónoma y sin conexión.

Su relevancia radica en ser un ejemplo de modelo conversacional en un idioma de recursos limitados (turco) con una huella de memoria inferior a 150 MB, utilizable en un procesador x86_64 con SSE4.2. La licencia Apache 2.0 facilita su reutilización comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (marcada como `superintelligence` en GGUF; detalles internos no disponibles) |
| Parámetros totales | 73.927.699 |
| Parámetros activos | no disponible (no es MoE, según la información disponible) |
| Longitud de contexto | 2048 tokens (contexto usado en las pruebas; no se especifica el máximo de entrenamiento) |
| Tipos de cuantización | F16, Q8_0, Q4_K_M (matrices `ffn_down` de 1408 en Q4_K_M: 10 en Q5_0 y 10 en Q8_0) |
| Idiomas soportados | Turco (tr), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (modelo base en safetensors) |

## Arquitectura y entrenamiento

El modelo se basa en Superintelligence-1, de 73,9 millones de parámetros. Sobre esa base se amplió el vocabulario turco y se continuó el preentrenamiento con texto adicional, seguido de un ajuste fino con diálogos. Todo el proceso se realizó en CPU, lo que condiciona el volumen de datos y el alcance del entrenamiento; el número de tokens de entrenamiento no está disponible en la documentación.

Los archivos GGUF emplean una arquitectura identificada como `superintelligence`, que requiere un fork específico de llama.cpp (CyberTofue/llama.cpp, rama `superintelligence`). La conversión F16 se hizo con `convert_hf_to_gguf.py` y las variantes Q8_0 y Q4_K_M se generaron por separado desde el F16, con cuantización mixta en el caso de Q4_K_M. Las pruebas de fidelidad se ejecutaron en CPU con contexto de 2048 tokens, decodificación greedy, límite de 80 tokens nuevos y limpieza de caché entre preguntas.

## Capacidades

- Generación de texto y diálogo conversacional de turnos cortos en turco.
- Respuestas a mensajes cotidianos, saludos y expresiones emocionales sencillas.
- Comprensión lectora básica (evaluada con tareas tipo Belebele en el modelo base).
- Soporte multilingüe limitado a turco e inglés, con foco claro en turco.
- Plantilla de chat incluida en los archivos GGUF (compatible con `--jinja` en llama.cpp).
- Capacidad de razonamiento y tool calling: no disponible en la documentación.
- Modo de pensamiento o etiquetas think: el ejemplo de ejecución indica "Reasoning effort: none", pero no se documenta un modo de razonamiento explícito.
- Capacidades de visión, audio o agentes: no disponibles.

## Casos de uso

- Chatbot de atención al cliente en turco para consultas breves: el modelo gestiona intercambios cortos con respuestas relevantes en mensajes cotidianos, y su contexto de 2048 tokens cubre conversaciones sencillas.
- Asistente conversacional offline en escritorio: la aplicación Kestane para Arch Linux descarga Q8_0 en el primer arranque y funciona sin conexión, guardando el historial en el dispositivo.
- Prototipado rápido de interfaces de chat: el tamaño de 51,7-148,7 MB permite cargar el modelo en segundos y probar flujos conversacionales sin GPU.
- Integración en aplicaciones embebidas o de bajo consumo: con Q4_K_M (51,7 MB) cabe en dispositivos con pocos recursos y CPU x86_64 con SSE4.2.
- Evaluación educativa de modelos pequeños en turco: sirve como referencia para comparar fidelidad de cuantización (98/100 en F16 frente a 32/100 en Q4_K_M sobre 100 preguntas).
- Generación de respuestas de bienvenida o mensajes de estado en aplicaciones turcas: el ejemplo documentado muestra respuestas apropiadas a mensajes cotidianos como quejas por un paquete retrasado.
- Pruebas de investigación sobre ajuste en idiomas de bajos recursos: permite estudiar el efecto de la ampliación de vocabulario y el ajuste fino en CPU.

## Benchmarks y rendimiento

No hay datos de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La documentación ofrece dos mediciones propias:

| Evaluación | Kestane 74M | nanochat-turkish |
|---|---|---|
| Respuestas relevantes en 50 mensajes turcos | 9 (18 %) | 2 (4 %) |
| Respuestas relevantes en 10 saludos | 3 | 2 |

Fidelidad de cuantización frente a FP32 en 100 preguntas turcas (coincidencia texto exacto; no equivale a tasa de acierto):

| Variante | Tamaño | Coincidencias con FP32 |
|---|---|---|
| F16 | 148,7 MB | 98/100 |
| Q8_0 | 79,5 MB | 86/100 |
| Q4_K_M | 51,7 MB | 32/100 |

## Requisitos de hardware

- VRAM estimada: no requiere GPU; en CPU, la memoria necesaria es el tamaño del archivo más el estado de ejecución (el autor indica que "se necesita memoria adicional al ejecutar", sin cifra).
- GPU recomendadas: no aplica ni se documentan; el modelo está orientado a CPU.
- Compatibilidad con GPU de consumo: cabe en cualquier GPU, pero no es su escenario previsto.
- CPU mínima: x86_64 con SSE4.2 (requisito de la aplicación Kestane).
- Opciones de despliegue: llama.cpp (fork CyberTofue, rama `superintelligence`) mediante `llama-completion`; aplicación Kestane para Arch Linux; vLLM, Ollama y TGI no están documentados como compatibles.
- Latencia y throughput: no disponibles; el ejemplo documentado limita la generación a 80 tokens nuevos con 2 hilos y temperatura 0.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Idiomas | Notas |
|---|---|---|---|---|---|
| Kestane 74M (GGUF) | 73,9 M | 2048 tokens (en pruebas) | Apache 2.0 | tr, en | 9/50 respuestas relevantes en prueba de diálogo |
| nanochat-turkish (thealper2) | no disponible | no disponible | no disponible | tr | 2/50 respuestas relevantes; 2/10 en saludos |
| Superintelligence-1 (plasmova) | no disponible | no disponible | no disponible | no disponible | Modelo base de Kestane |

Las métricas de la comparativa proceden de una prueba propia del autor con muestras pequeñas (50 mensajes y 10 saludos) y no son comparables con benchmarks estandarizados.

## Limitaciones y advertencias

- Rendimiento limitado: en la prueba del autor solo 9 de 50 mensajes recibieron una respuesta relevante; es un modelo de capacidades muy restringidas.
- Riesgo de alucinación alto y respuestas incoherentes en contextos que no sean frases cotidianas cortas.
- Contexto efectivo de 2048 tokens en las pruebas; no se garantiza un máximo de entrenamiento mayor.
- Cobertura lingüística limitada a turco e inglés, con calidad superior en turco.
- Los datos de fidelidad de cuantización muestran que Q4_K_M se aleja notablemente de FP32 (32/100 coincidencias); se recomienda Q8_0 o F16 para calidad.
- Los resultados pueden variar según hardware y runtime (el autor lo advierte en la documentación de conversión).
- El fork de llama.cpp requerido puede no estar mantenido ni ser compatible con versiones estándar de llama.cpp ("unknown model architecture").
- La aplicación Kestane está firmada de forma no verificada (paquete sin firma) y es específica de Arch Linux.
- La licencia Apache 2.0 permite uso comercial sin restricciones documentadas, pero la información sobre datos de entrenamiento es escasa.
- No dispone de tool calling, agentes ni modo de razonamiento documentados; no apto para tareas complejas.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/Fuwia/kestane-74m-GGUF
- Modelo base FP32: https://huggingface.co/Fuwia/kestane-74m
- Modelo original Superintelligence-1: https://huggingface.co/plasmova/Superintelligence-1/tree/70e467888ffab559bf556237a2fb77a65d3230b5
- Fork de llama.cpp compatible: https://github.com/CyberTofue/llama.cpp/tree/05b0251a47c0bfb660ed71246c789eb80cdaadfa
- Aplicación Kestane (Arch Linux): https://github.com/Fuwia/kestane-app
- Evaluación (100 preguntas turcas): https://huggingface.co/Fuwia/kestane-74m/blob/main/evaluation/eval_final100.jsonl
- Resultados de evaluación: https://huggingface.co/Fuwia/kestane-74m/blob/main/evaluation/mapped_scores.json
- Script de generación nativa: https://huggingface.co/Fuwia/kestane-74m/blob/main/generate_native.py
- Checksums SHA-256: https://huggingface.co/Fuwia/kestane-74m-GGUF/resolve/main/SHA256SUMS
- Modelo comparable nanochat-turkish: https://huggingface.co/thealper2/nanochat-turkish/tree/3712aeb99bac566d77605f8f6f4949b5369facce
