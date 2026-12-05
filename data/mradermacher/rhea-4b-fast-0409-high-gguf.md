# mradermacher/Rhea-4B-fast-0409-high-GGUF

## Resumen

Rhea-4B-fast-0409-high-GGUF es la version cuantizada en formato GGUF del modelo Rhea-4B-fast-0409-high, publicado por el usuario roskosmos19 y convertido a GGUF por mradermacher. Se trata de un modelo de lenguaje de aproximadamente 4.022 millones de parametros (4B) orientado a tareas de codigo, agentes y razonamiento multi-paso, segun indican sus etiquetas (code, agent, thinking, agentic). El modelo base declarado es roskosmos19/Orca-2-4B-hight, un ajuste fino sobre la familia Orca 2 de Microsoft, aunque las etiquetas del repositorio tambien mencionan qwen3, lo que sugiere una posible mezcla o confusion en la procedencia que conviene tratar con cautela.

El interes principal de esta publicacion es la disponibilidad de cuantizaciones estaticas en GGUF que van desde Q2_K (1,8 GB) hasta f16 (8,2 GB), lo que permite ejecutar un modelo de 4B en hardware de consumo modesto mediante llama.cpp u Ollama. El repositorio tiene un tamano total de 36,4 GB porque incluye todas las variantes de cuantizacion, no porque el modelo individual ocupe esa cifra.

La licencia es Apache 2.0, lo que facilita el uso comercial, y el idioma declarado es unicamente ingles. No obstante, la informacion publicada es muy escasa: no hay model card detallada del autor original, no se documentan datos de entrenamiento, contexto ni resultados de benchmarks, por lo que muchas especificaciones deben marcarse como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Orca 2 / posible influencia Qwen3, no confirmado) |
| Parametros totales | 4.022.468.096 (aproximadamente 4B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas); el modelo base en safetensors |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla de que se trata de un transformer de aproximadamente 4B de parametros. El modelo base declarado es roskosmos19/Orca-2-4B-hight, que a su vez deriva de Orca 2 de Microsoft, una familia entrenada con destilacion de razonamiento a partir de modelos mayores. Las etiquetas del repositorio incluyen "qwen3", lo que podria indicar que el ajuste fino se realizo sobre una base Qwen3 de 4B o que se emplearon datos generados por Qwen3; esta discrepancia no queda resuelta en la model card.

No se documentan el numero de tokens de entrenamiento, la composicion del dataset (salvo la referencia a roskosmos19/Rhea-Coding), ni si hubo RLHF, DPO u otra fase de alineamiento. Tampoco se describen innovaciones tecnicas como decodificacion especulativa o atencion lineal. La unica informacion tecnica concreta es la relativa al proceso de cuantizacion: se empleo quantize_version 2 con output_tensor_quantised 1 y convert_type hf, y se ofrecen tanto cuantizaciones estaticas (este repositorio) como cuantizaciones ponderadas/imatrix en el repositorio i1-GGUF.

## Capacidades

- Generacion de texto conversacional en ingles, segun la etiqueta conversational del repositorio.
- Generacion y asistencia en codigo, indicada por la etiqueta code y el dataset Rhea-Coding.
- Razonamiento multi-paso y modo "thinking", segun las etiquetas thinking y agentic (la model card no detalla el formato exacto de las etiquetas think).
- Uso como agente: las etiquetas agent y agentic sugieren soporte previsto para flujos de agente, aunque no se documenta tool calling ni function calling de forma explicita.
- Multilingue: limitado a ingles segun el campo language; no se declaran otros idiomas.
- No se declaran capacidades de vision, audio ni otras modalidades.

## Casos de uso

