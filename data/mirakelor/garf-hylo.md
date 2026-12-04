# Mirakelor/GARF-Hylo

## Resumen

GARF-Hylo es un modelo de reensamblaje 3D de fragmentos esqueleticos desarrollado por Mirakelor (con autoría de investigación asociada a Zetao Rong, Xinling Shi, Junlan You, Kailin Mo, Ziyi Wang y Pianpian Wei, de la Universidad de Fudan). El modelo estima las transformaciones rigidas de fragmentos oseos individuales para recuperar su configuracion espacial original, aplicado especificamente a craneos y mandibulas de gibon fragmentados. No es un modelo de lenguaje: es un modelo de vision por computador sobre nubes de puntos (point clouds) orientado a reconstruccion digital en arqueologia y antropologia biologica.

Tecnicamente, GARF-Hylo se construye mediante fine-tuning con LoRA sobre el framework preentrenado GARF (Generalizable 3D Reassembly Framework), que emplea flow matching en el grupo SE(3) para la estimacion de poses de fragmentos. La adaptacion de dominio entrena solo 7,58 millones de parametros con rango LoRA 128, lo que permite especializar el modelo en morfologia de gibon sin reentrenar el backbone completo.

Su relevancia radica en que automatiza una tarea tradicionalmente manual y lenta (el reensamblaje de especimenes fragmentados) y demuestra que la adaptacion eficiente de parametros mejora sustancialmente las metricas de reensamblaje frente al modelo base. El repositorio tiene un tamano de 0,1 GB y licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GARF (Generalizable 3D Reassembly Framework) con flow matching en SE(3), adaptado con LoRA |
| Parametros totales | no disponible (solo se declaran 7,58M parametros entrenables LoRA) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision 3D, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo linguistico) |
| Licencia | MIT |
| Formato de pesos | no disponible (repo de 0,1 GB; la model card no especifica formato) |

## Arquitectura y entrenamiento

GARF-Hylo parte del framework GARF, que aborda el reensamblaje 3D como un problema de estimacion de pose mediante flow matching en el grupo de transformaciones rigidas SE(3). El modelo predice las transformaciones rigidas de cada fragmento para reconstruir la configuracion original del especimen. La adaptacion se realiza con LoRA (rango 128, alpha 256, dropout 0,1), congelando el backbone preentrenado y entrenando unicamente 7,58M de parametros con AdamW (learning rate inicial 2e-4, batch efectivo 64, 100 epocas).

El dataset de entrenamiento se construyo a partir de mallas de superficie derivadas de CT obtenidas de MorphoSource: 111 individuos de gibon, 154 especimenes esqueleticos (76 craneos y 78 mandibulas), 1.517 escenas de fractura y 38.754 fragmentos, con entre 2 y 100 fragmentos por escena. Las fracturas se simularon con RigidFractureLab, basado en el Material Point Method (MPM). La particion se hizo a nivel de individuo: 1.013 escenas de entrenamiento, 247 de validacion y 257 de test.

## Capacidades

- Estimacion de transformaciones rigidas SE(3) de fragmentos oseos individuales para reensamblaje 3D.
- Reconstruccion digital de craneos y mandibulas de gibon fragmentados.
- Reensamblaje de escenas con entre 2 y 100 fragmentos.
- Robustez declarada frente a fragmentos faltantes y fragmentos extranos.
- Funcionamiento con estrategias de inicializacion estandar y de un solo paso (one-step initialization).
- No soporta tool calling, agentes, generacion de texto ni capacidades multilingues (no es un modelo linguistico).
- No dispone de modo thinking, vision 2D, audio ni otras capacidades multimodales declaradas.

## Casos de uso

