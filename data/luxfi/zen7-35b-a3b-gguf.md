# luxfi/zen7-35b-a3b-GGUF

## Resumen

Zen 7 Base 35B-A3B es un modelo de lenguaje de tipo Mixture of Experts (MoE) desarrollado por Zen LM junto con Hanzo AI y Zoo Labs Foundation. Esta ficha corresponde a la version cuantizada en GGUF publicada por el usuario luxfi en el Hub de Hugging Face, derivada del modelo base `zenlm/zen7-35b-a3b`. El paquete incluye cinco cuantizaciones del modelo de lenguaje (de Q2_K a Q8_0) mas una tabla de embeddings separada en Q8_0 y un fichero de pesos de recurrencia, lo que permite ejecutar el modelo en hardware muy distinto segun la cuantizacion elegida.

El modelo emplea una arquitectura hibrida MoE con 40 capas, 8 expertos enrutados por token sobre un total de 256, y una ventana de contexto declarada de 1.048.576 posiciones. Su relevancia practica radica en que combina un contexto extremadamente largo con una huella de inferencia reducible (la cuantizacion Q2_K ocupa aproximadamente 13,6 GB), lo que lo hace desplegable en GPUs de gama alta de consumo. La licencia Apache-2.0 facilita su uso comercial sin restricciones de atribucion mas alla de las habituales.

No se han publicado resultados de benchmarks para este paquete de pesos, por lo que cualquier evaluacion de calidad debera realizarse empiricamente por el usuario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrida (transformer con expertos enrutados, PLE y pesos de recurrencia), 40 capas, 8 expertos enrutados de 256 por token |
| Parametros totales | 20.480.458.752 (metadatos del Hub); el nombre del modelo indica 35B-A3B |
| Parametros activos | 3B (segun la nomenclatura A3B del nombre; no confirmado en la model card) |
| Longitud de contexto | 1.048.576 posiciones (configuracion); la model card advierte que el limite no garantiza calidad de recuperacion en toda esa longitud |
| Tipos de cuantizacion | Q2_K, Q3_K_M, Q4_K_M, Q6_K, Q8_0 (modelo de lenguaje) y Q8_0 para la tabla de embeddings PLE |
| Idiomas soportados | en, zh, multilingual |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones) y safetensors (pesos de recurrencia en `extras/zen7_loop_weights.safetensors`) |

## Arquitectura y entrenamiento

La configuracion del modelo describe una arquitectura hibrida MoE de 40 capas con 8 expertos enrutados por token seleccionados entre 256, un modulo PLE (probablemente Per-Layer Embedding o similar) con `ple_layer_ids = [2]` en la configuracion y codificacion de posiciones hasta 1.048.576. Ademas, el paquete incluye un fichero de pesos de recurrencia (`extras/zen7_loop_weights.safetensors`, 24.549.787 bytes) que sugiere algun mecanismo de recurrencia o iteracion sobre capas, aunque la model card no detalla su funcionamiento.

En los ficheros GGUF, la informacion de `ple.layers` contiene `[1]` y los seis tensores del adaptador PLE se ubican bajo `blk.1`, lo que implica una discrepancia de numeracion de capas entre la configuracion original y el GGUF. La model card advierte explicitamente de verificar la numeracion de capas del runtime antes de usar la tabla separada. No se dispone de informacion sobre volumen de tokens de entrenamiento, composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card indica que no acompana ningun informe de benchmarks a estos pesos y que la certificacion de formato emparejado queda sin verificar.

## Capacidades

- Generacion de texto conversacional y de proposito general segun el pipeline declarado (`text-generation`, `conversational`).
- Razonamiento y generacion de codigo: capacidades esperables en un modelo base de su familia, aunque no documentadas explicitamente en la model card.
- Contexto muy largo: la configuracion soporta hasta 1.048.576 posiciones, util para tareas de contexto extenso, con la advertencia del autor sobre la calidad de recuperacion a esas distancias.
- Multilingue: etiquetado para ingles, chino y multilingue generico.
- Compatible con endpoints de Hugging Face (`endpoints_compatible`) y con el ecosistema de runtimes GGUF, como llama.cpp u Ollama.
- No se documentan capacidades de vision, audio, tool calling ni modo de razonamiento explicito en la informacion disponible.
- Etiquetas think: no se mencionan en la model card.

## Casos de uso

