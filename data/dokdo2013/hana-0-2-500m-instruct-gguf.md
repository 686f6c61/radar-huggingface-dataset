# dokdo2013/Hana-0.2-500M-Instruct-GGUF

## Resumen

Hana-0.2-500M-Instruct-GGUF es la distribucion en formato GGUF del modelo Hana-0.2-500M-Instruct, un modelo de lenguaje de 499.192.832 parametros (aproximadamente 500M) desarrollado por dokdo2013 (Hana Labs) y publicado bajo licencia Apache-2.0. Se trata de un modelo instructivo orientado a generacion de texto conversacional, con soporte explicito de tool calling y capacidades multilingues centradas en coreano (ko) e ingles (en).

El modelo deriva de una arquitectura tipo Qwen3 (segun las etiquetas del repositorio) y se distribuye en tres precisiones GGUF: BF16, Q8_0 y Q4_K_M, lo que permite ejecutarlo en CPU, Apple Silicon y GPU mediante Ollama y llama.cpp. Su relevancia actual radica en que ofrece un modelo abierto de ~500M parametros con soporte de function calling, pensado para inferencia local en entornos con recursos limitados (edge, portatiles, contenedores pequenos) sin depender de APIs externas.

La ficha se centra en la variante GGUF, aunque el modelo base en safetensors (BF16) y el checkpoint base preentrenado estan tambien disponibles en el Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3 (segun tags del repo); detalles internos no disponibles |
| Parametros totales | 499.192.832 (~500M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el ejemplo de llama-server usa `-c 4096`) |
| Tipos de cuantizacion | BF16, Q8_0, Q4_K_M (GGUF) |
| Idiomas soportados | Coreano (ko), ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (safetensors BF16 disponible en el repo base) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer de tipo Qwen3, segun las etiquetas declaradas en el repositorio (`qwen3`). El checkpoint distribuido aqui corresponde al `v4.1` del modelo instructivo, exportado desde el repo original en BF16 safetensors. Un detalle tecnico relevante es que Hana-0.2-500M pliega un escalado residual de `1/32` dentro de los pesos de proyeccion durante la exportacion a Hugging Face; por eso se distribuye BF16 en lugar de F16, ya que BF16 preserva el rango completo de exponente FP32 sin subdesbordamiento de subnormales FP16. Las cuantizaciones Q8_0 y Q4_K_M se generan directamente desde el GGUF BF16 verificado, con paridad de token-ID 5/5 respecto al `tokenizer.json` de HF usando el mapeo de pre-tokenizador `smollm`.

No se dispone en la informacion proporcionada de datos sobre numero de tokens de entrenamiento, composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o SFT. La model card menciona que existen pesos QAT `Q4_0` STE exploratorios (46K) en el apendice A del informe tecnico, pero no se distribuyen en este repositorio. El modelo soporta tool calling, con una nota tecnica especifica sobre el serializado de JSON en historiales multi-turno (usar espacio tras los dos puntos, `": "` y `", "`, para respetar los limites de tokens BPE).

## Capacidades

- Generacion de texto conversacional en coreano e ingles.
- Razonamiento basico y respuesta a instrucciones (modelo instructivo).
- Tool calling / function calling con formato `<|tool_call|>` y bloques JSON.
- Soporte de conversaciones multi-turno (con la advertencia de serializacion JSON mencionada).
- Capacidades multilingues limitadas a ko y en.
- No se declaran capacidades de vision, audio ni modo de razonamiento extendido (thinking).
- Compatible con endpoints y despliegue via Ollama y llama.cpp.

## Casos de uso