- Asistente de codigo en local: con la cuantizacion Q4_K_M (2,6 GB) el modelo puede ejecutarse en un portatil con GPU de consumo y ofrecer autocompletado y explicacion de fragmentos de codigo en ingles, sin depender de la nube.
- Agente de automatizacion de tareas de desarrollo: las etiquetas agentic y thinking permiten plantearlo como planificador de pasos en pipelines de CI/CD, aunque la falta de documentacion sobre tool calling obliga a validar su comportamiento antes de produccion.
- Prototipado rapido de chatbots: al ser un modelo de 4B con licencia Apache 2.0, es adecuado para iterar sobre prototipos conversacionales en ingles con coste de hardware minimo.
- Educacion y experimentacion: util en entornos academicos para estudiar tecnicas de destilacion de razonamiento (herencia de Orca 2) y el efecto de distintas cuantizaciones en la calidad, dado el amplio abanico de quants ofrecido.
- Despliegue en dispositivos con recursos limitados: la variante Q2_K (1,8 GB) permite inferencia en CPU o en GPUs con 4 GB de VRAM, util para demos offline o entornos embebidos.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye desde Q2_K hasta f16, lo que lo convierte en un banco de pruebas practico para medir la degradacion de perplejidad segun el tipo de quant.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2 GB para Q2_K, 2,5-2,6 GB para Q4_K_S/Q4_K_M, 3,4 GB para Q6_K, 4,4 GB para Q8_0 y 8,2 GB para f16 (los tamanos de archivo son una cota inferior; la VRAM real depende del contexto y del backend).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para las cuantizaciones Q4; RTX 3060, RTX 4060, RTX 4090 o superiores para Q6_K/Q8_0; A100/H100 no son necesarias para un modelo de este tamano.
- Cabe en GPU de consumo: si, practicamente todas las cuantizaciones hasta Q8_0 caben en GPUs de 8 GB o mas; Q2_K y Q3 pueden ejecutarse incluso en CPU.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF; el repositorio tambien declara compatibilidad con endpoints (endpoints_compatible).
- Latencia y throughput: no disponibles; no se publican mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Rhea-4B-fast-0409-high-GGUF | ~4B | no disponible | Apache 2.0 | GGUF | Enfocado a codigo y agentes, solo ingles |
| Orca 2 7B (Microsoft) | 7B | no disponible en esta ficha | Licencia de investigacion (no comercial en algunos casos) | safetensors | Base conceptual del modelo; mayor tamano |
| Qwen2.5-Coder 7B | 7B | 32K (segun documentacion publica de Qwen) | Apache 2.0 | safetensors, GGUF | Referencia en codigo, multilingue |
| Llama 3.2 3B | 3B | 128K (segun documentacion publica de Meta) | Licencia Llama | safetensors, GGUF | Alternativa de tamano similar con contexto amplio |

La comparacion debe tomarse con cautela: no hay benchmarks publicados para Rhea-4B que permitan situarlo frente a estas alternativas, y la procedencia exacta del modelo base (Orca 2 frente a Qwen3) no esta confirmada.

## Limitaciones y advertencias

- Solo soporta ingles; no se declaran capacidades en castellano ni en otros idiomas.
- No se documentan la longitud de contexto ni el proceso de entrenamiento, lo que impide evaluar su comportamiento en conversaciones largas.
- Riesgo de alucinacion inherente a los modelos de 4B, especialmente en tareas de razonamiento complejo o codigo de produccion.
- La discrepancia entre el base_model declarado (Orca-2-4B-hight) y la etiqueta qwen3 genera incertidumbre sobre la arquitectura y el tokenizador reales; conviene verificar antes de integrarlo.
- No hay evidencia publicada de soporte real de tool calling ni de formato de agente, pese a las etiquetas.
- Las cuantizaciones Q2_K y Q3_K_M degradan la calidad de forma notable (el propio autor marca Q3_K_M como "lower quality"); para produccion se recomienda Q4_K_M o superior.
- Aunque la licencia es Apache 2.0, el modelo base Orca 2 de Microsoft tiene condiciones de uso propias que podrian afectar a la redistribucion comercial; conviene revisar la licencia del modelo original.
- El repositorio ocupa 36,4 GB por incluir todas las cuantizaciones; descargar solo el archivo necesario.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Rhea-4B-fast-0409-high-GGUF
- Modelo base: https://huggingface.co/roskosmos19/Orca-2-4B-hight
- Cuantizaciones ponderadas/imatrix: https://huggingface.co/mradermacher/Rhea-4B-fast-0409-high-i1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Rhea-4B-fast-0409-high-GGUF
- Dataset declarado: https://huggingface.co/datasets/roskosmos19/Rhea-Coding
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Analisis de cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
