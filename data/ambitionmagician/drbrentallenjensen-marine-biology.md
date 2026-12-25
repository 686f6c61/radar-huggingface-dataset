# ambitionmagician/drbrentallenjensen-marine-biology

## Resumen

El modelo `ambitionmagician/drbrentallenjensen-marine-biology` es un especialista conversacional en biología marina publicado por el investigador independiente Dr. Brent Allen Jensen (Radical Blueprinting Research) bajo el identificador `ambitionmagician`. Se trata de un ajuste especializado del modelo base HuggingFaceTB/SmolLM3-3B, con el adaptador de dominio fusionado en los pesos y distribuido en formato GGUF cuantizado (Q4_K_M, unos 1,9 GB), pensado para ejecutarse en hardware convencional y sin conexión a la nube.

Resuelve un caso de uso concreto: ofrecer respuestas centradas en oceanografía y biología marina (desde plancton hasta cetáceos) a estudiantes, aficionados y educadores que trabajan en entornos sin internet, como salidas de campo o aulas con equipos modestos. El autor lo presenta explícitamente como una demo gratuita de su kit de pago ("Pro"), que según indica combina un especialista mayor con una biblioteca de referencia consultable.

Su relevancia actual radica en el patrón de distribución: un modelo de 3.075.098.624 parámetros cuantizado para ejecución local mediante Ollama o cualquier runtime compatible con llama.cpp, con licencia Apache-2.0 y ficha orientada a uso educativo. La información disponible sobre el modelo es la de la model card y los metadatos del Hub; no hay datos publicados de arquitectura interna ni de benchmarks estándar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base: HuggingFaceTB/SmolLM3-3B, familia SmolLM3) |
| Parametros totales | 3.075.098.624 (según metadatos del Hub) |
| Parametros activos | No disponible (no se indica configuración MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (aproximadamente 1,9 GB) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (librería gguf) |

## Arquitectura y entrenamiento

El modelo deriva de HuggingFaceTB/SmolLM3-3B, un modelo de lenguaje de aproximadamente 3.000 millones de parámetros. Sobre ese base se aplicó un adaptador especializado en biología marina que posteriormente se fusionó en los pesos, y el resultado se cuantizó a GGUF Q4_K_M. No se detalla en la información disponible el número de tokens de entrenamiento del adaptador, la composición de los datos, ni si se emplearon técnicas de alineamiento como RLHF o DPO.

El único dato de evaluación aportado es la "sealed exam receipt" del autor: un incremento de +0,7355 en F1 medio sobre conjuntos de tokens (mean token-set F1) respecto al modelo base en un examen propio de biología marina retenido, compuesto por ejercicios plantillados con distribución similar a los datos de entrenamiento. El propio autor advierte de que esa cifra es una puntuación de simulacro y no garantiza rendimiento en un escenario real.

## Capacidades

- Generación de texto conversacional en inglés sobre temática marina: identificación de grupos marinos, redes tróficas, tipos de ecosistemas (p. ej. charcas de marea), acuarios y enseñanza asociada.
- Explicación de conceptos a distintos niveles de profundidad, comparación entre opciones, resolución guiada de ejercicios y generación de preguntas de repaso.
- Elaboración de preguntas para consultar a un experto real.
- Ejecución completamente local y sin conexión, apta para trabajo de campo o entornos sin acceso a internet.
- No se documenta soporte de tool calling, function calling, capacidades de agente, modo de razonamiento explícito ni multimodalidad.

## Casos de uso

- Docencia de secundaria y bachillerato en ciencias del mar: el modelo genera explicaciones y cuestionarios de repaso sobre redes tróficas y taxones marinos sin necesidad de conexión, adecuado para aulas con equipos modestos.
- Salidas de campo y trabajo en embarcaciones: al ejecutarse localmente con GGUF, permite consultas de identificación y vocabulario marino en entornos sin cobertura.
- Preparación de charcas de marea o visitas a acuarios: ayuda a planificar actividades didácticas y a anticipar conceptos que se observarán in situ.
- Autoría de preguntas para entrevistar a un biólogo marino o a un gestor de reservas: el modelo actúa como borrador de cuestionario estructurado.
- Repaso previo a exámenes de asignaturas de oceanografía y biología: formulación de preguntas de práctica y explicación de ejemplos resueltos.
- Demostración educativa de modelos especializados y despliegue local: sirve como ejemplo reproducible de ajuste de dominio sobre SmolLM3-3B y cuantización a GGUF.
- Primer filtro de consultas informativas en proyectos de divulgación científica marina que operen en local, siempre con revisión humana de las respuestas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El único dato de rendimiento reportado es el "sealed exam receipt" del autor: delta de +0,7355 en mean token-set F1 sobre el modelo base de referencia en un examen propio de biología marina, con ejercicios plantillados y de distribución similar a los del ajuste.

## Requisitos de hardware

- VRAM estimada para inferencia en Q4_K_M: en torno a 2,5-3 GB para el archivo de aproximadamente 1,9 GB más la caché KV y el overhead del runtime. El valor exacto no está publicado.
- GPU recomendadas: cualquier GPU con 4 GB o más de VRAM puede ejecutar cómodamente el Q4_K_M; en CPU moderna también es viable con llama.cpp. No se publican latencias ni throughput concretos.
- Cabe en GPU de consumo: sí, en tarjetas tipo RTX 3060 6 GB, RTX 4060, GTX 1660 y superiores, así como en equipos con gráfica integrada y memoria unificada con al menos 4-6 GB disponibles.
- Opciones de despliegue: Ollama (`ollama run ambitionmagician/drbrentallenjensen-marine-biology`), llama.cpp o cualquier runtime compatible con GGUF; los tags del Hub indican `endpoints_compatible`.
- Latencia y throughput estimados: no disponibles. No se publican mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ambitionmagician/drbrentallenjensen-marine-biology` | 3.075.098.624 (base SmolLM3-3B) | No disponible | +0,7355 F1 medio en examen propio del autor | Apache-2.0 | GGUF en HF y Ollama |
| `HuggingFaceTB/SmolLM3-3B` | ~3.000 millones | No disponible en la información disponible | Referencia del cálculo de delta del autor | Apache-2.0 | Pesos base en HF |
| Otros especialistas compactos en GGUF de dominio científico | No disponible | No disponible | No disponible | No disponible | No disponible |

El modelo base SmolLM3-3B es la referencia directa a efectos comparativos, ya que el especialista parte de él y el autor reporta una mejora de F1 en su examen propio. No se dispone de información sobre alternativas especializadas comparables en el segmento de 3.000 millones de parámetros en GGUF.

## Limitaciones y advertencias

- Sesgos: no se documentan sesgos específicos; al proceder de un modelo base generalista, hereda los sesgos propios de SmolLM3-3B.
- Riesgo de alucinación: el propio autor advierte de que "puede ser fluido y estar equivocado" ("It can be fluent and wrong") y recomienda verificar cualquier dato relevante con fuentes primarias. El modelo no es una fuente autorizada.
- Contexto e idioma: no se informa de la longitud de contexto; el modelo está entrenado y orientado únicamente a inglés, por lo que no debe esperarse calidad en castellano.
- Scope: es un modelo de demostración pequeño, centrado en biología marina divulgativa y educativa; no sustituye el juicio profesional licenciado, la normativa vigente ni los procedimientos de campo.
- Licencia: Apache-2.0, que permite uso comercial, modificación y redistribución con atribución y conservación del aviso de licencia. Aun así, la condición de demo del autor y el aviso sobre su fiabilidad limitan los usos de producción.
- En producción, cualquier respuesta con implicaciones sanitarias, legales, medioambientales o de gestión pesquera debe pasar por revisión humana.
- La información disponible no incluye detalles de la arquitectura interna ni de la ventana de contexto, lo que impide dimensionar con precisión casos de uso con documentos largos.

## Enlaces

- Hugging Face: https://huggingface.co/ambitionmagician/drbrentallenjensen-marine-biology
- Ollama: https://ollama.com/ambitionmagician/drbrentallenjensen-marine-biology
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM3-3B
