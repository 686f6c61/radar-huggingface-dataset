# ambitionmagician/drbrentallenjensen-geostatistics

## Resumen

Geostatistics Specialist (Demo) es una cuantización GGUF Q4_K_M de SmolLM3-3B a la que se ha fusionado un adaptador especializado en geoestadística, orientado a consultas en lenguaje natural sobre estadística espacial aplicada a datos terrestres. Lo publica el usuario de Hugging Face ambitionmagician, y la model card lo atribuye al investigador independiente Dr. Brent Allen Jensen (Radical Blueprinting Research). El objetivo declarado es ofrecer un asistente offline de estudio y referencia para tareas como diseñar campañas de muestreo, interpretar variogramas o explicar la incertidumbre en una estimación de recursos.

El modelo deriva de HuggingFaceTB/SmolLM3-3B, con 3.075.098.624 parámetros en los metadatos del Hub, y se distribuye como un único archivo GGUF de aproximadamente 1,9 GB (repo de 1,9 GB) ejecutable en llama.cpp y Ollama. La model card lo posiciona explícitamente como una demo gratuita de un kit "Pro" de pago no publicado en este repositorio, y advierte de que es un modelo pequeño que "puede ser fluido y estar equivocado".

Su relevancia es acotada pero concreta: es un ejemplo de especialización mediante adaptador fusionado sobre un modelo base abierto de 3B, con licencia Apache-2.0 y ejecución local sin nube ni cuenta, lo que permite su uso en campo o en entornos sin conectividad.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible en la información proporcionada (modelo base: HuggingFaceTB/SmolLM3-3B; cuantización GGUF de un adaptador fusionado) |
| Parámetros totales | 3.075.098.624 (metadatos del Hub) |
| Parámetros activos | No aplica / no disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | GGUF Q4_K_M |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (librería gguf; compatible con llama.cpp y Ollama) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base ni la del adaptador. Lo que sí se declara es el procedimiento: se parte de HuggingFaceTB.SmolLM3-3B, se fusiona un adaptador especializado en geoestadística ("Geostatistics specialist adapter merged in") y el resultado se cuantiza a GGUF Q4_K_M. No se especifican el número de tokens de entrenamiento, la composición del dataset del adaptador, ni si hubo etapas de RLHF, DPO o ajuste por preferencias.

El único dato cuantitativo de entrenamiento/evaluación aportado por el autor es un "sealed exam receipt": un delta de +0,4778 de F1 medio por conjunto de tokens (mean token-set F1) sobre el modelo base en un examen de geoestadística mantenido aparte. La propia model card matiza que se trata de ejercicios con plantilla dentro de la distribución ("templated in-distribution drills") y que una puntuación en ese tipo de prueba no constituye una garantía de rendimiento en campo.

## Capacidades

- Generación de texto conversacional en inglés, con etiqueta `conversational` y pipeline `text-generation`.
- Respuestas centradas en estadística espacial para datos terrestres: interpretación de variogramas, diseño de muestreo, explicación de incertidumbre en estimaciones de recursos.
- Explicación de conceptos con distintos niveles de profundidad ("explicar de forma sencilla", "comparar dos opciones").
- Resolución guiada de ejemplos paso a paso ("worked example").
- Generación de preguntas tipo examen y modo de repaso/interrogación al usuario.
- Redacción de preguntas para consultar a un especialista humano.
- Ejecución totalmente offline en hardware de consumo, sin cuenta ni servicios en la nube.
- No se documentan capacidades de tool calling, function calling, agentes multi-paso, visión, audio, modo de razonamiento extendido ni etiquetas think.
- Capacidad multilingüe: no disponible; solo inglés según los metadatos.

## Casos de uso

- Diseño de campañas de muestreo: el modelo puede proponer y discutir ubicaciones candidatas de muestreo a partir de una descripción textual del dominio, sirviendo como interlocutor de apoyo antes de validar el plan con software geoestadístico y criterio profesional.
- Interpretación de variogramas: permite plantear preguntas en lenguaje natural sobre el significado de rango, pepita y meseta, o sobre el efecto de la anisotropía, como apoyo formativo para quien está aprendiendo a leerlos.
- Explicación de incertidumbre en estimaciones de recursos: útil para preparar explicaciones divulgativas o material docente sobre por qué una estimación lleva asociada una varianza o un intervalo.
- Estudio y preparación de exámenes: genera preguntas de repaso y resuelve ejercicios guiados sobre estadística espacial, aprovechando que la model card describe un modo de "quiz" previo a examen.
- Trabajo de campo sin conectividad: al ser un GGUF Q4_K_M de 1,9 GB ejecutable con Ollama o llama.cpp, puede llevarse en un portátil y consultarse en ubicaciones sin acceso a internet.
- Redacción de consultas para expertos: ayuda a formular preguntas bien estructuradas antes de contactar con un especialista o un servicio profesional, reduciendo idas y vueltas en la consulta.
- Apoyo a la docencia y material de formación interna: generación de explicaciones alternativas y comparaciones entre métodos (por ejemplo, distintos enfoques de interpolación) para equipos que se inician en geoestadística.

