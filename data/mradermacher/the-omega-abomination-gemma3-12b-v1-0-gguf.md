# mradermacher/The-Omega-Abomination-Gemma3-12B-v1.0-GGUF

## Resumen

The-Omega-Abomination-Gemma3-12B-v1.0-GGUF es la distribucion en formato GGUF del modelo The-Omega-Abomination-Gemma3-12B-v1.0, un ajuste fino sobre Gemma 3 de 12B publicado por ReadyArt y cuantizado por mradermacher. El modelo esta orientado explicitamente a roleplay y contenido para adultos (ERP), con etiquetas de "nsfw", "explicit", "unaligned" y "dangerous" en el repositorio, lo que lo situa fuera del uso generalista y dentro de un nicho conversacional muy especifico.

El modelo base subyacente es Gemma 3 de Google en su variante de 11.765.792.256 parametros, una arquitectura transformer densa multimodal (la distribucion incluye ficheros mmproj para el proyector de vision). mradermacher ofrece unicamente cuantizaciones estaticas (no imatrix) en un rango de 4,9 GB (Q2_K) a 12,6 GB (Q8_0), lo que permite ejecutarlo en GPUs de consumo.

Su relevancia es limitada y acotada: se trata de una variante desalineada de un modelo abierto ampliamente disponible, con muy poca traccion (398 descargas, 1 like) y restricciones de licencia Gemma que condicionan su uso comercial. Es interesante como ejemplo de la ecosistema de ajustes finos "uncensored" sobre Gemma 3, no como modelo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso basado en Gemma 3 (multimodal con proyector de vision) |
| Parametros totales | 11.765.792.256 (~12B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Gemma 3) |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0; proyector multimodal mmproj-Q8_0 y mmproj-f16 |
| Idiomas soportados | en (ingles) |
| Licencia | gemma |
| Formato de pesos | GGUF (repo de 83,8 GB con todos los ficheros) |

## Arquitectura y entrenamiento

La arquitectura es la de Gemma 3 de 12B de Google: un transformer denso con atencion multi-cabeza estandar y soporte multimodal mediante un proyector de vision incluido en los ficheros mmproj. No es un modelo MoE ni hibrido. El modelo de 11,77 mil millones de parametros esta disenado originalmente por Google para tareas generales y multilingues, aunque esta variante concreta solo declara ingles.

El ajuste fino lo realizo ReadyArt sobre Gemma 3-12B, con un objetivo declarado de desalineacion ("unaligned") y roleplay explicito. No se han publicado en la informacion disponible datos sobre el dataset de ajuste, el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF, DPO o similares. Tampoco se documenta ningun metodo de cuantizacion especial mas alla de las cuantizaciones estaticas estandar de llama.cpp producidas por mradermacher (sin imatrix). Como innovacion tecnica destacable, solo la propia arquitectura Gemma 3 (que Google documento por separado) y la disponibilidad de proyector multimodal en GGUF para uso con llama.cpp.

## Capacidades

- Generacion de texto conversacional en ingles, orientada a roleplay y escenarios para adultos (ERP).
- Produccion de contenido explicito y NSFW, segun la propia model card.
- Capacidad multimodal de entrada via proyector de vision (mmproj), heredada de Gemma 3.
- Razonamiento y generacion de codigo heredados del modelo base, aunque no se garantiza que el ajuste fino los preserve y no hay benchmarks que lo verifiquen.
- Soporte multilenguas muy limitado: el repo declara exclusivamente ingles.
- No se documenta soporte de tool calling, function calling, agentes ni modo thinking en la informacion disponible.
- No se documentan capacidades de audio ni de generacion de imagenes.

## Casos de uso