- Reconstruccion digital de especimenes arqueologicos: el modelo estima la pose de cada fragmento de craneo o mandibula para recuperar la configuracion original, reduciendo el trabajo manual de reensamblaje en colecciones fragmentadas.
- Documentacion de colecciones antropologicas: integrado en flujos de digitalizacion 3D (escaneo CT, mallas de superficie) para generar reconstrucciones trazables de especimenes de gibon.
- Investigacion en morfologia comparada: permite reconstruir especimenes fragmentados para analisis morfometrico posterior sin manipulacion fisica de las piezas.
- Validacion de pipelines de fractura simulada: el modelo y su dataset (1.517 escenas generadas con RigidFractureLab/MPM) sirven como banco de pruebas para evaluar algoritmos de reensamblaje.
- Estudio de robustez en condiciones imperfectas: sus resultados frente a fragmentos faltantes y erosion superficial permiten analizar la viabilidad de reensamblaje automatico en escenarios reales degradados.
- Base para adaptacion a otros taxones: el esquema de fine-tuning LoRA (7,58M parametros entrenables) es reutilizable para especializar GARF en otras especies o tipos oseos con presupuesto computacional reducido.

## Benchmarks y rendimiento

La model card indica que GARF-Hylo supera al GARF preentrenado en validacion y test en las cinco metricas de evaluacion (Part Accuracy PA@0,01, Rotation RMSE, Translation RMSE, Chamfer Distance y Geodesic Rotation Error), tanto con inicializacion estandar como de un solo paso. Sin embargo, no se publican los valores numericos de dichas metricas en la informacion disponible.

| Metrica | GARF-Hylo | GARF preentrenado |
|---|---|---|
| Part Accuracy (PA@0,01) | mejora declarada, valor no disponible | valor no disponible |
| Rotation RMSE | mejora declarada, valor no disponible | valor no disponible |
| Translation RMSE | mejora declarada, valor no disponible | valor no disponible |
| Chamfer Distance | mejora declarada, valor no disponible | valor no disponible |
| Geodesic Rotation Error | mejora declarada, valor no disponible | valor no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; el modelo solo entrena 7,58M parametros LoRA, lo que sugiere un coste de adaptacion bajo, pero el tamano del backbone GARF no se especifica.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada; el repo ocupa 0,1 GB, pero el consumo de memoria en inferencia depende de la arquitectura GARF y del numero de fragmentos por escena (hasta 100).
- Opciones de despliegue: no disponible (no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI; al no ser un modelo linguistico, estas herramientas no aplican).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GARF-Hylo | no disponible (7,58M entrenables LoRA) | no aplica | Supera a GARF base en 5 metricas (sin valores) | MIT | Hugging Face |
| GARF (preentrenado) | no disponible | no aplica | Referencia base; GARF-Hylo lo supera | no disponible | no disponible en la informacion |
| Otros modelos de reensamblaje 3D | no disponible | no aplica | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para establecer una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Entrenado principalmente con fracturas simuladas (RigidFractureLab/MPM); su rendimiento en fragmentos arqueologicos reales requiere validacion adicional.
- La validacion en otros taxones distintos del gibon no esta confirmada; la adaptacion de dominio puede comprometer la generalizacion fuera del dominio de entrenamiento.
- La erosion superficial afecta de forma mas pronunciada al rendimiento que los fragmentos faltantes o extranos.
- No es un modelo de lenguaje: no genera texto, no soporta tool calling ni agentes, y no tiene capacidades multilingues.
- Riesgo de sesgo derivado del dataset: 111 individuos de gibon de MorphoSource, con morfologia y condiciones de fractura simuladas concretas.
- No se publican valores numericos de benchmarks ni detalles del formato de pesos, lo que dificulta la reproducibilidad directa.
- Licencia MIT: permite uso comercial, pero el modelo esta declarado para uso de investigacion; conviene verificar las condiciones de los datos de origen (MorphoSource) y del GARF base.

## Enlaces

- Hugging Face: https://huggingface.co/Mirakelor/GARF-Hylo
- Articulo asociado: "Generalizable flow-matching-based 3D reassembly of fragmented gibbon crania and mandibles: a computational framework for digital skeleton reconstruction" (Zetao Rong, Xinling Shi, Junlan You, Kailin Mo, Ziyi Wang, Pianpian Wei) — sin enlace directo en la informacion disponible.
- Contacto del autor de correspondencia: weipianpian@fudan.edu.cn
- MorphoSource (origen de las mallas CT): no disponible enlace directo en la informacion proporcionada.
- RigidFractureLab: no disponible enlace directo en la informacion proporcionada.
