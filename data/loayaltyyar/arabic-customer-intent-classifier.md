# LoayALtyyar/arabic-customer-intent-classifier

## Resumen

`arabic-customer-intent-classifier` es un clasificador de intenciones para mensajes de clientes de tiendas online en arabe, desarrollado por el usuario LoayALtyyar. No es un modelo de lenguaje neuronal: es un pipeline clasico de procesamiento de lenguaje natural compuesto por normalizacion de texto arabe, extraccion de caracteristicas TF-IDF (palabras, bigramas y n-gramas de caracteres de 3 y 4) y un clasificador de regresion logistica multinomial con `C=10`. El artefacto completo pesa unos 311 KB y se ejecuta en Python puro, sin GPU ni dependencias de aprendizaje profundo.

El modelo resuelve un problema acotado de enrutamiento: dada una frase de un cliente, asigna una de 8 intenciones predefinidas (disponibilidad de producto, cancelacion de pedido, queja, consulta de precio, devolucion y cambio, informacion de la tienda, agradecimiento y seguimiento de pedido) para dirigirla al departamento adecuado. Su relevancia practica esta en que ofrece una linea base ligera y auditable para triaje de atencion al cliente en arabe, con un formato de pesos en JSON seguro (sin pickle) y una implementacion equivalente en JavaScript para ejecucion en navegador.

