# ezejiemmanuel/vit-retina-multidisease-odir5k-384

## Resumen

ZemedicAI Retina Multi-Disease Screening (ODIR-5K) es un modelo de clasificación de imágenes de fondo de ojo desarrollado por el usuario ezejiemmanuel (bajo la marca ZemedicAI). Se trata de un fine-tuning de `google/vit-base-patch16-384`, un Vision Transformer con 86.096.648 parámetros, entrenado para detectar ocho afecciones oculares simultáneamente: normal, retinopatía diabética, glaucoma, cataratas, degeneración macular asociada a la edad, retinopatía hipertensiva, miopía y otras anomalías. El modelo se presenta como herramienta de triaje y apoyo a la decisión clínica, no como sistema de diagnóstico autónomo.

La relevancia principal del modelo reside en su rigor metodológico más que en sus cifras absolutas. El autor documenta un ablation pre-registrado que justifica la elección de la resolución de entrada de 384 px frente a 224 px y 448 px, con una mejora de +0.061 en AUC para retinopatía diabética respecto a 224 px. Además, publica particiones a nivel de paciente verificadas programáticamente, intervalos de confianza bootstrap, análisis de subgrupos por edad y sexo, y un manifiesto de partición completo. Esta transparencia es poco habitual en modelos de visión médica de autoría individual.

El modelo está pensado para el conjunto de datos ODIR-5K, una cohorte predominantemente china, y el propio autor advierte que sus métricas no son extrapolables a otras poblaciones sin recalibración. No cumple el perfil de producto objetivo de la OMS (sensibilidad ≥90% y especificidad ≥70%): la sensibilidad alcanza el 90,4% pero la especificidad se queda en el 47,0%.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-Base, patch 16, resolución 384) |
| Parametros totales | 86.096.648 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de imagen 384 x 384) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de visión, sin procesamiento de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo parte de `google/vit-base-patch16-384`, un Vision Transformer estándar con parches de 16 x 16 píxeles y resolución de entrada de 384 x 384. La cabeza de clasificación se sustituye por una cabeza multi-etiqueta con activación sigmoide y función de pérdida `BCEWithLogitsLoss`, con un `pos_weight` de frecuencia inversa para compensar el desequilibrio entre clases. Se entrenó durante 8 épocas con batch de 16, learning rate máximo de 3e-05 con decaimiento coseno, y aumentación de datos consistente en volteo horizontal, rotación de ±10 grados y variación de color. Semilla fija en 42.

La partición de datos es a nivel de paciente y estratificada, verificada programáticamente para garantizar que ambos ojos de un mismo paciente quedan en el mismo lado de la partición, sin fuga de pacientes. El conjunto de entrenamiento contiene 8.960 imágenes (2.350 pacientes), el de validación 1.902 imágenes (504 pacientes) y el de test 1.922 imágenes (504 pacientes). La selección del modelo se realizó sobre el AUC binario de retinopatía diabética en validación (0,770), no sobre la exactitud de las ocho clases. La innovación metodológica destacable es el ablation pre-registrado de resolución, que varió únicamente la resolución de entrada manteniendo fijos arquitectura, datos, partición, optimizador y planificación, y que sitúa el óptimo en 384 px frente a 224 px (AUC 0,729) y 448 px (AUC 0,768).

## Capacidades

- Clasificación multi-etiqueta de imágenes de fondo de ojo en ocho categorías: normal, retinopatía diabética, glaucoma, cataratas, degeneración macular asociada a la edad, retinopatía hipertensiva, miopía y otras anomalías.
- Detección binaria de retinopatía diabética referible con umbral de operación ajustable (documentado en 0,4128).
- Salida de probabilidades por clase que permite calibrar umbrales por sitio o población.
- Procesamiento de imágenes a resolución 384 x 384, con mayor sensibilidad a lesiones finas que la variante de 224 px.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No dispone de capacidades multilingües ni de procesamiento de texto.
- No dispone de modo de razonamiento (thinking), visión general, audio ni otras modalidades fuera de la imagen de fondo de ojo.

## Casos de uso

