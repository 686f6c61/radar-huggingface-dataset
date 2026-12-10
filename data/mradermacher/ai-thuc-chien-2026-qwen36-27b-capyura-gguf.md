# mradermacher/ai-thuc-chien-2026-qwen36-27b-capyura-GGUF

## Resumen

`mradermacher/ai-thuc-chien-2026-qwen36-27b-capyura-GGUF` es una recopilacion de cuantizaciones GGUF estaticas generadas por mradermacher a partir del modelo `danny2507/ai-thuc-chien-2026-qwen36-27b-capyura`. No se trata de un modelo entrenado por mradermacher, sino de una distribucion de pesos ya convertidos al formato GGUF para su uso con llama.cpp y otras herramientas compatibles, lo que facilita la inferencia en hardware modesto sin necesidad de GPU de datacenter.

El modelo base tiene 27.320.697.856 parametros (aproximadamente 27,3 mil millones), lo que lo situa en la categoria de modelos de tamano medio-grande. El nombre sugiere un origen vinculado a la familia Qwen (posiblemente una variante de Qwen3 de 27B) y un ajuste fino orientado a vietnamita, aunque esta informacion no se confirma en la documentacion disponible. El repositorio incluye tambien ficheros `mmproj`, lo que indica que el modelo base incorpora capacidades multimodales (vision).

La relevancia de esta publicacion es practica: ofrece hasta 12 variantes de cuantizacion (desde Q2_K de 11,4 GB hasta Q8_0 de 29,2 GB) que permiten ejecutar un modelo de 27B en GPUs de consumo, algo inviable con los pesos completos en precision original. La licencia y los idiomas soportados no estan declarados en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el nombre sugiere familia Qwen, sin confirmar) |
| Parametros totales | 27.320.697.856 (~27,3 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, ademas de mmproj-Q8_0 y mmproj-f16 |
| Idiomas soportados | vietnamita (tag `vi` en Hugging Face); resto no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones) y safetensors (modelo base) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base en la documentacion proporcionada. El recuento de parametros (27,3 B) y la presencia de ficheros `mmproj` apuntan a un transformer multimodal con un proyector de vision, coherente con las variantes Qwen de esa escala. El nombre del repositorio incluye "qwen36-27b", lo que sugiere una base Qwen de 27B, pero no hay confirmacion oficial en la model card.

Respecto al entrenamiento, no se documentan el numero de tokens, la composicion del dataset ni si hubo fases de RLHF, DPO o ajuste supervisado. La unica informacion disponible es que mradermacher ha realizado cuantizaciones estaticas (sin imatrix ni weighted quants, segun indica el propio autor), lo que implica que la calidad de las cuantizaciones de baja precision puede ser inferior a la de variantes con importancia matricial. No se detalla ninguna innovacion tecnica adicional (atencion lineal, decodificacion especulativa, etc.).

## Capacidades

- Generacion de texto conversacional: el tag `conversational` confirma el uso previsto para dialogos multi-turno.
- Capacidades multimodales: la presencia de ficheros `mmproj` indica soporte de entrada de imagenes (vision) en el modelo base.
- Idiomas: el tag `vi` sugiere especializacion o soporte de vietnamita; el resto de idiomas no esta declarado.
- Compatibilidad con endpoints: el tag `endpoints_compatible` indica que puede servirse mediante infraestructura de inferencia estandar.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo thinking: no disponible.

## Casos de uso

- Despliegue local de un modelo de 27B en GPU de consumo: con la cuantizacion Q4_K_M (17,1 GB) puede ejecutarse en una RTX 4090 de 24 GB o en una RTX 3090, permitiendo prototipado sin coste de API.
- Asistente conversacional en vietnamita: el tag `vi` y el tag `conversational` lo hacen adecuado para chatbots orientados a ese idioma, siempre que se valide la calidad real con pruebas propias.
- Procesamiento de documentos con imagenes: gracias a los ficheros `mmproj`, puede emplearse en tareas de descripcion de imagenes o extraccion de informacion de capturas y formularios, aunque la calidad multimodal debe verificarse.
- Inferencia en CPU con llama.cpp: las variantes Q3_K_S (12,4 GB) y Q2_K (11,4 GB) permiten ejecucion en servidores sin GPU con RAM suficiente, util para entornos de bajo presupuesto.
- Fine-tuning posterior sobre los pesos base: el modelo original en safetensors puede servir como punto de partida para ajustes especificos de dominio, aunque requiere hardware de mayor capacidad.
- Entornos de investigacion con requisitos de reproducibilidad: al ser cuantizaciones estaticas documentadas con tamanos exactos, facilitan la comparacion de calidad entre niveles de compresion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 11,4 GB (Q2_K) y 29,2 GB (Q8_0); la opcion recomendada Q4_K_M ocupa 17,1 GB.
- GPU recomendadas: RTX 4090 o RTX 3090 (24 GB) para Q4_K_M y Q5_K_M; A100 o H100 para Q8_0 y para el modelo base sin cuantizar.
- Cabe en GPU de consumo: si, en tarjetas de 16-24 GB con cuantizaciones Q4 y Q5; Q8_0 requiere 32 GB o mas.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF; el tag `endpoints_compatible` sugiere soporte en plataformas de inferencia gestionada.
- Latencia y throughput: no disponibles.
- Nota: los ficheros `mmproj` anaden 0,7-1,0 GB adicionales si se usa la parte multimodal.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento ni especificaciones de modelos comparables que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- Licencia no declarada: no se puede confirmar si el uso comercial esta permitido; es imprescindible verificar la licencia del modelo base antes de usarlo en produccion.
- Cuantizaciones estaticas sin imatrix: el propio autor advierte que no ha generado weighted/imatrix quants, por lo que las variantes de baja precision (Q2_K, Q3_K) pueden degradar la calidad mas de lo habitual.
- Idiomas: solo se declara vietnamita; el rendimiento en castellano u otros idiomas no esta verificado.
- Riesgo de alucinacion: no documentado, pero inherente a los modelos generativos de esta escala; requiere validacion en dominios sensibles.
- Contexto: la longitud de contexto no esta disponible, lo que impide planificar casos de uso con documentos largos.
- Origen del modelo base: no hay model card detallada del autor original, lo que limita la trazabilidad del entrenamiento y de los sesgos.
- Los resultados de busqueda web proporcionados no guardan relacion con el modelo y no aportan informacion adicional.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/ai-thuc-chien-2026-qwen36-27b-capyura-GGUF
- Modelo base: https://huggingface.co/danny2507/ai-thuc-chien-2026-qwen36-27b-capyura
- Pagina de descargas del autor: https://hf.tst.eu/model#ai-thuc-chien-2026-qwen36-27b-capyura-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Analisis de tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