El contexto de uso es limitado: se entrena sobre un conjunto de datos sintetico publicado por el mismo autor y no se ha validado sobre mensajes reales de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Clasificador lineal: TF-IDF (palabras, bigramas, n-gramas de caracteres 3-4) + regresion logistica multinomial |
| Parametros totales | No disponible (modelo no neuronal; artefacto de 311 KB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (clasificacion por documento, sin ventana definida) |
| Tipos de cuantizacion | No aplica (pesos en JSON de texto plano) |
| Idiomas soportados | Arabe (`ar`) |
| Licencia | MIT |
| Formato de pesos | JSON (`model.json`, diseno seguro alternativo a pickle) |

## Arquitectura y entrenamiento

El pipeline consta de tres etapas. Primero, una normalizacion del texto arabe que unifica alef, ya y ta marbuta, elimina diacriticos (tashkil) y homogeneiza numeros y enlaces. Segundo, extraccion de caracteristicas con TF-IDF sobre palabras, pares de palabras y segmentos de 3 y 4 caracteres. Tercero, regresion logistica multinomial con regularizacion `C=10`.

El entrenamiento se realiza con el script `train.py` sobre el dataset `LoayALtyyar/arabic-customer-intent`, de caracter sintetico. La model card no especifica el numero de tokens, la composicion del corpus ni si se aplicaron tecnicas de ajuste como RLHF o DPO (no aplicables a este tipo de modelo). Tampoco se documenta el numero exacto de ejemplos de entrenamiento; las metricas se calculan sobre conjuntos de validacion y test de 384 mensajes cada uno.

## Capacidades

- Clasificacion de texto en una de 8 intenciones de cliente: disponibilidad de producto, cancelacion de pedido, queja, consulta de precio, devolucion y cambio, informacion de la tienda, agradecimiento y seguimiento de pedido.
- Normalizacion de texto arabe (alef, ya, ta marbuta, diacriticos, numeros y URLs).
- Ejecucion en Python puro sin GPU ni bibliotecas de aprendizaje profundo.
- Implementacion equivalente en JavaScript (`classifier.js`) para inferencia en navegador.
- Carga de pesos en JSON seguro, sin deserializacion de pickle.
- No soporta tool calling, agentes, razonamiento multi-paso, vision, audio ni generacion de texto.
- Capacidad multilingue limitada al arabe; no se documenta soporte para otros idiomas.

## Casos de uso

- Triaje de bandeja de entrada de atencion al cliente: el clasificador asigna cada mensaje entrante a uno de los 8 departamentos, reduciendo el tiempo de enrutamiento manual en volumenes medios de correo o chat.
- Enrutamiento previo a un bot conversacional: como primera capa antes de un LLM o de un arbol de decision, permite decidir si el mensaje requiere respuesta automatica o escalado a agente humano.
- Monitorizacion de motivos de contacto: agregando las predicciones por periodo se obtiene la distribucion de intenciones (quejas, cancelaciones, consultas de precio) para informes operativos.
- Filtrado de agradecimientos: los mensajes clasificados como agradecimiento pueden cerrarse automaticamente sin intervencion humana, liberando cola de atencion.
- Clasificacion en el navegador: gracias a `classifier.js`, se puede integrar en un formulario web para etiquetar el motivo del contacto antes de enviarlo al backend, sin coste de servidor.
- Linea base para proyectos de NLP en arabe: sirve como referencia reproducible (con `train.py` y `results.json`) para comparar modelos mas complejos sobre el mismo dataset sintetico.
- Prototipado rapido en entornos sin GPU: al pesar 311 KB y no requerir dependencias pesadas, es adecuado para demos y pruebas de concepto en maquinas modestas.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Validacion cruzada de 5 particiones (macro F1) | 0.815 ± 0.025 |
| Test (384 mensajes) - Accuracy | 0.909 |
| Test (384 mensajes) - Macro F1 | 0.909 |
| Validacion (384 mensajes) - Accuracy | 0.885 |
| Validacion (384 mensajes) - Macro F1 | 0.884 |
| Linea base de palabras unicas (test) - Accuracy | 0.820 |
| Linea base de palabras unicas (test) - Macro F1 | 0.822 |

Rendimiento por clase en test:

| Clase | Precision | Recall | F1 |
|---|---|---|---|
| Disponibilidad de producto | 0.86 | 1.00 | 0.92 |
| Cancelacion de pedido | 0.94 | 1.00 | 0.97 |
| Queja | 0.83 | 0.83 | 0.83 |
| Consulta de precio | 1.00 | 0.83 | 0.91 |
| Devolucion y cambio | 1.00 | 1.00 | 1.00 |
| Informacion de la tienda | 1.00 | 0.83 | 0.91 |
| Agradecimiento | 0.83 | 0.83 | 0.83 |
| Seguimiento de pedido | 0.85 | 0.94 | 0.89 |

Todas las metricas se calculan sobre formulaciones no vistas durante el entrenamiento, segun la model card. No se han publicado comparaciones con modelos externos.

## Requisitos de hardware

- VRAM: 0 GB; el modelo no usa GPU.
- GPU recomendadas: no aplica (CPU suficiente).
- Cabe en cualquier equipo: el artefacto pesa 311 KB y se ejecuta con Python estandar.
- Opciones de despliegue: carga directa mediante `huggingface_hub.snapshot_download` y la clase `ArabicClassifier` de `arabic_clf.py`; version JavaScript (`classifier.js`) para navegador. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput: no disponibles en la informacion proporcionada; por la naturaleza del pipeline (TF-IDF + regresion logistica) se espera inferencia en microsegundos por mensaje en CPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. El modelo pertenece a la categoria de clasificadores lineales TF-IDF para texto arabe, pero no se han encontrado referencias en la model card ni en los metadatos que permitan una comparacion cuantitativa con alternativas.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| arabic-customer-intent-classifier | No disponible (311 KB) | No disponible | Macro F1 0.815 (CV), 0.909 (test) | MIT | Hugging Face |
| Alternativas | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Entrenado exclusivamente con datos sinteticos; no se ha validado sobre mensajes reales de clientes, por lo que el rendimiento en produccion puede degradarse.
- Solo conoce 8 intenciones; cualquier mensaje fuera de ese conjunto se asignara igualmente a una de las 8 clases (no hay clase "otro" ni mecanismo de rechazo).
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no aplica en sentido generativo, pero si existe riesgo de clasificacion erronea forzada en entradas fuera de dominio.
- Limitacion idiomatica: solo arabe; no se documenta el tratamiento de dialectos regionales ni de mezcla con otros idiomas.
- Restricciones de licencia: MIT, permite uso comercial con atribucion y sin garantia.
- Caveat para produccion: la model card advierte explicitamente de que no se ha probado con mensajes reales; se recomienda validacion sobre un conjunto etiquetado propio antes de desplegar.
- El formato de pesos JSON evita pickle, lo que reduce riesgos de seguridad en la carga, pero no sustituye la validacion del codigo `arabic_clf.py` en entornos de produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LoayALtyyar/arabic-customer-intent-classifier
- Dataset: https://huggingface.co/datasets/LoayALtyyar/arabic-customer-intent
- Demo (Space): https://huggingface.co/spaces/LoayALtyyar/arabic-customer-intent-demo
- Archivos del repositorio: `model.json`, `arabic_clf.py`, `classifier.js`, `train.py`, `results.json` (disponibles en la pagina del modelo)
