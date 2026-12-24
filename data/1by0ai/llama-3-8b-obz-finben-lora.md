# 1by0ai/Llama-3-8B-OBZ-FinBen-LoRA

## Resumen

Llama-3-8B-OBZ-FinBen-LoRA es un adaptador LoRA publicado por el usuario 1by0ai sobre el modelo base meta-llama/Meta-Llama-3-8B, orientado a tareas de analisis de sentimiento financiero en ingles. El adaptador se ha entrenado con conjuntos de datos de la suite FinBen (FPB, FiQA-SA y Headlines) y se distribuye a traves de la libreria PEFT, lo que permite cargarlo sobre el modelo base sin duplicar los pesos completos.

El modelo resuelve un problema acotado: clasificar el sentimiento de frases y titulares financieros en categorias positivas, negativas o neutras. Con 8.000 millones de parametros en el modelo base, ofrece una ventana de contexto amplia y un coste de despliegue moderado, lo que lo hace util para equipos que quieren evaluar rapidamente un clasificador financiero ajustado sin entrenar desde cero.

Su relevancia actual es limitada pero practica: es un ejemplo de adaptacion ligera (LoRA) sobre un modelo abierto de gran difusion, con resultados declarados por el autor en tres tareas de FinBen. La model card no incluye informacion sobre el proceso de entrenamiento, hiperparametros, datos de validacion ni verificacion independiente de las metricas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3) con adaptador LoRA (PEFT) |
| Parametros totales | 8.000 millones en el modelo base; parametros del adaptador no disponibles |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base Llama 3 8B soporta 8.192 tokens) |
| Tipos de cuantizacion | No disponible (el adaptador LoRA se aplica sobre los pesos del modelo base; las cuantizaciones dependen del base) |
| Idiomas soportados | Ingles (en) |
| Licencia | llama3 (Llama 3 Community License) |
| Formato de pesos | Adaptador PEFT/LoRA sobre safetensors del modelo base |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA (Low-Rank Adaptation) entrenado sobre meta-llama/Meta-Llama-3-8B, un transformer decoder-only de 8.000 millones de parametros con atencion causal y normalizacion RMSNorm. El adaptador se carga mediante la libreria PEFT y modifica un subconjunto de matrices de pesos del modelo base con matrices de bajo rango, lo que reduce el numero de parametros entrenables y el espacio de almacenamiento del artefacto.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion exacta del dataset, el uso de RLHF o DPO, ni los hiperparametros del ajuste. Los tags de la model card indican que se han utilizado los datasets TheFinAI/en-fpb, TheFinAI/en-fiqasa y TheFinAI/en-headlines, correspondientes a tareas de sentimiento financiero y clasificacion de titulares. No se documenta ninguna innovacion tecnica adicional como decodificacion especulativa o atencion lineal.

## Capacidades

- Clasificacion de sentimiento financiero en frases y noticias en ingles (tareas FPB y FiQA-SA).
- Clasificacion de titulares de noticias financieras (tarea Headlines).
- Generacion de texto condicionada por el modelo base Llama 3 8B, aunque el adaptador esta orientado a clasificacion.
- Soporte de tool calling y function calling: no documentado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: limitadas al ingles segun los metadatos.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Analisis de sentimiento de noticias financieras en tiempo real: el adaptador clasifica titulares y frases de prensa economica en positivo, negativo o neutro, lo que permite alimentar paneles de seguimiento de mercado con senales de sentimiento.
- Monitorizacion de redes sociales y foros de inversion: se puede aplicar a menciones de empresas cotizadas para detectar cambios de tono en el discurso publico, usando el modelo base para preprocesar y el adaptador para clasificar.
- Investigacion academica en finanzas computacionales: sirve como linea base ajustada para comparar con modelos especificos de dominio en las tareas FPB, FiQA-SA y Headlines de FinBen.
- Filtrado previo en pipelines de analisis de riesgo: el adaptador puede priorizar noticias con sentimiento negativo para revision humana en departamentos de cumplimiento o gestion de riesgos.
- Clasificacion de informes y comunicados corporativos: permite etiquetar automaticamente comunicados de prensa o resumenes de resultados segun su tono, reduciendo el trabajo manual de analistas.
- Evaluacion de adaptadores LoRA en produccion: equipos que quieran medir el coste y el rendimiento de servir un adaptador PEFT sobre Llama 3 8B pueden usar este modelo como caso de prueba realista con datos financieros.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados de forma independiente):

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| Financial sentiment (FPB) | FinBen FPB (Financial PhraseBank), split test | Weighted F1 | 0,877 |
| Financial sentiment (FiQA-SA) | FinBen FiQA-SA, split test | Weighted F1 | 0,875 |
| Gold news headline classification | FinBen Headlines, split test | AvgF1 | 0,979 |

