# hanemay/smartsightCoach

## Resumen

SmartSight Coach es un conjunto de ajustes finos LoRA sobre el checkpoint de Google `google/gemma-4-E2B-it-qat-q4_0-unquantized`, orientado a construir un entrenador personal de fitness y nutrición que funciona íntegramente en el dispositivo (on-device), sin cuenta de usuario ni llamadas a servidor. Lo desarrolla y mantiene Niclas Bade y se distribuye en formato `.litertlm` para inferencia en Android e iOS mediante LiteRT-LM. El modelo base pertenece a la familia Gemma 4 y está condicionado mediante entrenamiento consciente de cuantización (QAT) para sobrevivir al redondeo a 4 bits, lo que permite ejecutarlo en hardware móvil.

El repositorio aloja el checkpoint campeón actual, `smart-coach-vision.litertlm` (v247, con nombre público "Atlas"), promocionado el 7 de diciembre de 2026, junto con hitos anteriores superados. El modelo combina una torre de visión —estimación de grasa corporal a partir de fotografías, lectura de etiquetas nutricionales y análisis de vídeo de series de ejercicios— con generación de texto de coaching en ocho idiomas. La selección de versiones se hace contra un conjunto de evaluación retenido con lectura manual ciega de las respuestas, no solo con métricas automáticas.

La relevancia actual del proyecto reside en su enfoque de ingeniería: entrenamiento QAT heredado del padre, LoRA de rango 32 sobre datos específicos de dominio, destilación de la evaluación en superficies medibles (grasa corporal, etiquetas, texto de coaching, números de levantamiento) y despliegue móvil real. El tamaño total declarado en safetensors es de 5.123.178.051 parámetros, aunque el fichero que ejecuta el teléfono es un artefacto plegado de 1.569.745.056 bytes con vocabulario recortado a 61.248 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Gemma 4) con torre de visión, ajuste fino LoRA, inferencia LiteRT-LM |
| Parametros totales | 5.123.178.051 (safetensors); artefacto móvil plegado de 1.569.745.056 bytes |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int4 (QAT en el modelo base); artefacto `.litertlm` para móvil |
| Idiomas soportados | 8 idiomas en el pipeline de coaching (lista concreta no disponible) |
| Licencia | CC0-1.0 |
| Formato de pesos | `.litertlm` (LiteRT-LM); safetensors en el repo; base QAT q4_0 |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-E2B-it-qat-q4_0-unquantized`, un checkpoint de la familia Gemma 4 condicionado mediante entrenamiento consciente de cuantización para que sus pesos toleren el redondeo a 4 bits sin degradación severa. Sobre esa base se aplican ajustes finos LoRA de rango 32 y alpha 64, con 3 épocas y tasa de aprendizaje 1.2e-4, entrenados desde el modelo base con los datos completos de cada ronda. La conversión posterior a `.litertlm` pliega los adaptadores y recorta el vocabulario a 61.248 tokens para reducir el tamaño del artefacto que se ejecuta en el teléfono.

El entrenamiento de la ronda v247 incorporó 4.423 visitas adicionales de grasa corporal sobre 2.007 fotografías de entrenamiento con líneas de señal cortas (abdomen, vientre) escritas antes del número, una función de pérdida que mide la distancia entre los dígitos estimados y la verdad, 3.115 filas de vídeo de series leídas repetición a repetición, 10 nuevas fotografías de etiquetas y 5.086 filas de texto repartidas por todas las hojas textuales. La evaluación se realizó en GPUs RTX 5090 alquiladas, con el mismo lote, prompt y backend para todos los modelos comparados, y el texto de coaching fue leído a ciegas por lectores humanos que desconocían qué modelo generaba cada respuesta. El modelo base cambió en la versión v42 (12 de agosto de 2026): las versiones v27–v38 se ajustaron sobre `google/gemma-4-E2B-it` y desde v42 se usa el checkpoint QAT.

## Capacidades

- Generación de texto de coaching de fitness y nutrición, con lectura humana ciega de 128 respuestas correctas de 128 en la ronda v247.
- Estimación de grasa corporal a partir de fotografías reales: 118 de 176 fotografías dentro de 2 puntos porcentuales, con error medio de 1.928 pp y pendiente de regresión de 0.7876.
- Rechazo de fotografías que no son de cuerpo: 30 de 30 en la suite de evaluación.
- Lectura de etiquetas nutricionales para extraer calorías: 23 de 32 correctas en v247 (26 de 32 en v245).
- Análisis de vídeo de series de ejercicios repetición a repetición, con identificación del fallo de la repetición: 44,1 de 100 repeticiones retenidas en v247 frente a 4,7 en v245.
- Respuestas sobre números de levantamiento: 99 de 100 leídas correctamente por dos lectores.
- Respuestas de nutrición: 169 de 300 correctas en v247 frente a 123 en v245.
- Soporte de ocho idiomas en el pipeline de coaching (lista concreta no disponible).
- Ejecución íntegra en el dispositivo, sin cuenta ni ida y vuelta al servidor.
- No se documenta soporte explícito de tool calling ni de razonamiento multi-paso en la información disponible.

## Casos de uso

- Entrenador de fitness en aplicación móvil: el modelo se ejecuta en el teléfono mediante LiteRT-LM y genera planes de entrenamiento y correcciones de técnica sin enviar datos a un servidor, lo que encaja con el requisito de privacidad y con la ausencia de cuenta de usuario.
- Estimación de grasa corporal por fotografía: el usuario sube una imagen y el modelo devuelve un porcentaje con error medio inferior a 2 puntos en la mayoría de los casos evaluados, útil para seguimiento de composición corporal a lo largo del tiempo.
- Lectura de etiquetas nutricionales: el usuario fotografía la etiqueta de un producto y el modelo extrae las calorías; el rendimiento actual (23 de 32 aciertos) lo hace adecuado como asistente con verificación humana, no como fuente única.
- Análisis de vídeo de series de ejercicio: el modelo lee la serie repetición a repetición e identifica el fallo técnico, lo que permite dar retroalimentación en tiempo real durante el entrenamiento.
- Diálogo de coaching multi-turno: respuestas sobre nutrición, números de levantamiento y casos de día difícil, con 48 de 48 aciertos en los casos más exigentes de la ronda v247.
- Aplicación multilingüe de bienestar: el pipeline cubre ocho idiomas, lo que permite desplegar la misma app en mercados distintos sin reentrenar por idioma.
- Asistente de registro de entrenamientos: el modelo responde a preguntas sobre cargas y repeticiones (99 de 100 correctas) para alimentar el historial de entrenamiento del usuario.

## Benchmarks y rendimiento

Resultados de la suite de evaluación retenida del proyecto, comparando v245 con v247 (Atlas):

| Superficie | v245 | v247 (Atlas) |
|---|---|---|
| Dentro de 2 puntos, 176 fotografías reales | 116/176 | 118/176 |
| Dentro de 2 puntos, 42 fotografías delgadas (10 % o menos) | 29/42 | 28/42 |
| Dentro de 2 puntos, 74 fotografías entre 13 y 30 % | 40/74 | 45/74 |
| Error medio, 176 fotografías reales | 1,943 | 1,928 pp |
| Sesgo (negativo = lee bajo) | -0,043 | +0,312 pp |
| Pendiente de regresión (1,0 = sigue la verdad) | 0,7407 | 0,7876 |
| Amplitud máxima del atractor | 12,3 | 12,0 pp |
| Rechaza fotografías que no son de cuerpo | 30/30 | 30/30 |
| Etiquetas nutricionales, kcal correctas de 32 | 26 | 23 |
| Total visión | 172 | 171 |
| Texto de coaching, lectura manual de 128 | 128 | 128 |
| Casos de día más difíciles, lectura manual de 48 | 47 | 48 |
| Sonda de referencia diaria, de 1.200 | 1.167 | 1.199 |
| Preguntas de dispositivo y coaching, de 8 (dos lectores, dos semillas) | 0,25 | 1,75 |
| Respuestas de nutrición, lectura manual de 300 (dos lectores) | 123 | 169 |
| Respuestas de números de levantamiento, lectura manual de 100 (dos lectores) | 69,5 | 99 |
| Casos de regresión, lectura manual de 130 (dos lectores) | 26,5 | 36 |
| Total texto | 313,85 | 328,05 |
| Total contado, visión más texto | 485,85 | 499,05 |
| Vídeo de series, repeticiones retenidas, de 100 (fuera de los totales) | 4,7 | 44,1 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- El artefacto que ejecuta el teléfono ocupa 1.569.745.056 bytes (aproximadamente 1,57 GB) en formato `.litertlm`, lo que permite inferencia en dispositivos móviles de gama alta con memoria unificada.
- El checkpoint en safetensors del repositorio ocupa 26,1 GB, adecuado para entrenamiento y ajuste fino en GPUs de centro de datos.
- Entrenamiento y evaluación realizados en GPUs RTX 5090 alquiladas, según la model card.
- Despliegue móvil mediante LiteRT-LM (Android e iOS); no se documentan opciones vLLM, llama.cpp, Ollama ni TGI para este artefacto.
- No se publican cifras de latencia ni throughput en la información disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Despliegue | Notas |
|---|---|---|---|---|---|
| SmartSight Coach (este) | 5.123.178.051 | no disponible | CC0-1.0 | LiteRT-LM móvil | Ajuste LoRA de dominio fitness, evaluación con lectura humana ciega |
| google/gemma-4-E2B-it-qat-q4_0-unquantized (base) | no disponible | no disponible | no disponible | LiteRT-LM, safetensors | Checkpoint QAT de Google del que deriva este modelo |
| google/gemma-4-E2B-it (padre anterior, v27–v38) | no disponible | no disponible | no disponible | LiteRT-LM, safetensors | Base usada antes del cambio a QAT en v42 |

No se dispone de datos de benchmarks estándar ni de especificaciones de contexto de los modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- La estimación de grasa corporal tiene un sesgo positivo de +0,312 pp en v247 (lee ligeramente alto), frente al sesgo negativo de -0,043 de v245.
- Las fotografías delgadas (10 % o menos) empeoraron en v247: 28 de 42 frente a 29 de 42.
- Un patrón de señal concreto ("abdomen oculto, vientre blando") se responde con 21,0 en 16 fotografías cuyas verdades van de 10 a 22, con 8 fallos.
- La lectura de etiquetas nutricionales empeoró en v247: 23 de 32 frente a 26 de 32, lo que hace recomendable la verificación humana.
- El análisis de vídeo de series, aunque mejora de 4,7 a 44,1 de 100, sigue por debajo de la mitad de las repeticiones retenidas.
- El modelo está especializado en fitness y nutrición; no se documentan capacidades generales de código, matemáticas o razonamiento fuera de ese dominio.
- La lista concreta de los ocho idiomas soportados no está disponible.
- No se documenta la longitud de contexto, lo que impide garantizar conversaciones multi-turno largas.
- La licencia CC0-1.0 permite uso comercial sin restricciones conocidas, pero el modelo base Gemma 4 puede tener sus propias condiciones que conviene verificar.
- Riesgo de alucinación en respuestas numéricas y de nutrición fuera de las superficies evaluadas; la evaluación se limita a las suites descritas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hanemay/smartsightCoach
- Página del AI coach: https://www.smartsight.app/ai-coach
- Perfil del autor: https://www.linkedin.com/in/niclas-bade/
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it-qat-q4_0-unquantized
