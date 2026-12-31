# ambitionmagician/drbrentallenjensen-marine-navigation

## Resumen

Marine Navigation Specialist es un modelo especializado en navegación marítima desarrollado por el investigador independiente Dr. Brent Allen Jensen (Radical Blueprinting Research). Se construye sobre `HuggingFaceTB/SmolLM3-3B-Base`, un transformer de 3.075.098.624 parámetros, mediante la fusión de un adaptador especializado y su posterior cuantización a GGUF Q4_K_M, lo que reduce el artefacto a aproximadamente 1,9 GB.

El modelo aborda tareas concretas de navegación costera y de estima: trazado de derrotas por estima con corrección de rumbo y deriva, corrección de rumbo de aguja por declinación y desvío, lectura de balizas, luces y marcas diurnas, y resolución de fijaciones electrónicas y por demoras. Su propuesta de valor es la inferencia completamente offline en hardware convencional, sin nube ni cuenta, útil en entornos de estudio o en escenarios donde la conectividad no está garantizada.

Su relevancia actual radica en ser un ejemplo de especialización vertical sobre un modelo base pequeño: el autor reporta una mejora de F1 (token-set medio) de 0,2455 en el modelo base a 0,3600 tras el ajuste (+0,1145) en un examen cerrado de navegación marítima sintético. Se publica bajo licencia Apache-2.0, lo que permite uso comercial sin restricciones de redistribución.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base SmolLM3-3B-Base) |
| Parametros totales | 3.075.098.624 (3,08 B) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | GGUF Q4_K_M (publicado); el modelo base admite otras cuantizaciones GGUF mediante llama.cpp |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (Q4_K_M, ~1,9 GB) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del base `HuggingFaceTB/SmolLM3-3B-Base` con un adaptador específico de dominio de navegación marítima fusionado en los pesos. Posteriormente, el conjunto resultante se cuantiza a GGUF con el esquema Q4_K_M, orientado a inferencia en CPU y GPUs de gama media vía llama.cpp u Ollama. No se especifican en la información proporcionada detalles de la arquitectura interna del base (número de capas, cabezas de atención, dimensión oculta, tipo de atención), número de tokens de entrenamiento, composición del dataset ni si se empleó RLHF o DPO.

El entrenamiento del adaptador se evaluó con un examen cerrado ("sealed exam") de navegación marítima basado en preguntas y respuestas sintéticas variadas, congelado antes del entrenamiento. El autor reporta que la métrica F1 por token-set medio pasó de 0,2455 (base) a 0,3600 (ajustado), superando el umbral establecido de +0,05. El propio autor advierte que esta mejora demuestra aprendizaje sobre esa distribución sintética concreta y no dominio del mundo real. No se documentan innovaciones técnicas adicionales (decodificación especulativa, atención lineal, etc.) en la información disponible.

## Capacidades

- Generación de texto en ingles orientada a dominio náutico.
- Trazado de derrota por estima (DR) aplicando rumbo y deriva (set and drift).
- Corrección de rumbo de aguja por declinación (variación) y desvío (deviation).
- Interpretación de balizas, luces y marcas diurnas (aids to navigation).
- Resolución de fijaciones por demoras (p. ej. three-bearing fix) y fijaciones electrónicas.
- Interpretación de discrepancias entre sonda y carta náutica; conceptos como danger bearing.
- Ejecución totalmente offline sobre hardware convencional (CPU o GPU modesta) mediante llama.cpp u Ollama.
- Compatibilidad con endpoints (tag `endpoints_compatible` en el Hub).
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento extendido en la información proporcionada.

## Casos de uso

- Estudiar y practicar trazado de derrotas por estima con set and drift: útil para alumnos de navegación costera que quieren una herramienta de estudio interactiva sin conexión, ejecutable en un portátil.
- Repaso de corrección de rumbo por variación y desvío: el modelo responde a preguntas tipo "corrige este rumbo de aguja" y sirve como apoyo en exámenes de titulación náutica.
- Identificación y explicación de balizas, luces y marcas diurnas: permite consultar rápidamente la lógica de un IALA o las características de una luz sin depender de búsquedas en red.
- Formación en métodos de posición (tres demoras, danger bearing, fijaciones electrónicas): apropiado para simulacros de examen y refuerzo de conceptos antes de salir a bordo.
- Asistencia offline en entornos sin conectividad: gracias a la cuantización Q4_K_M (~1,9 GB) y su ejecución con llama.cpp u Ollama, puede desplegarse en un equipo embarcado sin nube ni cuentas, siempre como material de consulta y no como instrumento de navegación.
- Generación de resúmenes y explicaciones de conceptos náuticos para material didáctico: docentes o instructores pueden usar el modelo para redactar borradores de preguntas y explicaciones antes de revisarlos manualmente.
- Base para futuras especializaciones: al ser un ajuste con licencia Apache-2.0 sobre SmolLM3-3B, sirve de punto de partida para experimentos reproducibles de ajuste de dominio con evaluación cerrada.

## Benchmarks y rendimiento

| Modelo | Metrica | Resultado |
|---|---|---|
| Base (SmolLM3-3B-Base) | F1 token-set medio, examen cerrado de navegacion maritima | 0,2455 |
| Marine Navigation Specialist (ajustado) | F1 token-set medio, examen cerrado de navegacion maritima | 0,3600 |
| Delta | F1 token-set medio | +0,1145 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM/almacenamiento: el artefacto GGUF Q4_K_M ocupa ~1,9 GB en disco; la inferencia con Q4_K_M requiere del orden de 2,2–2,6 GB de memoria (pesos + overhead de contexto KV), estimación orientativa no publicada por el autor.
- GPU recomendadas: cualquier GPU con 4 GB o más de VRAM; no se publican pruebas específicas en A100, H100 o RTX 4090.
- CPU: ejecutable en CPU x86/ARM con llama.cpp u Ollama; la memoria RAM necesaria ronda los 3 GB para Q4_K_M con contexto moderado.
- Cabe en GPUs de consumo (gama RTX 3060 12 GB, RTX 4060 8 GB, GTX 1660 6 GB, etc.) con holgura; también en placas integradas con suficiente memoria unificada.
- Opciones de despliegue: Ollama (`ollama run ambitionmagician/drbrentallenjensen-marine-navigation`), llama.cpp y cualquier runner compatible con GGUF; tag `endpoints_compatible` en el Hub.
- Latencia y throughput: no publicados. Dado el tamaño (~3,08 B parámetros en Q4_K_M), se espera decenas de tokens por segundo en GPU de consumo media y varios tokens por segundo en CPU, pero no hay datos oficiales en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Marine Navigation Specialist (este) | 3,08 B | No disponible | Navegacion maritima (ingles) | Apache-2.0 | GGUF en HF + Ollama |
| SmolLM3-3B-Base | 3,08 B | No disponible en la info | Generalista multilingue (segun model card del base) | Apache-2.0 | HF (safetensors) |
| Gemma 3 4B (referencia de categoria) | ~4 B | No disponible en la info | Generalista multilingue | Gemma Terms | HF, Ollama, etc. |
| Qwen3 4B (referencia de categoria) | ~4 B | No disponible en la info | Generalista multilingue | Apache-2.0 | HF, Ollama, etc. |

Nota: las filas de Gemma 3 4B y Qwen3 4B son referencias de categoría a efectos de comparación de tamaño y licencia; los datos concretos de esos modelos no provienen de la información proporcionada en esta ficha.

## Limitaciones y advertencias

- Riesgo de alucinación: el autor advierte explícitamente que el modelo puede ser fluido e incorrecto ("fluent and wrong"); cualquier dato crítico debe verificarse contra fuentes primarias (cartas oficiales, avisos a navegantes, manuales).
- No es un sustituto de cartas náuticas oficiales, avisos a navegantes, formación en náutica ni del criterio del capitán. Uso declarado: ayuda didáctica/aprendizaje.
- Sesgo de dominio: entrenado sobre preguntas y respuestas sintéticas variadas del dominio concreto de navegación; el incremento de F1 (+0,1145) demuestra aprendizaje sobre esa distribución sintética, no dominio experto del mundo real.
- Idioma: solo inglés; no se garantiza calidad en castellano ni en otros idiomas.
- Contexto: no se publica la longitud de contexto efectiva en la información disponible; para conversaciones largas o documentos extensos debe comprobarse contra la ficha del modelo base.
- Cuantización Q4_K_M: introduce pérdida aproximada frente al modelo en precisión completa; el impacto en la tarea específica no está cuantificado en la información disponible.
- Licencia Apache-2.0: permisiva para uso comercial y modificaciones, con atribución y aviso de licencia; no impone restricciones de no uso militar o similar, pero el uso en contexto real de navegación conlleva responsabilidad total del operador.
- Sin datos de benchmarks generales publicados; no se puede extrapolar rendimiento fuera del dominio náutico.
- Creado el 2026-12-25 y actualizado el 2026-12-30; 308 descargas, 0 likes en el momento de la consulta; madurez y soporte comunitario limitados.

## Enlaces

- Hugging Face: https://huggingface.co/ambitionmagician/drbrentallenjensen-marine-navigation
- Ollama: https://ollama.com/ambitionmagician/drbrentallenjensen-marine-navigation
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM3-3B-Base
- Kits comerciales del autor: https://drbrentallenjensen.gumroad.com
