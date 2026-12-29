# mangaba-ai/Mangaba-Agente-Zero-595M-v2

## Resumen

Mangaba-Agente-Zero-595M-v2 es un modelo de lenguaje de 595,2 millones de parámetros desarrollado por mangaba-ai, entrenado desde cero (sin partir de ningún modelo base de terceros) y especializado en llamada de herramientas (function calling / tool calling) en portugués e inglés. Pertenece a la línea "Modelos base do zero" del autor, cuya arquitectura escala mediante técnicas de model growth: clonado de anchura y crecimiento en profundidad.

La versión v2 mantiene la misma arquitectura, pesos y tokenizador que la v1, pero añade una noche adicional de ajuste supervisado (SFT) sobre una mezcla de datos reequilibrada —menos peso en Glaive y más en ToolACE y Hermes— con el objetivo de corregir los errores observados en esas fuentes. El modelo emplea una arquitectura de decodificador estilo Qwen3 con 45 capas, dimensión de 1.152, 18 cabezas de atención (6 de clave/valor de 64 dimensiones) y un contexto de 2.048 tokens.

Su relevancia práctica radica en que demuestra un pipeline completo de preentrenamiento y ajuste desde cero en un modelo pequeño apto para GPU de consumo, con resultados notables en llamada de herramientas: 97,2 % de JSON válido, 98,0 % de decisión correcta y 65,7 % de llamada idéntica (nombre y argumentos) sobre un conjunto de 1.855 ejemplos separados antes del entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decodificador estilo Qwen3 (transformer) |
| Parametros totales | 595,2 millones (37,7 M en embedding, compartido con la salida) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (pesos en safetensors; el ejemplo de uso emplea bfloat16) |
| Idiomas soportados | Portugues (pt), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo es un transformer de tipo decodificador con 45 capas, dimensión de modelo 1.152, 18 cabeças de atención (6 de clave/valor de 64 dimensiones), FFN de 2.560 y ventana de contexto de 2.048 tokens. Su tokenizador es un BPE en bytes propio de 32.768 tokens, en el que `<tool_call>`, `<tool_response>` y `<tools>` son tokens únicos.

El entrenamiento partió de pesos aleatorios y aplicó técnicas de model growth: de 125 M a 409 M por clonado 2× de la anchura (22 de diciembre), y de 409 M a 595 M por crecimiento en profundidad (15 capas nuevas, una tras cada dos existentes, copias de la anterior con las proyecciones de salida a cero de modo que la diferencia en los logits antes de entrenar es 0). El preentrenamiento acumuló aproximadamente 1,13 mil millones de tokens en el 125 M (20/12), 0,29 mil millones adicionales en el 409 M (22/12) y 0,30 mil millones más en el 595 M durante 4 h 28 min (23/12), con una mezcla de portugués 45 % (GigaVerbo-v2, porción educativa), inglés 25 % (FineWeb-Edu), código 15 % (CodeParrot) y conversaciones con herramientas 15 %. El ajuste SFT de la v1 utilizó 283.597 conversaciones con herramientas (xLAM/APIGen, Glaive, Hermes y las versiones en portugués de function-calling-pt-pt), 0,41 mil millones de tokens en 6 h 08 min (24/12), en orden barajado por época y sin repetición dentro de la época (unas 2,5 épocas). La v2 añade una noche más de ajuste (25/12) sobre una NVIDIA L40S en un centro de datos en Brasil, con reequilibrio de la mezcla de datos.

## Capacidades

- Generación de texto conversacional y no conversacional en portugués e inglés.
- Llamada de herramientas (tool calling / function calling) con formato compatible con OpenAI; las llamadas se emiten entre los tokens `<tool_call>` y `</tool_call>`.
- Toma de decisión sobre cuándo llamar a una herramienta y cuándo responder en texto cuando ninguna herramienta es adecuada (evaluado en When2Call con 100 % de acierto en la decisión).
- Soporte de flujos con agentes multi-paso: tras la llamada, el resultado se devuelve mediante un mensaje con rol `tool`.
- Razonamiento básico y generación de código (el preentrenamiento incluye un 15 % de código de CodeParrot).
- Capacidad multilingüe limitada a portugués e inglés.
- No se han documentado capacidades de visión, audio ni modo de razonamiento explícito (thinking mode).

## Casos de uso

