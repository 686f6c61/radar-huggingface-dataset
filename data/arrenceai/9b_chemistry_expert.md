# ArRENCEAI/9b_Chemistry_Expert

## Resumen

ArRENCE 9B Chemistry Expert es un ajuste fino (fine-tune) del modelo Qwen3.5-9B, publicado por ArRENCE AI (Webb Local AI), especializado en química: química analítica (espectroscopía, cromatografía, instrumentación), mecanismos y síntesis orgánica, química inorgánica y de coordinación, fisicoquímica, ciencia de materiales, procedimientos de laboratorio y química aplicada. El modelo se distribuye en formato GGUF para su ejecución local con llama.cpp, LM Studio u Ollama.

Con 8.953.803.264 parámetros, el modelo hereda de Qwen3.5-9B su velocidad, huella de memoria y contexto largo, y añade un ajuste específico de dominio que, según el autor, reduce entre un 32% y un 35% los errores factuales frente al modelo base en 300 preguntas abiertas de química evaluadas por dos jueces de IA independientes, con respuestas un 33,9% más cortas (573 palabras frente a 867). Además, reporta una mejora de +4,4 puntos porcentuales en exact match sobre las 7 ramas científicas de ChemBench (1.110 preguntas, p = 0,0016) y de +8,2 pp en Química Orgánica (429 preguntas, p = 0,0006).

