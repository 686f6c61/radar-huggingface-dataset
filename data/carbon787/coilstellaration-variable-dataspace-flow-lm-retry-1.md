# Carbon787/coilstellaration-variable-dataspace-flow-lm-retry-1

## Resumen

El modelo `Carbon787/coilstellaration-variable-dataspace-flow-lm-retry-1` es un modelo generativo de tipo flow matching condicional, publicado por el usuario Carbon787, que genera directamente los coeficientes de Fourier y las corrientes relativas de una bobina (coil) para un número variable de bobinas únicas en el contexto del diseño de stellarators. El modelo parte del modelo base `a-hernandez/coilstellaration-net-lm` y se distribuye en formato ONNX bajo licencia MIT.

El modelo resuelve un problema de diseño inverso en el ámbito de la fusión nuclear: dado un contorno de plasma, cuatro requisitos de diseño, la periodicidad del campo y el número de bobinas, genera los coeficientes cartesianos de Fourier y las corrientes de cada bobina. El estado contiene hasta ocho bobinas, con 39 coeficientes de Fourier cartesianos y una corriente por bobina, y el modelo enmascara las posiciones no utilizadas durante el entrenamiento y el muestreo.

La relevancia de este modelo radica en su enfoque de flow matching condicional en el espacio de datos, combinado con un mecanismo de reintento mediante Levenberg–Marquardt y una implementación específica de topología conocida como LM (language model, en este contexto una implementación adaptada del modelo base). El campo de velocidad se entrenó sobre 145.164 ejemplos de entrenamiento de forma variable, y el checkpoint EMA en la actualización 50.000 se seleccionó por el error de velocidad enmascarado sobre 6.116 ejemplos reservados por contorno.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Flow matching condicional en espacio de datos con implementación LM específica de topología |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

El modelo emplea un flow matching condicional en el espacio de datos que genera directamente los coeficientes de Fourier y las corrientes relativas para el número solicitado de bobinas únicas. Las entradas son el contorno del plasma, cuatro requisitos de diseño, la periodicidad del campo y el número de bobinas. El estado contiene hasta ocho bobinas, cada una con 39 coeficientes de Fourier cartesianos y una corriente, y el modelo enmascara las posiciones no utilizadas tanto en entrenamiento como en muestreo. Tanto la pista de forma fija como la de forma variable utilizan el mismo grafo.

El campo de velocidad se entrenó sobre 145.164 ejemplos de entrenamiento de forma variable. El checkpoint EMA en la actualización 50.000 se seleccionó por el error de velocidad enmascarado sobre 6.116 ejemplos reservados por contorno. No se utilizaron diseños ni puntuaciones de evaluación oficiales para entrenar el modelo ni para seleccionar sus parámetros. Los límites del LM se seleccionaron usando mediciones de tiempo del grafo completo sobre 131 casos de entrenamiento reservados y estadísticas de tiempo de ejecución publicadas de una ejecución previa del evaluador. La implementación LM específica de topología y las comprobaciones físicas del contorno están adaptadas del modelo CoilStellaration Net-LM, bajo licencia MIT.

El proceso de muestreo utiliza dos extracciones gaussianas fijas independientes (PCG64 semilla 61704), cada una con 16 pasos de Euler. El primer diseño se refina con un máximo de 8 iteraciones de Levenberg–Marquardt. Si su ratio de peor restricción estimado supera uno, se realiza una segunda extracción con hasta 4 iteraciones. En el reintento, se devuelve el punto final con el menor ratio de peor restricción estimado; en caso de empate, se conserva el primer punto final.

## Capacidades

- Generación de coeficientes de Fourier cartesianos y corrientes relativas para bobinas de stellarators.
- Manejo de número variable de bobinas únicas (hasta ocho) mediante enmascaramiento de posiciones.
- Condicionamiento sobre contorno de plasma, cuatro requisitos de diseño, periodicidad del campo y número de bobinas.
- Refinamiento de diseños mediante Levenberg–Marquardt con reintento condicional basado en el ratio de peor restricción estimado.
- Generación de diseños con forma fija y forma variable usando el mismo grafo.
- No se dispone de información sobre soporte de tool calling, agentes, capacidades multilingües ni modos de razonamiento especiales.

## Casos de uso