- Triaje de cribado de retinopatía diabética: el modelo genera una probabilidad de DR referible por ojo que un servicio clínico puede usar para priorizar revisiones, con un umbral calibrado localmente. Su sensibilidad del 90,4% a umbral 0,4128 lo hace adecuado como filtro de primera línea que deriva casos sospechosos a oftalmología, aceptando una tasa de escalado del 65,3%.
- Cribado oportunista en atención primaria: integrado en un pipeline de captura de fondo de ojo, el modelo puede preclasificar imágenes en las ocho categorías y señalar cataratas, glaucoma o miopía con AUC superior a 0,94, lo que permite derivar al especialista correspondiente sin esperar a una lectura manual.
- Segunda lectura asistida en programas de cribado poblacional: dado su alto valor predictivo negativo (90,9%), puede emplearse para descartar casos con baja probabilidad de DR referible, reduciendo la carga de lectura de los especialistas siempre que se acompañe de revisión clínica.
- Investigación en visión médica: el manifiesto de partición, las curvas ROC y las tablas de AUC por enfermedad con intervalos bootstrap lo convierten en una línea base reproducible para comparar nuevas arquitecturas o estrategias de aumento de datos sobre ODIR-5K.
- Auditoría de equidad en modelos clínicos: el desglose por edad y sexo publicado permite estudiar cómo varía la sensibilidad por subgrupo y sirve como ejemplo de documentación de disparidades antes de un despliegue.
- Prototipado de sistemas de apoyo a la decisión: al ser un ViT-Base de 86 M de parámetros con licencia Apache 2.0, puede desplegarse en infraestructura modesta para validar flujos de integración con sistemas de historia clínica antes de invertir en modelos mayores.
- Evaluación comparativa de resoluciones de entrada: el ablation de 224/384/448 px documentado permite reutilizar la configuración como referencia en experimentos sobre el efecto de la resolución en lesiones finas.

## Benchmarks y rendimiento

Detección binaria de retinopatía diabética referible en el split de test retenido, a nivel de paciente (n=504, prevalencia 32,9%):

| Metrica | Valor | IC 95% |
|---|---:|---|
| AUC | 0,788 | 0,745–0,828 |
| Sensibilidad @ umbral 0,4128 | 90,4% | 84,9–94,0 |
| Especificidad @ umbral 0,4128 | 47,0% | 41,8–52,4 |
| VPP | 45,6% | no disponible |
| VPN | 90,9% | no disponible |
| Tasa de escalado a clínico | 65,3% | no disponible |

Matriz de confusión a ese umbral: VP 150, FP 179, FN 16, VN 159. El perfil de producto objetivo de la OMS (sensibilidad ≥90% y especificidad ≥70%) no se cumple.

AUC por enfermedad a nivel de paciente:

| Enfermedad | n+ | AUC | IC 95% |
|---|---:|---:|---|
| Miopía | 22 | 0,994 | 0,981–1,000 |
| Cataratas | 39 | 0,993 | 0,984–0,999 |
| Glaucoma | 26 | 0,941 | 0,862–0,985 |
| DMAE | 25 | 0,925 | 0,845–0,975 |
| Retinopatía hipertensiva | 15 | 0,853 | 0,723–0,960 |
| Retinopatía diabética | 166 | 0,788 | 0,745–0,828 |
| Otras anomalías | 137 | 0,726 | 0,674–0,772 |
| Normal | 164 | 0,724 | 0,679–0,766 |

Ablation de resolución de entrada (misma arquitectura, datos, partición, optimizador y planificación):

| Resolución de entrada | AUC DR en test | IC 95% |
|---|---:|---|
| 224 px | 0,729 | 0,683–0,775 |
| 384 px | 0,790 | 0,747–0,830 |
| 448 px | 0,768 | 0,723–0,810 |