Su relevancia actual radica en que ofrece un especialista de dominio ejecutable 100% en local, con licencia Apache-2.0, pensado para entornos donde los datos no deben salir de la máquina (laboratorios, I+D industrial, docencia), y con verificación estadística reproducible de sus mejoras frente al modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-9B; detalles internos no disponibles) |
| Parametros totales | 8.953.803.264 (~8,95B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible (hereda el contexto de Qwen3.5-9B, valor no especificado en la ficha) |
| Tipos de cuantizacion | GGUF Q4_K_M y Q5_K_M |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (tamano del repo: 12,1 GB) |
| Modelo base | Qwen/Qwen3.5-9B (finetune) |
| Libreria | gguf |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo es un fine-tune de Qwen/Qwen3.5-9B, un transformer de ~9B parámetros descrito por el autor como uno de los modelos abiertos más fuertes por debajo de 10B parámetros. No se han publicado en la información disponible detalles sobre la arquitectura interna concreta (número de capas, cabezas de atención, tipo de atención), ni sobre el número de tokens de entrenamiento, la composición del dataset de ajuste o si se emplearon técnicas de RLHF o DPO.

El autor indica que el ajuste se realizó con un pipeline repetible, el mismo empleado en su especialista previo ArRENCE 9B Linux Expert, aplicado a un dominio técnico completamente distinto. La evaluación se realizó sobre 300 preguntas abiertas de química retenidas (sin solapamiento con los datos de entrenamiento) y sobre el 100% de las 8 ramas factuales principales de ChemBench (1.785 preguntas, sin herramientas y con modo de razonamiento desactivado). No se mencionan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto especializada en química: química analítica, orgánica, inorgánica, fisicoquímica, ciencia de materiales y química aplicada.
- Respuestas directas y densas en contenido verificable, con una media de 573 palabras por respuesta y 33,3 afirmaciones verificables por respuesta.
- Razonamiento científico y resolución de preguntas factuales de química (evaluado en ChemBench).
- Procedimientos de laboratorio e instrumentación analítica (espectroscopía, cromatografía).
- Ejecución local completa: compatible con llama.cpp, LM Studio y Ollama.
- Compatibilidad con endpoints (tag `endpoints_compatible`) y uso conversacional.
- Capacidades multilingües: limitadas al inglés según la model card.
- No se documentan en la información disponible capacidades de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido (el benchmark se ejecutó con thinking off).

## Casos de uso

- Asistencia en laboratorio químico: el modelo responde consultas sobre procedimientos, instrumentación y técnicas analíticas (espectroscopía, cromatografía) sin enviar datos a la nube, lo que encaja con entornos donde la confidencialidad de las muestras y protocolos es crítica.
- Apoyo a la síntesis orgánica: con una mejora de +8,2 pp en exact match en la rama de Química Orgánica de ChemBench (72,0% frente a 63,9%), es adecuado para consultas sobre mecanismos de reacción y rutas sintéticas.
- Documentación técnica y fichas de seguridad: su menor tasa de errores factuales (32-35% menos que el modelo base) y respuestas más cortas (33,9% menos palabras) lo hacen útil para generar resúmenes técnicos densos y verificables.
- Docencia y formación en química: puede desplegarse en un portátil con GPU de consumo (el autor reporta 30 minutos para 1.785 preguntas en una RTX 3060), lo que permite usarlo como tutor local en aulas o estudio personal.
- Análisis de materiales: la rama de Ciencia de Materiales muestra una mejora de +3,6 pp sobre el modelo base, por lo que es aplicable a consultas sobre propiedades y caracterización de materiales.
- Integración en pipelines de I+D con requisito de soberanía de datos: al ejecutarse 100% en local con licencia Apache-2.0, puede integrarse en flujos internos de investigación sin restricciones de uso comercial ni fuga de información.
- Evaluación y verificación de respuestas químicas: su alta densidad de afirmaciones verificables (33,3 por respuesta) lo hace adecuado como generador de borradores que un experto humano revisa y valida.

## Benchmarks y rendimiento

Evaluación en 300 preguntas abiertas de química retenidas, con dos jueces de IA independientes (reponderación natural-mix, sin cortes de longitud):

| Metrica | ArRENCE 9B Chemistry Expert | Qwen3.5-9B (base) | Diferencia |
|---|---|---|---|
| Afirmaciones erroneas por 100 (Juez 1, GLM-5.3-Flash) | 4,43 | 6,51 | -32,0% (p = 6,7 × 10⁻¹¹) |
| Afirmaciones erroneas por 100 (Juez 2, DeepSeek-V4.1-Flash) | 4,60 | 7,03 | -34,5% (p = 3,3 × 10⁻¹²) |
| Respuestas sin errores (Juez 1) | 51,9% | 35,5% | +16,4 pp |
| Respuestas sin errores (Juez 2) | 35,4% | 15,4% | +20,0 pp (2,3x) |
| Victorias / derrotas (Juez 1) | 152 / 58 | — | — |
| Victorias / derrotas (Juez 2) | 168 / 63 | — | — |
| Palabras por respuesta | 573 | 867 | -33,9% |
| Afirmaciones por respuesta (Juez 2) | 33,3 | 32,6 | +0,7 |

Evaluación en ChemBench (1.785 preguntas, sin herramientas, thinking off):

| Rama / subconjunto | ArRENCE exact match | Qwen3.5-9B exact match | Diferencia |
|---|---|---|---|
| 7 ramas cientificas (1.110 preguntas) | 71,4% | 66,9% | +4,4 pp (p = 0,0016) |
| Quimica Organica (429 preguntas) | 72,0% | 63,9% | +8,2 pp (p = 0,0006) |
| Analitica | — | — | +6,6 pp |
| Materiales | — | — | +3,6 pp |
| Inorganica | — | — | +2,2 pp |
| General | — | — | +1,3 pp |
| Fisica | — | — | +0,6 pp |
| 8 ramas combinadas (1.785 preguntas, partial credit) | 70,2% | 67,5% | +2,65 pp (p = 0,0061) |
| 8 ramas combinadas (exact match) | 57,4% | 55,7% | +1,74 pp (p = 0,100) |
| Subconjunto human_wo_tool (115 preguntas) | 69,6% | 64,3% | +5,3 pp |
| Toxicidad y Seguridad | — | — | -2,7 pp |
| Technical | — | — | -10,0 pp |

Eficiencia: 113 tokens por respuesta de media en las 1.785 preguntas de ChemBench (202k tokens totales, 30 minutos en una RTX 3060) frente a 488 tokens del modelo base (871k tokens totales), es decir, 4,3 veces menos tokens y 3,5 veces más rápido.

## Requisitos de hardware

- VRAM estimada para inferencia: no se proporciona una cifra explícita en la información disponible. Con ~8,95B parámetros, las cuantizaciones GGUF Q4_K_M y Q5_K_M del repo (12,1 GB en total) permiten inferencia en GPU de consumo; el autor reporta ejecución en una RTX 3060.
- GPU recomendadas: RTX 3060 (verificado por el autor para el benchmark); por tamaño del modelo, cabe en GPUs de consumo con 8-12 GB de VRAM en cuantización Q4_K_M. No se indican recomendaciones para A100, H100 u otras GPUs de datacenter.
- Cabe en GPU de consumo: sí, según la ejecución reportada en RTX 3060.
- Opciones de despliegue: llama.cpp, LM Studio, Ollama (tags del modelo); también se indica compatibilidad con endpoints.
- Latencia y throughput: 3,5 veces más rápido que Qwen3.5-9B en el benchmark de ChemBench (113 frente a 488 tokens por respuesta); no se publican cifras absolutas de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en quimica | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ArRENCE 9B Chemistry Expert | ~8,95B | No disponible | 71,4% exact en 7 ramas cientificas de ChemBench; 72,0% en Organica | Apache-2.0 | GGUF en Hugging Face |
| Qwen3.5-9B (modelo base) | ~9B | No disponible | 66,9% exact en 7 ramas cientificas; 63,9% en Organica | Apache-2.0 (segun el autor) | Hugging Face |
| ArRENCE 9B Linux Expert | No disponible | No disponible | No disponible (dominio Linux, no quimica) | Apache-2.0 (tags del repo) | Hugging Face |

No se dispone en la información proporcionada de datos de otros especialistas de química comparables para establecer una comparativa más amplia.

## Limitaciones y advertencias

- Idioma: el modelo solo declara soporte de inglés (`en`); no se garantiza un rendimiento correcto en castellano u otros idiomas.
- Ramas con regresión: en ChemBench, el modelo obtiene peores resultados que el base en Toxicidad y Seguridad (-2,7 pp) y en Technical (-10,0 pp), por lo que no es fiable en esas áreas.
- Alucinaciones: aunque reduce los errores factuales un 32-35% frente al base, sigue produciendo afirmaciones erróneas (4,43-4,60 por cada 100 afirmaciones), por lo que requiere revisión experta en contextos críticos.
- Evaluación por jueces de IA: los resultados principales proceden de jueces automáticos (GLM-5.3-Flash y DeepSeek-V4.1-Flash), no de validación humana exhaustiva; el subconjunto humano de ChemBench es de solo 115 preguntas.
- Contexto: la longitud de contexto no está documentada en la ficha; conviene verificarla en la documentación de Qwen3.5-9B antes de usarlo en tareas de contexto largo.
- Licencia: Apache-2.0 permite uso comercial, pero debe conservarse la atribución y las condiciones de la licencia; el modelo base es de terceros (Qwen).
- Especialización estrecha: es un modelo de dominio químico; su uso fuera de ese ámbito no está evaluado y puede degradarse frente al modelo base.
- Procedencia: el modelo lo publica un tercero (ArRENCE AI) y no se documentan detalles del dataset de ajuste ni del proceso de entrenamiento, lo que limita la reproducibilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ArRENCEAI/9b_Chemistry_Expert
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Especialista previo (Linux): https://huggingface.co/ArRENCEAI/9b_Linux_Expert
- Dataset ChemBench: https://huggingface.co/datasets/jablonkagroup/ChemBench
- Web del autor: https://arrenceai.com
- Web de Webb Local AI: https://webblocalai.com
- Contacto comercial: https://webblocalai.com/#contact
- X (Twitter): https://x.com/ArRENCEAI
- Facebook: https://www.facebook.com/arrenceai
- YouTube: https://www.youtube.com/@ArRENCEAI
- LM Studio: https://lmstudio.ai
- llama.cpp: https://github.com/ggml-org/llama.cpp
