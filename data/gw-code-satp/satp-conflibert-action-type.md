# gw-code-satp/satp-conflibert-action-type

## Resumen

El modelo `gw-code-satp/satp-conflibert-action-type` es un clasificador de texto multi-etiqueta basado en BERT, desarrollado por el grupo de investigacion gw-code-satp (George Washington University) y afinado a partir de ConfliBERT-scr-cased. Su tarea es la codificacion automatica de eventos de conflicto: dado un resumen de incidente, predice que tipo de accion ocurrio (asalto armado, arresto, atentado, ataque a infraestructura, rendicion, incautacion, secuestro). Se entrena especificamente sobre resumenes de incidentes de la insurgencia maoista en la India extraidos del South Asia Terrorism Portal (SATP).

El modelo es relevante porque demuestra que un transformer de ~109 millones de parametros, afinado con datos anotados a mano, puede alcanzar un rendimiento cercano al de sistemas mas complejos en una tarea de codificacion de eventos politicos, con un micro F1 de 0,941 en el conjunto de prueba. Forma parte del proyecto Maoist Conflict Monitor y se distribuye como modelo de produccion junto con el codigo de entrenamiento y evaluacion del articulo asociado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (transformer encoder-only) |
| Parametros totales | 109.086.727 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (max_length de entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantizacion estandar de BERT via herramientas externas) |
| Idiomas soportados | ingles (en) |
| Licencia | GPL-3.0 |
| Formato de pesos | safetensors |
| Pipeline | text-classification (multi-etiqueta) |
| Modelo base | snowood1/ConfliBERT-scr-cased |
| Tamano del repositorio | 0,4 GB |

## Arquitectura y entrenamiento

El modelo parte de ConfliBERT-scr-cased, un BERT en minusculas/mayusculas preentrenado sobre corpus de ciencias politicas y conflictos. Sobre esa base se realiza un ajuste fino supervisado para clasificacion multi-etiqueta, con una regla de decision de sigmoide por etiqueta con umbral >= 0,5. El entrenamiento emplea 2 epocas, semilla 42 y longitud maxima de 512 tokens, siguiendo la configuracion del articulo de referencia.

Los datos proceden de resumenes de incidentes codificados a mano del South Asia Terrorism Portal sobre la insurgencia maoista en la India: 7.930 incidentes de entrenamiento, 1.005 de validacion y 986 de prueba. La mejor epoca se selecciona por micro F1 en validacion. Las etiquetas cubren siete tipos de accion: asalto armado, arresto, atentado, ataque a infraestructura, rendicion, incautacion y secuestro. No se documenta el uso de RLHF, DPO ni tecnicas de decodificacion especulativa, lo cual es coherente con un modelo encoder-only de clasificacion.

## Capacidades

- Clasificacion multi-etiqueta de eventos de conflicto en texto en ingles.
- Identificacion de siete categorias de accion: armed assault, arrest, bombing, infrastructure, surrender, seizure y abduction.
- Codificacion de resumenes de incidentes de violencia politica.
- Salida con probabilidades por etiqueta (sigmoides), lo que permite umbrales ajustables.
- Integracion directa con la libreria `transformers` mediante `pipeline("text-classification", top_k=None)`.
- No soporta generacion de texto, razonamiento generativo, tool calling, agentes, vision ni audio.

## Casos de uso

- Codificacion asistida de incidentes para bases de datos de conflictos: el modelo clasifica resumenes del SATP en las siete categorias de accion, reduciendo el trabajo manual de codificadores humanos en proyectos de seguimiento de violencia politica.
- Monitorizacion de la insurgencia maoista en la India: integrado en el proyecto Maoist Conflict Monitor, permite procesar de forma automatica resumenes de incidentes y generar series temporales por tipo de accion.
- Analisis cuantitativo de violencia politica para investigadores: al producir etiquetas multi-etiqueta con probabilidades, facilita estudios estadisticos sobre frecuencia y evolucion de distintos tipos de evento.
- Filtrado y priorizacion de alertas: en un flujo de informacion sobre conflictos, el modelo puede marcar que resumenes contienen acciones de alta gravedad (como atentados o asaltos armados) para revision humana prioritaria.
- Construccion de datasets etiquetados a escala: el modelo puede pre-etiquetar grandes volumenes de resumenes que despues se revisan manualmente, acelerando la anotacion de nuevos corpus.
- Validacion de consistencia en codificacion manual: comparar las predicciones del modelo con etiquetas humanas para detectar discrepancias y mejorar la calidad de la anotacion.
- Investigacion metodologica sobre codificacion automatica de eventos: el modelo sirve como referencia reproducible (con codigo de entrenamiento publicado) para comparar enfoques de clasificacion de eventos de conflicto.