## Benchmarks y rendimiento

El único resultado publicado en la información disponible es la métrica del autor sobre su propio conjunto de evaluación:

| Evaluación | Modelo | Resultado |
|---|---|---|
| Examen de geoestadística mantenido aparte (ejercicios con plantilla, in-distribution), F1 medio por conjunto de tokens | Geostatistics Specialist (Demo) frente a SmolLM3-3B base | Delta +0,4778 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible. Tampoco se aportan métricas absolutas del modelo base ni del especializado, solo la diferencia.

## Requisitos de hardware

- Tamaño de pesos: archivo GGUF Q4_K_M de aproximadamente 1,9 GB, lo que sitúa el requisito de memoria en torno a 2-3 GB de VRAM/RAM en inferencia, dependiendo de la longitud de contexto efectiva (no disponible).
- Cabe en GPU de consumo: sí, por tamaño; cualquier GPU con 4 GB o más de VRAM debería poder cargarlo en Q4_K_M, aunque el fabricante no publica una lista de GPU verificadas.
- Ejecución en CPU: viable con llama.cpp u Ollama, al tratarse de un GGUF de 3B cuantizado a 4 bits.
- Opciones de despliegue: Ollama (`ollama run ambitionmagician/drbrentallenjensen-geostatistics`) y cualquier runner compatible con llama.cpp; los metadatos indican `endpoints_compatible`. No se mencionan vLLM ni TGI.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Geostatistics Specialist (Demo) | 3.075.098.624 | No disponible | Geoestadística (adaptador fusionado) | Apache-2.0 | GGUF en HF y Ollama |
| HuggingFaceTB/SmolLM3-3B (base) | 3B (según nombre del modelo base) | No disponible en la información proporcionada | Generalista | No disponible en la información proporcionada | HF |
| Otros especialistas de dominio sobre modelos de 3B | No disponible | No disponible | Variable | Variable | No disponible |

La comparación cuantitativa con alternativas de la misma categoría (especialistas de dominio de ~3B) no está disponible en la información proporcionada. El único contraste documentado es frente a su propio modelo base, con el delta de +0,4778 en F1 medio por conjunto de tokens descrito arriba.

## Limitaciones y advertencias

- El propio autor advierte de que es un modelo pequeño y que "puede ser fluido y estar equivocado": riesgo alto de alucinación en contenido técnico y normativo.
- La evaluación se hizo sobre ejercicios con plantilla dentro de la distribución; la model card indica explícitamente que esa puntuación no es una garantía de rendimiento en campo.
- No sustituye el juicio profesional licenciado, la normativa vigente ni los procedimientos de sitio; debe verificarse cualquier dato crítico contra fuentes primarias.
- Solo inglés: no hay soporte declarado de español ni de otros idiomas.
- Longitud de contexto no especificada, lo que impide asumir ventanas amplias para documentos largos o conversaciones extensas.
- Licencia Apache-2.0: permisiva para uso comercial, pero conviene revisar las condiciones del modelo base SmolLM3-3B, cuyos términos no se detallan en la información disponible.
- Es la demo gratuita de un kit "Pro" de pago del autor; no se documenta la existencia de pesos no cuantizados, de un adaptador separado ni de versiones con mayor contexto.
- Ausencia de datos de benchmarks estándar y de latencia/throughput verificables dificulta su evaluación comparativa en producción.
- Con 0 likes y 145 descargas en el momento de la consulta, la adopción y el escrutinio de la comunidad son muy limitados.

## Enlaces

- Hugging Face: https://huggingface.co/ambitionmagician/drbrentallenjensen-geostatistics
- Ollama: https://ollama.com/ambitionmagician/drbrentallenjensen-geostatistics
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM3-3B
