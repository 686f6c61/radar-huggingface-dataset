# Janass1998/DualChain-LexFaith-Continuation

## Resumen

DualChain-LexFaith-Continuation es un repositorio de investigacion publicado por el usuario Janass1998 en Hugging Face, orientado a la prediccion de sentencias judiciales (legal judgment prediction) sobre el conjunto de datos LexGLUE ECtHR-A del Tribunal Europeo de Derechos Humanos. El modelo combina un codificador Legal-BERT compartido con dos vias de representacion a nivel de documento (contexto global y evidencia aprendida) que se fusionan mediante una compuerta escalar dependiente del caso, antes de dos cabezas de prediccion: una binaria (violacion si/no) y otra multietiqueta sobre diez articulos.

El trabajo se presenta explicitamente como un archivo de investigacion y evaluacion reproducible, con cinco configuraciones experimentales y tres semillas (42, 123, 2026) sobre un test oficial de 1.000 casos. La contribucion declarada no es la superioridad del modelo, sino el analisis controlado de contexto, pooling de evidencia y fusion: en los resultados publicados, la configuracion propuesta (E3) no supera de forma consistente a las lineas base.

El repositorio ocupa 58,7 GB, lo que sugiere que contiene no solo pesos del modelo sino tambien artefactos de evaluacion, figuras y manuscritos. Es relevante ahora como ejemplo de practica reproducible en NLP juridico, pero no como herramienta lista para produccion ni como asesoramiento legal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer jerarquico con Legal-BERT compartido y dos vias de representacion (contexto y evidencia) fusionadas con compuerta adaptativa |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventanas de 512 tokens con solapamiento de 50 tokens; maximo 12 ventanas retenidas por caso |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | other (licencia no estandar; consultar terminos del repositorio) |
| Formato de pesos | No disponible |

## Arquitectura y entrenamiento

El modelo parte de `nlpaueb/legal-bert-base-uncased` como codificador compartido y procesa cada caso en ventanas solapadas de 512 tokens con 50 tokens de contenido compartido, reteniendo como maximo las 12 primeras ventanas. La via de contexto combina los vectores `[CLS]` de cada ventana mediante atencion aditiva aprendida para obtener un vector de documento C. La via de evidencia calcula puntuaciones de relevancia a nivel de token y pesos de ventana para construir un vector de evidencia E sin necesidad de racionales anotados por humanos. Una compuerta escalar `g = sigmoid(W[C;E] + b)` produce la representacion final `F = gC + (1-g)E`.

Sobre esa representacion se aplican dos cabezas: una binaria de violacion y otra multietiqueta para diez articulos (2, 3, 5, 6, 8, 9, 10, 11, 14 y Protocolo 1 Articulo 1). La funcion de perdida combina clasificacion binaria, clasificacion de articulos, consistencia entre evidencia y prediccion y una penalizacion de esparsidad suave. Las dos cabezas no estan restringidas a coherencia logica entre si. El entrenamiento usa los splits oficiales de LexGLUE ECtHR-A: 9.000 casos de entrenamiento, 1.000 de validacion y 1.000 de test. No se especifica el presupuesto de entrenamiento ni la composicion detallada del dataset mas alla de los splits oficiales.

## Capacidades

- Clasificacion binaria de violacion de derechos humanos sobre documentos juridicos largos en ingles.
- Clasificacion multietiqueta de diez articulos concretos del Convenio Europeo de Derechos Humanos.
- Procesamiento de documentos largos mediante segmentacion en ventanas con solapamiento y agregacion jerarquica.
- Calculo de puntuaciones de relevancia de tokens y ventanas como evidencia aprendida (sin anotaciones humanas).
- Fusion adaptativa de contexto y evidencia con una compuerta dependiente del caso.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no; solo ingles.
- Generacion de texto libre: no es un modelo generativo, es un clasificador de documentos.

## Casos de uso

- Analisis experimental de fusion de contexto y evidencia: el modelo permite comparar configuraciones (contexto solo, evidencia solo, fusion fija, fusion aprendida) sobre el mismo split y backbone, util para investigacion metodologica en NLP juridico.
- Reproduccion de resultados publicados: el repositorio incluye artefactos de evaluacion oficial, CSV agregados y figuras, lo que facilita replicar los experimentos de las tres semillas.
- Estudio de prediccion de articulos en sentencias del TEDH: sirve como banco de pruebas para evaluar enfoques jerarquicos sobre casos largos con hasta 12 ventanas de 512 tokens.
- Investigacion sobre interpretabilidad de compuertas: permite analizar si los pesos de la compuerta alteran predicciones individuales, aunque el autor advierte que no deben interpretarse como atribuciones causales.
- Docencia y evaluacion metodologica: util como ejemplo de evaluacion controlada con multiples semillas y metricas balanceadas en clases desbalanceadas.
- Analisis de sesgos en prediccion juridica: el split tiene aproximadamente un 84,7 % de casos positivos, lo que permite estudiar el impacto de la precision binaria frente a la precision balanceada.
- Filtrado preliminar de casos en estudios academicos sobre jurisprudencia del TEDH, siempre con supervision humana y sin uso como asesoramiento legal.

