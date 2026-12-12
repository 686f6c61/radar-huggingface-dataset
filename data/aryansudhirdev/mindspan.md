# AryanSudhirDev/Mindspan

## Resumen

Mindspan es un modelo estadístico de regresión tabular desarrollado por AryanSudhirDev en el marco del proyecto Cognitive Decline Trajectory. No es un modelo de lenguaje ni una red neuronal: se trata de dos modelos lineales ajustados en JSON que predicen la puntuación futura del Mini-Mental State Examination (MMSE), una prueba de cribado cognitivo con escala de 0 a 30. El modelo estima la puntuación uno a tres años hacia delante a partir de la puntuación actual, la edad, el sexo, los años de educación y el historial de pruebas previas.

La relevancia del proyecto es metodológica: explora si los datos longitudinales de evaluaciones cognitivas permiten pronosticar trayectorias futuras con modelos transparentes y reproducibles. En la validación cruzada de desarrollo sobre 694 adultos de 65 años o más, el modelo seleccionado redujo el error absoluto medio aproximadamente un 27 % respecto a la línea base de "mantener la última puntuación". El autor advierte explícitamente de que se trata de una evaluación de desarrollo sobre datos previamente evaluados y de que los modelos predicen en gran medida una puntuación alta típica, por lo que no establecen predicción individualizada de deterioro cognitivo ni utilidad clínica.

La versión V3 se publica como artefactos estadísticos pequeños (ficheros JSON), con un cargador en Python de biblioteca estándar, pruebas con entradas sintéticas y resultados agregados. El repositorio no incluye registros de participantes ni predicciones por persona, y no ofrece endpoint de inferencia alojado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo lineal aditivo serializado en JSON (regresión sobre features tabulares) |
| Parametros totales | no disponible (modelo estadístico, no red neuronal; coeficientes en JSON) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada tabular de 8 campos, no secuencial) |
| Tipos de cuantizacion | no disponible (no aplica; pesos en JSON de precisión nativa) |
| Idiomas soportados | en (inglés) |
| Licencia | GPL-2.0-or-later |
| Formato de pesos | JSON (`v3_final_S7.json`, `v3_final_AMAX.json`) + `config.json` |

## Arquitectura y entrenamiento

El modelo es un regresor lineal aditivo cuyos coeficientes se serializan en JSON. La entrada es un vector de ocho campos: `MMSE` (puntuación actual), `age`, `horizon_years`, `male` (codificación binaria del dataset), `educ_years`, `prior_tests`, `has_history` y `prior_mean_dev`. La educación se recorta al intervalo [10, 24] mediante una transformación guardada, y `prior_tests` se limita a 3. Los campos `prior_tests`, `has_history` y `prior_mean_dev` se exigen para reproducir el contrato de features original aunque sus coeficientes ajustados sean cero.

Existen dos variantes según la convención de puntuación de la prueba de atención: `v3_final_S7.json` (convención de sietes en serie) y `v3_final_AMAX.json` (atención = máximo entre sietes en serie y WORLD al revés). Los artefactos se ajustaron únicamente sobre la cohorte VCAP; los modelos comparativos V1/V2 entrenados con PAQUID no se incluyen. El estudio V3 evaluó un procedimiento de selección de modelo sobre 694 adultos de 65 años o más, con horizontes de uno a tres años, y registró aproximadamente un 27 % menos de error absoluto medio que la línea base de no cambio bajo ambas convenciones de puntuación evaluadas. No se documenta en la información disponible el número de tokens ni un pipeline de RLHF/DPO, al no tratarse de un modelo de lenguaje.

## Capacidades

- Predicción tabular de la puntuación MMSE futura a uno, dos o tres años.
- Salida con la puntuación recortada, el cambio predicho y los términos aditivos exactos del modelo.
- Soporte de dos convenciones de puntuación de atención (S7 y AMAX) seleccionables en el cargador.
- Inferencia por lotes: el fichero de entrada puede ser un objeto único o un array de objetos.
- Validación de entrada estricta: rechaza valores no finitos o faltantes en lugar de imputarlos; acepta edades de 65 a 120 y horizontes de 1 a 3 años.
- Verificación de hashes SHA-256 de configuración y modelos antes de cargar.
- Descarga HTTPS explícita con la biblioteca estándar de Python 3.10+, sin dependencias externas ni GPU.
- No dispone de tool calling, razonamiento multi-paso, capacidades multimodales ni generación de texto.

## Casos de uso

