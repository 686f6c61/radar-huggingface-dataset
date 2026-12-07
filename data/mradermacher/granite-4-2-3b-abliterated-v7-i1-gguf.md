# mradermacher/granite-4.2-3b-abliterated-v7-i1-GGUF

## Resumen

Granite-4.2-3b-abliterated-v7-i1-GGUF es una cuantizacion en formato GGUF del modelo Wednesdayse1/granite-4.2-3b-abliterated-v7, una variante "abliterated" (con las capas de rechazo suavizadas o eliminadas) del modelo Granite 4.2 de 3B de IBM. El trabajo de cuantizacion lo firma mradermacher, un autor habitual en el ecosistema GGUF, y emplea el metodo i1 (imatrix) para generar un amplio conjunto de cuantizaciones que van desde IQ1_S (1,0 GB) hasta Q6_K (3,1 GB).

El modelo base cuenta con 3.659.737.600 parametros reales (segun los safetensors del repositorio), lo que lo situa en la categoria de modelos pequenos optimizados para inferencia local. La cuantizacion esta pensada para ejecutarse con llama.cpp y derivados (Ollama, LM Studio, etc.) en hardware de consumo, desde portatiles hasta GPUs de gama media.

La relevancia de esta ficha radica en que combina dos tendencias: por un lado, la familia Granite de IBM, orientada a casos de uso empresariales y con foco en eficiencia; por otro, las variantes abliterated, que buscan reducir las negativas del modelo ante ciertas peticiones. Es importante senalar que la model card del repositorio no aporta informacion sobre licencia, idiomas, contexto ni benchmarks, por lo que buena parte de los datos tecnicos debe marcarse como no disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Granite 4.2 de IBM; detalles no disponibles) |
| Parametros totales | 3.659.737.600 |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K_S, i1-Q2_K, i1-IQ3_XXS, i1-IQ3_XS, i1-Q3_K_S, i1-IQ3_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-IQ4_NL, i1-Q4_0, i1-Q4_K_S, i1-Q4_K_M, i1-Q4_1, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K |
| Idiomas soportados | en (segun la model card) |
| Licencia | no disponible |
| Formato de pesos | GGUF (con fichero imatrix para generar cuantizaciones propias) |

## Arquitectura y entrenamiento

La model card del repositorio de cuantizacion no documenta la arquitectura interna del modelo base. Por el nombre y el origen (Wednesdayse1/granite-4.2-3b-abliterated-v7) se trata de una variante del modelo Granite 4.2 de 3B de IBM, un transformer denso de aproximadamente 3,66 mil millones de parametros. El calificativo "abliterated" indica que se han aplicado tecnicas de abliteracion para reducir el comportamiento de rechazo del modelo original, un proceso que normalmente implica identificar y modular las direcciones de activacion asociadas a las respuestas negativas.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron fases de RLHF o DPO en el modelo base. Tampoco se detalla ninguna innovacion tecnica especifica (atencion lineal, decodificacion especulativa, etc.) en la informacion proporcionada. La cuantizacion i1 utiliza un fichero imatrix (matriz de importancia) para ponderar mejor los pesos durante la compresion, lo que en la practica suele mejorar la calidad de las cuantizaciones de baja precision frente a las estaticas.

## Capacidades

- Generacion de texto conversacional: el tag "conversational" del repositorio indica que el modelo esta orientado a dialogos multi-turno.
- Razonamiento general y respuesta a instrucciones, heredado del modelo Granite 4.2 de 3B.
- Generacion de codigo y tareas de matematicas basicas, asumiendo las capacidades tipicas de un modelo de 3B de la familia Granite (no verificado en la informacion disponible).
- Compatibilidad con endpoints (tag "endpoints_compatible"), lo que facilita su despliegue en plataformas de inferencia.
- Capacidades multilingues limitadas al ingles segun la model card; no se confirma soporte de castellano.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito.
- Al ser una variante abliterated, se espera una menor tasa de rechazos ante peticiones que el modelo original rechazaria, aunque este comportamiento no esta cuantificado en la informacion disponible.

## Casos de uso

