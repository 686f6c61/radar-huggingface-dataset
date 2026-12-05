# Jane-Duke-Music/Archmage

## Resumen

Archmage es un modelo de lenguaje conversacional publicado por el usuario Jane-Duke-Music en Hugging Face. El repositorio contiene unicamente pesos en formato GGUF (3,1 GB), lo que indica que se distribuye ya cuantizado para su uso con motores de inferencia como llama.cpp u Ollama. Los pesos en safetensors asociados al repositorio declaran 4.112.079.360 parametros totales, es decir, aproximadamente 4,1 mil millones, un tamano que encaja en la categoria de modelos pequenos aptos para hardware de consumo.

La model card publicada es practicamente vacia: solo incluye la declaracion de licencia GPL-3.0. No hay informacion sobre arquitectura, datos de entrenamiento, longitud de contexto, idiomas soportados ni procedimiento de alineacion. El autor tampoco ha publicado resultados de evaluacion ni documentacion adicional en el repositorio.

Por tanto, esta ficha se limita a reflejar los metadatos verificables del repositorio (tamano, formato, licencia, fecha de publicacion) y marca explicitamente como "no disponible" todo aquello que la informacion proporcionada no cubre. Cualquier evaluacion de calidad, rendimiento o idoneidad para produccion requeriria una inspeccion directa de los pesos y una bateria de pruebas propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 4.112.079.360 (aprox. 4,1 mil millones, segun safetensors) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo contiene pesos GGUF; no se detalla el nivel de cuantizacion) |
| Idiomas soportados | no disponible |
| Licencia | GPL-3.0 |
| Formato de pesos | GGUF (tamano del repo: 3,1 GB) |

## Arquitectura y entrenamiento

No disponible. La model card no describe la arquitectura (transformer, MoE, SSM o hibrida), ni el numero de tokens de entrenamiento, ni la composicion del dataset, ni si se aplicaron tecnicas de alineacion como RLHF, DPO o instruccion supervisada. El unico dato estructural verificable es el recuento de parametros en safetensors (4.112.079.360), que situa al modelo en la franja de 4B.

El tag "imatrix" en el repositorio sugiere que la cuantizacion GGUF se genero utilizando una matriz de importancia (importance matrix), una tecnica habitual en llama.cpp para reducir la perdida de calidad en cuantizaciones agresivas. Se trata, no obstante, de una inferencia a partir del tag, no de una afirmacion del autor.

## Capacidades

- Generacion de texto conversacional: el tag "conversational" indica que el modelo esta orientado a dialogos multi-turno, aunque no se especifica el formato de plantilla de chat.
- Compatibilidad con endpoints: el tag "endpoints_compatible" sugiere que puede servirse mediante la infraestructura de Inference Endpoints de Hugging Face.
- Razonamiento, codigo, matematicas, vision, audio, tool calling o modo thinking: no disponible; la informacion proporcionada no documenta ninguna de estas capacidades.
- Capacidades multilingues: no disponible.

## Casos de uso

Dado que no hay documentacion funcional, los siguientes escenarios son planteamientos generales para un modelo conversacional de ~4B en GGUF, no casos validados por el autor:

- Prototipado local de asistentes conversacionales: un modelo de 4B en GGUF puede ejecutarse en un portatil con GPU de gama media para experimentar con interfaces de chat sin coste de API.
- Despliegue en entornos con recursos limitados: el formato GGUF y el tamano de 3,1 GB permiten servir el modelo en CPU o en GPUs con poca VRAM, util para demos internas.
- Filtrado y clasificacion de texto: modelos pequenos se emplean habitualmente para tareas de etiquetado o moderacion previa a un modelo mayor; requeriria validacion empirica.
- Generacion de respuestas en aplicaciones de escritorio: integrable mediante llama.cpp u Ollama en herramientas ofimaticas o asistentes locales.
- Experimentacion academica: util como punto de partida para estudiar tecnicas de cuantizacion (el repo incluye tag imatrix) comparando calidad frente al modelo original.
- Evaluacion de licencias copyleft en pipelines: al ser GPL-3.0, sirve como caso de estudio para equipos que analizan implicaciones legales de integrar modelos con licencia fuerte en productos.

Ninguno de estos casos esta respaldado por documentacion del autor; deben tratarse como hipotesis a verificar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 4,1B parametros, una cuantizacion Q4_K_M ocuparia aproximadamente 2,5-2,8 GB; Q8_0 rondaria los 4,4 GB; FP16 requeriria unos 8,2 GB. Son estimaciones calculadas a partir del recuento de parametros, no datos del autor.
- GPU recomendadas: cualquier GPU consumer con 6-8 GB de VRAM (RTX 3060, RTX 4060, RTX 2070) deberia poder cargar cuantizaciones Q4-Q8. Para FP16 se recomienda 12 GB o mas (RTX 4070 Ti, RTX 3090).
- Cabe en GPU consumer: si, previsiblemente en la mayoria de tarjetas con 8 GB o mas usando cuantizacion.
- Opciones de despliegue: llama.cpp, Ollama, y potencialmente servidores compatibles con GGUF; el tag "endpoints_compatible" apunta a Hugging Face Inference Endpoints. No se confirma soporte de vLLM o TGI (estos suelen requerir safetensors y arquitecturas registradas).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento ni permite identificar con certeza la familia arquitectonica del modelo, por lo que no es posible establecer una comparacion rigurosa con alternativas de ~4B parametros (como Phi-3-mini, Llama 3.2 3B o Qwen2.5 3B). Cualquier comparacion seria especulativa.

## Limitaciones y advertencias

- Documentacion inexistente: la model card solo declara la licencia; no hay informacion sobre entrenamiento, sesgos, idiomas ni formato de prompt, lo que dificulta un uso responsable.
- Riesgo de alucinacion: desconocido y no evaluado; sin benchmarks no puede descartarse un comportamiento deficiente.
- Licencia GPL-3.0: es una licencia copyleft fuerte. Integrar el modelo en un producto propietario o distribuirlo junto con software puede obligar a liberar el codigo derivado bajo los mismos terminos; conviene revision legal antes de uso comercial.
- Procedencia y reproducibilidad: el autor es un usuario individual sin historial verificable en el repositorio (0 descargas, 0 likes en el momento de la consulta); no hay garantia de mantenimiento ni de que los pesos correspondan a un entrenamiento documentado.
- Idiomas y contexto: no disponibles; no debe asumirse soporte del castellano ni de ventanas de contexto largas.
- Formato unico GGUF: no se ofrecen safetensors originales en el repo, lo que limita el fine-tuning directo y la inspeccion de la arquitectura.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Jane-Duke-Music/Archmage

No se han encontrado otros enlaces (papers, blogs, repositorios de codigo o demos) en la informacion disponible.