- Investigación metodológica en ciencias cognitivas: reproducir el procedimiento de selección de modelo y comparar el error frente a la línea base de no cambio en cohortes longitudinales con MMSE.
- Análisis de sensibilidad a convenciones de puntuación: ejecutar la misma entrada con las variantes S7 y AMAX para estudiar cuánto cambia el pronóstico según cómo se puntúe la prueba de atención.
- Docencia y formación en modelado estadístico transparente: usar los coeficientes JSON y los términos aditivos exactos para explicar un regresor lineal y sus límites en un contexto aplicado.
- Auditoría de reproducibilidad: el cargador verifica hashes y configuración, lo que permite comprobar que una inferencia se ejecutó con los artefactos originales sin modificar.
- Integración en pipelines de investigación como componente de referencia: sirve como baseline interpretable contra el que comparar modelos más complejos de trayectorias cognitivas.
- Pruebas de contrato de datos: validar esquemas de entrada tabulares (rangos de edad, horizontes, codificación de sexo y educación) antes de alimentar otros modelos del mismo proyecto.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible son los de la validación cruzada de desarrollo del estudio V3, expresados como reducción relativa del error respecto a la línea base de no cambio.

| Metrica | Resultado | Referencia |
|---|---|---|
| Reduccion del MAE vs. linea base de no cambio (convencion S7) | aprox. 27 % | Validacion cruzada de desarrollo, V3 |
| Reduccion del MAE vs. linea base de no cambio (convencion AMAX) | aprox. 27 % | Validacion cruzada de desarrollo, V3 |
| Tamano de la cohorte evaluada | 694 adultos de 65+ anos | Estudio V3 |
| Horizontes evaluados | 1 a 3 anos | Estudio V3 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, ya que no es un modelo de lenguaje.

## Requisitos de hardware

- VRAM: no requiere GPU; la inferencia es puramente CPU sobre coeficientes JSON.
- GPU recomendadas: ninguna; no aplica.
- Cabe en cualquier equipo consumer: el cargador usa solo la biblioteca estándar de Python 3.10+ y no necesita pip, token de Hugging Face ni deserialización ejecutable de modelos.
- Opciones de despliegue: ejecución directa con `python3 mindspan.py --input ejemplo.json --convention S7` o importación de `predict` desde Python; no hay soporte para vLLM, llama.cpp, Ollama ni TGI porque no es un modelo neuronal.
- Latencia y throughput: no disponibles de forma publicada; por la naturaleza del modelo (evaluación de una expresión aditiva sobre ocho campos) el coste por predicción es despreciable, pero no se documentan cifras medidas.

## Comparativa con modelos similares

| Modelo | Tipo | Entrada | Horizonte | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mindspan V3 (S7/AMAX) | Regresion lineal en JSON | 8 campos tabulares | 1-3 anos | GPL-2.0-or-later | Hugging Face, sin endpoint |
| Linea base de no cambio | Persistencia de la ultima puntuacion | Puntuacion MMSE actual | 1-3 anos | no aplica | Referencia interna del estudio |
| Modelos V1/V2 entrenados con PAQUID | Comparativos del proyecto | no disponible | no disponible | no disponible | No incluidos en el repositorio |

No se dispone en la información proporcionada de otros modelos públicos comparables de predicción de trayectorias MMSE con los que establecer una comparación cuantitativa; indíquese como no disponible.

## Limitaciones y advertencias

- Evidencia de desarrollo: los resultados proceden de pruebas sobre datos previamente evaluados y no establecen predicción individualizada de deterioro cognitivo, detección de Alzheimer ni utilidad clínica.
- Sesgo hacia puntuaciones altas: los modelos seleccionados predicen en gran medida una puntuación alta típica; las puntuaciones bajas quedan fuera del régimen de techo cercano que sostiene el resultado.
- Alcance poblacional restringido: validado en adultos de 65 años o más de la cohorte VCAP; la validación de entrada admite edades de 65 a 120 y horizontes de 1 a 3 años, pero eso no constituye evidencia para todo ese rango.
- Codificación de sexo binaria del dataset (`male`: 1 hombre, 0 mujer), que no representa de forma general la identidad de género.
- Dependencia de la convención de puntuación: los pronósticos cambian según se use S7 o AMAX, por lo que hay que declarar la convención empleada.
- Sin registros de participantes ni predicciones por persona publicadas; el autor advierte de no subir datos reales de participantes a repositorios públicos.
- Licencia GPL-2.0-or-later: impone obligaciones de copyleft si se redistribuye o modifica el código y los artefactos; revisar `NOTICE.md` para atribución y procedencia de datos.
- No hay endpoint de inferencia alojado; el despliegue requiere ejecución local y verificación de hashes.
- Riesgo de alucinación no aplica en el sentido habitual, pero sí de sobreinterpretación de las salidas como pronóstico clínico; el propio modelo devuelve advertencias de investigación junto al resultado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AryanSudhirDev/Mindspan
- Documentación de estadísticas de descargas de Hugging Face: https://huggingface.co/docs/hub/models-download-stats
- Repositorio completo (clonado Git): https://huggingface.co/AryanSudhirDev/Mindspan (incluye informes y `test_mindspan.py`)
- Licencia GPL-2.0: https://www.gnu.org/licenses/old-licenses/gpl-2.0.html
