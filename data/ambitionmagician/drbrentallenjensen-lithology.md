# ambitionmagician/drbrentallenjensen-lithology

## Resumen
El modelo drbrentallenjensen-lithology es un asistente especializado en litología publicado por ambitionmagician con la autoría de Brent Allen Jensen (Radical Blueprinting Research). Se distribuye como cuantización GGUF Q4_K_M de un adaptador especializado fusionado en el modelo base SmolLM3-3B, por lo que su arquitectura y capacidades generales heredan del transformer de 3.075 millones de parámetros de SmolLM3.

El objetivo es servir como apoyo de estudio y referencia de campo para la identificación de rocas: descripción de muestras, clasificación de rocas ígneas, sedimentarias y metamórficas, ensamblajes minerales e interpretación de texturas. En el catálogo de Tensorics aparece como un modelo pequeño, offline, con licencia Apache-2.0 y una ventana de contexto publicada de 16.384 tokens, destinado a equipos modestos.

En su ficha aparece como alternativa cómoda para consultas técnicas puntuales en geología, con una única especialización declarada (litología) y no como sustituto de juicio profesional. En la ficha de catalogación transmitida la puntuación de este modelo es de 48/100.

## Especificaciones técnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (SmolLM3-3B, del bloque transformers) |
| Parametros totales | 3.075.098.624 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 16.384 tokens |
| Tipos de cuantizacion | GGUF Q4_K_M (aproximadamente 1,9 GB) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (apto para llama.cpp, Ollama y endpoints compatibles) |

## Arquitectura y entrenamiento
Se trata de un transformer denso de 3.075 millones de parámetros derivado de SmolLM3-3B, con un adaptador de especialización en litología fusionado en los pesos del modelo base. La distribución final es una cuantización GGUF Q4_K_M de aproximadamente 1,9 GB, pensada para ejecutarse localmente en un PC típico sin servicios en la nube.

No se detallan en la model card los volúmenes de datos de entrenamiento, la composición del dataset, ni si se emplearon técnicas como RLHF/DPO. El Autor publica una única métrica: un incremento de +0,6514 de F1 medio sobre el base en un "examen de litología" retenido de su propio conjunto, generado con plantillas y ejercicios in-distribution. En el catálogo de Tensorics aparece además la métrica de `score` guardrail de 0,06 en las pruebas de seguridad.

## Capacidades
- Generación de texto en inglés fluido, orientada a consultas técnicas de litología.
- Explicación de conceptos: tipos de roca, texturas, ensamblajes minerales y ambiente de formación.
- Comparación y clasificación de muestras descritas en lenguaje natural.
- Apoyo a estudio: explicaciones simples, ejemplos resueltos y preguntas tipo examen.
- Recomendación de preguntas para plantear a un especialista real.
- Ejecución totalmente offline, apta para trabajo de campo sin conexión.
- No se declara soporte específico de tool calling, agentes, visión o audio.

## Casos de uso
- Apoyo de estudio en campo para estudiantes de geología: describir una muestra y pedir clasificación preliminar y justificación de la textura; el modelo opera sin conexión en un portátil modesto.
- Preparación de exámenes y repaso: generar preguntas tipo test o ejercicios guiados a partir de anotaciones de clase, sirviéndose de sus 16.384 tokens de contexto.
- Diccionario técnico de bolsillo: consultas rápidas sobre minerales, asociaciones petrogenéticas o terminología litológica durante una salida de campo.
- Borrador de fichas de muestra: redactar descripciones normalizadas a partir de notas escritas, que el estudiante revisará antes de incorporarlas a su cuaderno.
- Apoyo a laboratorios docentes de petrología: revisar listas de minerales o problemas de clasificación con explicación de razonamiento paso a paso.
- Generación de preguntas para especialistas: preparar cuestionarios para consultar a un geólogo profesional antes de una visita de campo.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible. La única métrica declarada por el autor es:

| Metrica | Resultado | Nota |
|---|---|---|
| F1 medio sobre base (examen propio de Litología) | +0,6514 | Conjunto retenido del autor, plantillas in-distribution |

## Requisitos de hardware
- Tamaño de la distribución: aproximadamente 1,9 GB en cuantización GGUF Q4_K_M.
- VRAM estimada para inferencia: alrededor de 2-3 GB en Q4_K_M, más margen para la ventana de contexto; no se publican cifras de throughput ni latencia.
- GPU recomendadas: no hay domicilio oficial de los autores; por tamaño, GPUs de gama de consumo con 4 GB o más de VRAM (por ejemplo GTX 1650 4 GB, RTX 3050 8 GB, RTX 4060, RTX 4090) pueden ejecutarlo con holgura.
- Cabe en GPU de consumo. También en CPU con llama.cpp y RAM de aproximadamente 4 GB.
- Opciones de despliegue: llama.cpp, Ollama (`ollama run ambitionmagician/drbrentallenjensen-lithology`), endpoints compatibles con la API generativa.
- No se han publicado datos de latencia ni throughput.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| drbrentallenjensen-lithology | 3,075 B (denso) | 16.384 | Apache-2.0 | GGUF en Ollama y Hugging Face |
| HuggingFaceTB/SmolLM3-3B (base) | 3,075 B (denso) | 16.384 (según base) | Apache-2.0 | Modelo base original en Hugging Face |
| Gemma 2 2B | 2,6 B (denso) | 8.192 | Gemma Terms | Ampliamente disponible |
| Llama 3.2 3B | 3,2 B (denso) | 128.000 | Llama Community | Ampliamente disponible |

Además, su especialización es mucho más estrecha que la de los modelos generalistas citados.

## Limitaciones y advertencias
- Es un modelo pequeño: el propio autor advierte que "puede ser fluido y equivocado", por lo que no debe usarse para decisiones críticas.
- Sesgos: no se han documentado sesgos específicos; el modelo está entrenado en un dominio muy estrecho y solo en inglés, por lo que no se recomienda su uso fuera de geología litológica.
- Riesgo de alucinación relevante en terminología, nombres minerales, clasificaciones y referencias; el autor recomienda verificar los aspectos importantes con fuentes primarias.
- La puntuación de +0,6514 de F1 procede de un conjunto propio con ejercicios plantillados in-distribution; no garantiza generalización a campo real.
- Licencia Apache-2.0 permite uso comercial, pero no se documenta procedimiento de pruebas de seguridad en la ficha.
- La model card incluye enlaces y datos de soporte económico (Bitcoin, Ethereum, Gumroad) que conviene evaluar con cautela antes de utilizarlos.
- No hay soporte anunciado de tool calling, visión, audio ni razonamiento multi-paso con herramientas.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/ambitionmagician/drbrentallenjensen-lithology
- Demo en Ollama: https://ollama.com/ambitionmagician/drbrentallenjensen-lithology
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM3-3B
- Kit Pro del autor (Gumroad): https://drbrentallenjensen.gumroad.com/l/hmffjr
- No se han encontrado papers, repositorios ni demos adicionales en la información disponible.