- Asistente local en portatiles y equipos de sobremesa: con Q4_K_M (~335 MB) o Q8_0 (~533 MB) el modelo cabe en RAM modesta y puede ejecutarse en CPU sin GPU, ideal para asistentes personales offline.
- Inferencia en el edge y dispositivos embebidos: el tamano reducido permite desplegar el modelo en Raspberry Pi, mini-PC o contenedores ligeros para tareas de clasificacion, resumen o respuesta a preguntas sencillas.
- Agentes ligeros con tool calling: el soporte de function calling permite integrar el modelo en flujos de automatizacion (consultas a APIs, ejecucion de acciones) donde no se requiere un modelo grande.
- Prototipado rapido de aplicaciones conversacionales: gracias a Ollama (`ollama run hf.co/dokdo2013/Hana-0.2-500M-Instruct-GGUF:Q8_0`) se puede levantar un chatbot funcional en un solo comando para validar ideas.
- Aplicaciones centradas en coreano: es uno de los pocos modelos abiertos de ~500M con soporte nativo de coreano, util para chatbots de atencion al cliente o procesamiento de texto en ese idioma.
- Evaluacion y experimentacion academica: al ser Apache-2.0 y de tamano pequeno, sirve como banco de pruebas para estudiar cuantizacion, tool calling o tecnicas de alineacion en modelos pequenos.
- Generacion de texto en entornos sin conexion: util en escenarios con requisitos de privacidad donde no se puede enviar datos a APIs externas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite al informe tecnico (`hanalabs.kr/en/research/hana-0-2-500m-technical-report`) y al repositorio de evaluacion publica (`github.com/dokdo2013/hana`), pero no se incluyen cifras concretas (MMLU, HumanEval, GSM8K, etc.) en los datos proporcionados.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: Q4_K_M ~335 MB (320 MiB), Q8_0 ~533 MB (509 MiB), BF16 ~1.00 GB (955 MiB). Con overhead de contexto y runtime, se recomienda al menos 1-2 GB de RAM/VRAM.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) es mas que suficiente; tambien funciona en Apple Silicon y en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer e incluso en CPU sin GPU dedicada.
- Opciones de despliegue: Ollama (`ollama run hf.co/dokdo2013/Hana-0.2-500M-Instruct-GGUF:Q8_0`), llama.cpp (`llama-server -m ... -c 4096 --repeat-penalty 1.12`), y mediante el `Modelfile` incluido en el repo.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. El modelo se usa en una demo web en navegador sobre CPU (`try.hanalabs.kr`), lo que sugiere latencias interactivas en hardware modesto, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Hana-0.2-500M-Instruct-GGUF | ~500M | No disponible | ko, en | Apache-2.0 | GGUF |
| Qwen3 (variantes pequenas) | No disponible en la informacion | No disponible | No disponible | No disponible | No disponible |
| SmolLM (referencia por pre-tokenizador) | No disponible en la informacion | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes en la informacion proporcionada para una comparativa cuantitativa con alternativas concretas. El modelo se posiciona en la categoria de LLM pequenos (~500M) con soporte de tool calling y enfoque en coreano, donde la oferta abierta es limitada.

## Limitaciones y advertencias

- Tamano reducido (~500M): capacidad de razonamiento, conocimiento factual y generacion de codigo limitadas en comparacion con modelos de 7B o superiores; riesgo elevado de alucinacion en tareas complejas.
- Cobertura idiomatica restringida a coreano e ingles; el rendimiento en castellano no esta garantizado ni documentado.
- Longitud de contexto no documentada en la informacion disponible; el ejemplo de llama-server usa 4096 tokens, por lo que no debe asumirse ventanas mayores.
- Tool calling sensible al formato: en historiales multi-turno es necesario serializar el JSON con espacio tras los dos puntos (`": "` / `", "`) para evitar problemas de tokenizacion BPE.
- Licencia Apache-2.0: permite uso comercial y modificacion, pero conviene revisar las obligaciones de atribucion y el aviso de cambios.
- Los pesos QAT Q4_0 STE exploratorios mencionados en el informe tecnico no se distribuyen en este repositorio; no deben asumirse disponibles.
- No se han publicado benchmarks en la informacion proporcionada, por lo que no hay evidencia cuantitativa de rendimiento para produccion.

## Enlaces

- Repositorio GGUF: https://huggingface.co/dokdo2013/Hana-0.2-500M-Instruct-GGUF
- Modelo base (safetensors BF16): https://huggingface.co/dokdo2013/Hana-0.2-500M-Instruct
- Checkpoint base preentrenado: https://huggingface.co/dokdo2013/Hana-0.2-500M-Base
- Demo en navegador: https://try.hanalabs.kr
- Informe tecnico: https://hanalabs.kr/en/research/hana-0-2-500m-technical-report
- Nota sobre tool calling: https://hanalabs.kr/en/research/hana-0-2-500m-tool-calling-postmortem
- Codigo y evaluacion publica: https://github.com/dokdo2013/hana
