# marianapaco/ASPred-esm2-8M

## Resumen

ASPred-esm2-8M es un ajuste fino (fine-tune) del modelo de proteinas ESM-2 en su variante mas pequena, `facebook/esm2_t6_8M_UR50D`, publicado por el usuario marianapaco en Hugging Face. El nombre sugiere una especializacion en prediccion de alguna propiedad o tarea relacionada con proteinas (el sufijo "ASPred" no se documenta en la model card), partiendo de un encoder transformer preentrenado sobre secuencias de aminoacidos. El modelo base tiene aproximadamente 8 millones de parametros y una arquitectura transformer de 6 capas, disenada originalmente por Meta AI (Facebook) para representaciones de proteinas.

La relevancia de este modelo es limitada y muy especifica: se trata de un ajuste fino de un encoder pequeno, no de un modelo generativo de lenguaje. No dispone de model card descriptiva mas alla de los metadatos, no declara pipeline ni idiomas, y el repositorio ocupa 0.0 GB, lo que sugiere que los pesos pueden no estar subidos o son minimos. Es util unicamente como referencia de un experimento de fine-tuning sobre ESM-2 para tareas de bioinformatica, no como modelo de proposito general.

Dado que la informacion publicada es minima, esta ficha refleja exclusivamente lo que puede inferirse de los metadatos y del modelo base, marcando como "no disponible" todo aquello que el autor no ha documentado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ESM-2, 6 capas) |
| Parametros totales | ~8 millones (segun el modelo base esm2_t6_8M_UR50D) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el modelo base ESM-2 t6 admite hasta 1024 residuos, dato no confirmado en esta ficha) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de secuencias de proteinas, no de lenguaje natural) |
| Licencia | MIT |
| Formato de pesos | no disponible (repo de 0.0 GB; presumiblemente safetensors o PyTorch, sin confirmar) |

## Arquitectura y entrenamiento

El modelo parte de `facebook/esm2_t6_8M_UR50D`, un transformer encoder de la familia ESM-2 (Evolutionary Scale Modeling) entrenado por Meta AI sobre secuencias de proteinas. La variante t6 tiene 6 capas y unos 8 millones de parametros, y opera sobre tokens de aminoacidos (vocabulario UR50D, de 50 tokens incluyendo residuos y simbolos especiales). ESM-2 se entrena con objetivos de modelado de lenguaje enmascarado sobre grandes bases de datos de secuencias proteicas (UniRef), lo que produce representaciones contextuales utiles para tareas downstream.

No se dispone de informacion sobre el proceso de ajuste fino aplicado por marianapaco: no se documentan el dataset, el numero de pasos, la funcion de perdida, ni si hubo entrenamiento supervisado, RLHF o DPO (este ultimo no aplica a un encoder de proteinas). Tampoco se detalla ninguna innovacion tecnica anadida sobre el modelo base. La unica informacion disponible es la relacion de herencia (`base_model`) y la licencia MIT.

## Capacidades

- Generacion de embeddings contextuales de secuencias de proteinas (representaciones por residuo y por secuencia), heredadas del modelo base ESM-2.
- Prediccion de propiedades o etiquetas especificas de proteinas, presumiblemente la tarea "ASPred" del nombre, aunque no se documenta cual es.
- Extraccion de caracteristicas para tareas downstream de bioinformatica (clasificacion, regresion sobre secuencias).
- No es un modelo generativo de texto: no produce lenguaje natural ni codigo.
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- No se documentan capacidades multilingues (opera sobre aminoacidos, no sobre idiomas).
- No se documenta modo thinking, vision ni audio.

## Casos de uso

