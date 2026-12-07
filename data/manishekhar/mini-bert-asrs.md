# ManiShekhar/mini-bert-asrs

## Resumen

mini-bert-asrs es un clasificador de texto basado en arquitectura BERT en miniatura, con 11,2 millones de parámetros, desarrollado por ManiShekhar. Su tarea es asignar una de 18 categorías temáticas a narraciones de informes de seguridad aérea del sistema ASRS (Aviation Safety Reporting System). El modelo se construye en tres fases: destilación de conocimiento desde `bert-base-uncased`, adaptación al dominio mediante modelado de lenguaje enmascarado sobre narrativas ASRS, y finalmente un ajuste supervisado para clasificación con pooling por atención.

El modelo es relevante por su tamano reducido (0,2 GB de repositorio) y su enfoque en calibración: incorpora corrección de prior por clase y escalado de temperatura, y genera una senal de revision humana cuando la confianza cae por debajo de 0,863. Esto lo orienta a tareas de triaje, no a decisiones automatizadas. La licencia no esta disponible y el autor advierte explicitamente que no debe usarse para decisiones operativas o de seguridad critica.

Aunque su accuracy global (0,638) es modesta y su macro-F1 (0,299) es bajo, el modelo es un ejemplo de pipeline de destilacion y adaptacion de dominio aplicado a un nicho concreto, con documentacion transparente sobre sus limitaciones y su calibracion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT-mini (transformer encoder, 4 capas, hidden size 256, 4 cabezas de atencion) con pooling por atencion para clasificacion |
| Parametros totales | 11.175.442 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (ventana de 512, conservando primeros 384 y ultimos tokens en informes largos) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible |
| Formato de pesos | safetensors, onnx |
| Pipeline | text-classification |
| Numero de clases | 18 |
| Codigo personalizado | si (`configuration_bertmini.py`, `modeling_bertmini.py`), requiere `trust_remote_code=True` |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer tipo BERT-mini con 4 capas, tamano oculto 256 y 4 cabezas de atencion. La innovacion principal respecto a un BERT estandar es el uso de pooling por atencion en la cabeza de clasificacion, en lugar del pooling del token CLS, lo que requiere codigo personalizado (`modeling_bertmini.py`) y `trust_remote_code=True` para su carga. El entrenamiento se estructura en tres etapas: (1) destilacion desde un `bert-base-uncased` congelado sobre texto de Wikipedia, usando perdida de tokens enmascarados, etiquetas suaves del profesor y coincidencia de relaciones ocultas; (2) adaptacion de dominio mediante modelado de lenguaje enmascarado sobre narrativas ASRS, extendiendo las posiciones a 512; y (3) ajuste supervisado del clasificador con ajuste completo del encoder.

Los datos de entrenamiento provienen del dataset `sookiemonster/asrs-narratives-rebalance`, cuya licencia debe verificarse antes de redistribuir el modelo. No se especifica el numero total de tokens de entrenamiento ni la composicion detallada del dataset. El modelo incorpora correccion de prior por clase (fuerza 1,00) ajustada sobre datos de validacion y escalado de temperatura, lo que mejora la calibracion (ECE de 0,014). El umbral de revision humana se fija en confianza 0,863.

## Capacidades

- Clasificacion de texto en 18 categorias tematicas de informes de seguridad aerea (aeronave, aeropuerto, estructura del espacio aereo, factores humanos, clima, procedimiento, software y automatizacion, etc.).
- Manejo de informes largos mediante ventana de 512 tokens que conserva los primeros 384 y los ultimos tokens.
- Calibracion de confianza mediante escalado de temperatura y correccion de prior por clase.
- Senal de revision humana (`needs_review`) cuando la confianza es inferior a 0,863.
- Capacidad de procesamiento por lotes mediante el metodo `classify`.
- Soporte de exportacion a ONNX ademas de safetensors.
- No soporta tool calling, function calling, agentes, vision, audio ni razonamiento multi-paso.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Triaje de informes ASRS: el modelo clasifica narrativas en una de 18 categorias y marca para revision humana aquellas con confianza inferior a 0,863, permitiendo priorizar la carga de trabajo de analistas de seguridad. Es adecuado por su bajo coste computacional y su calibracion documentada.
- Preetiquetado en pipelines de anotacion: se puede usar para generar etiquetas iniciales que los revisores humanos corrigen, reduciendo el tiempo de anotacion en conjuntos de datos de seguridad aerea. La tasa de aceptacion automatica del 20,9% con un 92,3% de acierto entre ellas lo hace viable como primer filtro.
- Enrutamiento de informes a equipos especializados: las categorias asignadas permiten dirigir cada informe al area correspondiente (factores humanos, clima, procedimiento, software y automatizacion) sin intervencion manual en los casos de alta confianza.
- Analisis de tendencias en seguridad aerea: al clasificar grandes volumenes de narrativas, se pueden agregar estadisticas por categoria para detectar patrones emergentes, siempre que se trate como herramienta de exploracion y no como fuente de verdad.
- Filtrado de ruido en bases de datos documentales: el modelo puede separar informes relevantes de otros textos dentro de un repositorio, usando la categoria "ambiguous" y la senal de revision para descartar o derivar casos dudosos.
- Prototipado rapido en entornos con recursos limitados: con 11,2 millones de parametros y 0,2 GB, se puede desplegar en CPU o GPU de gama baja para validar flujos de clasificacion antes de escalar a modelos mayores.
- Educacion y demostracion de pipelines de destilacion: sirve como ejemplo reproducible de destilacion, adaptacion de dominio y calibracion en un dominio especializado, con codigo y datos documentados.

