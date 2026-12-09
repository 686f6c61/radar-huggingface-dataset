# mradermacher/Kvark-Sparkle-2.0-35B-A3B-i1-GGUF

## Resumen

Kvark-Sparkle-2.0-35B-A3B es un modelo de lenguaje de tipo Mixture of Experts (MoE) desarrollado por Egzakta y cuantizado por mradermacher en formato GGUF. Segun los metadatos del repositorio, se trata de un modelo orientado al razonamiento eficiente, con arquitectura MoE y soporte para decodificacion especulativa mediante multi-token prediction (MTP). El nombre indica 35B parametros totales con aproximadamente 3B parametros activos por token, aunque los safetensors del modelo base reportan 56.376.690.560 parametros totales, una discrepancia que conviene tener en cuenta.

Esta ficha describe concretamente la version cuantizada i1-GGUF publicada por mradermacher, que incluye cuantizaciones con imatrix (importancia matricial) en un rango que va desde IQ1_S (20,8 GB) hasta Q6_K (52 GB). El modelo base esta publicado bajo licencia Apache 2.0 y etiquetado como modelo de vision, con capacidad de razonamiento y orientado principalmente al idioma ingles.

La relevancia de esta publicacion radica en que permite ejecutar un modelo MoE de gran tamano en hardware de consumo mediante cuantizacion agresiva, manteniendo un equilibrio entre calidad y requisitos de memoria. El repositorio acumula mas de 9.300 descargas, lo que sugiere interes en la comunidad pese al bajo numero de likes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) con multi-token prediction (MTP), segun etiquetas del autor |
| Parametros totales | 56.376.690.560 (safetensors del modelo base); el nombre comercial indica 35B |
| Parametros activos | aproximadamente 3B (segun el sufijo A3B del nombre); no confirmado en la informacion disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K_S, i1-Q2_K, i1-IQ3_XXS, i1-IQ3_XS, i1-IQ3_M, i1-Q3_K_S, i1-IQ3_S, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-Q4_K_S, i1-Q4_1, i1-Q4_K_M, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K, mas fichero imatrix |
| Idiomas soportados | ingles (segun la model card del autor) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado con imatrix); el modelo base en safetensors |

## Arquitectura y entrenamiento

La informacion disponible indica que el modelo emplea una arquitectura Mixture of Experts con decodificacion especulativa basada en multi-token prediction (MTP). La etiqueta "qwen4" sugiere una base arquitectonica derivada de la familia Qwen, aunque no se confirma en la documentacion proporcionada. El sufijo A3B del nombre apunta a unos 3.000 millones de parametros activos por token, lo que explicaria su eficiencia computacional en inferencia pese al tamano total.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o similar. La model card del repositorio cuantizado se limita a describir el proceso de cuantizacion (imatrix, quants ponderados) y no incluye informacion sobre el entrenamiento del modelo base. La etiqueta "vision model" en la model card indica soporte multimodal, con ficheros mmproj disponibles en el repositorio estatico del mismo autor.

## Capacidades

- Generacion de texto conversacional en ingles.
- Razonamiento eficiente (etiquetas "reasoning" y "efficient-reasoning" en la model card).
- Capacidad multimodal de vision, segun la model card ("This is a vision model").
- Arquitectura MoE con parametros activos reducidos, lo que permite inferencia mas rapida que un modelo denso del mismo tamano total.
- Soporte de decodificacion especulativa mediante MTP.
- Compatibilidad con endpoints (etiqueta "endpoints_compatible").
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo se confirma ingles.

## Casos de uso

