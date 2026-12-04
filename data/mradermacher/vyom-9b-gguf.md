# mradermacher/Vyom-9b-GGUF

## Resumen

Vyom-9b-GGUF es la version cuantizada en formato GGUF del modelo Vyom-9b, desarrollado originalmente por AaravAggarwal y convertido a GGUF por mradermacher. Se trata de un modelo de generacion de texto de aproximadamente 9.200 millones de parametros, construido sobre la arquitectura Qwen 3.5 y afinado mediante LoRA fusionado (lora-merged) para tareas de tool calling y soporte de MCP (Model Context Protocol). El modelo esta disenado para integraciones conversacionales con capacidades de llamada a funciones, lo que lo hace relevante para pipelines de agentes y automatizacion.

La relevancia de esta publicacion reside en que ofrece el modelo base en una bateria completa de cuantizaciones GGUF estaticas (desde Q2_K hasta f16), lo que permite desplegarlo en hardware de consumo con llama.cpp u Ollama sin necesidad de GPUs de datacenter. El modelo base declara licencia Apache 2.0 y soporte unicamente para ingles, con una ventana de contexto no especificada en la informacion disponible.

Al estar construido sobre Qwen 3.5 y orientado a tool calling, Vyom-9b se posiciona como una alternativa de tamano medio para aplicaciones de agentes y asistentes que requieren invocar herramientas externas, aunque la ausencia de benchmarks publicados y de documentacion detallada sobre el entrenamiento limita la evaluacion rigurosa de su rendimiento real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (basada en Qwen 3.5), LoRA fusionado |
| Parametros totales | 9.197.093.888 (~9,2 B) |
| Parametros activos | no disponible (no es MoE segun la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | f16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas); modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo base Vyom-9b se construye sobre la arquitectura Qwen 3.5, un transformer decoder-only de aproximadamente 9.200 millones de parametros. Segun las etiquetas de la model card, el modelo ha sido sometido a un proceso de LoRA fusionado (lora-merged), lo que indica que se aplico un ajuste fino mediante Low-Rank Adaptation y posteriormente se fusionaron los adaptadores en los pesos base. Las etiquetas tambien indican especializacion en tool calling y MCP (Model Context Protocol), lo que sugiere un entrenamiento orientado a la invocacion de funciones y la integracion con servidores de herramientas.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se documentan innovaciones tecnicas especificas como decodificacion especulativa o atencion lineal. La cuantizacion fue realizada por mradermacher mediante conversion desde el formato Hugging Face (convert_type: hf) con cuantizacion de tensores de salida (output_tensor_quantised: 1). No se generaron cuantizaciones ponderadas/imatrix, solo estaticas.

## Capacidades

- Generacion de texto conversacional en ingles.
- Tool calling / function calling: el modelo esta etiquetado explicitamente para invocacion de herramientas.
- Soporte de MCP (Model Context Protocol): orientado a la integracion con servidores de herramientas y agentes.
- Razonamiento multi-paso y uso en agentes, derivado de su especializacion en tool calling.
- Compatibilidad con endpoints (tag endpoints_compatible).
- Capacidades multilingues: limitadas al ingles segun la model card.
- No se documentan capacidades de vision, audio ni modo thinking explicito.

## Casos de uso

