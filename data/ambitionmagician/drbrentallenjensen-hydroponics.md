# ambitionmagician/drbrentallenjensen-hydroponics

## Resumen
"drbrentallenjensen-hydroponics" es un modelo de lenguaje especializado en hidroponía desarrollado por Dr. Brent Allen Jensen (Radical Blueprinting Research, investigador independiente) y publicado en Hugging Face por el usuario "ambitionmagician". Se trata de una adaptación del modelo base SmolLM2-1.7B de Hugging Face, sobre el que se ha aplicado un ajuste fino con un adaptador especializado en hidroponía que después se ha fusionado con el modelo base y se ha cuantizado a GGUF Q4_K_M para ejecución local.

El modelo resuelve un problema muy concreto: ofrecer un asistente técnico offline, sin dependencia de la nube ni de APIs, sobre temas de cultivo hidropónico como el ajuste de pH y conductividad eléctrica (EC), la comparación entre sistemas (NFT, DWC, riego por goteo), el diagnóstico de deficiencias nutricionales a partir de patrones de hojas y el diseño de sistemas. Está orientado a estudiantes, aficionados y responsables de instalaciones que quieren un accesorio de consulta rápida en hardware convencional.

Su relevancia actual reside en el patrón de "especialista pequeño y cuantizado": un modelo de 1,7 mil millones de parámetros que ocupa alrededor de 1,1 GB en disco, se ejecuta completamente offline en GPUs de consumo o incluso en CPU, y permite a un autor independiente publicar un modelo de dominio acotado con una licencia permisiva Apache-2.0. La model card reporta una mejora medible sobre el modelo base en un examen sintético de hidroponía: F1 de 0,1716 en el modelo base a 0,2486 en el modelo ajustado (delta de +0,0770 en F1 de conjunto de tokens).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de SmolLM2-1.7B), adaptador fusionado y cuantizado |
| Parámetros totales | 1.711.376.384 (1,7 mil millones) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q4_K_M (GGUF) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento
El modelo parte de HuggingFaceTB/SmolLM2-1.7B, un transformer decoder-only de 1,7 mil millones de parámetros desarrollado por Hugging Face. Sobre ese modelo base se entrenó un adaptador especializado en hidroponía (el autor lo denomina "Hydroponics specialist adapter") que posteriormente se fusionó con el modelo base y se cuantizó a GGUF en formato Q4_K_M. La model card no detalla la arquitectura interna del adaptador ni la configuración exacta del ajuste fino.

El entrenamiento se realizó sobre un conjunto de preguntas y respuestas sintéticas y variadas, no sobre ejercicios plantillados. El autor reporta una evaluación "a libro cerrado" realizada antes del entrenamiento con un examen de hidroponía congelado, en el que el F1 de conjunto de tokens mediante coincidencia exacta de conjunto de tokens pasa de 0,1716 en el modelo base a 0,2486 en el modelo ajustado (+0,0770). El propio autor advierte que este delta demuestra aprendizaje sobre esa distribución sintética, no dominio real de la materia. No se indica el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades
- Generación de texto en inglés orientada a consultas técnicas de hidroponía.
- Ajuste de pH y EC según la fase de cultivo.
- Comparación de sistemas hidropónicos: NFT, DWC y riego por goteo.
- Diagnóstico orientado de deficiencias nutricionales a partir de patrones de hojas e historial de cultivo.
- Iluminación: respuestas sobre necesidades lumínicas de cultivos, como la lechuga.
- Oxígeno en la zona radicular y calidad del agua en solución nutritiva.
- Diseño de sistemas hidropónicos a nivel conceptual.
- Ejecución completamente offline en hardware convencional, sin cuentas ni servicios en la nube.
- Compatible con endpoints y con runners compatibles con llama.cpp.
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso
- Consulta de parámetros de solución nutritiva: el modelo responde preguntas sobre rangos de pH y EC por fase de cultivo, útil como referencia rápida en invernaderos con conectividad limitada.
- Diagnóstico preliminar de deficiencias: el usuario describe el patrón de las hojas y el historial de la solución nutritiva, y el modelo sugiere causas plausibles como punto de partida para una verificación con fuentes primarias.
- Comparación de sistemas dudosos: ayuda a plantear ventajas e inconvenientes de NFT, DWC y riego por goteo para decisiones de diseño docente o de pequeño proyecto.
- Formación y material de estudio: sirve como asistente de preguntas y respuestas en cursos de cultivo hidropónico, ejecutándose localmente sin enviar datos a terceros.
- Gestión de iluminación: respuestas orientativas sobre requerimientos lumínicos de hortalizas de hoja en instalaciones de interior.
- Operación de sistemas en zonas sin conectividad: al ejecutarse offline con un archivo GGUF de 1,1 GB, puede desplegarse en equipos locales de campo, como un portátil en un vivero o una granja vertical.
- Avisos sobre calidad del agua: razonamiento sobre temperatura de la solución, oxígeno disuelto y problemas asociados al agua caliente en el depósito.

## Benchmarks y rendimiento
La model card solo incluye un resultado propio en el examen sintético de hidroponía (F1 de conjunto de tokens):

| Métrica | Modelo base (SmolLM2-1.7B) | Modelo ajustado | Delta |
|---|---|---|---|
| F1 de conjunto de tokens (examen sintético de hidroponía) | 0,1716 | 0,2486 | +0,0770 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware
- El archivo GGUF Q4_K_M ocupa aproximadamente 1,1 GB en disco, lo que da una estimación de VRAM en el rango de 1,5 a 2,5 GB para inferencia con contexto moderado.
- Cabe en GPUs de consumo, incluidas tarjetas con 4 GB o más de VRAM (por ejemplo, RTX 3050, RTX 4060, RTX 3060); también puede ejecutarse en CPU con llama.cpp, aunque con mayor latencia.
- El modelo base de 1,7 mil millones de parámetros en Q4_K_M es adecuado para equipos portátiles sin GPU dedicada, siempre que se ejecute en CPU con memoria RAM suficiente (orientativamente 2 GB libres).
- Opciones de despliegue: llama.cpp y cualquier runner compatible con GGUF, incluido Ollama (el autor publica el comando `ollama run ambitionmagician/drbrentallenjensen-hydroponics`); no se documenta soporte para vLLM, TGI ni otros motores.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ambitionmagician/drbrentallenjensen-hydroponics | 1,7 mil millones | no disponible | inglés | Apache-2.0 | Hugging Face y Ollama |
| HuggingFaceTB/SmolLM2-1.7B (base) | 1,7 mil millones | no disponible en esta ficha | inglés | Apache-2.0 | Hugging Face |
| SmolLM2-360M (base, menor) | 360 millones | no disponible en esta ficha | inglés | Apache-2.0 | Hugging Face |
| SmolLM2-1.7B-Instruct | 1,7 mil millones | no disponible en esta ficha | inglés | Apache-2.0 | Hugging Face |

No se dispone de otros modelos especializados en hidroponía en la información proporcionada; la comparación se limita al modelo base y sus variantes de la familia SmolLM2.

## Limitaciones y advertencias
- El autor reconoce explícitamente que es un modelo compacto especializado que "puede ser fluido y estar equivocado": el riesgo de alucinación en datos técnicos (dosis de nutrientes, valores de pH, tiempos de riego) es alto y debe verificarse con fuentes primarias.
- El delta de rendimiento reportado (+0,0770 de F1) se midió sobre un examen sintético congelado; el autor aclara que demuestra aprendizaje sobre esa distribución sintética, no dominio real de la materia.
- Solo soporta inglés, lo que limita su uso directo en contextos en castellano.
- La longitud de contexto no está documentada, por lo que no es posible garantizar conversaciones multi-turno largas ni el análisis de documentos extensos.
- Uso educativo o como ayuda de estudio únicamente: el autor indica seguir las directrices de seguridad alimentaria, eléctrica y de nutrientes para cualquier sistema real.
- Sin datos de sesgos conocidos ni de evaluaciones de seguridad independientes.
- La licencia Apache-2.0 permite uso comercial y modificación con atribución, pero no se documentan garantías ni soporte.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validación de la comunidad.

## Enlaces
- Hugging Face: https://huggingface.co/ambitionmagician/drbrentallenjensen-hydroponics
- Ollama: https://ollama.com/ambitionmagician/drbrentallenjensen-hydroponics
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-1.7B
- Productos del autor: https://drbrentallenjensen.gumroad.com