La rama de 384 px se entrenó tres veces en sesiones independientes, con resultados de 0,790, 0,783 y 0,788. No se han publicado resultados de benchmarks en la información disponible para comparaciones con otros modelos en MMLU, HumanEval, GSM8K u otros conjuntos estándar, dado que se trata de un modelo de visión médica.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (fp32): aproximadamente 0,35 GB solo para pesos, más memoria de activaciones según el tamaño del batch; en la práctica, menos de 2 GB con batch pequeño.
- VRAM estimada en fp16: aproximadamente 0,18 GB para pesos; con batch de 16 a 384 x 384, la memoria total ronda 2-4 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM. Una RTX 3060, RTX 4060, T4 o superior es suficiente. Para procesamiento por lotes a gran escala, A100 o H100 no son necesarias pero aceleran el throughput.
- Cabe holgadamente en GPU de consumo: GTX 1650, RTX 3050, RTX 4060 y superiores.
- Opciones de despliegue: transformers con PyTorch, vLLM no aplica (no es un modelo generativo), ONNX Runtime, TorchScript, y exportación a formatos optimizados para inferencia. El tag `endpoints_compatible` indica compatibilidad con los endpoints de Hugging Face.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | AUC DR | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| vit-retina-multidisease-odir5k-384 (este) | 86,1 M | imagen 384 x 384 | 0,788 | Apache 2.0 | Hugging Face |
| vit-retina-multidisease-odir5k (224 px, mismo autor) | 86,1 M (aprox.) | imagen 224 x 224 | 0,729 | Apache 2.0 | Hugging Face |
| google/vit-base-patch16-384 (modelo base) | 86,1 M | imagen 384 x 384 | no aplica (no entrenado en ODIR) | Apache 2.0 | Hugging Face |

No se dispone de información sobre otros modelos comparables de clasificación multi-enfermedad de fondo de ojo en la documentación proporcionada. La comparativa se limita a la variante de 224 px del mismo autor y al modelo base.

## Limitaciones y advertencias

- Brecha de sensibilidad por edad: la sensibilidad desciende con la edad (100,0% en menores de 40, 93,5% en 55-64, 81,5% en 65-74 y 77,8% en mayores de 75), lo contrario de lo deseable en cribado de DR, ya que el riesgo aumenta con la edad. Las celdas de mayor edad tienen pocos positivos (9 y 27), por lo que el hallazgo es direccional.
- La cohorte ODIR-5K es predominantemente china: las métricas no son evidencia de rendimiento en pacientes africanos ni de otras poblaciones. Se requiere recalibración por población antes de cualquier afirmación de despliegue.
- Las etiquetas de ODIR se asignan por paciente (a partir de ambos ojos y la edad) y se propagan a cada ojo, por lo que un ojo puede portar una etiqueta derivada del ojo contralateral. Un experimento con 45.562 imágenes (5,1 veces más datos) solo movió el AUC de DR en +0,001, lo que localiza el techo en las etiquetas.
- Los umbrales de operación no son transferibles entre poblaciones con distinta prevalencia; se recomienda calibración por sitio.
- Las métricas publicadas son de aprendizaje automático sobre una partición retenida, no comparables con la cifra de concordancia clínica del 86% (1.000 casos, IC 95% 83,7–88,0) que maneja la plataforma en otra cohorte y con otro estándar de referencia.
- Riesgo de alucinación no aplica en sentido generativo, pero sí existe riesgo de falsos negativos (16 en el test) y de clasificaciones erróneas en enfermedades con pocos positivos (retinopatía hipertensiva, n+=15; miopía, n+=22).
- Uso previsto exclusivamente como apoyo a la decisión y triaje clínico; no es un dispositivo de diagnóstico y requiere revisión y firma de un clínico.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías clínicas ni regulatorias; cualquier uso en producción sanitaria exige validación local y cumplimiento normativo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ezejiemmanuel/vit-retina-multidisease-odir5k-384
- Modelo base: https://huggingface.co/google/vit-base-patch16-384
- Variante de 224 px del mismo autor: https://huggingface.co/ezejiemmanuel/vit-retina-multidisease-odir5k
- Conjunto de datos ODIR-5K: no disponible en la información proporcionada
- Paper o blog del autor: no disponible en la información proporcionada
- Repositorio de código: no disponible en la información proporcionada
- Demo: no disponible en la información proporcionada
