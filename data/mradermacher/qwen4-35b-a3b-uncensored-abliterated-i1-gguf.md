# mradermacher/Qwen4-35B-A3B-Uncensored-Abliterated-i1-GGUF

## Resumen

Qwen4-35B-A3B-Uncensored-Abliterated-i1-GGUF es una cuantizacion en formato GGUF realizada por mradermacher sobre el modelo dongfangshuo/Qwen4-35B-A3B-Uncensored-Abliterated, que a su vez deriva de la familia Qwen4 de Alibaba. Se trata de un modelo de arquitectura Mixture of Experts (MoE) con 35.000 millones de parametros nominales y aproximadamente 3.000 millones de parametros activos por token, lo que lo situa en la gama de modelos eficientes en inferencia pese a su tamano total. El modelo base ha sido sometido a un proceso de "abliteration" (eliminacion de las capas de rechazo aprendidas durante el alineamiento) y se presenta como "uncensored", orientado a usos creativos y roleplay sin las restricciones habituales de seguridad.

La relevancia de esta ficha radica en que combina tres caracteristicas poco frecuentes en un mismo artefacto: arquitectura MoE con bajo coste de activacion, capacidades multimodales (vision) y modo de razonamiento explicito (thinking). Ademas, mradermacher proporciona una bateria amplia de cuantizaciones con imatrix, desde IQ1_S (20,8 GB) hasta Q5_K_M (41,1 GB), lo que permite desplegarlo en hardware muy diverso.

Conviene senalar que los datos disponibles sobre el modelo base son escasos y que no se han publicado resultados de benchmarks en la informacion proporcionada. Esta ficha se limita a lo verificable a partir de la model card y de los metadatos de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Mixture of Experts), multimodal con vision |
| Parametros totales | 56.376.690.560 (dato real de safetensors); nominal 35B-A3B |
| Parametros activos | aproximadamente 3.000 millones (segun denominacion A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, IQ3_XS, IQ3_M, Q3_K_S, IQ3_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_K_S, Q4_1, Q4_K_M, Q5_K_S, Q5_K_M (imatrix) |
| Idiomas soportados | en, zh, ja, ko, ar, es, fr, ru, it, hi, th, vi |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con fichero imatrix separado; mmproj en el repositorio estatico) |

## Arquitectura y entrenamiento

El modelo es un transformer con arquitectura Mixture of Experts, segun los tags qwen4_moe y moe de la model card. La denominacion 35B-A3B indica 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token, aunque el recuento real de safetensors asciende a 56.376.690.560 parametros, cifra que probablemente incluye el codificador visual y posibles parametros no activos del router. El modelo base incorpora capacidades multimodales (vision) y un modo de razonamiento explicito (thinking).

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo original. El proceso de abliteration aplicado por dongfangshuo elimina las direcciones de activacion asociadas al rechazo, lo que reduce la tendencia del modelo a negarse a responder. mradermacher ha generado las cuantizaciones con imatrix (calibracion de importancia por tensor), lo que mejora la calidad respecto a cuantizaciones estaticas del mismo tamano. Los ficheros mmproj necesarios para la parte visual se alojan en el repositorio estatico asociado.

## Capacidades

- Generacion de texto conversacional y creativo, incluyendo roleplay sin filtros de rechazo.
- Razonamiento multi-paso mediante modo thinking (etiquetas think).
- Procesamiento de imagenes (vision) a traves de los ficheros mmproj del repositorio estatico.
- Soporte multilingue en 12 idiomas: ingles, chino, japones, coreano, arabe, espanol, frances, ruso, italiano, hindi, tailandes y vietnamita.
- Capacidad de function calling y tool calling heredada del modelo base Qwen4 (no documentada explicitamente en la model card).
- Uso en agentes y pipelines conversacionales multi-turno.
- Generacion de codigo y matematicas (capacidad esperable en la familia Qwen, aunque no verificada en la informacion disponible).

## Casos de uso

