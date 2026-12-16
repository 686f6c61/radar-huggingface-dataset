# bisectgroup/NovoMolGen_t5gemma_157m_smiles_gpe_4bf15dd5

## Resumen

NovoMolGen_t5gemma_157m_smiles_gpe_4bf15dd5 es un checkpoint preentrenado de un modelo de lenguaje quimico basado en la arquitectura T5Gemma, desarrollado por bisectgroup dentro del proyecto NovoMolGen. El modelo esta orientado a la generacion de moleculas representadas como cadenas SMILES, un formato textual estandar para describir estructuras quimicas, y se enmarca en la tarea text2text-generation. Con 157.384.704 parametros, se situa en la gama de modelos ligeros, lo que facilita su despliegue en entornos con recursos limitados.

El checkpoint emplea una parametrizacion muP (maximal-update parameterization) con anchura base d_base = 384, lo que exige aplicar un multiplicador de lectura (logit_mult = 384 / d_model = 0.5 para este modelo con d_model = 768) antes de muestrear. La model card advierte explicitamente de que no debe usarse directamente con AutoModelForCausalLM o AutoModelForSeq2SeqLM sin ese ajuste, ya que la temperatura efectiva de los logits seria incorrecta. Se recomienda cargarlo mediante la funcion load_novomolgen, que instala el hook de escalado automaticamente.

Su relevancia actual radica en que cubre una tarea de nicho, la generacion molecular asistida por modelos de lenguaje, con una licencia permisiva Apache 2.0 y un tamano que permite experimentacion rapida. Sin embargo, la informacion publica disponible es muy escasa: no se documentan idiomas soportados, dataset de entrenamiento, contexto ni benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | T5Gemma (encoder-decoder transformer) |
| Parametros totales | 157.384.704 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura corresponde a T5Gemma, un modelo encoder-decoder de la familia T5 adaptado, segun los tags del repositorio, a text2text-generation. El checkpoint se ha entrenado bajo parametrizacion muP con anchura base d_base = 384 y una anchura del modelo de d_model = 768, lo que implica un factor de escala de lectura de 0.5. Esta tecnica, propia de muP, permite transferir hiperparametros entre anchuras y mantener una temperatura efectiva consistente, pero obliga a aplicar el multiplicador en la salida antes de muestrear.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal. El tag "smiles" sugiere que el entrenamiento se ha realizado sobre cadenas SMILES, y el tag "gpe" podria referirse a un esquema de generacion o prompt especifico, pero no hay detalles publicados.

## Capacidades

- Generacion de texto orientada a la representacion de moleculas en formato SMILES.
- Tarea text2text-generation, es decir, transformacion de una secuencia de entrada en una secuencia de salida.
- Preentrenamiento en el dominio quimico segun los tags del repositorio (chemistry, molecular-generation).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta capacidad multilingue.
- No se documenta modo de pensamiento, vision ni audio.

## Casos de uso

- Generacion de moleculas candidatas: el modelo puede producir cadenas SMILES a partir de una descripcion o prompt textual, lo que permite proponer estructuras quimicas para cribado virtual en fases tempranas de descubrimiento de farmacos.
- Aumento de datos quimicos: dado que es un modelo ligero de 157 millones de parametros, puede usarse para generar variantes sinteticas de moleculas y ampliar datasets de entrenamiento en tareas de prediccion de propiedades.
- Exploracion de espacio quimico: integrado en un pipeline de generacion condicionada, sirve para muestrear regiones del espacio SMILES no cubiertas por bases de datos existentes.
- Prototipado rapido en investigacion: su tamano reducido permite experimentar en una unica GPU de consumo, lo que lo hace adecuado para pruebas academicas de generacion molecular.
- Filtrado y pre-seleccion en pipelines de quimica computacional: puede generar candidatos que despues se evaluaran con simulaciones de docking o dinamica molecular, reduciendo el coste de cribado.
- Educacion y demostraciones: sirve como ejemplo practico de modelos de lenguaje de dominio especifico en quimica, con un checkpoint pequeno y licencia permisiva.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Con 157 millones de parametros, en precision completa (fp32) ocuparia aproximadamente 630 MB de pesos, y en fp16/bf16 alrededor de 315 MB, sin contar activaciones ni cache.
- GPU recomendadas: no disponible. Por tamano, cualquier GPU con al menos 2-4 GB de VRAM deberia ser suficiente en precision reducida.
- Cabe en GPU de consumo: previsiblemente si (por ejemplo, RTX 3060, RTX 4060 o superiores), aunque no hay datos oficiales que lo confirmen.
- Opciones de despliegue: la model card indica carga mediante load_novomolgen desde el repositorio del proyecto; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos suficientes para establecer una comparativa rigurosa con alternativas de la misma categoria. El modelo comparte espacio con otros modelos de lenguaje quimico para generacion de SMILES, pero no se han publicado cifras de rendimiento ni especificaciones comparables en la informacion disponible.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NovoMolGen_t5gemma_157m_smiles_gpe_4bf15dd5 | 157.384.704 | no disponible | Apache 2.0 | Hugging Face |
| Alternativas de generacion molecular | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Requiere aplicar el multiplicador muP de lectura (logit_mult = 0.5 para d_model = 768) antes de muestrear; usarlo directamente con AutoModelForCausalLM o AutoModelForSeq2SeqLM produce logits con temperatura efectiva incorrecta.
- No se documentan sesgos conocidos, pero al ser un modelo de dominio quimico entrenado sobre SMILES, puede reflejar sesgos del dataset de entrenamiento no especificado.
- Riesgo de alucinacion: como modelo generativo, puede producir cadenas SMILES sintacticamente validas pero quimicamente inestables o no sintetizables; se recomienda validacion posterior con herramientas quimicas.
- Limitaciones de contexto e idioma: no disponibles en la informacion publicada.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin restricciones copyleft, pero conviene revisar las condiciones del proyecto NovoMolGen.
- Caveat para produccion: la ausencia de benchmarks, de documentacion de contexto y de guias de despliegue estandar (vLLM, TGI) limita su uso directo en entornos productivos sin validacion previa.
- El repositorio ocupa 6.3 GB, lo que sugiere la presencia de artefactos adicionales ademas de los pesos; conviene revisar el contenido antes de descargarlo en entornos con espacio limitado.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_t5gemma_157m_smiles_gpe_4bf15dd5
- Repositorio del proyecto NovoMolGen: no disponible en la informacion proporcionada.
- Paper: no disponible.
- Blog o demo: no disponible.