## Benchmarks y rendimiento

| Metrica (conjunto de prueba) | Este modelo | Articulo de referencia |
|---|---|---|
| Micro F1 | 0,941 | 0,942 |
| Macro F1 | 0,924 | no disponible |
| Subset accuracy | 0,885 | no disponible |

El conjunto de prueba es el mismo que el del articulo (986 incidentes). El mejor modelo se selecciona por micro F1 en validacion (1.005 incidentes).

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): aproximadamente 0,45 GB de pesos, mas overhead de activaciones; cabe holgadamente en cualquier GPU consumer.
- En fp16/bf16: aproximadamente 0,22 GB de pesos.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) es suficiente; tambien funciona en CPU para volumenes moderados.
- Cabe en GPU consumer sin problemas, incluso en GPUs de gama baja o en CPU.
- Opciones de despliegue: `transformers` (pipeline de text-classification), ONNX Runtime, TorchScript; tambien puede servirse con TGI o vLLM aunque no son necesarios para un modelo de este tamano.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; para un BERT de 109M de parametros con entrada de hasta 512 tokens, la inferencia en GPU es del orden de milisegundos por ejemplo, pero no se aportan cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gw-code-satp/satp-conflibert-action-type | 109M | 512 tokens | Clasificacion multi-etiqueta de eventos de conflicto (India, maoismo) | GPL-3.0 | Hugging Face |
| snowood1/ConfliBERT-scr-cased (modelo base) | ~109M (BERT base) | 512 tokens | Modelo preentrenado de dominio de conflictos; requiere ajuste fino | no disponible en la informacion | Hugging Face |
| Clasificadores BERT genericos (p. ej. bert-base-cased afinado) | ~109M | 512 tokens | Clasificacion de texto generica | Apache 2.0 (BERT base) | Hugging Face |

No se dispone de datos de benchmarks de modelos comparables en la informacion proporcionada; la comparativa se limita a parametros, contexto y licencia.

## Limitaciones y advertencias

- Entrenado unicamente con resumenes en ingles del SATP sobre una insurgencia concreta (maoista en India); se espera una precision menor en otras fuentes, regiones o conflictos.
- Las categorias raras son las menos fiables, segun la propia model card.
- Las predicciones estan pensadas para asistir a codificadores humanos, no para sustituirlos.
- Riesgo de alucinacion y sesgos: no se documentan analisis especificos de sesgo en la informacion disponible; al ser un clasificador, el riesgo se manifiesta como falsos positivos/negativos en categorias poco representadas.
- Licencia GPL-3.0: impone obligaciones de copyleft; para uso comercial en productos propietarios debe revisarse la compatibilidad con la licencia del modelo base y del codigo asociado.
- Longitud maxima de 512 tokens: resumenes mas largos deben truncarse, lo que puede perder informacion relevante.
- Solo soporta ingles; no hay capacidades multilingues.
- El modelo no genera texto ni razona: es exclusivamente un clasificador multi-etiqueta.

## Enlaces

- Hugging Face: https://huggingface.co/gw-code-satp/satp-conflibert-action-type
- Modelo base ConfliBERT: https://huggingface.co/snowood1/ConfliBERT-scr-cased
- Repositorio Maoist Conflict Monitor: https://github.com/gw-code-satp/maoist-conflict-monitor
- Codigo de entrenamiento: https://github.com/gw-code-satp/satp-classification/blob/main/models/classification-models/train_production.py
- Repositorio del articulo (codigo y datos): https://github.com/gw-code-satp/satp-classification
- Cita del articulo: Teitelbaum, Emmanuel; Shaik, Mohiddin Bacha; Sharma, Shiva Chakrabarty (2026). "The Limits and Promise of Automated Event Coding: Evidence from the South Asia Terrorism Portal". Working paper, George Washington University.
