# mradermacher/Qwen3.5-2B-conversational-i1-GGUF

## Resumen

`Qwen3.5-2B-conversational-i1-GGUF` es la coleccion de cuantizaciones GGUF generadas por mradermacher a partir del modelo base `Trelis/Qwen3.5-conversational`, un modelo de 2.000 millones de parametros (1.881.825.088 en los pesos completos segun los metadatos del Hub) afinado para uso conversacional. El modelo original pertenece a la familia Qwen3.5 de Alibaba, aqui ajustado por Trelis, y esta cuantizacion emplea el metodo i1 de mradermacher con ficheros imatrix para reducir el tamano de los pesos manteniendo calidad relativa.

El interes practico de esta publicacion es que permite ejecutar un modelo conversacional de 2B parametros en hardware de consumo, desde portatiles con CPU hasta GPUs de gama media, con ficheros que van de 0,9 GB (IQ1/IQ2) a 1,7 GB (Q6_K). El repo pesa 26,1 GB porque incluye todas las variantes de cuantizacion, no porque el modelo ocupe ese espacio.

Con licencia Apache 2.0, es una opcion util para prototipado rapido, aplicaciones de chat locales, entornos con recursos limitados y despliegues en el borde donde no es viable un modelo de mayor tamano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 1.881.825.088 (~1,88B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-IQ3_XXS, i1-Q2_K_S, i1-Q2_K, i1-Q3_K_S, i1-IQ3_XS, i1-IQ3_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-Q4_0, i1-IQ4_XS, i1-Q4_K_S, i1-IQ4_NL, i1-Q4_K_M, i1-Q4_1, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K |
| Idiomas soportados | en (ingles) segun la model card |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones i1 con imatrix); existe tambien una version static en `mradermacher/Qwen3.5-2B-conversational-GGUF` |

## Arquitectura y entrenamiento

La model card de esta cuantizacion no describe la arquitectura del modelo base ni los datos de entrenamiento. Se sabe por los metadatos del Hub que el modelo original es `Trelis/Qwen3.5-2B-conversational`, derivado de la familia Qwen3.5, y que el ajuste es de tipo conversacional. No hay informacion disponible sobre numero de tokens de entrenamiento, composicion del dataset, uso de RLHF o DPO, ni innovaciones tecnicas concretas (decodificacion especulativa, atencion lineal, etc.).

Lo que si documenta la model card es el proceso de cuantizacion: se han producido cuantizaciones ponderadas i1 con ficheros imatrix a partir del modelo base, con el objetivo de ofrecer un abanico de tamanos y calidades que cubre desde ~0,9 GB (IQ1/IQ2) hasta 1,7 GB (Q6_K). El autor indica que las cuantizaciones IQ suelen ser preferibles a las no-IQ de tamano similar, y sugiere Q4_K_M como opcion recomendada por equilibrio entre velocidad y calidad. Tambien se ofrece un fichero imatrix (0,1 GB) para quien quiera generar sus propias cuantizaciones.

## Capacidades

- Generacion de texto y conversacion multi-turno, objetivo principal del ajuste "conversational".
- Razonamiento y generacion de codigo: no documentado explicitamente en la model card; no disponible como capacidad verificada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: la model card declara unicamente ingles (`language: en`).
- Capacidades especiales (modo thinking, vision, audio): no disponible.
- Ejecucion local en formatos GGUF mediante llama.cpp y derivados (Ollama, LM Studio, etc.), lo que permite inferencia en CPU y GPU de consumo.

## Casos de uso

