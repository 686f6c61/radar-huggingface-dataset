# luluw/K2-Horizon-7B-80k-trim-GGUF

## Resumen

K2-Horizon-7B-80k-trim-GGUF es una redistribución de cuantizaciones GGUF del modelo K2-Horizon-7B, publicada por el usuario luluw en Hugging Face. No se trata de un modelo nuevo ni de un reentrenamiento: el autor parte de las cuantizaciones ya existentes de bartowski/K2-Horizon-7B-GGUF y recorta las matrices de embedding y de salida para eliminar las filas correspondientes a tokens que no pertenecen al vocabulario del modelo luluw/K2-Horizon-3.7B-en-80k-trim, fijado en 81.920 tokens. El resultado es una familia de ficheros GGUF más pequeños, sin recuantización, en la que solo se han eliminado filas.

La relevancia de esta publicación es muy acotada: interesa a quien quiera ejecutar K2-Horizon-7B con un vocabulario reducido y orientado al inglés, ahorrando espacio en disco y memoria asociada a la capa de embedding, a costa de un tokenizador distinto al original. El modelo subyacente tiene 7.617.155.072 parámetros según los datos de safetensors, aunque la model card de esta ficha no aporta información sobre arquitectura, contexto, licencia ni idiomas.

Conviene subrayar que la información disponible es escasa: la model card solo documenta el proceso de recorte y la lista de ficheros. Todo lo demás (arquitectura, entrenamiento, benchmarks, licencia) queda como no disponible en esta ficha, y el lector debería consultar el repositorio base de bartowski para obtener esos datos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 7.617.155.072 |
| Parametros activos | no aplica (no consta que sea MoE) |
| Longitud de contexto | no disponible (el nombre del repo sugiere 80k, sin confirmar) |
| Tipos de cuantizacion | IQ3_XXS, IQ3_XS, IQ3_M, IQ4_XS, IQ4_NL, Q3_K_S, Q3_K_M, Q3_K_L, Q4_0, Q4_1, Q4_K_S, Q4_K_M, Q4_K_L, Q5_K_S, Q5_K_M, Q6_K_S, Q6_K, Q6_K_L, Q8_0 |
| Idiomas soportados | no disponibles (el vocabulario recortado esta orientado al ingles) |
| Licencia | no disponible |
| Formato de pesos | GGUF (con fichero imatrix auxiliar) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura del modelo base K2-Horizon-7B en la documentacion proporcionada. El repositorio no incluye detalles sobre tipo de transformer, atencion, datos de entrenamiento, numero de tokens ni procesos de alineacion (RLHF, DPO u otros). El unico dato estructural verificable es el recuento de parametros: 7.617.155.072, coherente con un modelo denso de aproximadamente 7.600 millones de parametros.

La innovacion tecnica de esta publicacion concreta es el recorte de vocabulario. El autor toma las cuantizaciones de bartowski y elimina las filas de las matrices de embedding y de salida correspondientes a tokens fuera del vocabulario de luluw/K2-Horizon-3.7B-en-80k-trim, dejando 81.920 tokens. No hay recuantizacion: los bloques de cuantizacion quedan intactos y solo se eliminan filas. El fichero imatrix se copia sin modificar del repositorio original. Como consecuencia, los identificadores de token difieren del modelo original, por lo que es obligatorio usar el tokenizador incluido en cada GGUF o los ficheros de tokenizer del repositorio.

## Capacidades