- Razonamiento asistido en local: gracias a las cuantizaciones de 20-37 GB, el modelo puede ejecutarse en una GPU de consumo de 24-48 GB (RTX 4090, RTX 5090 o A6000) para tareas de razonamiento paso a paso en ingles, con la ventaja de la eficiencia MoE.
- Analisis de imagenes con descripcion textual: al ser un modelo de vision, puede recibir imagenes y generar descripciones o responder preguntas sobre ellas, usando los ficheros mmproj del repositorio estatico.
- Prototipado de asistentes conversacionales en ingles: su formato GGUF permite integrarlo en llama.cpp u Ollama para iterar rapidamente sobre prompts y flujos de dialogo sin infraestructura dedicada.
- Investigacion sobre cuantizacion: el repositorio ofrece una gama muy amplia de cuantizaciones (desde IQ1_S hasta Q6_K) con fichero imatrix, lo que lo convierte en un banco de pruebas para estudiar el impacto de la cuantizacion en modelos MoE.
- Despliegue en entornos con memoria limitada: la variante i1-IQ2_M (25 GB) o i1-Q3_K_M (30,1 GB) permite servir el modelo en GPUs de 24-32 GB con perdida de calidad controlada.
- Evaluacion comparativa de tecnicas de decodificacion especulativa: la inclusion de MTP permite experimentar con tecnicas de aceleracion de inferencia en pipelines de investigacion.
- Generacion de codigo y matematicas: no confirmado en la informacion disponible; se recomienda validar empiricamente antes de usarlo en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin overhead de contexto):
  - i1-IQ1_S: 20,8 GB
  - i1-IQ2_M: 25,0 GB
  - i1-IQ3_M: 28,2 GB
  - i1-Q4_K_M: 37,0 GB
  - i1-Q5_K_M: 41,9 GB
  - i1-Q6_K: 52,0 GB
- GPU recomendadas:
  - Cuantizaciones IQ1-IQ2: RTX 3090/4090 (24 GB) con offload parcial o GPU de 32 GB (A6000, V100 32 GB).
  - Cuantizaciones Q3-Q4: A6000 48 GB, RTX 6000 Ada, L40S, A100 40 GB.
  - Cuantizaciones Q5-Q6: A100 80 GB, H100 80 GB.
- Cabe en GPU de consumo: si, en RTX 3090/4090 con cuantizaciones IQ1-IQ2 y contexto reducido; en RTX 5090 (32 GB) con IQ3.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui; vLLM y TGI requeririan conversion a safetensors o AWQ/GPTQ, no incluidos en este repositorio.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Kvark-Sparkle-2.0-35B-A3B (este) | 56,4B (safetensors) | ~3B (segun nombre) | no disponible | Apache 2.0 | GGUF, safetensors |
| Qwen1.5-MoE-A2.7B | 14,3B | 2,7B | 32K | Apache 2.0 | safetensors, GGUF |
| Mixtral 8x7B | 46,7B | 12,9B | 32K | Apache 2.0 | safetensors, GGUF |
| DeepSeek-V2-Lite | 15,7B | 2,4B | 32K | codigo abierto con restricciones | safetensors |

La comparativa se ofrece como referencia de categoria MoE; no se dispone de datos de rendimiento del modelo evaluado para establecer una comparacion cuantitativa fiable.

## Limitaciones y advertencias

- Solo se confirma soporte de ingles; el rendimiento en castellano no esta documentado.
- No se han publicado benchmarks, por lo que no hay evidencia publica de su calidad en tareas estandar (MMLU, HumanEval, GSM8K).
- Existe una discrepancia entre el nombre comercial (35B) y los parametros reales en safetensors (56,4B); conviene verificar el modelo base antes de dimensionar infraestructura.
- Las cuantizaciones IQ1 e IQ2 conllevan perdida de calidad notable; el propio autor las etiqueta como "for the desperate" o "mostly desperate".
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se han publicado evaluaciones de fidelidad.
- Aunque la licencia es Apache 2.0, conviene revisar la licencia del modelo base Egzakta/Kvark-Sparkle-2.0-35B-A3B por si impone restricciones adicionales.
- El repositorio ocupa 697,8 GB, lo que complica su descarga y almacenamiento; se recomienda descargar solo la cuantizacion necesaria.
- No se dispone de informacion sobre sesgos, datos de entrenamiento ni procesos de alineacion.

## Enlaces

- Repositorio Hugging Face (cuantizado): https://huggingface.co/mradermacher/Kvark-Sparkle-2.0-35B-A3B-i1-GGUF
- Modelo base: https://huggingface.co/Egzakta/Kvark-Sparkle-2.0-35B-A3B
- Repositorio de cuantizaciones estaticas: https://huggingface.co/mradermacher/Kvark-Sparkle-2.0-35B-A3B-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Kvark-Sparkle-2.0-35B-A3B-i1-GGUF
- Solicitudes de modelos del autor: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
