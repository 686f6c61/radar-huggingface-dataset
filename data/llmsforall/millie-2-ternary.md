# llmsforall/Millie-2-Ternary

## Resumen

Millie 2 Ternary es un ajuste fino (finetune) del modelo Qwen/Qwen3.8-Flash-Next, desarrollado por el usuario llmsforall y publicado en Hugging Face. Se trata de una adaptacion orientada a generacion de texto en local ("on-device") que aplica cuantizacion ternaria a los pesos de los expertos enrutados y a los embeddings de n-gramas, reduciendo el modelo a un unico fichero GGUF de 36,89 GB en disco. El checkpoint declara aproximadamente 177 mil millones de parametros de texto totales, con unos 6,7 mil millones activos por token, lo que confirma una arquitectura de mezcla de expertos (MoE) dispersa.

El modelo resuelve el problema de ejecutar un LLM de gran tamano en hardware con memoria limitada mediante el Millie Runtime, que implementa tecnicas de "expert streaming" y "attention streaming" para operar cuando los pesos y la cache de atencion exceden la memoria disponible. La ventana de contexto nativa es de 262.144 tokens, extensible hasta un millon mediante YaRN, lo que lo situa en la gama de contextos largos.

Es relevante ahora porque combina tres tendencias: cuantizacion extrema (ternaria), arquitecturas MoE con bajo numero de parametros activos y despliegue en dispositivos de consumo (macOS, Linux, iPhone y Android segun el runtime del autor). La distribucion incluye una cabeza de prediccion multi-token (MTP) que debe descargarse junto con el resto del directorio del modelo. Los pesos se publican bajo la licencia Qwen Community License 1.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) tipo transformer, derivada de Qwen3.8-Flash-Next |
| Parametros totales | ~177 mil millones (texto) |
| Parametros activos | ~6,7 mil millones por token |
| Longitud de contexto | 262.144 tokens nativos; extensible a 1.000.000 con YaRN |
| Tipos de cuantizacion | Ternaria (pesos de expertos enrutados y embeddings de n-gramas); GGUF |
| Idiomas soportados | no disponible |
| Licencia | Qwen Community License 1.0 (identificador "other") |
| Formato de pesos | GGUF (36,89 GB en disco); incluye cabeza MTP |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.8-Flash-Next, un transformer con mezcla de expertos, y se ha ajustado fino para adaptarlo a generacion de texto local. La innovacion principal es la cuantizacion ternaria aplicada tanto a los expertos enrutados como a los embeddings de n-gramas, lo que reduce drasticamente el espacio de almacenamiento hasta los 36,89 GB del GGUF. Con unos 177 mil millones de parametros totales y solo 6,7 mil millones activos por token, el coste computacional por token se mantiene bajo pese al tamano del modelo.

El autor no detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO. La pieza tecnica diferencial es el Millie Runtime, descrito en el paper arXiv:2611.41874, que implementa expert streaming y attention streaming para ejecutar el modelo cuando los pesos y la cache de atencion superan la memoria disponible. El checkpoint incluye ademas una cabeza de prediccion multi-token (MTP), que debe descargarse junto con el modelo completo.

## Capacidades