- Diseño inverso de bobinas para stellarators: el modelo genera directamente los coeficientes de Fourier y las corrientes de las bobinas a partir de un contorno de plasma y requisitos de diseño, lo que permite explorar configuraciones de bobinas de forma rápida frente a métodos de optimización iterativos.
- Exploración de configuraciones con número variable de bobinas: gracias al enmascaramiento de posiciones, el modelo puede generar diseños con distinto número de bobinas únicas sin reentrenar, lo que facilita el estudio de compromisos entre complejidad de bobinas y calidad del campo.
- Refinamiento de diseños candidatos: el mecanismo de Levenberg–Marquardt con reintento permite refinar el primer diseño generado y, si el ratio de peor restricción estimado supera uno, probar una segunda extracción, lo que mejora la probabilidad de obtener diseños factibles.
- Integración en pipelines de evaluación de física de plasma: el modelo se puede usar como generador de candidatos que luego se evalúan con herramientas como DESC, tal como se hizo en la evaluación independiente sobre 51 casos del lado de entrenamiento.
- Investigación en flow matching aplicado a dominios científicos: el modelo sirve como referencia para estudiar flow matching condicional en espacios de datos con restricciones físicas y enmascaramiento de variables.
- Prototipado rápido de requisitos de diseño: al condicionar sobre cuatro requisitos de diseño y la periodicidad del campo, el modelo permite generar rápidamente diseños que cumplan distintos conjuntos de requisitos, útil en fases tempranas de exploración.

## Benchmarks y rendimiento

La información proporcionada indica que la evaluación independiente con DESC sobre 51 casos separados del lado de entrenamiento dio 5 aprobaciones estrictas en el primer arranque y 6 aprobaciones estrictas finales. La evaluación oficial es separada y no se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

| Metrica | Resultado |
|---|---|
| Evaluacion independiente DESC (51 casos) | 5 aprobaciones estrictas en primer arranque, 6 aprobaciones estrictas finales |
| Benchmarks estandar (MMLU, HumanEval, GSM8K) | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: el modelo se distribuye en formato ONNX, por lo que puede ejecutarse con runtimes de ONNX (ONNX Runtime, entre otros). No se dispone de información sobre soporte en vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible. La model card menciona que los límites del LM se seleccionaron usando mediciones de tiempo del grafo completo sobre 131 casos de entrenamiento reservados y estadísticas de tiempo de ejecución publicadas de una ejecución previa del evaluador, pero no se proporcionan cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Carbon787/coilstellaration-variable-dataspace-flow-lm-retry-1 | no disponible | no disponible | 6 aprobaciones estrictas finales en 51 casos (DESC) | MIT | ONNX en Hugging Face |
| a-hernandez/coilstellaration-net-lm | no disponible | no disponible | no disponible | MIT (según la model card) | Hugging Face |
| Otros modelos de la familia CoilStellaration | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información suficiente para comparar parámetros, contexto o rendimiento con alternativas de la misma categoría.

## Limitaciones y advertencias

- El modelo está especializado en un dominio muy concreto (diseño de bobinas para stellarators) y no es un modelo de propósito general.
- No se dispone de información sobre sesgos conocidos, riesgo de alucinación en el sentido habitual de los modelos de lenguaje, ni limitaciones de idioma.
- La evaluación independiente con DESC se realizó sobre 51 casos del lado de entrenamiento, no sobre el conjunto de evaluación oficial; los resultados de la evaluación oficial son separados y no se han publicado en la información disponible.
- El mecanismo de reintento devuelve el punto final con el menor ratio de peor restricción estimado, pero no garantiza que el diseño cumpla todas las restricciones físicas.
- La licencia MIT permite uso comercial, pero se debe conservar el aviso de copyright y la atribución correspondiente; además, la implementación LM y las comprobaciones físicas están adaptadas de CoilStellaration Net-LM, también bajo licencia MIT.
- El tamaño del repositorio es de 0.0 GB según la información disponible, lo que puede indicar que los pesos no están incluidos o que la información está incompleta.
- No se dispone de información sobre cuantizaciones, latencia o requisitos de hardware, lo que dificulta la planificación de despliegue en producción.

## Enlaces

- Hugging Face: https://huggingface.co/Carbon787/coilstellaration-variable-dataspace-flow-lm-retry-1
- Modelo base: https://huggingface.co/a-hernandez/coilstellaration-net-lm
- Repositorio del modelo base (referencia de implementación LM): https://huggingface.co/a-hernandez/coilstellaration-net-lm/tree/f731426d0018617d100332691b1054d390c74c20
- Dataset: https://huggingface.co/datasets/proxima-fusion/coilstellaration
