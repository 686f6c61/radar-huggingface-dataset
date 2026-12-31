# braindecode/r2gstnn-replicated-faced

## Resumen

R2GSTNN (Replicated on FACED) es un checkpoint de replicación supervisada del modelo R2GSTNN, publicado por el proyecto braindecode dentro del marco de evaluación NeuralBench. Se trata de una red neuronal jerárquica espacio-temporal diseñada para la clasificación de emociones a partir de señales EEG, entrenada específicamente sobre el conjunto de datos FACED (variante Chen2023Large) en la tarea de reconocimiento emocional.

El modelo se entrenó desde cero, sin pesos preentrenados, con una ventana de 5,0 segundos a 200 Hz y división predefinida de entrenamiento, validación y prueba del estudio original. Cuenta con 4.192.940 parámetros totales y una licencia MIT. Su relevancia es metodológica más que práctica: sirve como línea base reproducible para comparar arquitecturas EEG bajo un protocolo estandarizado, y documenta explícitamente que los modelos entrenados desde cero sin pesos liberados suelen Rendir cerca del azar en configuraciones cross-subject.

El checkpoint publicado corresponde a la semilla 35, seleccionada como mejor resultado de una ejecución con tres semillas (33, 34 y 35). Los resultados obtenidos (accuracy de test de 0,1252) indican que el modelo no alcanza un rendimiento útil en esta configuración, lo que lo convierte en una referencia de transparencia experimental más que en una herramienta lista para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal jerárquica espacio-temporal (R2GSTNN) para EEG |
| Parametros totales | 4.192.940 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (ventana de entrada de 5,0 s a 200 Hz) |
| Tipos de cuantizacion | No disponible (checkpoint PyTorch Lightning en punto flotante) |
| Idiomas soportados | No aplica (señales EEG; no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | PyTorch Lightning checkpoint (`best.ckpt`, 16,84 MB) y `config.yaml` |

## Arquitectura y entrenamiento

R2GSTNN es una red jerárquica espacio-temporal que modela la información EEG desde nivel regional hasta global, combinando dependencias espaciales entre canales con dinámicas temporales. El nombre proviene del artículo "From Regional to Global Brain: A Novel Hierarchical Spatial-Temporal Neural Network Model for EEG Emotion Recognition" (IEEE Transactions on Affective Computing, 2022, early access 2019; DOI 10.1109/TAFFC.2019.2922912). En esta replicación, el modelo se implementa en braindecode (PR #2170).

El entrenamiento se realizó desde cero con inicialización aleatoria, sin cargar pesos preentrenados. Se optimizó durante un máximo de 60 épocas con parada temprana (paciencia 15) monitorizando `val/bal_acc`. La entrada usa señales a 200 Hz, ventana de 5,0 s con inicio en 0,0 s, y la división predefinida del estudio FACED (Chen2023Large) para la tarea `emotion`. No se menciona en la información disponible el uso de RLHF, DPO ni otros métodos de ajuste por preferencias, algo esperable en un modelo de clasificación de señales y no de lenguaje.

## Capacidades

- Clasificación de emociones a partir de señales EEG multicanal en ventanas de 5,0 s a 200 Hz.
- Modelado espacio-temporal jerárquico de la actividad cerebral (de regional a global).
- Evaluación estandarizada bajo el protocolo NeuralBench con métricas de accuracy, balanced accuracy, F1 macro y micro, AUROC, AUPRC y pérdida.
- Entrenamiento reproducible desde cero con semillas documentadas (33, 34, 35) y checkpoint de mejor validación.
- No dispone de generación de texto, razonamiento lingüístico, código, matemáticas ni visión.
- No soporta tool calling, function calling ni comportamiento de agente.
- No es un modelo multilingüe: su dominio son señales fisiológicas, no idiomas.

## Casos de uso

- Replicación y verificación de protocolos de evaluación EEG: el checkpoint permite reproducir exactamente la métrica de test reportada (accuracy 0,1252, AUROC 0,5327) y auditar la implementación de R2GSTNN en braindecode bajo NeuralBench.
- Línea base para comparación de arquitecturas: investigadores que propongan nuevos modelos EEG pueden usar este checkpoint como referencia estandarizada con división predefinida y métricas homogéneas.
- Estudio de modelos entrenados desde cero: sirve para documentar empíricamente cuánto rinde una arquitectura espacio-temporal sin pesos preentrenados en clasificación emocional cross-subject, donde los resultados quedan cerca del azar.
- Análisis de sensibilidad a semillas: al publicarse la semilla 35 junto con la media y desviación de tres semillas, permite evaluar la variabilidad de entrenamiento de redes EEG con inicialización aleatoria.
- Desarrollo de pipelines de investigación en neurociencia afectiva: como componente de entrenamiento en experimentos con datos FACED (Chen2023Large) para tareas de emoción, con fines de validación metodológica.
- Reproducción de experimentos en entornos de cómputo modesto: el checkpoint ocupa 16,84 MB y 4,19 M de parámetros, lo que facilita ejecutar inferencia en CPU o GPU consumer para tareas de verificación.

## Benchmarks y rendimiento

Resultados reportados en la model card para el conjunto de test del protocolo NeuralBench sobre FACED (Chen2023Large, tarea `emotion`):

| Metrica | Semilla publicada (35) | Media ± desviacion (n=3) |
|---|---:|---:|
| `test/acc` | 0,1252 | 0,1188 ± 0,0058 |
| `test/bal_acc` | 0,1252 | 0,1188 ± 0,0058 |
| `test/f1_score_macro` | 0,1224 | 0,1158 ± 0,0066 |
| `test/f1_score_micro` | 0,1252 | 0,1188 ± 0,0058 |
| `test/auroc` | 0,5327 | 0,5306 ± 0,0041 |
| `test/auprc` | 0,1301 | 0,1290 ± 0,0024 |
| `test/loss` | 2,3147 | 2,3061 ± 0,0255 |
| `val/bal_acc` | 0,2171 | 0,2230 ± 0,0052 |

No se han publicado resultados de benchmarks del artículo original en la información disponible (las tablas de SEED del paper aparecen vacías en la model card).

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en punto flotante de 32 bits, dado que el modelo tiene 4,19 M de parámetros y el checkpoint pesa 16,84 MB; el consumo real dependerá de los lotes de entrada EEG.
- GPU recomendadas: no se requiere GPU de datacenter; cualquier GPU consumer (por ejemplo, RTX series) o incluso CPU es suficiente para inferencia y evaluación.
- Cabe en GPU consumer: sí, holgadamente, y también en CPU para inferencia y reproducción de métricas.
- Opciones de despliegue: carga directa del checkpoint PyTorch Lightning con braindecode y el paquete NeuralBench (`exca`); no hay integración documentada con vLLM, llama.cpp, Ollama ni TGI, dado que no es un modelo de lenguaje.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la información disponible. Como referencia del propio protocolo, la model card señala que los modelos fundacionales entrenados desde cero sin pesos liberados suelen rendir cerca del azar en NeuralBench, lo que contextualiza el resultado de 0,1252 de accuracy frente a otros checkpoints del mismo banco de evaluación, para los que no hay cifras en esta ficha.

## Limitaciones y advertencias

- Rendimiento cercano al azar: accuracy de test de 0,1252 y AUROC de 0,5327 indican que el checkpoint no es útil para clasificación emocional real en esta configuración cross-subject.
- Entrenado desde cero sin pesos preentrenados, lo que limita su capacidad de generalización frente a modelos con preentrenamiento a gran escala.
- Los resultados no son directamente comparables con los del artículo original: NeuralBench usa preprocesado estandarizado y divisiones cross-subject o predefinidas por el estudio, mientras que el paper reporta configuraciones subject-dependent y subject-independent sobre SEED.
- Sesgos conocidos: no disponibles en la información proporcionada; al tratarse de señales EEG, los sesgos pueden depender de los sujetos, la colocación de electrodos y las condiciones del registro del dataset FACED.
- Riesgo de alucinación: no aplica en el sentido lingüístico, pero existe riesgo de falsas predicciones confiadas en clasificación, agravado por el bajo rendimiento observado.
- Restricciones de licencia: MIT, permisiva para uso comercial y modificación, con la obligación habitual de conservar el aviso de copyright; no se indican restricciones adicionales.
- Caveat de producción: no debe desplegarse en aplicaciones que tomen decisiones sobre emociones o estados afectivos reales; es un artefacto de investigación y reproducibilidad.
- Solo se publica la semilla 35; la variabilidad entre semillas (desviación de 0,0058 en accuracy) se documenta pero no se liberan los otros checkpoints.

## Enlaces

- Hugging Face: https://huggingface.co/braindecode/r2gstnn-replicated-faced
- Repositorio braindecode: https://github.com/braindecode/braindecode
- PR de braindecode #2170: https://github.com/braindecode/braindecode/pull/2170
- Paper de referencia (DOI): https://doi.org/10.1109/TAFFC.2019.2922912
