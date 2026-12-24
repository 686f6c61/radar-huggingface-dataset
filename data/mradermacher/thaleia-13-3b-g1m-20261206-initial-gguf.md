# mradermacher/Thaleia-13.3B-G1m-20261206-initial-GGUF

## Resumen

Thaleia-13.3B-G1m-20261206-initial-GGUF es la version cuantizada en formato GGUF del modelo Lambent/Thaleia-13.3B-G1m-20261206-initial, publicada por el usuario mradermacher el 24 de diciembre de 2026. Se trata de un modelo de lenguaje conversacional de aproximadamente 13.270 millones de parametros (segun los metadatos del Hub), pensado para inferencia local y compatible con el ecosistema GGUF/llama.cpp.

El modelo base pertenece al proyecto Lambent y su nombre sugiere una variante de 13.3B con contexto largo (el sufijo "G1m" apunta a una ventana de 1 millon de tokens, aunque el dato no esta confirmado en la informacion disponible). La cuantizacion la firma mradermacher, conocido por producir y mantener cientos de versiones GGUF de modelos open source para la comunidad.

Es relevante porque pone a disposicion en un formato ligero y portable un modelo de 13.3B bajo licencia Apache 2.0, lo que facilita su despliegue en GPU de consumo y su integracion en herramientas como llama.cpp, Ollama o LM Studio sin depender de infraestructura cloud.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (no se detalla en la informacion disponible) |
| Parametros totales | 13.270.822.912 |
| Parametros activos | no aplica (se desconoce si es MoE; no disponible) |
| Longitud de contexto | no disponible (el sufijo "G1m" podria indicar 1M, no confirmado) |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, IQ4_XS (listado en metadatos) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 96.6 GB con todos los cuantos) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna ni sobre el proceso de entrenamiento del modelo base Thaleia-13.3B-G1m-20261206-initial en la documentacion proporcionada. Los metadatos indican que es un modelo compatible con `transformers` y que el autor original es Lambent, pero no se especifican tipo de atencion, numero de capas, datos de entrenamiento (tokens, composicion del dataset) ni tecnicas de alineamiento como RLHF o DPO.

Por el nombre del checkpoint ("G1m") y la cifra de 13.3B de parametros se puede inferir que se trata de un modelo denso de la familia de los 13B con posible extension de contexto, pero esta afirmacion no puede confirmarse con la informacion disponible. La version aqui descrita es unicamente el proceso de cuantizacion estatica realizada por mradermacher sobre el modelo base, sin reentrenamiento ni ajuste posterior.

## Capacidades

- Generacion de texto en ingles.
- Uso conversacional multi-turno (etiqueta `conversational` en el Hub).
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`), lo que sugiere soporte para APIs al estilo OpenAI/TGI.
- No se documentan capacidades de vision, audio, tool calling ni modo razonamiento en la informacion disponible.
- No se documenta soporte multilingue mas alla del ingles.

## Casos de uso

- Chat local en estaciones de trabajo: cargar el GGUF Q4_K_M (8.5 GB) en llama.cpp u Ollama para tener un asistente conversacional en ingles sin enviar datos a la nube.
- Prototipado de aplicaciones conversacionales: usar el modelo con la libreria `transformers` o servidores compatibles con endpoints para validar prompts e interfaces antes de pasar a modelos mayores.
- Investigacion academica sobre cuantizacion: comparar la calidad de las distintas variantes Q2_K, Q4_K_M, Q6_K y Q8_0 con el mismo prompt para estudiar la degradacion por cuantizacion.
- Despliegue edge o entornos con GPU limitada: el Q2_K de 5.5 GB cabe en una GPU de 8 GB, permitiendo inferencia en tarjetas de consumo.
- Privacidad de datos: al ejecutarse integramente en local, es adecuado para procesar texto interno de una organizacion que no puede salir a servicios externos.
- Generacion de borradores y tareas auxiliares de redaccion: por su tamano y velocidad en cuantos bajos (Q4/Q5), es util como modelo de segunda linea para completar tareas cortas mientras un modelo mayor atiende las criticas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia:
  - Q2_K (5.5 GB): aproximadamente 6 a 8 GB de VRAM con contexto moderado.
  - Q4_K_M / Q4_K_S (8.5 GB): aproximadamente 9 a 11 GB de VRAM.
  - Q6_K (11.7 GB): aproximadamente 12 a 14 GB.
  - Q8_0 (14.8 GB): aproximadamente 15 a 17 GB.
- GPU recomendadas: RTX 3060 12 GB, RTX 4070, RTX 4090, A10, L4, A100 o H100 (estas ultimas para mayor throughput).
- Cabe en GPU de consumo: si, desde el Q2_K en Adelante en tarjetas de 8 GB; Q4_K_M en tarjetas de 12 GB o superiores.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, servidores compatibles con endpoints (TGI/vLLM requieren cargar el modelo base en safetensors, no el GGUF).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Thaleia-13.3B-G1m-20261206-initial-GGUF | 13.27B | no disponible | Apache 2.0 | GGUF | Hugging Face (mradermacher) |
| Modelo base Lambent/Thaleia-13.3B-G1m-20261206-initial | 13.27B | no disponible | Apache 2.0 | safetensors (presumible) | Hugging Face |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion suficiente sobre modelos comparables de 13B con contexto extendido bajo licencia Apache 2.0 publicados en la misma fecha; la comparativa se limita al propio modelo base y su version cuantizada.

## Limitaciones y advertencias

- Solo se ha documentado el idioma ingles; el rendimiento en castellano u otros idiomas no esta garantizado.
- No se han publicado evaluaciones (benchmarks) del modelo, por lo que su calidad frente a otros modelos de 13B no puede verificarse con datos.
- La cuantizacion degrada la calidad respecto al modelo base, especialmente en los cuantos Q2_K y Q3_K; para uso en produccion se recomienda Q4_K_M o superior.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion ni filtros de seguridad del modelo base; debe evaluarse internamente antes de exponerlo a usuarios finales.
- El renombre "G1m" no esta confirmado y podria no corresponder a 1 millon de tokens de contexto; hay que verificar la ficha del modelo base antes de asumir esa ventana.
- Aunque la licencia es Apache 2.0, conviene revisar tambien la ficha original de Lambent por si incluye condiciones adicionales de uso o atribucion.
- El modelo es una cuantizacion recien publicada (0 descargas, 0 likes en el momento de escribir); conviene tratar los ficheros como no contrastados por la comunidad.

## Enlaces

- Repositorio GGUF en Hugging Face: https://huggingface.co/mradermacher/Thaleia-13.3B-G1m-20261206-initial-GGUF
- Modelo base: https://huggingface.co/Lambent/Thaleia-13.3B-G1m-20261206-initial
- Pagina de descargas de cuantos del autor: https://hf.tst.eu/model#Thaleia-13.3B-G1m-20261206-initial-GGUF
- FAQ sobre peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de TheBloke sobre uso de GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de calidad por cuantizacion: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizacion: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
