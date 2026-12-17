# eteitelbaum/satp-conflibert-action-type

## Resumen

El modelo `satp-conflibert-action-type` es un clasificador de texto basado en BERT, desarrollado por el usuario `eteitelbaum` (vinculado al proyecto Maoist Conflict Monitor de la Universidad George Washington), que identifica el tipo de accion en incidentes de violencia politica. Se trata de un ajuste fino de ConfliBERT (`snowood1/ConfliBERT-scr-cased`), un modelo preentrenado especificamente sobre corpus de conflicto politico, sobre resumenes de incidentes codificados manualmente del South Asia Terrorism Portal (SATP) relativos a la insurgencia maoista en India.

La tarea es clasificacion multi-etiqueta con siete categorias: asalto armado, arresto, atentado con bomba, infraestructura, rendicion, incautacion y secuestro. El modelo tiene 109.086.727 parametros (arquitectura BERT base con vocabulario cased) y una longitud maxima de entrada de 512 tokens. Es relevante porque forma parte de un flujo de codificacion automatizada de eventos de conflicto que busca reducir el coste del codificado manual, y acompaña a un articulo de trabajo con codigo y datos publicos.

El modelo esta pensado como herramienta de asistencia a codificadores humanos, no como sustituto, y su rendimiento reportado en test es de micro-F1 0.941, macro-F1 0.924 y exactitud de subconjunto 0.885.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (encoder transformer, cased) |
| Parametros totales | 109.086.727 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (longitud maxima de entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos safetensors; cuantizable a int8/FP16 con herramientas estandar de transformers) |
| Idiomas soportados | ingles (`en`) |
| Licencia | GPL-3.0 |
| Formato de pesos | safetensors |
| Pipeline | text-classification (multi-etiqueta) |
| Modelo base | `snowood1/ConfliBERT-scr-cased` |
| Tamano del repositorio | 0,4 GB |
| Umbral de decision | probabilidad sigmoide >= 0,5 por etiqueta |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de un encoder BERT cased sobre el modelo base ConfliBERT-scr-cased, especializado en texto de conflicto politico. La cabeza de clasificacion es multi-etiqueta con activacion sigmoide y umbral de decision 0,5 por etiqueta. La longitud maxima de secuencia es de 512 tokens.

El entrenamiento se realizo sobre resumenes de incidentes del South Asia Terrorism Portal (SATP) codificados manualmente, relativos a la insurgencia maoista en India. El conjunto se divide en 7.930 incidentes de entrenamiento, 1.005 de validacion y 986 de test (el mismo conjunto de test que el articulo de referencia). La configuracion de produccion fue de 2 epocas, semilla 42 y longitud maxima 512. La mejor epoca se selecciono por micro-F1 en validacion. No se indica en la informacion disponible si hubo tecnicas adicionales como RLHF, DPO o aumento de datos.

## Capacidades

- Clasificacion multi-etiqueta de incidentes de conflicto en siete categorias: asalto armado, arresto, atentado con bomba, infraestructura, rendicion, incautacion y secuestro.
- Procesamiento de texto en ingles con entradas de hasta 512 tokens.
- Asistencia a la codificacion de eventos de conflicto (event coding) sobre resumenes narrativos.
- Integracion directa con el pipeline `text-classification` de Hugging Face Transformers.
- No soporta tool calling, agentes, vision, audio ni modo de razonamiento extendido (es un clasificador encoder puro).

## Casos de uso

- Codificacion automatizada de incidentes en bases de datos de conflicto: el modelo clasifica resumenes del SATP en las siete categorias de accion, lo que permite pre-etiquetar grandes volumenes de incidentes antes de la revision humana y reducir el tiempo de codificado.
- Monitorizacion de la insurgencia maoista en India: integrado en el proyecto Maoist Conflict Monitor, permite generar series temporales y geograficas de tipos de accion a partir de fuentes periodisticas y de seguridad.
- Analisis cuantitativo de violencia politica para investigacion: investigadores pueden procesar corpus historicos de SATP y obtener variables dependientes consistentes para estudios de conflicto, con micro-F1 0.941 en el dominio de entrenamiento.
- Sistemas de alerta temprana: al clasificar incidentes en tiempo casi real, el modelo puede alimentar paneles que detecten aumentos de categorias concretas (por ejemplo, atentados o secuestros) en distritos especificos.
- Filtrado y enrutado de noticias de seguridad: el clasificador puede separar resumenes relevantes de conflicto de otros textos y dirigirlos a los analistas o categorias adecuadas.
- Anotacion asistida en proyectos de etiquetado: el modelo propone etiquetas con probabilidad sigmoide >= 0,5 que un codificador humano confirma o corrige, acelerando la creacion de nuevos conjuntos de datos.
- Evaluacion comparativa de fuentes: al aplicarse a resumenes de distintas fuentes (periodicos, informes oficiales), permite medir diferencias de cobertura y encuadre entre ellas, siempre que se tenga en cuenta la limitacion de dominio.