- Roleplay conversacional para adultos: el modelo esta ajustado explicitamente para ERP y contenido NSFW en ingles, y las cuantizaciones Q4_K_M (7,4 GB) o Q5_K_M (8,5 GB) permiten ejecutarlo localmente en GPUs de 12-16 GB, manteniendo la conversacion privada sin servicios externos.
- Simulacion de personajes en aplicaciones de ficcion: puede integrarse en frontends de chat tipo SillyTavern o KoboldCpp, dado que las cuantizaciones GGUF son compatibles con llama.cpp y con los formatos de prompt de esas herramientas.
- Generacion de narrativa explicita: util para writers que necesitan borradores de escenas adultas en ingles, aprovechando el ajuste especifico sobre Gemma 3 y la ventana de contexto de Gemma 3 (no confirmada en este repo).
- Investigacion sobre alineacion y seguridad: este modelo sirve como caso de estudio de "un-alignment" sobre un modelo de Google, util para un equipo que estudie hasta que punto se puede revertir el comportamiento seguro de un modelo ajustandolo en dominio especifico.
- Pruebas de red teaming y evaluacion de filtros: al ser un modelo desalineado con licencia Gemma y publicado abiertamente, puede usarse para probar filtros de contenido y clasificadores de seguridad en pipelines propios.
- Despliegue local en estaciones de trabajo con GPU consumer: la cuantizacion Q4_K_S (7 GB) cabe en una RTX 3060 de 12 GB o en una RTX 4090, y con 8 GB en una RTX 3070/4060 Ti de 8 GB usando Q3_K_M (6,1 GB) o Q4_K_S en el limite.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 5 GB (Q2_K) y 13 GB (Q8_0) aproximadamente, segun el fichero; los cuantos recomendados Q4_K_S (7,0 GB) y Q4_K_M (7,4 GB) requieren del orden de 8-9 GB de VRAM incluyendo cache de contexto.
- GPU recomendadas: RTX 4090 (24 GB) para Q8_0 con contexto amplio; RTX 4080/4070/3090 (12-24 GB) para Q5_K_M o Q6_K; RTX 3080/4060 Ti (12-16 GB) para Q4_K_M.
- Cabe en consumer GPU: si, en placas de 8 GB con cuantizaciones Q3_K_M o Q4_K_S (con contexto moderado), y en GPUs de 12-16 GB con Q4_K_M o Q5_K_S.
- Opciones de despliegue: llama.cpp (nativo), Ollama, KoboldCpp, LM Studio, text-generation-webui; tambien via vLLM si se usa el modelo base no cuantizado. La model card indica compatibilidad con endpoints.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| The-Omega-Abomination-Gemma3-12B-v1.0-GGUF | 11,77B | no disponible | Gemma | Hugging Face, 398 descargas | Ajuste fino uncensored de Gemma 3-12B, solo ingles |
| Gemma 3-12B de Google (base) | 11,77B | no disponible en la info | Gemma | Ampliamente disponible | Modelo generalista multimodal y multilingue, sin ajuste NSFW |
| ReadyArt/The-Omega-Abomination-Gemma3-12B-v1.0 | 11,77B | no disponible | Gemma | Hugging Face | Version original sin cuantizar del mismo ajuste |
| mradermacher/...-i1-GGUF | 11,77B | no disponible | Gemma | Hugging Face | Cuantizaciones con imatrix, mayor calidad por tamano |

No hay benchmarks publicados que permitan comparar el rendimiento numerico con alternativas.

## Limitaciones y advertencias

- Contenido explicitamente NSFW y para adultos: no apto para productos de cara al publico general ni para uso en entornos de trabajo.
- El autor etiqueta el modelo como "unaligned" y "dangerous": los mecanismos de seguridad del modelo Gemma 3 original estan presumiblemente debilitados o ausentes, lo que aumenta el riesgo de respuestas inapropiadas o dañinas.
- Riesgo elevado de alucinacion en tareas factuales, agravado por el enfoque en roleplay y la falta de evaluacion.
- Idioma: solo ingles declarado. El ajuste fino se sobre un modelo multilingue pero el repo no garantiza comportamiento en castellano.
- Licencia Gemma: impone restricciones de uso comercial y obligaciones de la licencia de Google; ademas, el uso en contexto de contenido adulto puede chocar con las condiciones de la propia licencia.
- El autor del ajuste no publica datos de entrenamiento, dataset ni proceso, por lo que no se puede auditar el sesgo introducido.
- Tanto la baja traccion (398 descargas, 1 like) como la ausencia de evaluacion externa sugieren que no debe tratarse como modelo de produccion.
- No se documenta el manejo de system prompts, tool calling ni agentes, y es probable que el ajuste degradado hayan diezmado las capacidades generalistas de Gemma 3.
- El repositorio completo ocupa 83,8 GB: descargar solo el fichero cuantizado necesario.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/The-Omega-Abomination-Gemma3-12B-v1.0-GGUF
- Modelo base: https://huggingface.co/ReadyArt/The-Omega-Abomination-Gemma3-12B-v1.0
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/The-Omega-Abomination-Gemma3-12B-v1.0-i1-GGUF
- Lista de ficheros y descargas: https://hf.tst.eu/model#The-Omega-Abomination-Gemma3-12B-v1.0-GGUF
- Guia de uso de GGUF (README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- FAQ y peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Grafica de perplejidad de cuants de ikawrakow: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Empresa del autor: https://www.nethype.de/
