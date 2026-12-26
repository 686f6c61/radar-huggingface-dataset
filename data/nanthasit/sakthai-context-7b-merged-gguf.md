# Nanthasit/sakthai-context-7b-merged-GGUF

## Resumen

SakThai Context 7B merged (GGUF) es la distribucion cuantizada en formato GGUF del checkpoint fusionado `Nanthasit/sakthai-context-7b-merged`, desarrollado por el autor Nanthasit dentro de la familia SakThai (House of Sak). El modelo parte de Qwen2.5-7B-Instruct y combina el comportamiento de uso de herramientas de `sakthai-context-7b-tools` con la capacidad de contexto largo de `sakthai-context-7b-128k`.

Resuelve un problema practico: ofrecer un modelo de 7.615.616.512 parametros (aproximadamente 7,6 B) con soporte de tool calling y contexto largo que pueda ejecutarse en CPU o en GPU de consumo mediante llama.cpp u Ollama, sin necesidad de servidores de inferencia de gama alta. El repositorio contiene unicamente el archivo cuantizado Q8_0 (8.098.526.816 bytes, unos 8,10 GB), mientras que los pesos completos en safetensors, el tokenizador y los archivos de evaluacion permanecen en el repositorio principal.

Su relevancia radica en la combinacion de tres factores: licencia Apache 2.0 heredada del modelo base, integracion directa con el ecosistema llama.cpp/Ollama y un checkpoint que agrega dos lineas de entrenamiento (herramientas y contexto largo) sobre una base ampliamente probada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer, basada en Qwen2.5-7B-Instruct (merge de checkpoints `sakthai-context-7b-tools` y `sakthai-context-7b-128k`) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | 128 000 tokens en el checkpoint `sakthai-context-7b-128k` de origen; los ejemplos de ejecucion usan `-c 4096` / `n_ctx=4096`, configurables en tiempo de inferencia |
| Tipos de cuantizacion | Q8_0 (unico archivo publicado en este repositorio) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (el repositorio principal contiene safetensors) |

## Arquitectura y entrenamiento

La arquitectura corresponde a la de Qwen2.5-7B-Instruct, un transformer de 7,615.616.512 parametros, sin mezcla de expertos. El checkpoint publicado aqui es el resultado de una fusion (merge) de dos variantes entrenadas sobre la misma base: `sakthai-context-7b-tools`, orientada a tool calling y function calling, y `sakthai-context-7b-128k`, orientada a contexto largo. No se detalla en la informacion disponible la tecnica exacta de fusion (por ejemplo, peso medio, SLERP o DARE) ni los hiperparametros empleados.

Los datos de entrenamiento declarados son tres conjuntos: `Nanthasit/sakthai-combined-v6`, `Nanthasit/sakthai-combined-v7` y `Nanthasit/sakthai-irrelevance-supplement`, este ultimo aparentemente destinado a reforzar la deteccion de consultas irrelevantes. No se especifica el numero de tokens, la composicion del corpus ni si se aplico RLHF, DPO o alguna tecnica de alineamiento posterior. Tampoco se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal; el modelo se distribuye para ejecucion estandar con llama.cpp, incluyendo soporte de plantilla Jinja (`--jinja`).

## Capacidades

- Generacion de texto conversacional multi-turno en ingles.
- Tool calling y function calling, herencia de la variante `sakthai-context-7b-tools`.
- Soporte de agentes y razonamiento multi-paso mediante llamadas encadenadas a herramientas.
- Manejo de contexto largo, hasta 128 000 tokens segun el checkpoint de origen.
- Deteccion de consultas irrelevantes o fuera de dominio, gracias al conjunto `sakthai-irrelevance-supplement`.
- Ejecucion en CPU o GPU de consumo mediante llama.cpp, llama-server, llama-cpp-python y Ollama.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).
- No se documentan capacidades de vision, audio, generacion de codigo especializada ni modo de razonamiento explicito con etiquetas think.

## Casos de uso