- Chat local en portatil sin GPU: el modelo cabe en 1-1,7 GB en cuantizaciones Q4/Q5/Q6, por lo que se puede ejecutar con llama.cpp u Ollama en un equipo domestico para asistencia conversacional basica.
- Prototipado rapido de asistentes conversacionales en ingles: al ser un modelo de 2B afinado para conversacion, sirve para validar prompts, flujos de dialogo y diseno de interfaz antes de escalar a un modelo mayor.
- Despliegue en el borde (edge) o dispositivos con poca memoria: las variantes IQ2/IQ3 (0,9-1,2 GB) permiten ejecutar el modelo en Raspberry Pi, moviles o mini-PC con RAM limitada para tareas de generacion de texto de baja latencia.
- Generacion de texto en pipelines por lotes: con cuantizaciones Q4_K_M (~1,4 GB) se pueden procesar volumenes moderados de texto en CPU o en una GPU pequena sin saturar memoria.
- Aplicaciones educativas y demos de IA generativa: el bajo requisito de hardware lo hace adecuado para talleres, cursos y demostraciones donde no se dispone de GPU dedicada.
- Base para fine-tuning ligero o experimentation: al estar en Apache 2.0 y con pesos en GGUF y en formato transformers (modelo base), se puede usar como punto de partida para ajustes especificos de dominio en ingles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1-2 GB para las cuantizaciones Q4-Q6; 0,9-1,3 GB para IQ1-IQ3. El fichero de pesos ocupa entre 0,9 y 1,7 GB, mas overhead de contexto KV.
- GPU recomendadas: cualquier GPU con 2-4 GB de VRAM es suficiente; tambien funciona en CPU. GPUs como RTX 3060, RTX 4060, GTX 1660 o superiores son mas que suficientes; A100/H100 no son necesarias para este tamano.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna con 2 GB o mas de VRAM, y en la mayoria de CPUs modernas via llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, kobold.cpp y otros runtimes compatibles con GGUF. Tambien se puede usar con transformers cargando el modelo base en formato original.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo base en la informacion proporcionada, por lo que la comparativa se limita a caracteristicas estructurales.

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3.5-2B-conversational (este, via mradermacher i1-GGUF) | ~1,88B | no disponible | Apache 2.0 | GGUF (multiples cuantizaciones) | Ajuste conversacional de Trelis; solo ingles |
| Qwen3.5-2B-conversational-GGUF (static) | ~1,88B | no disponible | Apache 2.0 | GGUF estatico | Mismo modelo, cuantizaciones estaticas |
| Trelis/Qwen3.5-2B-conversational (base) | ~1,88B | no disponible | Apache 2.0 | safetensors/transformers | Modelo original sin cuantizar |
| Otros modelos 2B de la familia Qwen | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificados en la informacion proporcionada |

## Limitaciones y advertencias

- Idioma: la model card declara unicamente ingles; el rendimiento en castellano no esta garantizado y probablemente sea inferior.
- Sesgos conocidos: no documentados en la informacion disponible; al ser un modelo de 2B entrenado mayoritariamente en ingles, es esperable sesgo linguistico y cultural hacia ese idioma.
- Riesgo de alucinacion: inherente a modelos de este tamano; no hay evaluaciones publicadas que lo cuantifiquen.
- Contexto: no se especifica la longitud de contexto soportada; conviene verificarla antes de usar en tareas de contexto largo.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda revisar la licencia del modelo base original (Trelis/Qwen3.5-2B-conversational) por si anade condiciones adicionales.
- Caveat de cuantizacion: las variantes IQ1/IQ2 y Q2_K degradan notablemente la calidad; para produccion se recomienda Q4_K_M o superior. El autor advierte explicitamente de que IQ1 esta pensado "for the desperate".
- Capacidades no verificadas: tool calling, agentes, vision y modo thinking no estan documentados; no asumir su disponibilidad sin pruebas.
- El repo ocupa 26,1 GB en total por incluir todas las cuantizaciones; descargar solo el fichero necesario.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Qwen3.5-2B-conversational-i1-GGUF
- Modelo base: https://huggingface.co/Trelis/Qwen3.5-2B-conversational
- Cuantizaciones estaticas: https://huggingface.co/mradermacher/Qwen3.5-2B-conversational-GGUF
- Pagina de resumen del autor: https://hf.tst.eu/model#Qwen3.5-2B-conversational-i1-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y peticiones de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests
