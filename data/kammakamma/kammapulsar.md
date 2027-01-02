# kammakamma/KammaPulsar

## Resumen

KammaPulsar (identificador interno `KAMMA-PSR-01`) es un modelo de clasificación tabular desarrollado por el usuario kammakamma que clasifica estrellas de neutrones en cinco categorías (púlsares ordinarios, binarios, RRAT, magnetares y XDINS) a partir únicamente de dos magnitudes observacionales: el periodo de rotación en segundos y su derivada temporal. No es un modelo de lenguaje: es un ensemble de árboles con boosting de gradiente entrenado sobre datos del catálogo ATNF de púlsares.

El modelo se publica como una librería ligera de inferencia en CPU (sin ficheros pickle) que se descarga desde Hugging Face y se carga con el módulo `kamma_models`. Su relevancia radica en la robustez frente a entradas incompletas o ruidosas: el promedio de varios ensembles entrenados con copias perturbadas de los datos mantiene un AUC de 0,874 en esas condiciones, frente a 0,827 de la versión simple.

El conjunto de entrenamiento contiene 2.898 púlsares con periodo y derivada del periodo, y la validación cruzada reportada alcanza un AUC medio entre clases de 0,927. La licencia de pesos y textos es CC BY 4.0 y la del código MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ensemble de árboles con boosting de gradiente (gradient-boosted trees) |
| Parametros totales | no disponible (no se publica el número de árboles ni el recuento de parámetros) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo tabular con 2 variables de entrada) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (etiquetas de clases y documentación en inglés) |
| Licencia | CC BY 4.0 para pesos y textos; MIT para el código |
| Formato de pesos | no disponible (descarga mediante `snapshot_download`; sin ficheros pickle) |

## Arquitectura y entrenamiento

El modelo es un promedio de varios ensembles de árboles con boosting de gradiente entrenados de forma independiente con configuraciones distintas, incluyendo copias del conjunto de datos con valores ausentes y con ruido añadido. La entrada son dos características numéricas por objeto: `period_s` (periodo en segundos) y `period_derivative` (derivada del periodo). La salida es una distribución de probabilidad sobre cinco clases: púlsar ordinario, binario, RRAT, magnetar y XDINS.

El entrenamiento utilizó 2.898 púlsares procedentes del catálogo ATNF (Manchester et al., 2005). Las métricas se obtuvieron mediante validación cruzada con todos los pasos de entrenamiento dentro de cada fold; el fichero publicado se reentrenó después con todos los objetos. No se menciona uso de RLHF, DPO ni datos multimodales. El autor indica que el desarrollo contó con ayuda de IA (Claude).

## Capacidades

- Clasificación tabular multiclase de estrellas de neutrones en cinco categorías a partir de periodo y derivada del periodo.
- Inferencia robusta ante entradas ausentes o con mayor ruido, gracias al promedio de ensembles entrenados con copias perturbadas.
- Ejecución en CPU con dependencias mínimas (`numpy` y `huggingface_hub`).
- Salida en forma de probabilidades por clase, lo que permite ajustar umbrales de decisión.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión, tool calling, capacidades de agente ni modo de pensamiento.

## Casos de uso

