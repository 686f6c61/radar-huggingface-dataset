# medalion-tech/pl-drug-nli

## Resumen

pl-drug-nli es un modelo especializado en verificacion de afirmaciones farmacologicas (NLI, natural language inference) para el polaco. Lo desarrolla medalion-tech y su funcion es comprobar si una afirmacion sobre un medicamento —por ejemplo, una frase generada por un chatbot o un asistente clinico— se corresponde con un fragmento de la Charakterystyka Produktu Leczniczego (ChPL), el equivalente polaco de la ficha tecnica. Devuelve una de tres etiquetas (`POTWIERDZONE`, `SPRZECZNE` o `BRAK_INFORMACJI`) junto con el extracto literal del documento y su posicion en el texto.

Tecnicamente no es un unico modelo, sino un conjunto de dos cross-encoders derivados de la familia ModernBERT polaca de OPI-PIB: una variante base de 149 millones de parametros y una variante large de 476 millones, cuyas puntuaciones se promedian mediante la clase `ChplVerifier`. Esa capa de orquestacion anade reglas deterministas de seguridad para cifras, unidades y tablas de dosificacion, ademas de un modo en cascada opcional con un LLM externo servido por vLLM para los casos de incertidumbre intermedia.

Su relevancia actual radica en el nicho: la verificacion factual en dominio sanitario con un enfasis explicito en minimizar falsos positivos (afirmaciones erroneas marcadas como confirmadas), que es el error mas peligroso en un asistente farmacologico. La licencia Apache 2.0 y la disponibilidad en safetensors y ONNX facilitan su integracion en pipelines de RAG clinico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cross-encoder basado en ModernBERT (dos modelos: base y large) con capa de orquestacion y reglas deterministas |
| Parametros totales | 149.657.091 (variante base, segun safetensors); la variante large tiene 476 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (se menciona division en ventanas de secciones largas, sin cifra publicada) |
| Tipos de cuantizacion | ONNX INT8 (backend `onnx-int8`); pesos PyTorch en safetensors |
| Idiomas soportados | polaco (pl) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX |
| Modelo base | OPI-PIB/pl-ModernBERT-base y OPI-PIB/pl-ModernBERT-large |
| Pipeline | text-classification |
| Tamano del repositorio | 11,3 GB |

## Arquitectura y entrenamiento

El modelo se compone de dos cross-encoders fine-tuneados desde los checkpoints polacos de ModernBERT de OPI-PIB, uno base (149 M) y otro large (476 M). El tokenizador se amplio para cubrir simbolos clinicos habituales (`<`, `≥`, `°`, `µ`, `×`) y letras mayusculas polacas (`Ł`, `Ż`), un detalle relevante porque las fichas tecnicas usan profusamente estos caracteres en tablas de dosis y umbrales. Las predicciones de ambos encoders se promedian en la clase `ChplVerifier`, que ademas aplica una bateria de reglas de seguridad: enrutamiento de frases con senales de permiso ("można", "bez zmiany dawki", "bezpiecznie") a una ruta de mayor rigor, bloqueo del estado `POTWIERDZONE` si alguna otra frase del fragmento contradice la afirmacion, y verificacion en codigo de condiciones numericas y tablas de dosificacion (edad, eGFR, aclaramiento de creatinina, peso corporal, unidades g/mg/µg y dosis diaria calculada a partir de dosis unitaria y frecuencia).

El entrenamiento se realizo sobre pares de afirmaciones y fragmentos de ChPL, con especial atencion a la generalizacion a principios activos no vistos. Los conjuntos de evaluacion excluyen explicitamente los farmacos cuyas sustancias activas aparecian en el entrenamiento. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplico RLHF o DPO; al tratarse de una tarea de clasificacion supervisada, es previsible un ajuste supervisado clasico, pero no se confirma. La innovacion destacable es la hibridacion entre el clasificador neuronal y reglas deterministas de dominio, junto con el modo en cascada opcional que delega los casos de incertidumbre (aproximadamente el 17-19 % de las consultas) a un LLM externo con exigencia de cita literal.

## Capacidades

