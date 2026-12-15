# EmogheneAkpomedaye/BioMistral-7B-GGUF

## Resumen

BioMistral-7B-GGUF es una conversion a formato GGUF del modelo BioMistral-7B, un modelo de lenguaje de 7.241.732.096 parametros desarrollado por el grupo BioMistral y publicado en este repositorio por el usuario EmogheneAkpomedaye. Se trata de un ajuste de dominio (further pre-training) sobre Mistral-7B-Instruct-v0.1 entrenado con texto biomedico de PubMed Central Open Access, orientado a tareas de generacion de texto y respuesta a preguntas en el ambito medico y biologico.

El modelo parte de la arquitectura Mistral (transformer decoder-only) con una longitud de contexto de 2048 tokens, y esta disponible en 9 idiomas segun los metadatos del Hub: frances, ingles, aleman, neerlandes, espanol, portugues, polaco, rumano e italiano. La relevancia de esta ficha radica en que ofrece una version cuantizada en GGUF de un modelo especializado en dominio biomedico, lo que facilita su despliegue en entornos con recursos limitados mediante llama.cpp u Ollama.

El repositorio tiene un tamano de 45.5 GB, lo que sugiere la presencia de multiples ficheros GGUF con distintos niveles de cuantizacion, aunque la model card no detalla los nombres ni los parametros exactos de cada uno de ellos. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Mistral-7B-Instruct-v0.1) |
| Parametros totales | 7.241.732.096 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 tokens |
| Tipos de cuantizacion | GGUF (niveles concretos no disponibles en la model card); el modelo original ofrece AWQ (q_group_size 128, w_bit 4, versiones GEMM y GEMV) y BnB 4/8 bits |
| Idiomas soportados | fr, en, de, nl, es, pt, pl, ro, it |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repositorio); el modelo original en safetensors |

## Arquitectura y entrenamiento

BioMistral-7B se construye sobre Mistral-7B-Instruct-v0.1 mediante further pre-training con datos textuales de PubMed Central Open Access (con licencias CC0, CC BY, CC BY-SA y CC BY-ND). El entrenamiento se realizo en el supercomputador frances Jean Zay del CNRS. No se dispone en la informacion proporcionada del numero exacto de tokens de entrenamiento, de la composicion detallada del dataset ni de si se aplicaron tecnicas de RLHF o DPO adicionales.

La familia BioMistral incluye variantes obtenidas mediante tecnicas de fusion de modelos (DARE, TIES, SLERP) y versiones cuantizadas con AWQ y bitsandbytes. La model card reporta que el modelo original en FP16/BF16 ocupa aproximadamente 15.02 GB de VRAM, mientras que la version AWQ de 4 bits reduce el uso a 4.68 GB con distintos factores de tiempo de inferencia (x1.41 en GEMM y x10.30 en GEMV).

## Capacidades

- Generacion de texto en dominio biomedico y medico, con respuesta a preguntas (QA) sobre conocimiento clinico y biologico.
- Capacidades multilingues en 9 idiomas (fr, en, de, nl, es, pt, pl, ro, it), evaluadas en el paper original mediante traduccion automatica de benchmarks medicos.
- Razonamiento y respuesta a preguntas de opcion multiple en tareas de QA medico.
- Compatibilidad con endpoints (tag endpoints_compatible) y uso conversacional.
- No se documenta soporte explicito de tool calling, function calling, agentes o modos de razonamiento extendido en la informacion disponible.
- No se documentan capacidades de vision, audio ni otras modalidades.

## Casos de uso

