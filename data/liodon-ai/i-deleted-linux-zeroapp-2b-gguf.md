# liodon-ai/I-Deleted-Linux-ZeroApp-2B-GGUF

## Resumen

I-Deleted-Linux-ZeroApp-2B-GGUF es una coleccion de cuantizaciones en formato GGUF del modelo base alesha-pro/I-Deleted-Linux-ZeroApp-2B, publicada por Liodon AI. El modelo original es un transformer de 2.516.756.480 parametros (aproximadamente 2,5 mil millones) orientado a generacion de texto conversacional. Esta version cuantizada esta pensada para inferencia local en llama.cpp, Ollama, LM Studio y Jan, lo que permite ejecutarlo en hardware de consumo.

La relevancia de esta publicacion es practica: ofrece siete variantes de cuantizacion (desde Q2_K de 1,04 GB hasta Q8_0 de 2,68 GB) con estimaciones de VRAM que van de 1 a 3 GB, lo que sitúa el modelo al alcance de practicamente cualquier GPU consumer e incluso de CPU. El repositorio acumula 1079 descargas, aunque no registra likes.

La informacion disponible sobre el modelo base es muy limitada: no se detallan la arquitectura interna, los datos de entrenamiento ni el contexto maximo. La licencia figura como "other" tanto en el modelo base como en la cuantizacion, sin que se especifiquen los terminos concretos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (detalle no disponible); formato GGUF para llama.cpp |
| Parametros totales | 2.516.756.480 (~2,5 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_M, Q4_0, Q4_K_M, Q5_K_M, Q6_K, Q8_0 (y variantes iMatrix en repo aparte) |
| Idiomas soportados | no disponible |
| Licencia | other (terminos no especificados) |
| Formato de pesos | GGUF |
| Modelo base | alesha-pro/I-Deleted-Linux-ZeroApp-2B |
| Cuantizador | liodon-ai |
| Tamano del repo | 11,9 GB |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base mas alla de que se trata de un transformer de aproximadamente 2,5 mil millones de parametros destinado a generacion de texto. La model card de la cuantizacion no detalla el numero de capas, dimensiones ocultas, mecanismo de atencion ni si emplea alguna variante como atencion lineal o decodificacion especulativa.

Tampoco se documentan los datos de entrenamiento: no hay informacion sobre el numero de tokens, la composicion del dataset, ni si se aplicaron tecnicas de alineacion como RLHF o DPO. La unica informacion tecnica concreta es el proceso de cuantizacion, que produce variantes de 2 a 8 bits mediante llama.cpp. Se menciona un repositorio adicional con cuantizaciones sub-4-bit calibradas con iMatrix para mayor calidad.

## Capacidades

- Generacion de texto conversacional (pipeline_tag: text-generation, tag "conversational").
- Inferencia local mediante llama.cpp, Ollama, LM Studio y Jan.
- Compatibilidad con endpoints (tag endpoints_compatible).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta capacidad multilingue especifica.
- No se documentan capacidades especiales como modo thinking, vision o audio.

## Casos de uso

- Prototipado local de asistentes conversacionales: con la variante Q4_K_M (1,56 GB) el modelo cabe en cualquier GPU con 2 GB de VRAM, lo que permite iterar rapidamente en un portatil sin depender de la nube.
- Despliegue en dispositivos de gama baja: la variante Q2_K (1,04 GB) permite ejecutar el modelo en equipos con recursos muy limitados o incluso en CPU, util para demos y pruebas de concepto.
- Experimentacion con pipelines de llama.cpp: sirve como modelo de pruebas para validar integraciones con llama-cli, servidores compatibles con la API de OpenAI y herramientas como LM Studio.
- Generacion de texto offline: al no requerir conexion, encaja en entornos con requisitos de privacidad donde los datos no deben salir del equipo.
- Evaluacion comparativa de cuantizaciones: las siete variantes permiten medir el impacto de la cuantizacion en calidad y latencia sobre un mismo modelo base.
- Educacion y aprendizaje: su tamano reducido lo hace adecuado para estudiar el funcionamiento de modelos de lenguaje y el formato GGUF en cursos o talleres.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada segun la model card: ~1 GB (Q2_K, Q3_K_M), ~2 GB (Q4_0, Q4_K_M, Q5_K_M, Q6_K), ~3 GB (Q8_0).
- GPU recomendadas: cualquier GPU consumer con al menos 2-3 GB de VRAM (por ejemplo, GTX 1650, RTX 3050, RTX 4060); tambien cabe en iGPU y CPU.
- Cabe en GPU consumer: si, en practicamente todas las GPU modernas, y en CPU con suficiente RAM.
- Opciones de despliegue: llama.cpp (llama-cli), Ollama, LM Studio, Jan y servidores compatibles con endpoints.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| I-Deleted-Linux-ZeroApp-2B-GGUF | ~2,5 B | no disponible | other | GGUF | Hugging Face |
| Modelo base alesha-pro/I-Deleted-Linux-ZeroApp-2B | ~2,5 B | no disponible | other | safetensors (presumible) | Hugging Face |
| Alternativas de ~2-3 B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento ni de modelos comparables documentados en la informacion proporcionada para establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- La licencia "other" no especifica terminos; es necesario consultar el modelo base antes de cualquier uso comercial.
- No hay informacion sobre sesgos, datos de entrenamiento ni evaluaciones de seguridad.
- Riesgo de alucinacion inherente a modelos de este tamano, agravado por la falta de benchmarks publicados.
- Las cuantizaciones de 2 y 3 bits (Q2_K, Q3_K_M) degradan la calidad respecto a Q4_K_M o superiores; para produccion se recomienda Q4_K_M como minimo.
- No se documenta la longitud de contexto, por lo que no se puede garantizar el manejo de conversaciones largas.
- No se documentan los idiomas soportados; el rendimiento en castellano es desconocido.
- El nombre del modelo ("I-Deleted-Linux-ZeroApp") no aporta informacion sobre su proposito real; conviene validar su comportamiento antes de integrarlo.
- No hay likes ni documentacion adicional del autor que permita evaluar la fiabilidad del modelo base.

## Enlaces

- Repositorio GGUF: https://huggingface.co/liodon-ai/I-Deleted-Linux-ZeroApp-2B-GGUF
- Modelo base: https://huggingface.co/alesha-pro/I-Deleted-Linux-ZeroApp-2B
- Repositorio iMatrix (mencionado en la model card): https://huggingface.co/liodon-ai/I-Deleted-Linux-ZeroApp-2B-imatrix-GGUF
- Perfil del cuantizador: https://huggingface.co/liodon-ai