## Benchmarks y rendimiento

Resultados en el split de test reservado (9868 informes):

| Metrica | Valor |
|---|---:|
| Accuracy | 0,638 |
| Macro-F1 | 0,299 |
| Expected calibration error (ECE) | 0,014 |
| Aceptacion automatica en el umbral de revision | 20,9% de los informes |
| Precision entre los aceptados automaticamente | 92,3% |

La correccion de prior por clase (fuerza 1,00) mejoro la accuracy de test de 0,591 a 0,638 y el macro-F1 de 0,288 a 0,299. Segun el autor, un baseline simple de TF-IDF + regresion logistica alcanzo una accuracy bruta similar o superior, por lo que el modelo debe tratarse como ayuda de triaje y no como autoridad.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa (11,2 millones de parametros, aproximadamente 45 MB en fp32); el repositorio ocupa 0,2 GB.
- GPU recomendadas: cualquier GPU consumer moderna (GTX 1650, RTX 3060, RTX 4090) es suficiente; tambien funciona en CPU sin problemas.
- Cabe en cualquier GPU consumer y en entornos sin GPU.
- Opciones de despliegue: transformers con `trust_remote_code=True`, ONNX Runtime (hay pesos ONNX en el repositorio), y potencialmente llama.cpp u Ollama no aplican por ser un modelo de clasificacion, no generativo. vLLM y TGI no estan orientados a este tipo de modelo.
- Latencia y throughput: no disponibles en la informacion proporcionada; por el tamano del modelo, se espera un throughput alto en CPU y muy alto en GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| mini-bert-asrs | 11,2 M | 512 | Clasificacion ASRS (18 clases) | no disponible | Hugging Face |
| bert-base-uncased | 110 M | 512 | Modelo base general (no clasificador ASRS) | Apache 2.0 | Hugging Face |
| TF-IDF + regresion logistica (baseline del autor) | no aplica | no aplica | Clasificacion ASRS | no disponible | No publicado como modelo |

No se dispone de datos de benchmarks comparativos con otros clasificadores especificos de ASRS en la informacion proporcionada. El propio autor indica que el baseline TF-IDF + regresion logistica alcanzo accuracy similar o superior, lo que relativiza la ventaja del modelo frente a alternativas mas simples.

## Limitaciones y advertencias

- Accuracy modesta (0,638) y macro-F1 bajo (0,299): las categorias con pocos ejemplos raramente se predicen correctamente y algunas categorias se solapan semanticamente.
- El baseline TF-IDF + regresion logistica del propio autor alcanzo accuracy similar o superior, por lo que el modelo no supera claramente alternativas mas simples.
- La senal de fuera de dominio es una advertencia debil, verificada solo contra texto de Wikipedia, no una garantia.
- No debe usarse para decisiones operativas o de seguridad critica; esta pensado como ayuda de triaje con revision humana.
- Licencia no disponible: no se puede confirmar el uso comercial ni la redistribucion. Ademas, el dataset de entrenamiento (`sookiemonster/asrs-narratives-rebalance`) tiene su propia licencia que debe verificarse.
- Requiere `trust_remote_code=True` por el codigo personalizado de pooling por atencion; el autor recomienda leer `configuration_bertmini.py` y `modeling_bertmini.py` antes de ejecutar.
- Solo soporta ingles.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si de clasificaciones erroneas con confianza alta en categorias poco representadas.
- El umbral de revision (0,863) y la correccion de prior estan ajustados sobre datos de validacion del mismo dominio; su comportamiento en otros dominios o distribuciones no esta verificado.

## Enlaces

- Hugging Face: https://huggingface.co/ManiShekhar/mini-bert-asrs
- Dataset de entrenamiento: https://huggingface.co/datasets/sookiemonster/asrs-narratives-rebalance
- Modelo profesor: https://huggingface.co/bert-base-uncased
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion proporcionada.