- Investigacion biomedica asistida: el modelo puede responder preguntas sobre literatura cientifica y conceptos medicos gracias a su pre-entrenamiento sobre PubMed Central, siendo util como herramienta de exploracion para investigadores.
- Soporte a la revision de literatura: dado su entrenamiento en texto de PubMed, puede resumir y explicar conceptos de articulos cientificos en varios idiomas, facilitando la busqueda y comprension de informacion.
- Educacion medica y formacion: puede emplearse como asistente de estudio para estudiantes de medicina y biologia, generando explicaciones y respondiendo preguntas de opcion multiple en el ambito de la salud.
- Evaluacion multilingue de modelos medicos: el modelo sirve como referencia para investigar la generalizacion multilingue en dominio clinico, dado que el paper original evalua 7 idiomas adicionales al ingles.
- Despliegue en entornos con recursos limitados: al estar en formato GGUF, puede ejecutarse en hardware modesto mediante llama.cpp u Ollama, lo que permite prototipado rapido en estaciones de trabajo sin GPU de gran capacidad.
- Investigacion sobre sesgos y alineacion en modelos medicos: el modelo puede utilizarse como objeto de estudio para analizar sesgos y riesgos en LLM de dominio sanitario, tal como advierte la model card.
- Generacion de texto tecnico en ciencias de la salud: puede asistir en la redaccion de borradores de contenido biologico o medico, siempre con supervision humana y fuera de entornos clinicos reales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona que el paper original evalua el modelo en 10 tareas de QA medico en ingles y en 7 idiomas adicionales, pero no incluye las cifras concretas en el contenido proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo original en FP16/BF16 requiere aproximadamente 15.02 GB; la version AWQ de 4 bits requiere 4.68 GB; BnB 4 bits 5.03 GB y BnB 8 bits 8.04 GB. Para las cuantizaciones GGUF del repositorio no se especifican tamanos concretos, pero al tratarse de un modelo de 7B se espera que las versiones Q4 ocupen del orden de 4-5 GB.
- GPU recomendadas: para FP16 se recomienda al menos una GPU con 16 GB o mas (A100, H100, RTX 4090, RTX A6000); para cuantizaciones de 4 bits son suficientes GPUs consumer con 8 GB o mas.
- Cabe en GPU consumer: si, en configuraciones cuantizadas de 4 bits en GPUs como RTX 3060, RTX 4060, RTX 4070 o superiores.
- Opciones de despliegue: llama.cpp y Ollama para los ficheros GGUF; vLLM, TGI y Transformers para el modelo original en safetensors; tambien compatible con endpoints.
- Latencia y throughput: la model card reporta factores de tiempo relativos para el modelo original (x1.00 para FP16, x1.41 para AWQ GEMM, x3.25 para BnB 4 bits, x4.34 para BnB 8 bits, x10.30 para AWQ GEMV), pero no se proporcionan valores absolutos de latencia ni throughput para las versiones GGUF.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BioMistral-7B-GGUF | 7.24B | 2048 | Biomedico | Apache 2.0 | GGUF en Hugging Face |
| BioMistral-7B (original) | 7.24B | 2048 | Biomedico | Apache 2.0 | Safetensors en Hugging Face |
| Mistral-7B-Instruct-v0.1 | 7.24B | 2048 | Generalista | Apache 2.0 | Safetensors en Hugging Face |
| BioMistral-7B-DARE / TIES / SLERP | 7.24B | 2048 | Biomedico | Apache 2.0 | Safetensors en Hugging Face |

No se dispone en la informacion proporcionada de datos de rendimiento comparativo entre estas variantes ni frente a otros modelos medicos de codigo abierto.

## Limitaciones y advertencias

- La model card incluye un aviso explicito: el modelo no ha sido alineado para transmitir conocimiento medico de forma segura o adecuada en entornos profesionales, y se desaconseja su uso en contextos clinicos reales sin alineacion especifica y ensayos controlados.
- Riesgo de sesgos inherentes no evaluados exhaustivamente.
- El rendimiento no ha sido evaluado en entornos clinicos reales.
- Se recomienda su uso estrictamente como herramienta de investigacion y no para produccion en generacion de lenguaje con fines sanitarios o profesionales.
- La longitud de contexto es limitada (2048 tokens), lo que restringe el procesamiento de documentos largos.
- No se documentan capacidades de tool calling ni de agentes, lo que limita su integracion en flujos automatizados complejos.
- La licencia Apache 2.0 permite uso comercial, pero las advertencias de la model card restringen el uso en aplicaciones medicas profesionales.
- El repositorio GGUF tiene 0 descargas y 0 likes, sin evidencia de validacion comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/EmogheneAkpomedaye/BioMistral-7B-GGUF
- Modelo original BioMistral-7B: https://huggingface.co/BioMistral/BioMistral-7B
- Variante DARE: https://huggingface.co/BioMistral/BioMistral-7B-DARE
- Variante TIES: https://huggingface.co/BioMistral/BioMistral-7B-TIES
- Variante SLERP: https://huggingface.co/BioMistral/BioMistral-7B-SLERP
- Modelo base Mistral-7B-Instruct-v0.1: https://huggingface.co/mistralai/Mistral-7B-Instruct-v0.1
- Paper (arXiv 2402.10373): https://arxiv.org/abs/2402.10373
- Repositorio Transformers: https://github.com/huggingface/transformers