- Clasificacion NLI de tres vias: confirmacion, contradiccion y ausencia de informacion, con etiquetas en polaco.
- Extraccion de evidencia: devuelve el extracto literal del documento y su rango de caracteres en el texto original, con rol de cada cita (confirma o refuta).
- Verificacion numerica determinista: compara edades, eGFR, aclaramiento de creatinina, peso y unidades de dosis, incluyendo el calculo de dosis diaria a partir de dosis unitaria y frecuencia.
- Manejo de tablas de dosificacion: descarta filas de tabla y parrafos relativos a otras poblaciones de pacientes antes de la evaluacion neuronal.
- Segmentacion en ventanas de secciones largas con devolucion de citas posicionadas.
- Flag `needs_review` cuando hay premisas contradictorias o una regla numerica ha alterado la decision.
- Procesamiento por lotes mediante `verify_many`.
- Modo cascada opcional con un LLM externo servido por vLLM (`SecondVerifier`) para casos de incertidumbre intermedia.
- Backends de inferencia: PyTorch y ONNX INT8 con numero de hilos configurable.
- No soporta tool calling, agentes autonomos, vision ni audio: es un clasificador de pares texto-afirmacion.

## Casos de uso

- Verificacion de respuestas de asistentes farmacologicos: antes de mostrar una recomendacion al paciente o al farmaceutico, el sistema pasa la afirmacion generada junto con el fragmento relevante de la ChPL y solo la libera si el modelo devuelve `POTWIERDZONE` sin `needs_review`.
- Guardrail en pipelines RAG sobre ChPL: el modelo actua como capa de control entre el recuperador y el generador, bloqueando afirmaciones que el documento no respalda o que contradice.
- Revision de interacciones medicamentosas: dado un fragmento de la seccion 4.5 de la ChPL, comprueba si una combinacion concreta esta contraindicada, permitida con precaucion o no mencionada, con cita literal para auditoria.
- Soporte a scribes medicos con IA: validar que las notas generadas sobre posologia y condiciones de uso coinciden con la ficha tecnica antes de incorporarlas al historial clinico.
- Revision de medicacion (medication review): herramienta de apoyo que senala el extracto exacto de la documentacion que confirma o rebate una recomendacion, agilizando la revision por parte del farmaceutico.
- Control de calidad de contenido regulatorio: verificacion automatica de materiales divulgativos o fichas internas frente al texto oficial de la ChPL, con trazabilidad de la cita y su posicion.
- Evaluacion de dosis en tablas: el modulo de reglas numericas permite comprobar ajustes por edad, funcion renal o peso, un escenario donde los LLM genericos fallan con frecuencia.
- Moderacion de contenido en foros o chatbots de salud: marcar afirmaciones sin respaldo documental antes de su publicacion.

## Benchmarks y rendimiento

Los resultados publicados en la model card se obtuvieron sobre conjuntos de test con farmacos cuyas sustancias activas no aparecian en el entrenamiento. La tabla recoge los resultados de los conjuntos con cifras completas en la informacion disponible:

| Conjunto de test | Backend | Falsas confirmaciones | Confirmaciones correctas |
|---|---|---:|---:|
| Dosis, unidades y tablas (5155 pares) | PyTorch | 14/3168 (0,44 %) | 1898/1987 (95,5 %) |
| Dosis, unidades y tablas (5155 pares) | ONNX INT8 | 13/3168 (0,41 %) | 1883/1987 (94,8 %) |
| Registro nacional URPL (2631 pares) | PyTorch | 11/1650 (0,67 %) | 776/981 (79,1 %) |
| Registro nacional URPL (2631 pares) | ONNX INT8 | 17/1650 (1,03 %) | 777/981 (79,2 %) |

En el agregado de cuatro conjuntos de test con 512 farmacos fuera de entrenamiento, el modelo confirma correctamente el 76,4 % de las afirmaciones que se derivan de la documentacion y emite una confirmacion erronea en el 0,83 % de los casos (rango 0,66-0,95 % segun el conjunto). El modo cascada con LLM externo eleva la sensibilidad al 85,3 % con un 0,32 % de falsas confirmaciones. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, algo esperable dado que la tarea es de clasificacion NLI en dominio especifico.