- Asistentes conversacionales con invocacion de herramientas: el modelo puede gestionar dialogos multi-turno e invocar funciones externas (APIs, bases de datos) gracias a su entrenamiento en tool calling, integrandose en backends de atencion al cliente.
- Agentes autonomos con MCP: al soportar Model Context Protocol, puede conectarse a servidores de herramientas estandarizados para tareas como consulta de documentacion, ejecucion de comandos o acceso a servicios web.
- Automatizacion de flujos de trabajo: en pipelines de CI/CD o RPA, el modelo puede decidir que herramienta invocar en cada paso y generar las llamadas con los parametros adecuados.
- Despliegue en hardware de consumo: las cuantizaciones Q4_K_M (5,9 GB) y Q5_K_M (6,8 GB) permiten ejecutar el modelo en GPUs consumer de 8-12 GB de VRAM mediante llama.cpp u Ollama, habilitando prototipos locales de agentes.
- Chatbot de soporte tecnico en ingles: con contexto conversacional y capacidad de consultar bases de conocimiento mediante function calling, adecuado para entornos donde el idioma de trabajo sea el ingles.
- Generacion de codigo asistida por herramientas: el modelo puede invocar interpretes o linters a traves de tool calling para validar y refinar el codigo generado en un bucle agente.
- Evaluacion e investigacion de agentes: como modelo de 9B con licencia Apache 2.0 y multiples cuantizaciones, sirve como banco de pruebas para experimentos de agentes y MCP en entornos con recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion (pesos + overhead de contexto):
  - Q2_K (4,1 GB): ~5-6 GB de VRAM.
  - Q3_K_M (4,9 GB): ~6-7 GB de VRAM.
  - Q4_K_M (5,9 GB): ~7-8 GB de VRAM.
  - Q5_K_M (6,8 GB): ~8-9 GB de VRAM.
  - Q6_K (7,7 GB): ~9-10 GB de VRAM.
  - Q8_0 (9,9 GB): ~11-12 GB de VRAM.
  - f16 (18,5 GB): ~20 GB de VRAM.
- GPU recomendadas: RTX 3060 12 GB, RTX 4070, RTX 4080, RTX 4090 para cuantizaciones Q4-Q8; A100/H100 solo necesarias para f16 o alto throughput.
- Cabe en GPU consumer: si, en RTX 3060 12 GB con Q4_K_M o Q5_K_M; en GPUs de 8 GB con Q3_K_M o IQ4_XS.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF; el modelo base puede servirse con vLLM o TGI en formato safetensors.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Vyom-9b-GGUF | ~9,2 B | no disponible | Apache 2.0 | GGUF | Tool calling, MCP, solo ingles |
| Qwen 2.5 7B Instruct (GGUF) | ~7,6 B | 32K (tipico) | Apache 2.0 | GGUF | Multilingue, base similar |
| Llama 3.1 8B Instruct (GGUF) | ~8 B | 128K | Llama 3.1 Community | GGUF | Multilingue, tool calling |
| Mistral 7B Instruct (GGUF) | ~7,2 B | 32K | Apache 2.0 | GGUF | Multilingue, tool calling |

La comparativa es orientativa: no se dispone de benchmarks de Vyom-9b que permitan contrastar rendimiento real frente a estas alternativas. La ventaja principal de Vyom-9b es su especializacion en MCP y tool calling con licencia Apache 2.0; su limitacion es el soporte exclusivo de ingles y la falta de documentacion sobre contexto y entrenamiento.

## Limitaciones y advertencias

- Solo soporta ingles; no apto para produccion en castellano u otros idiomas sin evaluacion adicional.
- Longitud de contexto no documentada: riesgo de truncamiento en conversaciones largas o tareas de agente con mucho historial.
- Ausencia total de benchmarks publicados: no hay evidencia cuantitativa de calidad en MMLU, HumanEval, GSM8K ni tareas de tool calling.
- Riesgo de alucinacion inherente a modelos de 9B, especialmente en invocacion de herramientas con parametros complejos.
- Sesgos desconocidos: no se documenta la composicion del dataset de entrenamiento ni procesos de alineacion (RLHF/DPO).
- Las cuantizaciones Q2_K y Q3_K_M degradan la calidad; para produccion se recomienda Q4_K_M o superior.
- No hay cuantizaciones imatrix/ponderadas disponibles, lo que puede reducir la calidad frente a alternativas con calibracion.
- Repo de 84 GB: requiere descargar solo el archivo de cuantizacion deseado, no el repositorio completo.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base y de los datos de entrenamiento antes de uso comercial.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/mradermacher/Vyom-9b-GGUF
- Modelo base: https://huggingface.co/AaravAggarwal/Vyom-9b
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#Vyom-9b-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests
