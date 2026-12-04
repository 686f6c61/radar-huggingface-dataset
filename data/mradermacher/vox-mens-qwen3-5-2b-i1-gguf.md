# mradermacher/vox-mens-qwen3.5-2b-i1-GGUF

## Resumen

vox-mens-qwen3.5-2b-i1-GGUF es la version cuantizada con imatrix del modelo base vox-foundation/vox-mens-qwen3.5-2b, un modelo de lenguaje de aproximadamente 1.880 millones de parametros construido sobre la familia Qwen 3.5. El trabajo de cuantizacion lo firma mradermacher, un autor habitual en la publicacion de pesos GGUF para llama.cpp, que en este caso distribuye 25 variantes de cuantizacion con y sin imatrix. La relevancia practica reside en que permite ejecutar un modelo de 2B en hardware de consumo con requisitos de VRAM muy contenidos, desde 0,8 GB en IQ1_S hasta 1,7 GB en Q6_K.

El modelo base incorpora la etiqueta gated-delta-networks, lo que sugiere una arquitectura hibrida con capas de atencion lineal de tipo Gated DeltaNet combinadas con atencion clasica, un patron que se ha popularizado en las generaciones recientes de Qwen para reducir el coste de atencion en contextos largos. El ajuste se realizo con QLoRA y RS-LoRA sobre el dataset vox-mens-data-vox-lang, y el autor declara que el modelo ha superado la puerta de evaluacion sobre vox-mens-eval-vox-lang-bench.

La licencia Apache 2.0 facilita el uso comercial sin restricciones adicionales, aunque el soporte linguistico declarado se limita al ingles. El repositorio incluye tanto pesos en formato GGUF como referencias a transformers, vLLM y text-generation-inference, lo que lo hace apto para despliegues en produccion ligera o en entornos de experimentacion con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con Gated DeltaNet (según etiquetas del autor) |
| Parametros totales | 1.881.825.088 (~1,88 B) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ3_XXS, Q2_K_S, Q2_K, Q3_K_S, IQ3_XS, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_K_S, IQ4_NL, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K (mas fichero imatrix) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (imatrix y estaticos en repo separado) |

## Arquitectura y entrenamiento

El modelo base parte de la familia Qwen 3.5 y, segun las etiquetas declaradas por el autor (gated-delta-networks), incorpora capas de atencion lineal basadas en Gated DeltaNet. Este tipo de capa sustituye parte de la atencion cuadratica clasica por un mecanismo de estado recurrente con compuertas, lo que reduce el coste computacional y de memoria en secuencias largas manteniendo la capacidad de modelado. La combinacion de capas hibridas es coherente con el tamano compacto del modelo (1,88 B de parametros) y con su orientacion a inferencia eficiente.

El ajuste fino se realizo mediante QLoRA (cuantizacion de los pesos base durante el entrenamiento) y RS-LoRA (una variante con inicializacion y escalado mejorados de los adaptadores), sobre el dataset vox-mens-data-vox-lang. El autor indica que el modelo ha pasado la evaluacion gate-passed sobre vox-mens-eval-vox-lang-bench, aunque no se detallan en la informacion disponible ni el numero de tokens de entrenamiento, ni la composicion exacta del dataset, ni si hubo fases de RLHF o DPO posteriores al ajuste supervisado.

La cuantizacion de mradermacher emplea ficheros imatrix (matrices de importancia) para ponderar la perdida de calidad en cada tensor, lo que en la practica mejora la fidelidad de las cuantizaciones de baja precision (IQ1, IQ2, IQ3) frente a las estaticas equivalentes. El repositorio incluye ademas un GGUF imatrix independiente para que el usuario pueda generar sus propias cuantizaciones.

## Capacidades

- Generacion de texto conversacional en ingles, con etiquetas de chat compatibles con el formato Qwen.
- Generacion de codigo, segun la etiqueta code del repositorio.
- Razonamiento multi-paso y conversaciones multi-turno (etiquetas conversational y text-generation-inference).
- Compatibilidad declarada con vLLM, text-generation-inference y candle para despliegue.
- Soporte de tool calling y function calling: no confirmado en la informacion disponible.
- Capacidades de agente autonomo: no confirmado en la informacion disponible.
- Vision, audio o modalidades adicionales: no disponible.
- Modo thinking explicito: no disponible en la informacion proporcionada.
- Multilingue: limitado al ingles segun el campo language del repositorio.

## Casos de uso

- Asistentes conversacionales locales en ingles: el modelo cabe en menos de 2 GB de VRAM en cuantizaciones Q4_K_M, por lo que puede ejecutarse en portatiles y mini-PC sin GPU dedicada, gestionando dialogos multi-turno con latencia baja.
- Generacion de codigo asistida en el editor: con la etiqueta code y un tamano de 2B, es adecuado para autocompletado y generacion de fragmentos cortos en entornos con recursos limitados, integrándose en plugins de VS Code o Neovim mediante llama.cpp.
- Prototipado rapido de pipelines de IA generativa: sirve como modelo de sustitucion en fases de desarrollo antes de escalar a modelos mayores, gracias a su compatibilidad con la API de transformers y con servidores OpenAI-compatibles.
- Clasificacion y extraccion de informacion en ingles: con cuantizaciones Q5_K_M o Q6_K se obtiene una fidelidad cercana al modelo original para tareas de etiquetado, resumen y extraccion de entidades en lotes.
- Despliegue en dispositivos de borde: el rango de 0,8 a 1,7 GB permite ejecutarlo en Raspberry Pi 5 con 8 GB de RAM, moviles de gama alta o navegadores mediante WebAssembly, para tareas de asistencia offline.
- Educacion e investigacion: util como modelo de referencia para estudiar el comportamiento de arquitecturas hibridas con Gated DeltaNet y para experimentar con tecnicas de cuantizacion imatrix sin necesidad de infraestructura grande.
- Fine-tuning ligero sobre dominio: al ser un modelo de 2B con licencia Apache 2.0, es viable reajustarlo con LoRA en una unica GPU de 24 GB para adaptarlo a dominios especificos en ingles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor menciona que el modelo ha superado la evaluacion gate-passed sobre vox-mens-eval-vox-lang-bench, pero no se proporcionan cifras concretas (MMLU, HumanEval, GSM8K u otras) ni comparaciones numericas con modelos de referencia.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 0,8 GB (IQ1_S) y 1,7 GB (Q6_K); la opcion recomendada Q4_K_M ocupa 1,4 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para cuantizaciones bajas; RTX 3060, RTX 4060, RTX 4090, A100 y H100 sobradas para todas las variantes.
- Cabe en GPU de consumo: si, en practicamente todas las GPU dedicadas de los ultimos diez anos, e incluso en graficas integradas con memoria compartida suficiente.
- Opciones de despliegue: llama.cpp, Ollama (importando el GGUF), text-generation-inference, vLLM (para el modelo base en safetensors) y candle.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo, se espera un throughput alto en GPU modernas, pero no se aportan cifras verificables.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| vox-mens-qwen3.5-2b-i1-GGUF | ~1,88 B | no disponible | Apache 2.0 | GGUF en HF |
| Qwen2.5-1.5B-Instruct | 1,54 B | 32.768 tokens | Apache 2.0 | safetensors y GGUF |
| Llama-3.2-1B-Instruct | 1,24 B | 131.072 tokens | Llama 3.2 Community | safetensors y GGUF |
| Gemma-2-2B-it | 2,61 B | 8.192 tokens | Gemma Terms | safetensors y GGUF |

La comparacion con Qwen2.5-1.5B-Instruct y Llama-3.2-1B-Instruct es la mas directa por rango de parametros y por licencia permisiva en el caso de Qwen. No se dispone de datos de rendimiento del modelo evaluado que permitan establecer una comparacion cuantitativa con estas alternativas.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; al derivar de Qwen 3.5 y ajustarse sobre un dataset propio, pueden persistir sesgos del modelo base y del corpus de ajuste.
- Riesgo de alucinacion: inherente a los modelos de 2B, especialmente en cuantizaciones por debajo de Q4; se recomienda validacion externa en produccion.
- Limitacion de idioma: el campo language declara unicamente ingles, por lo que el rendimiento en castellano u otros idiomas no esta garantizado.
- Longitud de contexto: no especificada; conviene verificar en el modelo base antes de disenar aplicaciones con ventanas largas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el usuario debe conservar el aviso de licencia y atribuir correctamente al modelo base y al cuantizador.
- Cuantizaciones muy bajas (IQ1, IQ2) degradan notablemente la calidad; el propio autor las etiqueta como "for the desperate" o "mostly desperate".
- El repositorio no incluye informacion sobre tool calling ni sobre formato de plantilla de chat; es necesario consultar el modelo base para integrarlo correctamente.
- No se han publicado metricas de evaluacion que permitan verificar el rendimiento real frente a las alternativas de la misma categoria.

## Enlaces

- Repositorio Hugging Face del GGUF: https://huggingface.co/mradermacher/vox-mens-qwen3.5-2b-i1-GGUF
- Modelo base: https://huggingface.co/vox-foundation/vox-mens-qwen3.5-2b
- Cuantizaciones estaticas del mismo modelo: https://huggingface.co/mradermacher/vox-mens-qwen3.5-2b-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#vox-mens-qwen3.5-2b-i1-GGUF
- Dataset de evaluacion: https://huggingface.co/datasets/vox-foundation/vox-mens-eval-vox-lang-bench
- Dataset de entrenamiento: https://huggingface.co/datasets/vox-foundation/vox-mens-data-vox-lang
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico comparativo de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantizacion del autor: https://huggingface.co/mradermacher/model_requests
