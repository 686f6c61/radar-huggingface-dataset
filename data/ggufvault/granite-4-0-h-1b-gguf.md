# ggufvault/granite-4.0-h-1b-GGUF

## Resumen

`ggufvault/granite-4.0-h-1b-GGUF` es una coleccion de cuantizaciones GGUF estaticas (formato K-Quant) del modelo `ibm-granite/granite-4.0-h-1b`, publicado por el usuario ggufvault. Se trata de un modelo de 1.461.538.368 parametros (~1,46B) con arquitectura `GraniteMoeHybridForCausalLM`, orientado a generacion de texto conversacional y con una ventana de contexto maxima de 131.072 tokens.

El modelo subyacente pertenece a la familia Granite 4.0 de IBM, disenada para despliegue local y en el borde con un equilibrio entre tamano reducido y contexto largo. Esta build concreta no es un modelo nuevo: es una conversion a GGUF pensada para ejecutarse con llama.cpp, Ollama, LM Studio, Jan y Open WebUI, lo que facilita su uso en portatiles y equipos sin GPU dedicada.

Su relevancia actual radica en que ofrece un modelo de ~1,5B con contexto de 128K y licencia Apache 2.0, lo que lo hace atractivo para prototipado rapido, agentes ligeros y tareas de extraccion o resumen sobre documentos largos en entornos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GraniteMoeHybridForCausalLM (hibrida MoE segun tag `granitemoehybrid`) |
| Parametros totales | 1.461.538.368 (~1,46B) |
| Parametros activos | no disponible |
| Longitud de contexto | 131.072 tokens (128K) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quant estaticas via llama.cpp) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (tambien disponible el original en safetensors en el repo base) |

## Arquitectura y entrenamiento

La arquitectura declarada es `GraniteMoeHybridForCausalLM`, etiquetada en los tags como `granitemoehybrid`, lo que indica un diseno hibrido con componentes de mezcla de expertos (MoE). No se dispone de informacion detallada sobre el numero de expertos, la proporcion de parametros activos por token ni la composicion exacta de capas hibridas (atencion clasica frente a componentes recurrentes o de estado).

En cuanto al entrenamiento, esta ficha no incluye datos del proceso de preentrenamiento, numero de tokens, composicion del dataset ni si hubo fases de RLHF o DPO. La unica informacion disponible sobre datos es la del corpus de calibracion usado para generar las cuantizaciones GGUF: `bartowski_v6` (GGUFVault v6 Hybrid), compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, con el objetivo de cubrir chat multi-turno, tool calling, razonamiento matematico con cadena de pensamiento y codigo. Este corpus afecta a la calibracion de las K-Quants, no al entrenamiento del modelo base.

## Capacidades

