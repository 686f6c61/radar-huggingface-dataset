# BerkCpro/turkce-llm-124m

## Resumen

Türkçe 124M LLM es un modelo de lenguaje decoder-only de 124.275.456 parámetros entrenado desde cero en PyTorch por el desarrollador BerkCpro, con foco exclusivo en el idioma turco. Se trata de un proyecto educativo y de portafolio pensado para recorrer de forma completa el ciclo de vida de un LLM: preparación de datos, entrenamiento de un tokenizador BPE propio adaptado a la morfología aglutinante del turco, preentrenamiento desde pesos aleatorios, ajuste supervisado (SFT) e inferencia.

El modelo sigue una arquitectura de estilo Llama con 12 capas, dimensión de modelo 768, 12 cabezas de atención, SwiGLU con dimensión de feed-forward 2560, RMSNorm, RoPE, atención con SDPA y weight tying. El preentrenamiento consumió 2.500 millones de tokens en turco procedentes de FineWeb-2 TR (91,4 %) y Wikipedia en turco (8,6 %), completando una época en 4.768 pasos y alcanzando una pérdida de validación final de 3,4818 (perplejidad 32,52).

Su relevancia radica en que es un ejemplo reproducible de entrenamiento de un LLM pequeño y monolingüe con tokenizador propio (1,748 tokens por palabra frente a 3,629 de GPT-2, un 51,8 % menos), lo que lo convierte en una referencia útil para investigar eficiencia de tokenización en lenguas con alta flexión morfológica. No está orientado a producción, sino a experimentación y aprendizaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo Llama (12 capas, d_model=768, 12 cabezas, SwiGLU d_ff=2560, RMSNorm, RoPE, SDPA, weight tying) |
| Parametros totales | 124.275.456 |
| Parametros activos | No procede (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Turco (tr) |
| Licencia | MIT |
| Formato de pesos | PyTorch (.pt, archivo `sft_best.pt`); tokenizer en `tokenizer.json` y configuración en `model_124m.json` |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 12 capas con dimensión de modelo 768 y 12 cabezas de atención, sin mezcla de expertos. Utiliza SwiGLU como bloque de feed-forward con dimensión intermedia 2560, normalización RMSNorm, codificación posicional rotatoria (RoPE), atención escalada de punto-producto (SDPA) y compartición de pesos entre la capa de embedding y la de salida (weight tying). El tokenizador es un BPE a nivel de byte entrenado específicamente para turco, con vocabulario de 32.768 tokens, normalización NFC y división individual de dígitos, lo que reduce el coste de tokenización a 1,748 tokens por palabra en un conjunto de evaluación reservado.

El preentrenamiento se realizó desde inicialización aleatoria (perplejidad inicial aproximada de 32.768) sobre 2.500 millones de tokens en turco, compuestos por un 91,4 % de FineWeb-2 TR y un 8,6 % de Wikipedia en turco, durante una época completa en 4.768 pasos. Posteriormente se aplicó ajuste supervisado con los conjuntos `TFLai/Turkish-Alpaca` y `serhatkagans/turkish-chat-sft-v4` (sin modo de razonamiento) más ejemplos sintéticos de llamada a herramientas en turco para las funciones `calc(...)`, `tarih()` y `saat()`, empleando enmascaramiento de pérdida solo sobre las respuestas del asistente (máscara -100). No se indica el uso de RLHF ni DPO.

## Capacidades

- Generación de texto en turco para conversaciones cortas y explicaciones de conceptos sencillos.
- Cálculo aritmético de las cuatro operaciones básicas y expresiones con paréntesis mediante llamadas a herramienta con etiquetas tool y la función `calc(...)`.
- Consulta de fecha y hora actuales mediante las herramientas `tarih()` y `saat()`.
- Formato de chat ajustado por SFT con enmascaramiento de pérdida sobre el turno del asistente.
- Soporte básico de tool calling en turco (calculadora, fecha y hora).
- Capacidad multilingüe: no disponible; entrenado exclusivamente en turco.
- No se documentan capacidades de visión, audio, razonamiento extendido ni agentes multi-paso.

## Casos de uso

- Educación y aprendizaje de ingeniería de LLM: sirve como caso de estudio completo y reproducible (tokenizador, preentrenamiento, SFT, inferencia) para cursos o tutoriales sobre entrenamiento de modelos desde cero.
- Asistente de chat breve en turco: adecuado para demostraciones y prototipos de conversación de pocos turnos en turco, dado su ajuste SFT sobre conjuntos de chat turcos.
- Calculadora conversacional: puede procesar peticiones aritméticas sencillas emitiendo llamadas a la herramienta `calc(...)`, útil para integrarlo en flujos educativos de tool calling.
- Consultas de fecha y hora en turco: mediante `tarih()` y `saat()` responde preguntas temporales, útil en demos de invocación de herramientas.
- Evaluación de tokenizadores en lenguas morfológicamente ricas: su BPE de 32.768 tokens permite comparar tasas de tokenización frente a tokenizadores multilingües como el de GPT-2 en experimentos de investigación.
- Banco de pruebas de despliegue en hardware limitado: por su tamaño de 124 millones de parámetros y peso de repositorio de 0,5 GB, puede usarse para validar pipelines de inferencia en PyTorch en entornos de recursos moderados.
- Base para fine-tuning posterior en dominios turcos concretos: al estar bajo licencia MIT, puede partirse de `sft_best.pt` para adaptarlo a tareas específicas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor únicamente reporta métricas de entrenamiento: pérdida de validación final de 3,4818 y perplejidad de 32,52 tras el preentrenamiento, además de la ratio de 1,748 tokens por palabra en turco frente a 3,629 de GPT-2.

| Metrica | Valor |
|---|---|
| Perdida de validacion final (pretraining) | 3,4818 |
| Perplejidad final (pretraining) | 32,52 |
| Tokens por palabra (turco, held-out) | 1,748 |
| Tokens por palabra (GPT-2, referencia) | 3,629 |
| Tokens de entrenamiento | 2.500 millones (1 epoca, 4.768 pasos) |

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (fp32): aproximadamente 0,5 GB para los pesos, más memoria para activaciones y KV cache; la longitud de contexto no está disponible, por lo que el coste de KV cache no puede precisarse.
- GPU recomendadas: cualquier GPU con al menos unos pocos GB de VRAM; el tamaño del modelo permite ejecutarlo en tarjetas consumer como RTX 3060, RTX 4060, RTX 4090 o superiores, así como en GPU de datacenter (A100, H100) sin problemas.
- Cabe en GPU consumer: sí, en cualquier GPU consumer moderna con al menos 1-2 GB de VRAM libre, aunque no se especifican requisitos oficiales.
- Opciones de despliegue: los pesos están en formato PyTorch (`.pt`), por lo que la inferencia se hace con PyTorch directamente. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.
- Repositorio de 0,5 GB, lo que facilita su descarga y ejecución local.

## Comparativa con modelos similares

No se dispone de resultados de benchmarks públicos del modelo ni de una comparativa oficial con alternativas. Se ofrecen datos básicos de modelos comparables por tamaño y enfoque, sin métricas de rendimiento verificadas.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Türkçe 124M LLM (BerkCpro) | 124,3 M | No disponible | MIT | Hugging Face y GitHub |
| GPT-2 small (OpenAI) | 124 M | 1.024 tokens | MIT | Hugging Face |
| GPT-2 medium (OpenAI) | 355 M | 1.024 tokens | MIT | Hugging Face |
| Alternativas turcas de tamano similar | No disponible | No disponible | No disponible | No disponible |

La diferencia principal frente a GPT-2 es el tokenizador especializado en turco y el ajuste SFT con soporte de tool calling; las capacidades multilingües de GPT-2 no están presentes aquí, ya que este modelo es monolingüe en turco.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor. Al entrenarse sobre FineWeb-2 TR y Wikipedia en turco, puede heredar sesgos de esas fuentes.
- Riesgo de alucinación: elevado en preguntas factuales detalladas, valores numéricos y eventos futuros o actuales, dada la escala de 124 millones de parámetros.
- En conversaciones multi-turno largas puede desviarse del tema.
- Longitud de contexto: no disponible, lo que limita el diseño seguro de aplicaciones con historial extenso.
- Restricciones de licencia: el modelo es MIT, pero los datos de preentrenamiento proceden de FineWeb-2 (ODC-By 1.0) y Wikipedia (CC BY-SA 4.0); conviene revisar las obligaciones de atribución de esas fuentes.
- Uso en producción: el autor lo declara explícitamente no apto para sistemas críticos ni de producción; su finalidad es investigación y educación.
- Soporte de idiomas: solo turco; cualquier otro idioma queda fuera del alcance del entrenamiento.
- Formato de pesos PyTorch: no hay versiones GGUF ni cuantizadas publicadas, lo que complica el despliegue en herramientas estándar de inferencia optimizada.
- El autor indica que se emplearon herramientas de codificación asistidas por IA durante el desarrollo; no se especifican detalles adicionales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BerkCpro/turkce-llm-124m
- Repositorio y reportes: https://github.com/BerkCpro/turkce-llm-124m
- Demo en vivo (HF Space): https://huggingface.co/spaces/BerkCpro/turkce-llm-124m
- Conjunto de datos FineWeb-2: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- Conjunto de datos Wikipedia: https://huggingface.co/datasets/wikimedia/wikipedia
- TFLai/Turkish-Alpaca: https://huggingface.co/datasets/TFLai/Turkish-Alpaca
- serhatkagans/turkish-chat-sft-v4: https://huggingface.co/datasets/serhatkagans/turkish-chat-sft-v4
