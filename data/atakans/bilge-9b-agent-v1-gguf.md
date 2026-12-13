# atakans/Bilge-9B-Agent-v1-GGUF

## Resumen

Bilge-9B-Agent-v1 es un modelo de lenguaje de 9.031.693.312 parámetros (aproximadamente 9B) especializado en razonamiento con llamada a herramientas (tool calling) en turco e inglés. Lo desarrolla el usuario atakans sobre la base BILGEM-AI/Bilge-9B-base, un modelo de la familia Qwen3 según las etiquetas del repositorio, y esta ficha concreta corresponde a la versión cuantizada en GGUF del modelo fusionado atakans/Bilge-9B-Agent-v1.

El modelo resuelve el problema de la generación fiable de llamadas a funciones (JSON válido, selección de herramienta y abstención cuando no procede usar ninguna) en un contexto bilingüe turco-inglés, un nicho poco cubierto por los modelos generalistas. Su entrenamiento combina una primera fase de ajuste supervisado (SFT) con una segunda fase de optimización por política con GRPO, lo que según la model card eleva la tasa de acierto estricto en dominio del 87,5 % al 89,0 % y la validez del JSON de herramientas del 98,3 % al 99,4 %.

La relevancia actual reside en su empaquetado práctico: se distribuye en dos cuantizaciones GGUF (Q8_0 de 9,0 GB y Q4_K_M de 5,2 GB) que caben en GPU de consumo, con velocidades medidas en una RTX 4090 de 89,7 y 139,4 tokens por segundo respectivamente a 16K de contexto. La longitud máxima de contexto no se especifica en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3, según etiquetas del repositorio); detalles de capas y atención no disponibles |
| Parametros totales | 9.031.693.312 (aproximadamente 9B) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible (los ejemplos de despliegue usan -c 16384) |
| Tipos de cuantizacion | Q8_0 (9,0 GB) y Q4_K_M (5,2 GB) en esta ficha GGUF |
| Idiomas soportados | Turco (tr) e inglés (en) |
| Licencia | bilge-community-1.0 (license: other; enlace a bilge.gov.tr/license) |
| Formato de pesos | GGUF (modelo fusionado en BF16 disponible en el repo base) |

## Arquitectura y entrenamiento

El modelo parte de BILGEM-AI/Bilge-9B-base, un transformer de aproximadamente 9B parámetros que las etiquetas identifican con la familia Qwen3. Sobre esa base se aplica un entrenamiento en dos etapas: primero un ajuste supervisado (SFT) y después una fase de GRPO (Group Relative Policy Optimization, una variante de RL sin modelo crítico separado). Esta combinación está orientada específicamente a mejorar la calidad de las llamadas a herramientas y la decisión de abstenerse cuando no hay herramienta adecuada.

Los datos de entrenamiento provienen de tres conjuntos declarados: atakans/tr-agentic-tool-calling-v1 (4.800 filas de datos agénticos y GRPO en turco), NousResearch/hermes-function-calling-v1 y TFLai/Turkish-Alpaca. No se especifica el número total de tokens de entrenamiento ni la composición exacta del dataset. La model card indica que el parámetro --repeat-penalty 1.0 está preconfigurado en los metadatos del GGUF para el caso de uso de tool calling.

## Capacidades

- Generación de llamadas a herramientas (tool calling / function calling) con salida JSON válida en el 99,4 % de los casos según la evaluación del autor.
- Razonamiento agéntico multi-paso orientado a la selección y encadenamiento de herramientas.
- Abstención controlada: decide no invocar ninguna herramienta cuando la consulta no lo requiere (56,0 % de acierto en el conjunto de evaluación de abstención).
- Generalización a herramientas no vistas en entrenamiento (zero-shot): 66,0 % de acierto estricto y 77,1 % de conformidad de esquema con 10 herramientas nuevas.
- Capacidades bilingües turco-inglés, con mejor rendimiento declarado en inglés (96,0 %) que en turco (86,7 %) en el conjunto en dominio.
- No se declaran capacidades de visión, audio ni modo de razonamiento extendido (thinking mode) en la información disponible.

## Casos de uso

- Automatización de atención al cliente en turco: el modelo puede gestionar conversaciones multi-turno e invocar herramientas de consulta de pedidos o estado de cuenta, con un JSON de llamada válido en el 99,4 % de los casos, lo que reduce errores de integración en producción.
- Agentes de back-office para empresas turcas: encadenamiento de varias herramientas (consulta de bases de datos, envío de correos, actualización de registros) gracias a su entrenamiento específico en razonamiento agéntico multi-paso.
- Integración en pipelines de CI/CD y asistentes de desarrollo: al soportar function calling estructurado, puede conectarse a APIs de compilación, despliegue o monitorización y decidir qué acción ejecutar según el contexto.
- Despliegue en local con llama.cpp: la cuantización Q4_K_M (5,2 GB, 139,4 tok/s en RTX 4090) permite ejecutar el agente en estaciones de trabajo con GPU de consumo sin depender de la nube, útil para entornos con requisitos de privacidad.
- Enrutamiento de consultas y selección de herramienta: el modelo puede actuar como capa de decisión que determina si una petición requiere una herramienta, cuál y con qué argumentos, incluyendo la abstención cuando no procede.
- Asistentes bilingües turco-inglés para soporte técnico: permite atender a usuarios en ambos idiomas con un único modelo y mantener la coherencia en la generación de llamadas a funciones.
- Evaluación y prototipado de sistemas agénticos: su conjunto de datos de entrenamiento público (atakans/tr-agentic-tool-calling-v1, 4.800 filas) y sus métricas de abstención y zero-shot facilitan reproducir y comparar pipelines de tool calling en turco.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre 300 preguntas reservadas (held-out):