- Asistente conversacional local: el modelo puede ejecutarse en un portatil con llama.cpp u Ollama usando la cuantizacion Q4_K_M (2,3 GB), gestionando dialogos multi-turno en ingles con una huella de memoria reducida.
- Prototipado rapido en entornos sin GPU: las cuantizaciones IQ2 o Q2_K (1,2-1,6 GB) permiten probar flujos conversacionales en CPU con requisitos minimos de RAM.
- Generacion de texto en aplicaciones de escritorio: integrable mediante la libreria transformers o llama.cpp en herramientas de escritorio que necesiten generacion de texto sin conexion.
- Filtrado y clasificacion de textos: un modelo de 3B cuantizado a Q4 puede procesar lotes de documentos en local para tareas de etiquetado o resumen simple, con coste energetico bajo.
- Investigacion sobre alineacion y abliteracion: util para estudiar como la eliminacion de capas de rechazo afecta al comportamiento del modelo en dominios sensibles, comparando con el modelo base no abliterated.
- Despliegue en entornos con recursos limitados: gracias al tag endpoints_compatible y al formato GGUF, puede servirse con backends ligeros en contenedores pequenos, aunque la falta de datos de licencia obliga a verificar los terminos antes de uso comercial.
- Educacion y experimentacion: sirve como modelo de referencia para aprender a cuantizar, comparar tipos de cuantizacion (IQ frente a Q_K) y medir el impacto en calidad usando el fichero imatrix incluido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 1,0 GB (IQ1_S) y 3,1 GB (Q6_K) solo para los pesos; anadir aproximadamente 0,5-1,5 GB adicionales para el contexto KV segun la longitud de contexto configurada (no documentada).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para cuantizaciones Q4; RTX 3060, RTX 4060, RTX 4090 o superiores para mayor velocidad; A100/H100 no son necesarias para un modelo de este tamano.
- Cabe en GPU de consumo: si, practicamente en cualquier GPU moderna con 4-8 GB de VRAM, e incluso en iGPU con RAM compartida usando cuantizaciones bajas.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y cualquier runtime compatible con GGUF; el tag endpoints_compatible sugiere tambien despliegue en plataformas de inferencia gestionada.
- Latencia y throughput: no disponibles en la informacion proporcionada; en un modelo de 3B cuantizado a Q4 en una RTX 4090 se espera un throughput alto, pero no se aportan cifras verificables.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| granite-4.2-3b-abliterated-v7-i1-GGUF (este) | 3,66 B | no disponible | no disponible | GGUF (i1) | Variante abliterated cuantizada por mradermacher |
| granite-4.2-3b (original de IBM) | ~3,66 B | no disponible en esta ficha | no disponible en esta ficha | safetensors / GGUF | Modelo base sin abliterar; comportamiento de rechazo estandar |
| mradermacher/granite-4.2-3b-abliterated-v7-GGUF | 3,66 B | no disponible | no disponible | GGUF (estatico) | Misma base, cuantizaciones estaticas en lugar de i1 |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- La model card no especifica licencia, lo que impide confirmar si el uso comercial esta permitido; es imprescindible verificar la licencia del modelo base (Wednesdayse1/granite-4.2-3b-abliterated-v7) y del Granite original de IBM antes de cualquier despliegue en produccion.
- El modelo solo declara soporte de ingles; el rendimiento en castellano u otros idiomas no esta garantizado.
- Al ser una variante abliterated, el modelo puede generar contenido que el modelo original rechazaria; esto incrementa el riesgo de respuestas inapropiadas, sesgadas o daninas y exige filtros adicionales en produccion.
- Riesgo de alucinacion inherente a los modelos de 3B: la capacidad de razonamiento y la fidelidad factual son limitadas en comparacion con modelos mayores.
- No se documentan sesgos conocidos ni evaluaciones de seguridad para esta variante; la ausencia de benchmarks impide estimar su calidad real frente al modelo base.
- Las cuantizaciones de muy baja precision (IQ1, IQ2, Q2_K) degradan notablemente la calidad; la propia model card advierte que IQ1_S es "for the desperate" y que Q2_K_S es de "very low quality".
- El repositorio tiene 42,9 GB por la acumulacion de todas las cuantizaciones; conviene descargar solo el fichero GGUF necesario y no clonar el repositorio completo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/granite-4.2-3b-abliterated-v7-i1-GGUF
- Modelo base: https://huggingface.co/Wednesdayse1/granite-4.2-3b-abliterated-v7
- Cuantizaciones estaticas: https://huggingface.co/mradermacher/granite-4.2-3b-abliterated-v7-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#granite-4.2-3b-abliterated-v7-i1-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico comparativo de cuantizaciones de ikawrakow: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/ (enlace truncado en la model card)