No se han publicado resultados comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia general, el modelo base Llama 3 8B en FP16 requiere aproximadamente 16 GB de VRAM; en cuantizacion de 8 bits unos 8-10 GB y en 4 bits unos 5-6 GB, pero estos valores no estan confirmados para este adaptador.
- GPU recomendadas: no disponibles en la informacion proporcionada. El modelo base es compatible con GPU de clase A100, H100, L40S y, en cuantizacion, con RTX 4090 y RTX 3090.
- Compatibilidad con GPU de consumo: no confirmada en la informacion disponible; depende de la cuantizacion del modelo base.
- Opciones de despliegue: el adaptador es PEFT, por lo que puede cargarse con la libreria peft junto con transformers. No se documentan configuraciones para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en sentimiento financiero | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3-8B-OBZ-FinBen-LoRA | 8B base + adaptador LoRA | No disponible (base: 8.192 tokens) | F1 0,877 en FPB; F1 0,875 en FiQA-SA; AvgF1 0,979 en Headlines (declarados por el autor) | llama3 | Gated en Hugging Face |
| FinBERT | ~110M | 512 tokens | No disponible en esta ficha | Apache 2.0 (segun fuente publica, no verificada aqui) | Publico |
| Llama-3-8B base | 8B | 8.192 tokens | No disponible | llama3 | Gated en Hugging Face |
| Modelos FinBen de referencia | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes para una comparativa cuantitativa rigurosa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Las metricas declaradas no han sido verificadas de forma independiente (campo "verified": false en el model-index).
- No se documenta el proceso de entrenamiento, los hiperparametros, la semilla ni el conjunto de validacion, lo que dificulta reproducir los resultados.
- El modelo esta orientado exclusivamente al ingles; su uso en castellano u otros idiomas no esta soportado.
- El adaptador esta especializado en clasificacion de sentimiento financiero; su uso como generador general puede degradar la calidad respecto al modelo base.
- Riesgo de alucinacion y sesgos: no hay evaluacion publicada de sesgos ni de tasas de alucinacion.
- Licencia llama3: el uso comercial esta sujeto a los terminos de la Llama 3 Community License, que incluyen restricciones y obligaciones de atribucion; debe revisarse antes de desplegar en produccion.
- El acceso al modelo esta restringido (gated) en Hugging Face y requiere aceptar condiciones.
- El modelo tiene 0 descargas y 1 like en el momento de la consulta, lo que indica una validacion comunitaria muy limitada.
- No se documenta compatibilidad con herramientas de despliegue como vLLM, TGI o llama.cpp, por lo que la integracion en produccion requerira pruebas adicionales.

## Enlaces

- Hugging Face: https://huggingface.co/1by0ai/Llama-3-8B-OBZ-FinBen-LoRA
- Modelo base: https://huggingface.co/meta-llama/Meta-Llama-3-8B
- Dataset FPB: https://huggingface.co/datasets/TheFinAI/en-fpb
- Dataset FiQA-SA: https://huggingface.co/datasets/TheFinAI/en-fiqasa
- Dataset Headlines: https://huggingface.co/datasets/TheFinAI/en-headlines