- Generacion de texto conversacional: la etiqueta "conversational" del repositorio indica uso previsto para dialogo, aunque no se detallan capacidades concretas.
- Compatibilidad con endpoints: la etiqueta "endpoints_compatible" sugiere que el formato GGUF puede servirse mediante infraestructura compatible con endpoints de inferencia.
- Ejecucion local con llama.cpp y derivados: al ser GGUF, es compatible con el ecosistema habitual de inferencia local.
- Capacidades multilingues: no disponibles; el recorte de vocabulario penaliza explicitamente idiomas distintos del ingles y simbolos poco frecuentes.
- Tool calling, agentes, vision, audio, modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue local en equipos con poca VRAM: las cuantizaciones IQ3_XXS (3,28 GB) e IQ3_XS (3,48 GB) permiten ejecutar un modelo de 7.600 millones de parametros en GPUs de consumo con 6-8 GB de memoria, usando llama.cpp u Ollama.
- Prototipado de chatbots en ingles: el vocabulario recortado esta orientado al ingles, por lo que resulta adecuado para asistentes conversacionales en ese idioma donde el ahorro de espacio en la capa de embedding importa.
- Pruebas de integracion en pipelines de CI: al ser ficheros pequenos (desde 3,28 GB), se pueden descargar y validar rapidamente en entornos de integracion sin depender de GPUs de datacenter.
- Evaluacion comparativa de tokenizadores: el repositorio permite estudiar el impacto del recorte de vocabulario en la calidad de tokenizacion y en el rendimiento, comparando contra el modelo base sin recortar.
- Inferencia en CPU: las cuantizaciones Q3 y Q4 caben en memoria RAM de estaciones de trabajo convencionales, lo que permite servir el modelo sin GPU para tareas de baja concurrencia.
- Experimentacion academica con modelos cuantizados: util para investigacion sobre cuantizacion GGUF, recorte de vocabulario y su efecto en la perplejidad y en la calidad de generacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada segun cuantizacion: IQ3_XXS ~3,3 GB; IQ3_XS ~3,5 GB; Q3_K_S ~3,5 GB; Q4_K_M ~4,8 GB; Q5_K_M ~5,8 GB; Q6_K ~6,7 GB; Q8_0 ~8,1 GB. Anadir margen para cache KV segun contexto.
- GPUs recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080/4090 para cuantizaciones altas; A100 o H100 solo si se necesita concurrencia elevada o contexto muy largo.
- Cabe en GPU de consumo: si, desde 6 GB para IQ3_XXS e IQ3_XS, y desde 8 GB para Q4_K_M y superiores.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, llama-cpp-python y servidores compatibles con GGUF; la etiqueta endpoints_compatible sugiere soporte en plataformas de inferencia gestionada.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| luluw/K2-Horizon-7B-80k-trim-GGUF | 7.617.155.072 | no disponible | no disponible | GGUF | Vocabulario recortado a 81.920 tokens |
| bartowski/K2-Horizon-7B-GGUF | no disponible | no disponible | no disponible | GGUF | Modelo base sin recortar |
| luluw/K2-Horizon-3.7B-en-80k-trim | no disponible | no disponible | no disponible | no disponible | Version menor cuyo vocabulario se usa para el recorte |

No se dispone de datos de rendimiento ni de especificaciones completas de las alternativas para establecer una comparacion cuantitativa fiable.

## Limitaciones y advertencias

- El recorte de vocabulario degrada la tokenizacion de texto en otros idiomas, simbolos raros y caracteres poco frecuentes; en algunos casos el texto directamente no podra tokenizarse.
- Los identificadores de token no coinciden con el modelo original: hay que usar el tokenizador incluido en cada GGUF o los ficheros de tokenizer del repositorio, o los resultados seran incorrectos.
- No se ha publicado informacion sobre sesgos, riesgo de alucinacion ni evaluaciones de seguridad del modelo base.
- La licencia no esta disponible, por lo que no se puede confirmar el uso comercial; conviene verificar la licencia del modelo base antes de cualquier despliegue en produccion.
- Repositorio con cero descargas y cero likes en el momento de la consulta: no hay evidencia de validacion por parte de la comunidad.
- El fichero imatrix es una copia del original y no se ha recalculado para el vocabulario recortado, lo que puede afectar a la calidad de las cuantizaciones IQ.
- El tamano del repositorio (94,1 GB) incluye todas las cuantizaciones; descargar solo el fichero necesario.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/luluw/K2-Horizon-7B-80k-trim-GGUF
- Modelo base de cuantizaciones: https://huggingface.co/bartowski/K2-Horizon-7B-GGUF
- Modelo cuyo vocabulario se usa para el recorte: https://huggingface.co/luluw/K2-Horizon-3.7B-en-80k-trim