- Analisis de documentos extensos: con 1.048.576 posiciones de contexto, el modelo puede procesar libros, expedientes o repositorios completos en una sola pasada, util para resumen o busqueda semantica, siempre que se valide la calidad de recuperacion a esas longitudes.
- Generacion de codigo en pipelines locales: la cuantizacion Q4_K_M (22,1 GB) o Q6_K (29,6 GB) cabe en estaciones de trabajo con 24-48 GB de VRAM y permite autocompletado y refactorizacion sin salida a la nube.
- Prototipado de asistentes conversacionales en ingles y chino: la licencia Apache-2.0 y la disponibilidad en GGUF facilitan desplegar un chatbot multilingue en entornos con requisitos de privacidad.
- Investigacion en arquitecturas MoE hibridas: el paquete incluye pesos de recurrencia y una tabla PLE separada, lo que permite estudiar el comportamiento de estos componentes y reproducir la carga con distintas configuraciones de runtime.
- Evaluacion de cuantizaciones: al ofrecer cinco niveles de cuantizacion del mismo modelo (Q2_K a Q8_0), es adecuado para estudios comparativos de impacto de cuantizacion en calidad y latencia.
- Despliegue en hardware de consumo: la variante Q2_K (13,6 GB) mas la tabla PLE Q8_0 (21,7 GB) permite ejecutar el modelo en GPUs de 24 GB o en configuraciones mixtas CPU/GPU, util para demos y desarrollos individuales.
- Integracion via endpoints compatibles: la etiqueta `endpoints_compatible` y el formato GGUF facilitan servir el modelo a traves de infraestructuras gestionadas o runtimes ligeros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La propia model card indica que este paquete de pesos no acompana ningun informe de benchmarks y que la certificacion de formato emparejado queda sin verificar.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos del modelo de lenguaje): Q2_K ~13,6 GB, Q3_K_M ~17,6 GB, Q4_K_M ~22,1 GB, Q6_K ~29,6 GB, Q8_0 ~38,2 GB. La tabla de embeddings PLE Q8_0 anade ~21,7 GB si se usa la version separada; el runtime puede residirla en CPU o memoria del sistema.
- GPU recomendadas: A100 40/80 GB o H100 para Q8_0 y Q6_K con tablas completas en VRAM; RTX 4090 (24 GB) para Q4_K_M o Q3_K_M; GPUs de 16 GB o configuraciones CPU/GPU mixtas para Q2_K.
- Cabe en GPU de consumo: si, en RTX 4090 o similar (24 GB) con Q4_K_M y en GPUs de 16 GB con Q2_K, asumiendo que la tabla PLE se ubica en RAM del sistema o se cuantiza segun la configuracion del runtime.
- Opciones de despliegue: llama.cpp, Ollama y otros runtimes compatibles con GGUF; la model card no menciona soporte especifico de vLLM, TGI u otros servidores. La etiqueta `endpoints_compatible` sugiere compatibilidad con endpoints gestionados.
- Latencia y throughput: no disponibles en la informacion proporcionada. El tamano del repo (142,9 GB en 7 ficheros) implica descargas prolongadas y necesidad de verificar integridad con `SHA256SUMS`.

## Comparativa con modelos similares

No se dispone de datos de benchmarks del modelo ni de fichas comparables en la informacion proporcionada para una comparativa cuantitativa. La model card menciona como variante relacionada "Zen 7 Mini" (`zenlm/zen7-mini-35b-a3b-GGUF`), que incluye expertos ternarios en precision mixta, a modo de alternativa del mismo proyecto, pero no se aportan datos de rendimiento de ninguno de los dos.

| Modelo | Parametros | Contexto | Benchmarks | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Zen 7 Base 35B-A3B (GGUF) | 20,4B (metadatos Hub) | 1.048.576 | No disponibles | Apache-2.0 | Hugging Face |
| Zen 7 Mini 35B-A3B (GGUF) | 35B (nombre) | No disponible | No disponibles | No disponible | Hugging Face |
| Otras alternativas comparables | No disponibles | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; al estar entrenado en ingles y chino, es previsible un sesgo hacia esos idiomas y culturas.
- Riesgo de alucinacion: sin benchmarks publicados ni evaluaciones de fidelidad, el riesgo no puede estimarse a priori y requiere evaluacion propia.
- Contexto: aunque la configuracion admite 1.048.576 posiciones, el autor advierte explicitamente que el limite de posiciones no establece por si solo la calidad de recuperacion a esas distancias.
- Numeracion de capas: en los GGUF, `ple.layers` contiene `[1]` frente a `ple_layer_ids = [2]` en la configuracion original; hay que verificar la numeracion del runtime antes de usar la tabla PLE separada.
- Integridad y certificacion: la certificacion de formato emparejado queda sin verificar; se recomienda comprobar los ficheros con `SHA256SUMS` tras la descarga.
- Licencia: Apache-2.0 permite uso comercial, aunque deben revisarse los creditos y atribuciones del fichero `NOTICE`.
- Parametros: existe una discrepancia entre el nombre del modelo (35B) y los parametros totales reportados en los metadatos del Hub (20.480.458.752); conviene contrastar con la model card del repositorio base `zenlm/zen7-35b-a3b`.
- Repositorio publicado por un tercero (`luxfi`) a partir del modelo base: no es un release oficial del autor original, lo que refuerza la necesidad de validacion antes de produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/luxfi/zen7-35b-a3b-GGUF
- Repositorio base: zenlm/zen7-35b-a3b (en la misma organizacion de Hugging Face)
- Variante relacionada: https://huggingface.co/zenlm/zen7-mini-35b-a3b-GGUF
- SHA256SUMS: https://huggingface.co/zenlm/zen7-35b-a3b-GGUF/raw/main/SHA256SUMS
- Licencia: https://huggingface.co/zenlm/zen7-35b-a3b-GGUF/raw/main/LICENSE
- Atribuciones: https://huggingface.co/zenlm/zen7-35b-a3b-GGUF/raw/main/NOTICE
- Zen LM: https://zenlm.io
- Hanzo AI: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