## Benchmarks y rendimiento

Resultados publicados en el test oficial de 1.000 casos, en porcentaje, media ± desviacion estandar muestral sobre tres semillas (42, 123, 2026). El autor indica que son resultados descriptivos y no afirmaciones de significancia estadistica.

| Configuracion | Precision binaria | Precision binaria balanceada | Exactitud de coincidencia de articulos |
|---|---:|---:|---:|
| E1 - Contexto | 85,33 ± 0,35 | 66,71 ± 1,73 | 59,17 ± 0,91 |
| E2 - Evidencia | 85,60 ± 0,50 | 66,33 ± 1,44 | 58,67 ± 0,25 |
| E3 - DualChain-LexFaith | 85,17 ± 0,67 | 62,59 (media) | 58,63 ± 0,55 |
| E4 - Fusion fija | 85,53 ± 0,47 | Ver CSV agregado | 58,23 ± 0,93 |
| E5 - Pooling uniforme | 85,67 ± 0,55 | Ver CSV agregado | 58,77 ± 0,81 |

La configuracion propuesta (E3) no supera de forma consistente a las lineas base. La coincidencia exacta de articulos exige acertar las diez etiquetas para un caso. La clase binaria esta muy desbalanceada (aproximadamente 84,7 % de casos positivos), por lo que la precision binaria aislada puede ser enganosa.

## Requisitos de hardware

- VRAM para inferencia: no disponible de forma especifica; el backbone Legal-BERT base opera con ventanas de 512 tokens y hasta 12 ventanas por caso, lo que implica lotes de hasta 12 secuencias por documento.
- GPU recomendadas: no disponibles; por el tamano del backbone (BERT base) cabe en GPUs de consumo como RTX 3090 o RTX 4090 en inferencia con ventanas individuales.
- Cabe en GPU de consumo: si, previsiblemente, para inferencia con una ventana a la vez; no hay datos oficiales de memoria.
- Opciones de despliegue: no disponible; el repositorio es un archivo de investigacion, no una integracion de servido.
- Latencia y throughput: no disponibles.
- Nota: el repositorio completo ocupa 58,7 GB, pero ese tamano incluye artefactos de evaluacion, figuras y manuscritos, no solo pesos del modelo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DualChain-LexFaith-Continuation | No disponible | 12 ventanas de 512 tokens | ECtHR-A binaria y multietiqueta | other | Hugging Face, 0 descargas |
| Legal-BERT base (`nlpaueb/legal-bert-base-uncased`) | No disponible en la informacion | 512 tokens | Codificador juridico general | No disponible en la informacion | Hugging Face |
| Lineas base E1/E2/E4/E5 del mismo estudio | No disponible | Igual que E3 | Igual que E3 | other | Incluidas en el mismo repositorio |

No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El propio autor declara que es un modelo de investigacion y un archivo de evaluacion, no una herramienta de asesoramiento legal.
- Los pesos de evidencia se aprenden a partir de etiquetas de resultado, no son explicaciones validadas del razonamiento judicial.
- La compuerta adaptativa no establece mejoras consistentes sobre las lineas base; los coeficientes no deben interpretarse como atribuciones causales ni como racionales juridicamente validos.
- Los casos largos pueden truncarse al retener como maximo 12 ventanas de 512 tokens.
- Solo soporta ingles.
- La licencia es "other" y no se detallan los terminos; es necesario revisar el repositorio antes de cualquier uso comercial.
- La clase binaria esta muy desbalanceada (aproximadamente 84,7 % positivos), lo que infla la precision binaria; deben consultarse precision balanceada, sensibilidad y especificidad.
- Las dos cabezas de prediccion no estan restringidas a coherencia logica, por lo que pueden producir predicciones contradictorias entre la salida binaria y las etiquetas de articulo.
- El repositorio tiene 0 descargas y 0 likes, sin senales de validacion por parte de la comunidad.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero si existe riesgo de clasificaciones erroneas sin calibracion documentada.
- La reproducibilidad depende de artefactos almacenados en revisiones Git concretas (`official-test-v1`), no necesariamente en la rama `main`.

## Enlaces

- Hugging Face: https://huggingface.co/Janass1998/DualChain-LexFaith-Continuation
- Suplemento del manuscrito (ruta en el repositorio): `journal_analysis/official_test_v1/paper3_accuracy_manuscript_v1/`
- Artefactos de evaluacion oficial (ruta en el repositorio): `final_evaluation/official_test_v1/`
- Backbone: `nlpaueb/legal-bert-base-uncased` (Hugging Face)
- Dataset: LexGLUE ECtHR-A (splits oficiales de 9.000 / 1.000 / 1.000 casos)