- **Triaje de candidatos en catálogos de púlsares**: dado un objeto nuevo con periodo y derivada del periodo medidos, el modelo devuelve la probabilidad de pertenecer a cada clase y permite priorizar qué candidatos revisar manualmente.
- **Búsqueda de magnetares y XDINS en datos de survey**: con un umbral de falsos positivos del 1 %, la versión simple recupera el 91 % de magnetares y el 86 % de XDINS, lo que permite filtrar listas de candidatos antes de seguimiento con telescopios.
- **Clasificación preliminar en pipelines de observación**: la inferencia en CPU sin dependencias pesadas permite integrar el modelo en un script de reducción de datos que etiquete objetos justo después de la detección.
- **Análisis de datos con calidad heterogénea**: en conjuntos donde algunas medidas de derivada del periodo son imprecisas o faltan, la variante robusta (AUC 0,874) evita descartar objetos que la versión simple clasificaría peor.
- **Docencia y divulgación en astrofísica computacional**: la API de dos variables y la ausencia de pickle facilitan demostrar cómo un clasificador tabular separa poblaciones de estrellas de neutrones.
- **Generación de etiquetas previas para entrenamiento de modelos mayores**: las probabilidades del modelo pueden usarse como pseudoetiquetas para prefiltrar catálogos antes de un etiquetado supervisado más costoso.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| AUC medio entre clases (validación cruzada) | 0,927 |
| AUC con entradas parcialmente ausentes o más ruidosas | 0,874 |
| AUC con entradas parcialmente ausentes o ruidosas (versión simple) | 0,827 |
| Recuperación a 1 % de falsos positivos, versión simple: magnetares | 91 % |
| Recuperación a 1 % de falsos positivos, versión simple: XDINS | 86 % |
| Recuperación a 1 % de falsos positivos, versión simple: binarios | 19 % |
| Recuperación a 1 % de falsos positivos, versión simple: RRAT | 12,5 % |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que el modelo no es de lenguaje.

## Requisitos de hardware

- Inferencia en CPU: el autor indica explícitamente que el modelo funciona en CPU.
- VRAM estimada: no aplica; no requiere GPU.
- GPU recomendadas: ninguna; cualquier CPU es suficiente.
- Cabe en GPU consumer: sí, pero es innecesario; el cuello de botella es la carga del módulo, no el cálculo.
- Opciones de despliegue: descarga con `huggingface_hub.snapshot_download` y carga mediante `kamma_models.load("KAMMA-PSR-01", folder=folder)`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles en la información proporcionada; el tamaño del repositorio es de 0,0 GB y las dependencias son `numpy` y `huggingface_hub`.

## Comparativa con modelos similares

No se han identificado en la información disponible modelos comparables publicados con la misma tarea (clasificación de estrellas de neutrones a partir de periodo y derivada del periodo). Como referencia del dominio, el propio autor cita el catálogo ATNF como fuente de datos, pero no como modelo alternativo.

| Modelo | Tarea | Entradas | Licencia | Disponibilidad |
|---|---|---|---|---|
| KammaPulsar (KAMMA-PSR-01) | Clasificación tabular en 5 clases | Periodo y derivada del periodo | CC BY 4.0 (pesos), MIT (código) | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El conjunto de entrenamiento contiene solo 22 magnetares y 7 XDINS, por lo que las métricas de esas dos clases tienen alta varianza y pueden no generalizar a poblaciones con distribuciones distintas.
- Los magnetares de campo débil, como J0418+5732, no se detectan correctamente.
- Los RRAT se diferencian de los púlsares ordinarios por su comportamiento de emisión, no por su reloj; el modelo, que solo usa periodo y derivada, tiene un rendimiento bajo en esa clase (12,5 % de recuperación a 1 % de falsos positivos).
- La recuperación de binarios también es baja (19 % a 1 % de falsos positivos), por lo que no es adecuado como único criterio para esa clase.
- El modelo solo acepta dos variables numéricas; no incorpora información de luminosidad, campo magnético, posición ni características de emisión.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero las probabilidades de salida pueden ser poco calibradas en clases con muy pocos ejemplos.
- La documentación y las etiquetas están en inglés; no se declara soporte multilingüe.
- Uso comercial permitido por CC BY 4.0 con atribución; el código es MIT. Es obligatorio citar la fuente según el texto de crédito indicado por el autor.
- El autor declara que el desarrollo se realizó con ayuda de IA (Claude); conviene revisar la reproducibilidad de los resultados antes de usarlo en producción científica.

## Enlaces

- Hugging Face: https://huggingface.co/kammakamma/KammaPulsar
- Repositorio GitHub: https://github.com/KammaKamma/kamma-models
- Catálogo ATNF de púlsares: https://www.atnf.csiro.au/research/pulsar/psrcat/