- Agentes de automatizacion con herramientas: el modelo puede emitir llamadas estructuradas a funciones, por lo que resulta adecuado para flujos donde un orquestador expone APIs (calendario, CRM, consultas a bases de datos) y el modelo decide que herramienta invocar y con que argumentos.
- Asistentes conversacionales de contexto largo: con capacidad de hasta 128 000 tokens, puede mantener el historial de una sesion extensa o procesar documentos largos en una sola pasada sin fragmentar el contexto.
- Inferencia en CPU y entornos sin GPU: al distribuirse en GGUF Q8_0 y ofrecer recetas para llama.cpp y Ollama, es viable desplegarlo en portatiles, servidores sin acelerador o entornos de desarrollo locales.
- Filtrado de consultas fuera de dominio: el conjunto de irrelevancia sugiere que el modelo puede clasificar peticiones que no corresponden al dominio de una aplicacion antes de enrutarlas.
- Prototipado rapido de pipelines de agentes: la integracion con `llama-cpp-python` permite incrustar el modelo en scripts Python con `create_chat_completion`, util para validar disenos de agente antes de pasar a un modelo mayor.
- Chat de soporte tecnico en ingles: la combinacion de contexto largo y llamadas a herramientas permite recuperar informacion de sistemas internos y responder en una misma conversacion.
- Evaluacion comparativa de cuantizaciones: al ser Q8_0 el unico formato publicado, sirve como referencia de alta fidelidad para medir la perdida de calidad frente a cuantizaciones menores que el usuario genere a partir de los safetensors del repositorio principal.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite al repositorio principal (`Nanthasit/sakthai-context-7b-merged`) para consultar benchmarks, limites y detalles de entrenamiento, pero esos datos no aparecen en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo Q8_0 ocupa 8,10 GB (8.098.526.816 bytes); con overhead de contexto y cache KV, se recomienda al menos 10-12 GB de memoria para ejecucion completa en GPU con contexto moderado (4096 tokens).
- GPU recomendadas: GPU con 12 GB o mas de VRAM para descargar todas las capas en GPU (`n_gpu_layers=-1`), como RTX 3060 12 GB, RTX 4070, RTX 4090, A100 o H100. En GPU de 8 GB seria necesario descargar parte de las capas a CPU.
- Ejecucion en CPU: viable, ya que el modelo esta empaquetado en GGUF y la model card incluye la etiqueta `cpu-inference`; el rendimiento dependera del numero de nucleos y del ancho de banda de memoria.
- Opciones de despliegue: llama.cpp (`llama serve -hf ...:Q8_0 -c 4096` o `llama-server -m ... -c 4096 --jinja`), Ollama (`ollama run hf.co/Nanthasit/sakthai-context-7b-merged-GGUF:Q8_0`) y llama-cpp-python.
- Latencia y throughput: no disponible; no se publican mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| SakThai Context 7B merged (GGUF) | 7.615.616.512 | hasta 128 000 tokens (checkpoint de origen) | Apache 2.0 | GGUF Q8_0 | Merge de variantes tools y 128k sobre Qwen2.5-7B-Instruct |
| Qwen2.5-7B-Instruct | 7,6 B aprox. | 128 000 tokens | Apache 2.0 | safetensors, GGUF (comunidad) | Modelo base oficial; sin el ajuste de tool calling ni el suplemento de irrelevancia |
| SakThai Context 7B (repositorio principal) | 7.615.616.512 | hasta 128 000 tokens | Apache 2.0 | safetensors | Pesos completos, tokenizador y evaluacion; incluye benchmarks |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada, por lo que la comparativa se limita a parametros, contexto, licencia y disponibilidad.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan; al derivar de Qwen2.5-7B-Instruct y de datasets propios del autor, hereda los sesgos del modelo base y de esos conjuntos, que no se describen.
- Riesgo de alucinacion: no se publican tasas de alucinacion ni evaluaciones de fidelidad; en tareas de tool calling conviene validar los argumentos generados antes de ejecutar acciones.
- Idioma: solo se declara ingles; el rendimiento en castellano no esta garantizado ni evaluado.
- Contexto: aunque el checkpoint de origen soporta 128 000 tokens, los ejemplos de la model card configuran 4096 tokens; el uso de ventanas muy largas incrementa el consumo de memoria y puede degradar la calidad sin evaluaciones publicadas.
- Licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones de los datasets de entrenamiento, que no se detallan.
- Cuantizacion: solo se ofrece Q8_0; no hay versiones Q4_K_M, Q5_K_M ni otras que reduzcan el requisito de memoria.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia comunitaria de uso ni validacion independiente.
- No se documentan benchmarks, limites de entrenamiento ni detalles de la fusion, lo que dificulta la evaluacion rigurosa en produccion.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Nanthasit/sakthai-context-7b-merged-GGUF
- Repositorio principal (pesos safetensors y evaluacion): https://huggingface.co/Nanthasit/sakthai-context-7b-merged
- Archivo Q8_0: https://huggingface.co/Nanthasit/sakthai-context-7b-merged-GGUF/resolve/main/sakthai-context-7b-merged-Q8_0.gguf
- Dataset `sakthai-combined-v6`: https://huggingface.co/datasets/Nanthasit/sakthai-combined-v6
- Dataset `sakthai-combined-v7`: https://huggingface.co/datasets/Nanthasit/sakthai-combined-v7
- Dataset `sakthai-irrelevance-supplement`: https://huggingface.co/datasets/Nanthasit/sakthai-irrelevance-supplement
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Modelo base Qwen2.5-7B-Instruct: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