## Requisitos de hardware

- VRAM estimada: la variante base en FP16 ronda los 0,3 GB de pesos; la variante large en FP16 ronda los 1 GB. Con overhead de activaciones y tokenizador, un despliegue completo en PyTorch cabe holgadamente en 4-6 GB de VRAM.
- Backend ONNX INT8: reduce el consumo aproximadamente a la mitad respecto a FP16 y permite ejecucion en CPU con 4 hilos, tal como documenta el autor.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente; para lotes grandes o el modo cascada con LLM externo conviene una A100 o H100, aunque el cuello de botella estara en el LLM auxiliar, no en el verificador.
- Cabe en GPU consumer: si, sin dificultad, incluso en GPUs de gama baja con 4 GB o en CPU mediante ONNX INT8.
- Opciones de despliegue: PyTorch con Transformers, ONNX Runtime (backend `onnx-int8`), y el modo cascada requiere un servidor vLLM externo. El tag `text-embeddings-inference` sugiere compatibilidad con TEI, aunque no se detalla en la informacion disponible.
- Latencia y throughput: no disponibles. La naturaleza de cross-encoder implica una pasada por par afirmacion-fragmento, por lo que el coste escala linealmente con el numero de pares.

## Comparativa con modelos similares

No se dispone de comparaciones directas publicadas con otros verificadores NLI en polaco o en dominio farmaceutico. Como referencia estructural, se pueden considerar los propios modelos base:

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pl-drug-nli (base + large) | 149 M + 476 M | no disponible | NLI farmaceutico en polaco | Apache 2.0 | Hugging Face |
| OPI-PIB/pl-ModernBERT-base | 149 M | no disponible | encoder general en polaco | no disponible | Hugging Face |
| OPI-PIB/pl-ModernBERT-large | 476 M | no disponible | encoder general en polaco | no disponible | Hugging Face |

Frente a un LLM generico usado como juez, la ventaja de pl-drug-nli es la tasa de falsas confirmaciones por debajo del 1 % en dominio y la devolucion de citas posicionadas; la desventaja es que solo cubre polaco y el dominio ChPL, y no razona fuera del fragmento proporcionado.

## Limitaciones y advertencias

- El modelo evalua exclusivamente el fragmento de texto que se le entrega; no es una base de datos de interacciones ni conoce la ChPL completa por si mismo.
- La etiqueta `BRAK_INFORMACJI` significa que el fragmento no menciona el tema, no que la combinacion sea segura. Es un error de interpretacion frecuente y peligroso.
- El resultado requiere validacion por una persona con cualificaciones medicas antes de cualquier uso clinico.
- No es un producto sanitario; un sistema que lo use para generar alertas clinicas sobre pacientes concretos puede quedar sujeto al Reglamento (UE) 2017/745 (MDR).
- Cobertura limitada al polaco; no hay soporte multilingue declarado.
- Tasa de falsas confirmaciones no nula (0,66-1,03 % segun conjunto y backend); en un volumen alto de verificaciones esto implica un numero no despreciable de errores que deben gestionarse con revision humana o con el modo cascada.
- La sensibilidad del 76,4 % en farmacos fuera de entrenamiento implica que aproximadamente una de cada cuatro afirmaciones correctas no se confirma automaticamente y requiere revision.
- Riesgo de alucinacion del LLM externo en el modo cascada: aunque se le exige cita literal, la verificacion final depende de la calidad de ese segundo modelo.
- Dependencia de la calidad y estructura del texto de entrada: fragmentos mal segmentados o tablas mal extraidas pueden degradar el rendimiento de las reglas numericas.
- No se detallan sesgos especificos ni la composicion del dataset de entrenamiento, lo que limita la evaluacion de posibles sesgos de dominio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/medalion-tech/pl-drug-nli
- Modelo base (variante base): https://huggingface.co/OPI-PIB/pl-ModernBERT-base
- Modelo base (variante large): https://huggingface.co/OPI-PIB/pl-ModernBERT-large