- **Asistente de atención al cliente en portugués**: el modelo decide si debe invocar una herramienta (consulta de pedidos, estado de tickets) o responder directamente, con una tasa de decisión correcta del 98,0 % sobre 1.855 ejemplos; su ventana de 2.048 tokens es suficiente para turnos cortos con historial compacto.
- **Agentes de automatización de tareas en aplicaciones empresariales**: se integra con APIs externas mediante function calling en formato OpenAI y devuelve resultados con rol `tool` para encadenar pasos.
- **Generación de consultas estructuradas en pipelines de CI/CD**: con un 97,2 % de JSON válido, el modelo es fiable para producir salidas parseables automáticamente por sistemas de integración.
- **Asistentes de productividad en inglés y portugués**: enrutamiento de peticiones del usuario hacia herramientas (previsión del tiempo, cálculo, reservas) mediante el mismo esquema de herramientas que emplea el entrenamiento.
- **Prototipado ajustado a presupuesto en GPU de consumo**: sus 595 M de parámetros permiten desplegarse en tarjetas modestas (véase la sección de hardware), lo que lo hace adecuado para entornos educativos y pruebas locales.
- **Filtro de intención ante llamada de herramientas**: la alta precisión en When2Call (100 % en 568 ejemplos) lo hace utilizable como una capa previa al orquestador que decide si se debe invocar una herramienta o no.
- **Microservicios de generación de texto en portugués**: con licencia Apache 2.0 y pesos safetensors estándar de transformers, se puede servir con text-generation-inference o endpoints compatibles.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre un conjunto de 1.855 ejemplos separados antes de cualquier entrenamiento (fuentes xLAM, Glaive, ToolACE, When2Call y Hermes; en portugués e inglés):

| Base de prueba | Ejemplos | JSON valido | Decision correcta | Nombre | Llamada identica |
|---|---:|---:|---:|---:|---:|
| xLAM (ingles) | 325 | 99,4 % | 99,7 % | 97,2 % | 77,8 % |
| xLAM traducido (portugues) | 321 | 99,4 % | 99,7 % | 97,2 % | 76,9 % |
| Glaive | 175 | 100 % | 92,0 % | 78,4 % | 70,3 % |
| ToolACE (ingles) | 201 | 93,8 % | 95,5 % | 73,3 % | 49,4 % |
| ToolACE (portugues) | 201 | 93,2 % | 94,0 % | 69,8 % | 42,4 % |
| Hermes traducido (portugues) | 28 | 89,3 % | 96,4 % | 67,9 % | 32,1 % |
| When2Call (saber cuando no llamar), EN y PT | 568 | — | 100 % | — | — |
| **General** | **1.855** | **97,2 %** | **98,0 %** | **87,4 %** | **65,7 %** |

Frente a la v1 del modelo, la v2 mejora en +1,1 puntos el JSON válido, +0,7 la decisión, +2,6 el nombre de la herramienta y +0,7 la llamada idéntica. Las mejoras más marcadas fueron en Glaive (nombre +13,5, llamada idéntica +10,8, decisión +2,9), en ToolACE en inglés (nombre +5,3) y en Hermes en portugués (nombre +25,0, aunque sobre solo 28 ejemplos). En ToolACE en portugués la llamada idéntica empeoró 1,8 puntos.

Definiciones: "decisión correcta" mide haber llamado a la herramienta cuando era necesario y haberse contestado en texto cuando ninguna herramienta servía.

## Requisitos de hardware

- Con 595,2 M de parámetros, la inferencia en bfloat16 requiere aproximadamente 1,2 GB de VRAM solo para los pesos, más memoria para activaciones del contexto (hasta 2.048 tokens); la memoria total depende del batch.
- Con cuantización a 8 bits, el peso ronda los 600 MB; con cuantizaciones de 4 bits, alrededor de 300-400 MB, aunque el autor no publica versiones cuantizadas oficiales ni cifras de latencia.
- Cabe en GPU de consumo como la RTX 4090 (24 GB), y también en tarjetas de 8 GB o inferiores en cuantización reducida.
- GPUs de datacenter recomendadas según el tamaño: L40S (utilizada por el autor en la noche de ajuste), A100, H100; con este tamaño de modelo no se requiere hardware de gran formato.
- Opciones de despliegue: transformers (con `AutoModelForCausalLM` y `AutoTokenizer`), text-generation-inference y endpoints compatibles (segun las etiquetas del Hub). No se documentan conversiones oficiales a GGUF ni a Ollama.
- No se han publicado cifras de latencia ni throughput de inferencia.