- Clasificacion de secuencias proteicas: usar los embeddings del encoder para entrenar un clasificador ligero (por ejemplo, regresion logistica o una cabeza MLP) sobre familias o funciones de proteinas, aprovechando que el modelo ya ha sido ajustado sobre la tarea objetivo.
- Prediccion de propiedades fisicoquimicas: extraer representaciones por secuencia y alimentar un modelo de regresion para predecir estabilidad, solubilidad u otras propiedades, dado el bajo coste computacional de un encoder de 8M de parametros.
- Filtrado en pipelines de proteinas: integrar el modelo como etapa de scoring rapida en un pipeline de diseno o cribado de proteinas, donde el reducido tamano permite procesar lotes grandes en CPU o GPU modesta.
- Prototipado e investigacion: servir como baseline reproducible para comparar tecnicas de fine-tuning sobre ESM-2 en experimentos academicos.
- Extraccion de caracteristicas para busqueda de similitud: generar embeddings de secuencias y construir indices vectoriales para recuperar proteinas con representaciones proximas.
- Despliegue en entornos con recursos limitados: al tratarse de un modelo de ~8M de parametros, puede ejecutarse en CPU o en GPUs de consumo para inferencia por lotes en laboratorios sin infraestructura dedicada.
- Educacion y demostraciones: ejemplo didactico de ajuste fino de un modelo de proteinas con licencia permisiva.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa (fp32) para un modelo de ~8M de parametros; en fp16 o int8 el consumo es marginal (decenas o pocos cientos de MB).
- GPU recomendadas: cualquier GPU moderna sirve; no se requiere A100 ni H100. Una RTX 4090, RTX 3090 o incluso GPUs de gama baja son mas que suficientes.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU con al menos 1-2 GB de VRAM; tambien es viable en CPU.
- Opciones de despliegue: PyTorch con la libreria `transformers` (clase ESM), y en general cualquier runtime que soporte modelos Hugging Face. No se documenta soporte especifico de vLLM, llama.cpp, Ollama o TGI (herramientas orientadas a LLMs generativos, no a encoders de proteinas).
- Latencia y throughput: no disponibles; por el tamano, se espera un throughput alto en lotes, pero no hay datos publicados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ASPred-esm2-8M | ~8M | no disponible | prediccion sobre proteinas (no documentada) | MIT | Hugging Face |
| facebook/esm2_t6_8M_UR50D | ~8M | hasta 1024 residuos (segun ESM-2) | embeddings de proteinas | MIT | Hugging Face |
| facebook/esm2_t12_35M_UR50D | ~35M | hasta 1024 residuos (segun ESM-2) | embeddings de proteinas | MIT | Hugging Face |
| facebook/esm2_t33_650M_UR50D | ~650M | hasta 1024 residuos (segun ESM-2) | embeddings de proteinas | MIT | Hugging Face |

La comparativa se limita a variantes de la misma familia ESM-2, ya que no se dispone de datos de rendimiento del modelo ajustado ni de modelos comparables de la misma tarea concreta.

## Limitaciones y advertencias

- Model card practicamente vacia: no se documenta la tarea, el dataset de ajuste, el rendimiento ni las metricas, lo que impide validar su utilidad real.
- El repositorio ocupa 0.0 GB, lo que sugiere que los pesos pueden no estar disponibles o son incompletos; conviene verificar antes de usarlo.
- No es un modelo de lenguaje: no debe emplearse para generacion de texto, codigo, atencion al cliente ni tareas conversacionales.
- Riesgo de sobreajuste y de generalizacion limitada al dataset de ajuste, desconocido.
- Sesgos potenciales heredados del corpus de secuencias proteicas de ESM-2 (sobrerrepresentacion de proteinas bien estudiadas), no evaluados en este ajuste.
- Licencia MIT permisiva para uso comercial, pero sin garantias del autor sobre el modelo.
- Sin soporte documentado ni mantenimiento; el modelo tiene 0 likes y 58 descargas, lo que indica escasa validacion por la comunidad.
- No apto para produccion sin una evaluacion propia previa sobre la tarea concreta.

## Enlaces

- Hugging Face: https://huggingface.co/marianapaco/ASPred-esm2-8M
- Modelo base: https://huggingface.co/facebook/esm2_t6_8M_UR50D