- Generacion de texto conversacional multi-turno, segun el pipeline `text-generation` y el tag `conversational`.
- Soporte de tool calling y function calling mediante plantilla de chat Jinja2 con etiquetas XML `tools` y `tool_call` para invocar funciones con argumentos en JSON.
- Capacidad de trabajo con documentos: la plantilla incluye un bloque `documents` que instruye al modelo a responder alineado estrictamente con los hechos del contexto proporcionado, util para RAG.
- Ventana de contexto de 131.072 tokens, adecuada para tareas sobre documentos extensos.
- Razonamiento y matematicas: el corpus de calibracion incluye `gsm8k`, lo que sugiere foco en problemas aritmeticos basicos con cadena de pensamiento, aunque no hay benchmarks publicados en esta ficha que lo confirmen.
- Generacion de codigo: el corpus de calibracion incluye instrucciones de Python, si bien no se aportan resultados de HumanEval ni similares.
- Capacidades multilingues: no disponible (el campo de idiomas del repo no esta informado).
- Modo de pensamiento explicito (`think`): no disponible en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 128K tokens, lo que permite mantener historiales largos sin truncar en aplicaciones de escritorio con Ollama o LM Studio.
- RAG sobre documentos largos: la plantilla de chat incluye un bloque `documents` con instrucciones para responder alineado con las fuentes, lo que lo hace adecuado para resumen y Q&A sobre informes extensos en un portatil.
- Agentes ligeros con tool calling: el soporte nativo de etiquetas `tool_call` con argumentos JSON permite integrarlo en pipelines de automatizacion (consulta de APIs internas, envio de correos, busqueda) en entornos con pocos recursos.
- Generacion asistida de codigo en el editor: con cuantizacion Q4_K_M o Q5_K_M cabe en GPU de consumo y puede servir como autocompletado o explicacion de fragmentos en plugins de IDE que hablen con llama.cpp.
- Clasificacion y extraccion de informacion estructurada: el modelo puede recibir documentos largos y devolver campos en JSON aprovechando la ventana de 128K, util para procesar facturas, contratos o tickets en lotes pequenos.
- Prototipado e investigacion de arquitecturas MoE hibridas: al ser un modelo pequeno con arquitectura `GraniteMoeHybridForCausalLM` y licencia Apache 2.0, es un candidato comodo para estudiar el comportamiento de modelos hibridos sin necesidad de grandes clusters.
- Chatbot de atencion al cliente en el borde: por su tamano reducido y disponibilidad en GGUF, puede desplegarse en dispositivos con CPU y poca RAM para consultas frecuentes con fallback a un modelo mayor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (1,46B parametros): aproximadamente 1,6 GB en Q8_0, 1,2 GB en Q6_K, 1,0 GB en Q5_K_M y 0,9 GB en Q4_K_M, sin contar el overhead de contexto KV; con 128K de contexto el consumo de KV puede crecer de forma notable y conviene reducirlo en equipos modestos.
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM es suficiente para las cuantizaciones Q4_K_M y Q5_K_M; para Q8_0 con contexto largo se recomienda 8 GB o mas. Modelos como RTX 3060, RTX 4060, RTX 4090, A100 o H100 pueden ejecutarlo sin problemas, aunque en A100/H100 el modelo queda muy sobredimensionado.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna con 4 GB o mas, y tambien en CPU con RAM suficiente (2-4 GB).
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI y cualquier runtime compatible con GGUF; el repo tambien declara compatibilidad con `transformers` y `endpoints_compatible`.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; con un modelo de 1,46B en Q4_K_M sobre GPU de consumo es razonable esperar decenas de tokens por segundo, pero no hay cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| granite-4.0-h-1b (esta build GGUF) | 1,46B | 131.072 | Apache 2.0 | GGUF en HF, base en safetensors |
| Llama 3.2 1B Instruct | 1,2B | 128K | Llama 3.2 Community | GGUF y safetensors en HF |
| Qwen2.5 1.5B Instruct | 1,5B | 32.768 | Apache 2.0 | GGUF y safetensors en HF |
| SmolLM2 1.7B Instruct | 1,7B | 8.192 (ampliable) | Apache 2.0 | GGUF y safetensors en HF |

La comparativa se basa en datos publicos de los modelos alternativos; no se dispone de resultados de benchmarks de esta build que permitan comparar rendimiento numerico frente a ellos.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; al ser un modelo pequeno entrenado por IBM, es esperable que herede sesgos de sus datos, pero no hay documentacion al respecto en esta ficha.
- Riesgo de alucinacion: inherente a modelos de ~1,5B; la plantilla de chat incluye instrucciones para ceñirse a los documentos proporcionados, pero no garantiza eliminar alucinaciones.
- Limitaciones de contexto o idioma: el campo de idiomas no esta informado en el repo; la ventana de 128K es teorica y el rendimiento real en contextos muy largos puede degradarse.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; no se identifican restricciones adicionales en la informacion disponible.
- Caveats para produccion: se trata de una cuantizacion de terceros (ggufvault), no oficial de IBM; conviene validar la calidad de las K-Quants frente al modelo original antes de desplegar. El repo no informa de parametros activos ni de detalles MoE, lo que dificulta estimar coste real por token en escenarios de alto throughput.
- El campo de idiomas del repo esta vacio, por lo que no se puede asumir soporte multilingue solido sin evaluacion propia.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/granite-4.0-h-1b-GGUF
- Modelo base: https://huggingface.co/ibm-granite/granite-4.0-h-1b
- Modelo base upstream: https://huggingface.co/ibm-granite/granite-4.0-h-1b-base
- Variante iQuant (IQ4_NL, IQ4_XS, IQ3_M, etc.): https://huggingface.co/ggufvault/granite-4.0-h-1b-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