- Roleplay y narrativa interactiva: la abliteration elimina las capas de rechazo, lo que permite explorar tramas y personajes sin que el modelo se niegue a continuar; el modo thinking ayuda a mantener coherencia argumental en sesiones largas.
- Generacion creativa sin restricciones: escritura de ficcion, guiones o dialogos con tematicas adultas o controvertidas donde los modelos alineados suelen declinar; adecuado para entornos controlados de investigacion creativa.
- Asistente multimodal de escritorio: con los ficheros mmproj y una cuantizacion Q4_K_M (37 GB) puede procesar capturas de pantalla o documentos escaneados y responder preguntas sobre ellos en local.
- Analisis de imagenes en idiomas no ingleses: al soportar espanol, arabe, hindi o tailandes, resulta util para describir o extraer informacion de imagenes en mercados multilinguales.
- Despliegue en hardware de gama alta para investigacion: las cuantizaciones IQ2 o Q3 (22-31 GB) permiten ejecutar el modelo en una sola GPU de 24-48 GB con llama.cpp, util para experimentos de alineamiento y seguridad.
- Chatbot de atencion al cliente sin censura corporativa: en escenarios donde se requiere responder a consultas sensibles (salud, legal, finanzas) sin evasivas, el modelo puede mantener conversaciones directas, aunque requiere supervision humana.
- Prototipado de agentes con tool calling: integrable en pipelines que necesiten razonamiento multi-paso y llamadas a funciones, aprovechando los aproximadamente 3.000 millones de parametros activos para reducir latencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada segun cuantizacion: IQ1_S 20,8 GB; IQ2_M 25,0 GB; IQ3_M 28,2 GB; IQ4_XS 32,0 GB; Q4_K_M 37,0 GB; Q5_K_M 41,1 GB. Anadir aproximadamente 1-2 GB para el contexto y el mmproj visual.
- GPU recomendadas: A100 80 GB o H100 para cuantizaciones Q5 y superiores con contexto largo; A100 40 GB o RTX 6000 Ada para Q4_K_M; RTX 4090 (24 GB) solo para IQ1/IQ2 con contexto reducido.
- Cabe en GPU de consumo: si, en RTX 3090/4090 (24 GB) unicamente con cuantizaciones IQ1_S a IQ2_M y contexto limitado; para Q4_K_M se requiere una GPU de 48 GB o repartir entre dos GPU.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF; los pesos originales en transformers requieren vLLM o TGI.
- Latencia y throughput: no disponibles; al ser MoE con aproximadamente 3.000 millones de parametros activos, se espera un throughput notablemente superior al de un modelo denso de 35B, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-Abliterated (este) | 56,4B reales (35B nominales) | ~3B | no disponible | Apache 2.0 | GGUF, safetensors |
| Qwen4-35B-A3B (base oficial) | 35B nominales | ~3B | no disponible | Apache 2.0 | safetensors |
| Modelos densos de 30-35B (p. ej. familia Llama o Qwen) | 30-35B | 30-35B | variable | variable | safetensors, GGUF |

La ventaja principal frente a un denso de 35B es el coste de inferencia: al activar solo unos 3.000 millones de parametros, el throughput se aproxima al de un modelo de 3B con la calidad de uno mucho mayor. Frente al Qwen4-35B-A3B oficial, la diferencia es la abliteration (sin capas de rechazo) y la disponibilidad de cuantizaciones GGUF con imatrix. No se dispone de datos de benchmarks para establecer comparaciones cuantitativas de calidad.

## Limitaciones y advertencias

- La abliteration elimina los mecanismos de rechazo, por lo que el modelo puede generar contenido danino, ilegal o sexualmente explicito; no es apto para produccion sin filtros externos.
- Riesgo elevado de alucinacion, agravado por la falta de benchmarks publicados que validen su fiabilidad.
- No se dispone de informacion sobre la longitud de contexto real, lo que impide planificar aplicaciones con ventanas largas.
- El recuento real de parametros (56,4B) difiere de la denominacion comercial (35B), lo que afecta a los requisitos de memoria.
- La licencia Apache 2.0 permite uso comercial, pero el contenido generado puede infringir normativas locales (por ejemplo, en la UE) y la responsabilidad recae en el desplegador.
- Los ficheros mmproj para vision estan en el repositorio estatico, no en este; sin ellos el modelo funciona solo como texto.
- El modelo base tiene pocas descargas y likes (2), lo que sugiere poca validacion comunitaria.
- No hay garantia de soporte de tool calling ni de calidad en codigo o matematicas, al no estar documentado.

## Enlaces

- Repositorio Hugging Face (esta cuantizacion): https://huggingface.co/mradermacher/Qwen4-35B-A3B-Uncensored-Abliterated-i1-GGUF
- Modelo base: https://huggingface.co/dongfangshuo/Qwen4-35B-A3B-Uncensored-Abliterated
- Cuantizaciones estaticas (incluye mmproj): https://huggingface.co/mradermacher/Qwen4-35B-A3B-Uncensored-Abliterated-GGUF
- Pagina de descargas de mradermacher: https://hf.tst.eu/model#Qwen4-35B-A3B-Uncensored-Abliterated-i1-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