- Generacion de texto conversacional (pipeline declarado: text-generation).
- Razonamiento y generacion de texto general heredados del modelo base Qwen3.8-Flash-Next.
- Procesamiento de contextos muy largos: hasta 262.144 tokens nativos y hasta 1.000.000 con YaRN.
- Prediccion multi-token mediante la cabeza MTP incluida en el directorio del modelo.
- Ejecucion en local mediante Millie Runtime con streaming de expertos y de atencion.
- Despliegue previsto en macOS, Linux, iPhone y Android segun la documentacion del runtime.
- Soporte de tool calling, function calling y comportamiento agentico: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponible en la informacion proporcionada.
- Cobertura multilingue concreta: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente conversacional en local: el modelo puede mantener dialogos multi-turno en dispositivos de usuario final gracias al runtime de streaming, que permite operar aunque los pesos no quepan integramente en memoria. Adecuado para escenarios de privacidad donde no se desea enviar datos a la nube.
- Procesamiento de documentos largos: con 262.144 tokens de contexto nativo (y hasta un millon con YaRN) puede resumir, extraer informacion o responder preguntas sobre libros, expedientes o bases de codigo extensas en una sola pasada.
- Inferencia en estaciones de trabajo sin GPU de datacenter: el formato GGUF de 36,89 GB y el streaming de expertos permiten ejecutar un modelo de 177 mil millones de parametros en equipos con memoria limitada, reduciendo el coste de infraestructura.
- Aplicaciones moviles de generacion de texto: la documentacion del Millie Runtime menciona soporte para iPhone y Android, lo que habilita asistentes de texto integrados en aplicaciones sin conexion.
- Analisis de repositorios de codigo: el contexto largo permite cargar varios ficheros y mantener coherencia entre ellos para tareas de revision, explicacion o generacion de parches.
- Prototipado e investigacion en cuantizacion: al ser un checkpoint ternario publico con paper asociado, sirve para reproducir y evaluar tecnicas de expert streaming y cuantizacion extrema en entornos academicos.
- Despliegue de bajo consumo por token: con solo 6,7 mil millones de parametros activos, es adecuado para servicios donde el coste por token generado es critico frente al coste de memoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: el fichero GGUF ocupa 36,89 GB en disco; el runtime esta disenado para funcionar cuando los pesos y la cache de atencion exceden la memoria disponible, por lo que se requiere al menos espacio de almacenamiento equivalente y memoria suficiente para el streaming (cifra exacta no disponible).
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no confirmada explicitamente; el enfoque del runtime (streaming de expertos y de atencion) sugiere orientacion a hardware con memoria limitada, pero no se detallan modelos concretos.
- Opciones de despliegue: Millie Runtime (macOS, Linux, iPhone y Android) segun el repositorio del autor; otros motores como llama.cpp, vLLM, Ollama o TGI no se mencionan en la informacion disponible.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Millie 2 Ternary | ~177 B | ~6,7 B | 262.144 (1 M con YaRN) | Qwen Community License 1.0 | GGUF ternario |
| Qwen/Qwen3.8-Flash-Next (base) | no disponible | no disponible | no disponible | no disponible | no disponible |
| Alternativas comparables de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos alternativos en la informacion proporcionada para establecer una comparacion cuantitativa fiable.

## Limitaciones y advertencias

- La cuantizacion ternaria de expertos y embeddings puede degradar la calidad respecto al modelo base completo; no se han publicado evaluaciones que cuantifiquen esa perdida.
- No hay informacion sobre sesgos conocidos del modelo ni sobre la composicion del dataset de ajuste.
- Riesgo de alucinacion inherente a los modelos generativos; no se documentan medidas de mitigacion especificas.
- Idiomas soportados no declarados: no se puede garantizar un rendimiento adecuado fuera de los idiomas del modelo base.
- La licencia Qwen Community License 1.0 impone condiciones especificas para uso comercial; es necesario revisar el fichero LICENSE antes de desplegar en produccion.
- Es obligatorio descargar el directorio completo del modelo, incluida la cabeza MTP; un uso parcial del checkpoint puede romper la inferencia.
- El modelo depende del Millie Runtime para funcionar en escenarios de memoria limitada; no se documenta compatibilidad con otros motores de inferencia.
- El contexto extendido a un millon de tokens mediante YaRN puede requerir memoria adicional significativa y no se detalla su impacto en calidad o latencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/llmsforall/Millie-2-Ternary
- Paper de Millie 2: https://arxiv.org/abs/2611.41874
- Repositorio de Millie Runtime: https://github.com/llmsforall/millie-runtime
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
