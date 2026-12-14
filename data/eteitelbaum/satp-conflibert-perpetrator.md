# eteitelbaum/satp-conflibert-perpetrator

## Resumen

El modelo `satp-conflibert-perpetrator` es un clasificador de texto en ingles especializado en la codificacion de eventos de conflicto armado. Desarrollado por Emmanuel Teitelbaum (George Washington University) y colaboradores, se obtiene por ajuste fino del modelo ConfliBERT (`snowood1/ConfliBERT-scr-cased`) sobre resumenes de incidentes codificados manualmente a partir del South Asia Terrorism Portal (SATP), centrados en la insurgencia maoista en India. Su tarea es asignar una etiqueta unica de perpetrador a cada incidente: Security, Maoist o Unknown.

El modelo resuelve un problema concreto de la investigacion en ciencias sociales computacionales: automatizar parcialmente la codificacion de eventos de violencia politica que tradicionalmente requiere anotacion humana. Con 109 millones de parametros y una ventana de contexto de 128 tokens, esta disenado para clasificar resumenes cortos de incidentes, no documentos largos.

Es relevante ahora porque forma parte de la infraestructura de produccion del proyecto Maoist Conflict Monitor y acompana a un working paper de 2026 sobre los limites y promesas de la codificacion automatizada de eventos. Su interes es metodologico y de nicho: demuestra como un modelo BERT especializado en dominio puede alcanzar una precision cercana a la de la codificacion manual en un corpus acotado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (encoder transformer), base ConfliBERT-scr-cased |
| Parametros totales | 109.083.651 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 128 tokens (longitud maxima de entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos safetensors en fp32; admite cuantizacion estandar via transformers/bitsandbytes, no documentada por el autor) |
| Idiomas soportados | ingles (en) |
| Licencia | GPL-3.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de tipo BERT con 109 millones de parametros, inicializado desde ConfliBERT, un checkpoint de BERT entrenado especificamente sobre corpus de conflicto politico. Sobre esa base se anade una cabeza de clasificacion de tres clases (Security, Maoist, Unknown) y se ajusta de forma supervisada con etiqueta unica, usando la etiqueta con mayor probabilidad softmax como regla de decision.

El conjunto de entrenamiento consta de 7.930 incidentes, con 991 de validacion y 992 de test, extraidos de resumenes del SATP sobre la insurgencia maoista en India. El ajuste se realizo con 2 epocas, semilla 42 y longitud maxima de 128 tokens, seleccionando la mejor epoca por f1_weighted en validacion. No se documenta uso de RLHF, DPO ni tecnicas de decodificacion especulativa; se trata de un ajuste fino supervisado convencional para clasificacion.

## Capacidades

- Clasificacion de texto de etiqueta unica en tres categorias: Security, Maoist y Unknown.
- Codificacion de eventos de conflicto: identifica el perpetrador de un incidente de violencia politica a partir de un resumen textual.
- Especializacion en dominio: entrenado sobre vocabulario y estilo del SATP relativos a la insurgencia maoista india.
- Funcionamiento sobre textos cortos (hasta 128 tokens).
- Salida de probabilidades softmax por clase, lo que permite umbrales de confianza y revision humana.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni agentes.
- No dispone de modo thinking, vision ni audio.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Codificacion asistida de eventos para investigacion: el modelo preetiqueta resumenes de incidentes del SATP y los investigadores revisan y corrigen, reduciendo el coste de la codificacion manual en corpus de miles de incidentes.
- Monitorizacion de conflicto en tiempo casi real: integrado en el pipeline del Maoist Conflict Monitor, clasifica nuevos resumenes de incidentes y alimenta paneles de seguimiento de violencia.
- Triaje de documentos: filtra grandes volumenes de resumenes para priorizar los que requieren atencion humana, usando la probabilidad softmax como medida de confianza.
- Analisis cuantitativo de violencia politica: genera variables de perpetrador para estudios estadisticos sobre patrones de la insurgencia maoista en India.
- Validacion de anotaciones: compara las etiquetas del modelo con las de codificadores humanos para detectar discrepancias y mejorar protocolos de codificacion.
- Prototipado de clasificadores de dominio: sirve como punto de partida para ajustar modelos similares en otros conflictos o regiones, dado que el codigo de entrenamiento es publico.

## Benchmarks y rendimiento

| Modelo | Accuracy | F1 macro | F1 weighted |
|---|---|---|---|
| Este modelo | 0,949 | 0,904 | 0,948 |
| Paper (referencia) | 0,952 | 0,907 | 0,951 |

Resultados sobre el conjunto de test de 992 incidentes, identico al del paper. No se han publicado resultados en benchmarks generales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (109 millones de parametros); menos de 500 MB en fp16.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es suficiente; tambien funciona en CPU para volumenes moderados.
- Cabe holgadamente en GPU consumer y en entornos sin GPU.
- Opciones de despliegue: pipeline de transformers, TorchServe, TGI, ONNX Runtime; tambien es convertible a GGUF para llama.cpp aunque no es el flujo habitual para clasificacion.
- Latencia y throughput: no disponibles en la informacion proporcionada; por tamano, se espera procesamiento por lotes de miles de textos por minuto en GPU consumer.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| satp-conflibert-perpetrator | 109 M | 128 tokens | Clasificacion de perpetrador (3 clases) | GPL-3.0 | Hugging Face |
| snowood1/ConfliBERT-scr-cased | 109 M | 512 tokens (BERT estandar) | Modelo base de dominio, sin cabeza de clasificacion | no disponible en la informacion | Hugging Face |
| BERT-base (bert-base-cased) | 109 M | 512 tokens | Clasificacion generica | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo con otros clasificadores de eventos de conflicto en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado unicamente sobre resumenes en ingles del SATP relativos a la insurgencia maoista en India; se espera una precision menor en otras fuentes, regiones o conflictos.
- Las categorias raras son las menos fiables, segun el propio autor.
- Las predicciones estan pensadas para asistir a codificadores humanos, no para sustituirlos.
- Riesgo de alucinacion de etiqueta: al ser un clasificador, siempre asigna una de las tres clases, aunque el texto no encaje; conviene usar umbrales de confianza.
- Sesgos derivados de la fuente: el SATP tiene su propia linea editorial y criterios de seleccion que pueden introducir sesgo en las etiquetas.
- Ventana de contexto de solo 128 tokens: textos mas largos se truncan.
- Licencia GPL-3.0: impone obligaciones de copyleft para uso comercial y distribucion de derivados; revisar compatibilidad antes de integrar en productos propietarios.
- Sin datos publicos sobre latencia, throughput ni robustez fuera de dominio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/eteitelbaum/satp-conflibert-perpetrator
- Modelo base ConfliBERT: https://huggingface.co/snowood1/ConfliBERT-scr-cased
- Proyecto Maoist Conflict Monitor: https://github.com/eteitelbaum/maoist-conflict-monitor
- Codigo de entrenamiento: https://github.com/eteitelbaum/code-satp/blob/production-models/models/classification-models/train_production.py
- Repositorio de codigo y datos del paper: https://github.com/eteitelbaum/code-satp
- South Asia Terrorism Portal: no disponible en la informacion proporcionada