## Comparativa con modelos similares

No se han publicado en la informacion disponible comparativas del autor frente a modelos de igual tamaño; las únicas comparaciones internas son frente a la v1 (Mangaba-Agente-Zero-595M). En cuanto a alternativas externas de la categoría (familias de ~0,5-0,6 B con soporte de function calling, como Qwen3-0.6B o Gemma/Rio de rango similar), el autor no aporta resultados comparativos y no se dispone de datos verificados en esta ficha.

| Modelo | Parametros | Contexto | Licencia | Datos de comparacion aportados |
|---|---:|---:|---|---|
| Mangaba-Agente-Zero-595M-v2 | 595,2 M | 2.048 | Apache 2.0 | Resultados propios de la tabla de benchmarks |
| Mangaba-Agente-Zero-595M (v1) | 595,2 M | 2.048 | Apache 2.0 | Inferior en las cuatro metricas (ver benchmarks) |
| Modelos comparables de ~0,6 B | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- **Sesgos**: el modelo se entreno con una mezcla orientada a portugués (45 %) e inglés (25 %) y datos educativos y de código; no se han publicado análisis específicos de sesgos del autor.
- **Riesgo de alucinacion**: en llamada de herramientas, el 65,7 % de llamadas idénticas implica que cerca de un tercio de las llamadas en el conjunto de evaluación no coinciden exactamente en nombre y argumentos; en ToolACE en portugués la tasa de llamada idéntica cae al 42,4 %, y en Hermes al 32,1 %. El modelo puede inventar nombres de herramientas o argumentos si la descripción no está bien definida.
- **Validez del formato**: aunque el 97,2 % de JSON es válido, un 2,8 % de salidas no es parseable, y el 89,3 % en Hermes es el punto más débil en formato.
- **Contexto limitado**: 2.048 tokens de ventana restringen conversaciones largas y el tamaño de las definiciones de herramientas; con muchas herramientas descritas el contexto se agota rápidamente.
- **Idiomas**: solo portugués e inglés; no hay cobertura documentada de castellano ni de otros idiomas.
- **Licencia**: Apache 2.0 permite uso comercial sin restricciones documentadas adicionales, pero conviene verificar las condiciones de los datasets de origen (por ejemplo, Glaive, Hermes y los dataset de function calling) si se redistribuyen datos derivados.
- **Caveats de producción**: el autor advierte que esta es una línea experimental de modelos entrenados desde cero con presupuestos modestos; el tamaño de 595 M limita el razonamiento complejo y las capacidades generales frente a modelos de mayor escala. Además, los resultados de benchmarks son autorreportados y no verificados (campo `verified: false` en el model-index) y algunos conjuntos son muy pequeños (Hermes, 28 ejemplos).

## Enlaces

- Hugging Face: https://huggingface.co/mangaba-ai/Mangaba-Agente-Zero-595M-v2
- Modelo v1: https://huggingface.co/mangaba-ai/Mangaba-Agente-Zero-595M
- Coleccion "Modelos base do zero": https://huggingface.co/collections/mangaba-ai/mangaba-ai-modelos-base-do-zero-6b0c19c808e24bb8c2fa4471
- Articulo de la v2: https://www.mangaba.ia.br/artigos/agente-595m-v2-reequilibrado-em-uma-noite
- Articulo de la v1 (595M mas profundo): https://www.mangaba.ia.br/artigos/agente-595m-mais-fundo-em-duas-noites
- Dataset Polygl0t/gigaverbo-v2: https://huggingface.co/datasets/Polygl0t/gigaverbo-v2
- Dataset HuggingFaceFW/fineweb-edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset codeparrot/codeparrot-clean: https://huggingface.co/datasets/codeparrot/codeparrot-clean
- Dataset argilla/apigen-function-calling: https://huggingface.co/datasets/argilla/apigen-function-calling
- Dataset glaiveai/glaive-function-calling-v2: https://huggingface.co/datasets/glaiveai/glaive-function-calling-v2
- Dataset NousResearch/hermes-function-calling-v1: https://huggingface.co/datasets/NousResearch/hermes-function-calling-v1
- Dataset jgalego/function-calling-pt-pt: https://huggingface.co/datasets/jgalego/function-calling-pt-pt