| Benchmark | Base (Bilge-9B-base) | Etapa 1 (SFT) | Etapa 2 (SFT + GRPO) |
|---|---:|---:|---:|
| Acierto estricto en dominio (200: 150 TR + 50 EN) | 0,0 % | 87,5 % | 89,0 % (TR 86,7 %, EN 96,0 %) |
| JSON de herramienta válido | 0,0 % | 98,3 % | 99,4 % |
| Abstención (sin herramienta) | no disponible | 48,0 % | 56,0 % |
| Zero-shot con herramientas no vistas (100, 10 nuevas) | 0,0 % | 64,0 % | 66,0 % (esquema 77,1 %) |

Rendimiento de inferencia medido en RTX 4090 con contexto de 16K:

| Cuantización | Tamano | VRAM | Velocidad |
|---|---:|---:|---:|
| Q8_0 | 9,0 GB | 10,2 GiB | 89,7 tok/s |
| Q4_K_M | 5,2 GB | 6,6 GiB | 139,4 tok/s |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 6,6 GiB para Q4_K_M y 10,2 GiB para Q8_0 a 16K de contexto (datos medidos por el autor en RTX 4090).
- GPU recomendadas: RTX 4090 para las velocidades declaradas; cualquier GPU con al menos 10-12 GB de VRAM para Q4_K_M y 12-16 GB para Q8_0. Para servidores, A100 o H100 permitirían mayor paralelismo y contextos más largos, aunque no se aportan cifras.
- Cabe en GPU de consumo: sí, Q4_K_M en tarjetas de 8 GB o más (con margen ajustado) y Q8_0 en tarjetas de 12 GB o más.
- Opciones de despliegue: llama.cpp (llama-server) es el método documentado, con --jinja, plantilla de chat propia y --repeat-penalty 1.0. Al ser GGUF, también es compatible con Ollama y otros runners basados en llama.cpp; el soporte en vLLM o TGI no está confirmado para este formato.
- Latencia y throughput: 139,4 tok/s (Q4_K_M) y 89,7 tok/s (Q8_0) en RTX 4090 a 16K de contexto, según el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Bilge-9B-Agent-v1 (GGUF) | ~9B | no disponible | Tool calling TR/EN, SFT + GRPO | bilge-community-1.0 | Hugging Face (GGUF y BF16) |
| Qwen3-8B | ~8B | no disponible en esta ficha | Modelo generalista multilingüe | Apache 2.0 (según familia Qwen3) | Hugging Face |
| Hermes 3 (8B) | ~8B | no disponible en esta ficha | Function calling generalista | Llama 3 Community License (según variante) | Hugging Face |

No se dispone de datos de benchmarks comparativos directos entre estos modelos en la información proporcionada; la comparación se limita a parámetros, enfoque y licencia.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la información disponible; al entrenarse con Turkish-Alpaca y Hermes, puede heredar sesgos de esos conjuntos.
- Riesgo de alucinación: aunque el 99,4 % de los JSON son válidos, la validez sintáctica no garantiza que los argumentos sean correctos; la abstención solo acierta en el 56,0 %, por lo que puede invocar herramientas innecesarias o no invocarlas cuando debería.
- Limitaciones de idioma: solo turco e inglés; el rendimiento en turco (86,7 %) es inferior al de inglés (96,0 %) en el conjunto en dominio.
- Contexto: la longitud máxima no está documentada; los ejemplos usan 16K y no se garantiza un comportamiento correcto más allá.
- Licencia: bilge-community-1.0 (license: other) con enlace a bilge.gov.tr/license; es imprescindible revisar sus términos antes de uso comercial, ya que no es una licencia de código abierto estándar.
- Producción: el autor advierte de mantener --repeat-penalty 1.0 para tool calling; cambiarlo puede degradar la calidad de las llamadas. El modelo tiene 0 descargas y 0 likes en el momento de la ficha, por lo que carece de validación externa.
- El rendimiento zero-shot con herramientas nuevas (66,0 %) es notablemente inferior al rendimiento en dominio (89,0 %), lo que limita su uso con esquemas de herramientas no vistos durante el entrenamiento.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/atakans/Bilge-9B-Agent-v1-GGUF
- Modelo fusionado BF16: https://huggingface.co/atakans/Bilge-9B-Agent-v1
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Dataset de entrenamiento agéntico en turco: https://huggingface.co/datasets/atakans/tr-agentic-tool-calling-v1
- Dataset Hermes function calling: https://huggingface.co/datasets/NousResearch/hermes-function-calling-v1
- Dataset Turkish-Alpaca: https://huggingface.co/datasets/TFLai/Turkish-Alpaca
- Licencia: https://bilge.gov.tr/license