## Benchmarks y rendimiento

| Conjunto | Metrica | Este modelo | Articulo de referencia |
|---|---|---|---|
| Test (986 incidentes) | micro-F1 | 0,941 | 0,942 |
| Test (986 incidentes) | macro-F1 | 0,924 | no disponible |
| Test (986 incidentes) | subset accuracy | 0,885 | no disponible |

El mejor checkpoint se selecciono por micro-F1 en validacion. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible, ya que el modelo es un clasificador especifico de dominio y no un modelo generativo de proposito general.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,4-0,5 GB en FP32 (109 M de parametros), alrededor de 0,25 GB en FP16 y menos de 0,2 GB en int8. Cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con 2 GB o mas de VRAM es suficiente; funciona en CPU con latencia aceptable para volumenes moderados. No requiere A100, H100 ni RTX 4090.
- Cabe en GPU consumer: si, en practicamente cualquier tarjeta moderna (GTX 1650, RTX 3060, RTX 4090, etc.) e incluso en CPU.
- Opciones de despliegue: Hugging Face `pipeline("text-classification")`, Transformers con PyTorch, ONNX Runtime, y servidores de inferencia como TGI o vLLM para clasificacion (aunque para un modelo de 109 M parametros no son necesarios). No se distribuye en GGUF, pero puede convertirse con herramientas de la comunidad.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; para un BERT base de 109 M parametros en GPU consumer se espera un throughput alto (cientos o miles de textos por segundo en lotes), pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `eteitelbaum/satp-conflibert-action-type` | 109 M | 512 tokens | Clasificacion multi-etiqueta de acciones en incidentes de conflicto | GPL-3.0 | Hugging Face |
| `snowood1/ConfliBERT-scr-cased` (base) | ~110 M | 512 tokens | Modelo preentrenado de dominio de conflicto politico; requiere ajuste fino | no disponible en la informacion | Hugging Face |
| BERT base cased estandar | ~110 M | 512 tokens | Clasificacion de texto generica en ingles | Apache-2.0 | Hugging Face |

No se dispone en la informacion proporcionada de otros clasificadores especificos de codificacion de eventos de conflicto con los que comparar directamente; la comparativa con BERT base y ConfliBERT se ofrece como referencia arquitectonica y de dominio, no como comparativa de rendimiento en la misma tarea.

## Limitaciones y advertencias

- Entrenado sobre resumenes en ingles del SATP de una sola insurgencia (maoista en India); se espera menor precision en otras fuentes, regiones o conflictos.
- Las categorias raras son las menos fiables; el macro-F1 (0,924) es inferior al micro-F1 (0,941), lo que indica peor rendimiento en etiquetas poco frecuentes.
- Riesgo de alucinacion: al ser un clasificador, no genera texto, pero puede asignar etiquetas incorrectas con alta confianza en textos fuera de dominio; las predicciones estan pensadas para asistir a codificadores humanos, no para reemplazarlos.
- Limitacion de idioma: solo ingles; no soporta castellano ni otros idiomas.
- Limitacion de contexto: 512 tokens; resumenes mas largos deben truncarse o dividirse, lo que puede perder informacion relevante.
- Restricciones de licencia: GPL-3.0, heredada del modelo base; implica obligaciones de copyleft para obras derivadas y puede ser problematico en productos comerciales cerrados. Debe revisarse con cuidado antes de uso comercial.
- El modelo no es generativo ni conversacional; no debe usarse para tareas de generacion, razonamiento o agentes.
- El umbral de decision 0,5 por etiqueta es una regla fija; en aplicaciones con costes asimetricos de falsos positivos y falsos negativos conviene calibrar umbrales por categoria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/eteitelbaum/satp-conflibert-action-type
- Modelo base ConfliBERT: https://huggingface.co/snowood1/ConfliBERT-scr-cased
- Proyecto Maoist Conflict Monitor: https://github.com/gw-code-satp/maoist-conflict-monitor
- Codigo de entrenamiento (`train_production.py`): https://github.com/gw-code-satp/satp-classification/blob/main/models/classification-models/train_production.py
- Repositorio del articulo (codigo y datos): https://github.com/gw-code-satp/satp-classification
- Cita del articulo de trabajo: Teitelbaum, Emmanuel; Shaik, Mohiddin Bacha; Sharma, Shiva Chakrabarty (2026), "The Limits and Promise of Automated Event Coding: Evidence from the South Asia Terrorism Portal", working paper, George Washington University.
