# mradermacher/Vesper-31B-Nocturne-heretic-GGUF

## Resumen

Vesper-31B-Nocturne-heretic-GGUF es la distribucion en formato GGUF del modelo Vesper-31B-Nocturne-heretic, un modelo de lenguaje de 30.697 millones de parametros orientado a generacion de texto conversacional, roleplay y contenido para adultos. Lo publica mradermacher, un conocido cuantizador de la comunidad open source, a partir de los pesos originales de sh0ck0r. La model card lo etiqueta como "heretic", "uncensored", "decensored" y "abliterated", lo que indica que se ha aplicado una tecnica de ablacion de direcciones de rechazo para reducir el comportamiento de negativa del modelo base.

El modelo se distribuye exclusivamente en formato GGUF con cuantizaciones estaticas que van desde Q2_K (12,0 GB) hasta Q8_0 (32,7 GB), ademas de dos ficheros mmproj (Q8_0 y f16) que apuntan a un componente multimodal, aunque la informacion disponible no detalla la arquitectura de vision. La licencia declarada es Apache 2.0 y el unico idioma soportado explicitamente es el ingles.

Es relevante ahora porque cubre un nicho concreto: modelos de 31B sin censura, ejecutables en hardware de consumo, para aplicaciones de rol conversacional y personajes multiples. No hay informacion publicada sobre arquitectura interna, datos de entrenamiento ni benchmarks, por lo que esta ficha se limita a lo verificable en la model card y en los metadatos del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base sh0ck0r/Vesper-31B-Nocturne-heretic; sin detalle arquitectonico en la informacion proporcionada) |
| Parametros totales | 30.697.345.596 (~30,7B) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0; mmproj en Q8_0 y f16 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas); existen cuantizaciones con imatrix en mradermacher/Vesper-31B-Nocturne-heretic-i1-GGUF |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo: no se especifica si es un transformer denso, un MoE o una arquitectura hibrida, ni el numero de capas, dimensiones ocultas o cabezas de atencion. Los metadatos de cuantizacion indican `quantize_version: 2`, `output_tensor_quantised: 1` y `convert_type: hf`, lo que confirma que los GGUF se generaron a partir de pesos en formato Hugging Face del modelo base sh0ck0r/Vesper-31B-Nocturne-heretic.

Tampoco se detalla el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF, DPO o similar. La etiqueta "abliterated" sugiere que se aplico una ablacion de direcciones en el espacio de activaciones para eliminar la tendencia a rechazar peticiones, y "reproducible" figura entre las etiquetas del autor, aunque sin mas contexto. La presencia de ficheros mmproj apunta a un componente de proyeccion multimodal, pero no se especifica que modalidad ni que encoder visual lo acompanan.

## Capacidades

- Generacion de texto conversacional multi-turno, con enfasis en roleplay y personajes multiples (etiquetas `roleplay`, `multi-character`, `ensemble`).
- Contenido para adultos y tematica madura (etiquetas `nsfw`, `adult-content`, `mature`), con comportamiento de rechazo reducido por ablacion (`heretic`, `uncensored`, `decensored`, `abliterated`).
- Conversacion en ingles unicamente; no se declara soporte multilingue.
- Posible soporte multimodal a traves de los ficheros mmproj, aunque la informacion disponible no detalla que entradas acepta ni como se activa.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, modo thinking, codigo ni matematicas.

## Casos de uso

- Roleplay conversacional de larga duracion: el modelo esta etiquetado explicitamente para `roleplay` y `multi-character`, por lo que encaja en entornos de chat donde se mantiene una persona o varias a lo largo de la conversacion. La cuantizacion Q4_K_M (18,8 GB) permite ejecutarlo en una sola GPU de 24 GB.
- Simulacion de personajes multiples en una misma sesion: la etiqueta `ensemble` sugiere capacidad de gestionar varios interlocutores; util para narrativa interactiva o juegos de texto donde el modelo interpreta a distintos personajes.
- Escritura creativa para adultos: la ablacion reduce las negativas, lo que lo hace adecuado para ficcion explicita o narrativa madura en ingles, siempre con las salvaguardas legales y eticas correspondientes.
- Prototipado local de asistentes conversacionales sin censura: con llama.cpp u Ollama y la cuantizacion Q4_K_S (17,9 GB) se puede desplegar en una RTX 4090 o A6000 para pruebas de concepto de chatbots tematicos.
- Generacion de dialogos para videojuegos o narrativa ramificada: la naturaleza multi-personaje y el formato GGUF permiten integrarlo en motores locales sin dependencia de API externa.
- Experimentacion en investigacion sobre alineacion y ablacion: util para estudiar el efecto de tecnicas de decensurado sobre el comportamiento conversacional, comparando con el modelo base no ablacionado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada segun cuantizacion (tamano de fichero como referencia; la VRAM real es algo superior por el contexto y el overhead de inferencia):
  - Q2_K: ~12,0 GB
  - Q3_K_S: ~13,9 GB
  - Q3_K_M: ~15,4 GB
  - Q3_K_L: ~16,7 GB
  - IQ4_XS: ~17,0 GB
  - Q4_K_S: ~17,9 GB
  - Q4_K_M: ~18,8 GB
  - Q5_K_S: ~21,4 GB
  - Q5_K_M: ~21,9 GB
  - Q6_K: ~25,3 GB
  - Q8_0: ~32,7 GB
- GPU recomendadas: RTX 4090 (24 GB) o RTX 3090 para Q4_K_M y Q5_K_M; A6000, A100 40/80 GB o H100 para Q6_K y Q8_0 sin offload.
- Cabe en GPU de consumo: si, con cuantizaciones Q4 o inferiores en tarjetas de 24 GB; en tarjetas de 16 GB seria necesario Q3 o IQ4_XS con offload parcial a CPU.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF; los ficheros mmproj requieren un runtime que soporte el modo multimodal correspondiente.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones internas del modelo base, por lo que no es posible establecer una comparativa cuantitativa fiable con alternativas de la misma categoria. La informacion disponible no permite identificar modelos comparables con rigor.

## Limitaciones y advertencias

- Modelo etiquetado `not-for-all-audiences`: genera contenido para adultos y explicito; no es apto para entornos sin control de edad ni para uso generalista.
- La ablacion de rechazo ("abliterated", "heretic") puede degradar la utilidad en tareas que requieren negativas seguras, como moderacion o asistencia sensible.
- Solo soporta ingles; no se declara ni garantiza calidad en castellano.
- Riesgo de alucinacion no cuantificado: no hay benchmarks ni evaluaciones publicadas.
- Licencia Apache 2.0 declarada, pero conviene verificar las condiciones del modelo base sh0ck0r/Vesper-31B-Nocturne-heretic y de los datos de entrenamiento originales antes de un uso comercial.
- No se documenta longitud de contexto, por lo que no se puede garantizar el manejo de conversaciones largas.
- La fecha de creacion del repositorio (2026-11-27) y la ausencia de likes y de documentacion adicional sugieren un modelo de nicho con poca validacion externa.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Vesper-31B-Nocturne-heretic-GGUF
- Cuantizaciones con imatrix: https://huggingface.co/mradermacher/Vesper-31B-Nocturne-heretic-i1-GGUF
- Modelo base: https://huggingface.co/sh0ck0r/Vesper-31B-Nocturne-heretic
- Pagina de resumen del cuantizador: https://hf.tst.eu/model#Vesper-31B-Nocturne-heretic-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico comparativo de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
