# abdo7800/pathotrust-phikon2-mlp-v2

## Resumen

PathoTrust v2 es un prototipo de investigación publicado por el usuario abdo7800 que aborda un problema poco habitual en la literatura de modelos médicos: determinar cuándo no se debe confiar en un sistema de IA. En lugar de presentar únicamente un clasificador de histopatología colorrectal, el repositorio empaqueta un pipeline completo de validación que combina un backbone congelado (Phikon-v2, de Owkin), una cabeza MLP con calibración por temperature scaling y un sistema de triaje basado en detección de out-of-distribution (OOD) mediante KNN con similitud coseno, entropía y umbrales de confianza.

El modelo resuelve una tarea de clasificación de 9 clases sobre imágenes de tejido colorrectal (NCT-CRC-HE-100K como fuente de entrenamiento y CRC-VAL-HE-7K como test externo bloqueado, con pacientes y portaobjetos distintos). Su tesis central es que la calibración obtenida en datos limpios no se transfiere bajo cambio de dominio: el ECE pasa de 0,00094 en validación a 0,04141 en el test externo, mientras que el sistema de triaje sí mantiene su función, a costa de derivar a revisión humana el 54% de los casos.

El interés del artefacto es metodológico más que de rendimiento bruto: demuestra que un clasificador con precisión del 94,47% puede operar con una tasa de error del 0% entre los casos que marca como fiables, siempre que se acepte una carga de revisión humana elevada. Es un prototipo de hackathon, no un dispositivo médico, y su licencia no está declarada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone ViT congelado (Phikon-v2, embeddings de 1024 dimensiones) + cabeza MLP + calibrador de temperatura + detector OOD KNN (k=10, coseno) |
| Parametros totales | no disponible (el repo pesa 0,7 GB; el bundle de servicio 319 MB y la cabeza 6 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | no disponible (artefactos en pickle, sin versiones GGUF ni safetensors) |
| Idiomas soportados | en (etiquetas y documentación en inglés) |
| Licencia | no disponible (el backbone se remite a la licencia de owkin/phikon-v2) |
| Formato de pesos | pickle (`bundle-v2.pkl`, `final_head.pkl`); sin safetensors ni GGUF |

## Arquitectura y entrenamiento

El sistema es un pipeline en dos etapas. La primera es un extractor de características congelado: Phikon-v2, el ViT de histopatología de Owkin, que produce embeddings de 1024 dimensiones sin fine-tuning. La segunda es una cabeza MLP entrenada sobre esos embeddings para la clasificación de 9 clases tisulares, seguida de un calibrador de temperature scaling con T=1,172 ajustado exclusivamente sobre el split de calibración (no sobre validación ni test). El triaje añade un detector OOD KNN (k=10, distancia coseno), entropía de la predicción y umbrales de confianza, todos ajustados también en el split de calibración.

El entrenamiento usa NCT-CRC-HE-100K como fuente y reserva CRC-VAL-HE-7K (7.180 imágenes) como test externo bloqueado, evaluado una sola vez con las decisiones congeladas de antemano. La validación interna alcanzó 0,9988 de accuracy, pero el split es a nivel de imagen y sin identificadores de paciente, por lo que esas cifras son optimistas; la brecha con CRC-VAL es la medida honesta. No se documentan número de tokens, composición detallada del dataset ni uso de RLHF o DPO (no aplica a un clasificador de visión).

## Capacidades

- Clasificación de imágenes de histopatología colorrectal en 9 clases tisulares (tejido tumoral, estroma, músculo, linfoide, mucina, fondo, etc.).
- Calibración de probabilidades mediante temperature scaling, con ECE reportado tanto en validación como bajo cambio de dominio.
- Detección de out-of-distribution mediante KNN sobre embeddings, complementada con entropía y umbrales de confianza.
- Triaje automático: marca casos para revisión humana y filtra los que considera fiables.
- Evaluación de fidelidad de explicaciones (mencionada en la model card como parte del proyecto).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni generación de texto: es un clasificador de visión, no un modelo de lenguaje.
- Capacidad multilingüe: no aplica; solo etiquetas en inglés.

## Casos de uso

- Triaje de muestras en un pipeline de patología digital: el sistema clasifica cada parche tisular y deriva a revisión humana el 54% marcado como dudoso, de modo que el patólogo solo examina los casos ambiguos o fuera de distribución. Es adecuado porque el error entre los casos "fiables" fue del 0% en el test externo.
- Monitorización de deriva (drift) en producción: al comparar la tasa de casos derivados a revisión con la esperada, un aumento súbito del review rate señala un cambio de dominio (nuevo escáner, nuevo laboratorio) antes de que se degrade la precisión.
- Control de calidad de datasets de entrenamiento: usar el detector OOD para identificar parches atípicos o mal etiquetados dentro de un conjunto de imágenes antes de reentrenar.
- Investigación en calibración bajo cambio de dominio: el repositorio incluye los JSON de evaluación v1 y v2, lo que permite reproducir el análisis de transferencia de calibración entre splits.
- Selección de casos para anotación experta: priorizar la revisión humana sobre los casos con mayor entropía o mayor distancia KNN, reduciendo el coste de anotación frente a un muestreo aleatorio.
- Prototipado de sistemas de IA médica con validación explícita: sirve como plantilla de referencia para proyectos que necesiten separar clasificador, calibrador y detector OOD en componentes auditables.

## Benchmarks y rendimiento

Resultados sobre CRC-VAL-HE-7K (7.180 imágenes, test externo bloqueado, evaluado una vez):

| Metrica | Valor |
|---|---|
| Accuracy | 0,9447 |
| Macro F1 | 0,9240 |
| Tasa de revisión (umbrales v2) | 54,01% |
| Errores capturados en el conjunto de revisión | 397 / 397 |
| Tasa de error entre casos "fiables" | 0,0% |
| ECE bajo cambio de dominio | 0,04141 (validación: 0,00094) |

Rendimiento por clase (extremos): BACK 0,9994 F1, LYM 0,9976, MUC 0,9961 como clases más fuertes; STR 0,6853 y MUS 0,7241 como más débiles (confusión de textura entre estroma y músculo). No se han publicado comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- El backbone Phikon-v2 es un ViT de tamaño moderado; la inferencia requiere una GPU con al menos 8-16 GB de VRAM para procesar lotes de parches a resolución nativa, aunque el dato exacto no está disponible en la model card.
- GPU recomendadas: RTX 4090 o A100/H100 para procesamiento por lotes a gran escala; una RTX 3060 de 12 GB o superior debería bastar para inferencia en lotes pequeños.
- Cabe en GPU de consumo: sí, con toda probabilidad, dado que el backbone está congelado y solo se ejecuta la cabeza MLP sobre embeddings de 1024 dimensiones.
- Opciones de despliegue: el repositorio está pensado para cargarse mediante la clase `InferenceService` del proyecto (`medtrust/serving.py`); no hay versiones para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles. El cuello de botella es la extracción de embeddings del ViT, no la cabeza MLP ni el detector KNN.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PathoTrust v2 (Phikon-v2 + MLP) | no disponible (backbone ViT + MLP) | no aplica | Accuracy 0,9447 en CRC-VAL-HE-7K | no disponible | Hugging Face (repo abdo7800) |
| Phikon-v2 (Owkin) | no disponible | no aplica | no disponible en esta ficha | ver owkin/phikon-v2 | Hugging Face |
| Otros clasificadores sobre NCT-CRC-HE-100K | no disponible | no aplica | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de alternativas en la información proporcionada, por lo que la comparación cuantitativa no es posible.

## Limitaciones y advertencias

- Prototipo de investigación, no un dispositivo médico: la model card prohíbe explícitamente el uso clínico.
- La calibración se degrada bajo cambio de paciente o centro (ECE de 0,00094 a 0,04141); el triaje se mantiene, pero a costa de una tasa de revisión del 54%.
- Clases débiles: STR (F1 0,6853) y MUS (0,7241) por confusión de textura entre estroma y músculo.
- La validación interna (0,9988) es optimista porque el split es a nivel de imagen y sin identificadores de paciente; no debe citarse como rendimiento real.
- Los artefactos son ficheros pickle, que pueden ejecutar código arbitrario al cargarse: solo deben cargarse desde esta fuente de confianza.
- Licencia no declarada en el repositorio; el uso comercial queda sujeto a la licencia del backbone (owkin/phikon-v2) y a la de los datasets originales (Kather et al.).
- El repositorio no distribuye las imágenes, solo pesos y artefactos derivados.
- Sin soporte de lenguaje natural, tool calling ni agentes; cualquier caso de uso que requiera texto queda fuera de su alcance.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/abdo7800/pathotrust-phikon2-mlp-v2
- Backbone Phikon-v2: https://huggingface.co/owkin/phikon-v2
- Dataset NCT-CRC-HE-100K y CRC-VAL-HE-7K (Kather et al.): no disponible en la información proporcionada
- Paper o blog del proyecto: no disponible
- Repositorio de código (`medtrust/serving.py`): no disponible
