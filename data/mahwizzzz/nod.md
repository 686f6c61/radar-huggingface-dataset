# mahwizzzz/nod

## Resumen

Nod es un modelo de clasificación de texto en urdu orientado a la detección de "backchannel" (señales conversacionales breves como asentimientos o confirmaciones) en modo offline. Lo desarrolla el usuario mahwizzzz y se publica en Hugging Face bajo el pipeline `text-classification`, con pesos en formato NumPy y ONNX y código de inferencia en Python.

Se trata de un modelo extremadamente pequeño: 109.473 parámetros (8.420 características dispersas × 13 salidas + 13), lo que lo sitúa en la categoría de modelos ligeros para ejecución local sin GPU. Su relevancia radica en que aborda una tarea muy específica y poco cubierta (backchannel en urdu) con un despliegue mínimo, apto para entornos sin conexión y con requisitos de recursos casi nulos.

No es un modelo generativo ni un LLM: es un clasificador que produce 13 salidas a partir de características dispersas, con soporte para dos backends (NumPy y ONNX Runtime). La información disponible sobre entrenamiento, datos y arquitectura interna es muy limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (clasificador sobre características dispersas; 8.420 características de entrada, 13 salidas) |
| Parametros totales | 109.473 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Urdu (ur) |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | NumPy y ONNX (ONNX Runtime) |

## Arquitectura y entrenamiento

La model card indica únicamente que el modelo tiene 8.420 características dispersas y 13 salidas, con 109.473 parámetros totales calculados como `8,420 × 13 + 13`. No se especifica si se trata de una regresión logística multinomial, una capa lineal única u otra estructura; tampoco se detalla la naturaleza de las características dispersas (por ejemplo, n-gramas, hashing de tokens o representaciones bag-of-words).

No hay información sobre el conjunto de datos de entrenamiento, el número de tokens, la composición del corpus, ni sobre si se aplicaron técnicas de ajuste como RLHF o DPO. Tampoco se describen innovaciones técnicas destacables más allá del soporte dual de backends (NumPy y ONNX Runtime) y la inclusión de código de inferencia y gráficos de benchmark en el repositorio.

## Capacidades

- Clasificación de texto en urdu con 13 salidas, orientada a la detección de backchannel conversacional.
- Inferencia offline mediante dos backends: NumPy y ONNX Runtime.
- Ejecución local sin dependencia de servicios en la nube.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta capacidad multilingüe más allá del urdu.
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Detección de señales de escucha activa en asistentes de voz en urdu: el modelo clasifica fragmentos de texto transcrito para identificar confirmaciones breves ("nod") y decidir si el sistema debe continuar o ceder el turno, con inferencia offline y requisitos mínimos de cómputo.
- Moderación o filtrado de intervenciones en sistemas de transcripción en tiempo real: al ser un clasificador ligero, puede ejecutarse en el mismo dispositivo que captura el audio y etiquetar segmentos sin enviar datos a un servidor.
- Anotación automática de corpus conversacionales en urdu: permite preetiquetar turnos como backchannel para acelerar la revisión humana en proyectos de investigación lingüística.
- Integración en pipelines de análisis de diálogo: sus 13 salidas pueden mapearse a categorías de respuesta conversacional para estudios de interacción o evaluación de sistemas de diálogo.
- Despliegue en dispositivos con recursos muy limitados: con 109.473 parámetros y formato ONNX, cabe en entornos embebidos o móviles donde no es viable cargar un LLM.
- Prototipado rápido de clasificadores específicos: el código de inferencia incluido (`inference.py`) y los pesos en NumPy permiten reproducir el comportamiento sin infraestructura adicional.
- Evaluación comparativa de políticas de decisión: el repositorio incluye benchmarks de sistemas "policy", "gate", "rules" y "silence", útil para comparar estrategias de activación en sistemas conversacionales.

## Benchmarks y rendimiento

Los resultados publicados en la model card corresponden a un "challenge benchmark" con cuatro sistemas evaluados:

| Sistema | F1 | Precision | Recall | Accuracy |
|---|---:|---:|---:|---:|
| policy | 0.8725 | 0.9570 | 0.8018 | 0.8750 |
| gate | 0.9145 | 0.8699 | 0.9640 | 0.9038 |
| rules | 0.8640 | 0.7770 | 0.9730 | 0.8365 |
| silence | 0.0000 | 0.0000 | 0.0000 | 0.4663 |

El autor advierte explícitamente que estos resultados son mediciones registradas y no una garantía de seguridad en producción. No se proporcionan resultados de benchmarks estándar como MMLU, HumanEval o GSM8K, que no aplican a un clasificador de esta naturaleza.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 MB para los pesos (109.473 parámetros en precisión estándar), por lo que no requiere GPU.
- GPU recomendadas: no aplica; el modelo está diseñado para ejecución en CPU con NumPy u ONNX Runtime.
- Cabe en cualquier GPU consumer y también en CPU, dispositivos embebidos y móviles.
- Opciones de despliegue: ONNX Runtime (backend documentado), NumPy (backend documentado) y el script `inference.py` incluido en el repositorio.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables de la misma categoría (clasificadores de backchannel en urdu con pesos ONNX/NumPy). No disponible.

## Limitaciones y advertencias

- El modelo está entrenado y evaluado únicamente para urdu; no hay evidencia de funcionamiento en otros idiomas.
- El tamaño extremadamente reducido (109.473 parámetros) limita la capacidad de representación y puede provocar errores en contextos lingüísticos complejos.
- No se documenta el conjunto de entrenamiento ni el proceso de anotación, lo que dificulta evaluar sesgos y generalización.
- El autor advierte que los resultados del benchmark no constituyen una garantía de seguridad en producción.
- La licencia CC-BY-SA-4.0 exige atribución y compartir derivados bajo la misma licencia, lo que puede condicionar el uso comercial.
- El repositorio figura con 0 descargas y 0 likes en el momento de la consulta, sin evidencia de validación por parte de la comunidad.
- No se documentan mecanismos de calibración de probabilidades ni umbrales recomendados para las 13 salidas.
- El tamaño del repositorio aparece como 0.0 GB, lo que sugiere que los artefactos pueden no estar completos o que la métrica no se ha actualizado.

## Enlaces

- Hugging Face: https://huggingface.co/mahwizzzz/nod
- Repositorio de código y artefactos: incluido en el propio repositorio de Hugging Face (`inference.py`, `model/`, `graphs/`, `results/benchmarks.csv`)
- Licencia: `LICENSE` y `NOTICE` dentro del repositorio de Hugging Face
