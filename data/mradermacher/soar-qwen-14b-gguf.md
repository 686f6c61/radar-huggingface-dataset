# mradermacher/Soar-qwen-14b-GGUF

## Resumen

Soar-qwen-14b-GGUF es la version cuantizada en formato GGUF del modelo Soar-qwen-14b, desarrollado por julien31 y cuantizado por mradermacher. Se trata de un modelo de lenguaje de 14.770.033.664 parametros (aproximadamente 14,8 mil millones) orientado a generacion de texto y codigo, con enfasis en sintesis de programas, algoritmos evolutivos y resolucion de tareas de tipo ARC (Abstraction and Reasoning Corpus) y ARC-AGI. El modelo base esta construido sobre la familia Qwen de 14B, y ha sido ajustado con un dataset especifico denominado `julien31/soar_arc_train_5M`.

La relevancia de esta ficha radica en que ofrece una via practica de despliegue local del modelo mediante cuantizacion GGUF, con opciones que van desde 5,9 GB (Q2_K) hasta 15,8 GB (Q8_0), lo que permite ejecutarlo en GPUs de consumo y en entornos con recursos limitados. El modelo esta publicado bajo licencia Apache 2.0 y soporta unicamente el idioma ingles segun los metadatos del Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen, segun el nombre del modelo base) |
| Parametros totales | 14.770.033.664 (aproximadamente 14,8B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas); el modelo base en formato Hugging Face/transformers |

## Arquitectura y entrenamiento

El modelo base Soar-qwen-14b es una adaptacion de la familia Qwen de 14B parametros, segun indica el nombre y la referencia `base_model: julien31/Soar-qwen-14b`. Los tags del modelo apuntan a un ajuste orientado a generacion de codigo, sintesis de programas, algoritmos evolutivos y tareas ARC/ARC-AGI. El dataset de entrenamiento declarado es `julien31/soar_arc_train_5M`, cuyo nombre sugiere aproximadamente 5 millones de ejemplos, aunque no se dispone de detalles sobre su composicion, numero de tokens ni si se aplicaron tecnicas de RLHF o DPO.

La innovacion principal de esta publicacion no es arquitectonica sino de distribucion: mradermacher ha generado cuantizaciones estaticas en formato GGUF del modelo base, lo que facilita su ejecucion en herramientas como llama.cpp u Ollama. No se dispone de informacion sobre innovaciones tecnicas adicionales como decodificacion especulativa, atencion lineal u otras.

## Capacidades

- Generacion de texto en ingles.
- Generacion de codigo y sintesis de programas.
- Resolucion de tareas de razonamiento abstracto tipo ARC y ARC-AGI.
- Aplicacion de algoritmos evolutivos (segun los tags del modelo).
- Soporte conversacional (tag `conversational`).
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun los metadatos.
- Capacidades especiales (modo thinking, vision, audio): no disponible en la informacion proporcionada.

## Casos de uso

- **Sintesis de programas para tareas ARC-AGI**: el modelo puede generar programas candidatos que transformen cuadriculas de entrada en salidas segun las reglas inferidas, siendo util en pipelines de investigacion sobre razonamiento abstracto.
- **Generacion de codigo en entornos locales**: al estar disponible en GGUF, puede integrarse en editores o asistentes de codigo que se ejecuten en maquinas sin GPU de datacenter, usando cuantizaciones Q4_K_M (9,1 GB) o Q5_K_M (10,6 GB).
- **Investigacion en algoritmos evolutivos**: el ajuste del modelo sobre datos de sintesis de programas y evolucion lo hace adecuado para generar variantes de programas que luego se evaluan y seleccionan en un bucle evolutivo.
- **Prototipado de agentes de razonamiento**: el tag `conversational` y la compatibilidad con endpoints permiten usar el modelo como backend en prototipos de agentes que resuelven problemas paso a paso, siempre que se valide su comportamiento en tareas multi-paso.
- **Evaluacion comparativa de cuantizaciones**: el repositorio ofrece 11 cuantizaciones distintas, lo que permite estudiar el compromiso entre tamano, velocidad y calidad en tareas de generacion de codigo.
- **Despliegue en entornos con recursos limitados**: con la cuantizacion Q2_K (5,9 GB) o Q3_K_S (6,8 GB) el modelo puede ejecutarse en GPUs de consumo con 8 GB de VRAM, facilitando pruebas locales de modelos de 14B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- **VRAM estimada para inferencia**: depende de la cuantizacion. Aproximadamente 5,9 GB para Q2_K, 8,7-9,1 GB para Q4_K_S/Q4_K_M, 10,4-10,6 GB para Q5_K_S/Q5_K_M, 12,2 GB para Q6_K y 15,8 GB para Q8_0, mas overhead de contexto y KV cache.
- **GPU recomendadas**: no disponible en la informacion proporcionada. Por tamano, cabria en GPUs de consumo como RTX 3090/4090 (24 GB) con cuantizaciones Q4 a Q8, y en GPUs de datacenter como A100 o H100.
- **Cabe en consumer GPU**: si, en GPUs con 8 GB o mas de VRAM usando cuantizaciones Q2_K a Q4_K_M; con 16 GB o mas se pueden usar Q5 y Q6; con 24 GB se puede usar Q8_0.
- **Opciones de despliegue**: llama.cpp, Ollama y otras herramientas compatibles con GGUF; el modelo base en formato transformers puede servirse con vLLM o TGI (no confirmado en la informacion).
- **Latencia y throughput estimados**: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Soar-qwen-14b-GGUF | 14,8B | no disponible | Apache 2.0 | GGUF | Ajustado para ARC, sintesis de programas y algoritmos evolutivos |
| Qwen 14B (base) | ~14B | no disponible | Apache 2.0 (segun familia Qwen) | safetensors, GGUF | Modelo generalista de la misma familia; Soar deriva de el |
| Alternativas de 14B (p. ej. otros modelos Qwen ajustados) | ~14B | no disponible | variable | GGUF | No disponible en la informacion proporcionada |

No se dispone de datos suficientes en la informacion proporcionada para establecer una comparativa cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- **Idioma**: el modelo solo soporta ingles segun los metadatos; no se garantiza un buen rendimiento en castellano u otros idiomas.
- **Sesgos conocidos**: no disponible en la informacion proporcionada.
- **Riesgo de alucinacion**: no se han publicado evaluaciones; como modelo de 14B ajustado para tareas especificas, puede alucinar en dominios fuera de su entrenamiento.
- **Restricciones de licencia**: Apache 2.0 permite uso comercial, pero se recomienda revisar las condiciones del modelo base y del dataset de entrenamiento.
- **Caveats para produccion**: las cuantizaciones Q2_K y Q3_K_M estan marcadas como de menor calidad en la model card; para produccion se recomienda Q4_K_M o superior. No hay cuantizaciones ponderadas/imatrix disponibles en el momento de la publicacion.
- **Contexto**: no se ha publicado la longitud de contexto, lo que impide planificar aplicaciones que dependan de ventanas largas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Soar-qwen-14b-GGUF
- Modelo base: https://huggingface.co/julien31/Soar-qwen-14b
- Dataset de entrenamiento: https://huggingface.co/datasets/julien31/soar_arc_train_5M
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#Soar-qwen-14b-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Preguntas frecuentes del cuantizador: https://huggingface.co/mradermacher/model_requests
