# ggufvault/Qwen3-4B-Thinking-2507-heretic-i1-GGUF

## Resumen

Qwen3-4B-Thinking-2507-heretic-i1-GGUF es una cuantizacion GGUF en formato IQ4_XS del modelo heretic-org/Qwen3-4B-Thinking-2507-heretic, una variante "abliterated" (sin censura) del Qwen3-4B-Thinking-2507 de Alibaba Qwen. La cuantizacion la publica el usuario ggufvault mediante llama.cpp con calibracion iMatrix (perfil tensor-protected con tensores de salida y embedding en Q8_0), pensada para despliegue local en Ollama, llama.cpp, LM Studio, Jan y Open WebUI.

El modelo base cuenta con 4.022.468.096 parametros (4,02B), arquitectura Qwen3ForCausalLM y una ventana de contexto maxima de 262.144 tokens (256K). Su rasgo diferencial frente al Qwen3-4B-Thinking-2507 original es la eliminacion de mecanismos de rechazo ("heretic"/"abliterated"), lo que permite respuestas sin filtros de seguridad del proveedor original, algo relevante para casos de investigacion, red teaming o generacion creativa sin restricciones editoriales.

La relevancia actual radica en que ofrece el rendimiento del Qwen3-4B-Thinking-2507 (que mejora notablemente al Qwen3-4B Thinking original en razonamiento, codigo y agentes) en un paquete de 2,4 GB apto para GPU de consumo, con licencia Apache 2.0 y soporte de plantilla ChatML con etiquetas think y tool calling.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3ForCausalLM (transformer decoder-only) |
| Parametros totales | 4.022.468.096 (4,02B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens (256K) |
| Tipos de cuantizacion | IQ4_XS (iMatrix, perfil tensor-protected con Q8_0 en salida/embedding); los K-quants estaticos Q8_0, Q6_K, Q5_K_M y Q4_K_M estan en el repo ggufvault/Qwen3-4B-Thinking-2507-heretic-GGUF |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); el modelo base upstream esta en safetensors |
| Tamano del repo | 2,4 GB |
| Plantilla de chat | ChatML (Qwen / Thinking-Ready), compatible con --jinja |
| Tokens EOS / stop | `<|im_end|>`, `<|im_start|>` |
| Sampling por defecto | temperature=0.6, top_p=0.95, top_k=20 |
| Corpus de calibracion | bartowski_v6 (GGUFVault v6 Hybrid: chat + tool + code + CoT) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de la familia Qwen3 (Qwen3ForCausalLM) con 4,02B parametros densos, sin mezcla de expertos. La variante "Thinking-2507" corresponde a la actualizacion de julio de 2025 del modo thinking de Qwen3, con mejoras en razonamiento matematico, generacion de codigo y uso de agentes respecto al Qwen3-4B Thinking original. El modelo incorpora etiquetas think para el modo de razonamiento extendido, que se activa mediante la plantilla ChatML.

El upstream heretic-org/Qwen3-4B-Thinking-2507-heretic es una version "abliterated" del modelo oficial, obtenida mediante tecnicas de abliteracion que eliminan direcciones de rechazo del espacio de activaciones, manteniendo el resto de capacidades. Sobre esa variante, ggufvault aplica cuantizacion IQ4_XS con calibracion iMatrix usando un corpus hibrido multidisciplinar (Bartowski calibration_datav5, OpenHermes-2.5, GSM8K y Python Code Instructions 18k Alpaca) para preservar calidad en chat multi-turno, tool calling, matematicas CoT y codigo. No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base ni sobre el proceso de RLHF/DPO aplicado por Qwen.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla ChatML.
- Modo de razonamiento extendido mediante etiquetas think (Thinking-2507).
- Razonamiento matematico y resolucion de problemas con cadena de pensamiento.
- Generacion y comprension de codigo en multiples lenguajes.
- Tool calling / function calling con formato XML `<tool_call>` y JSON de argumentos.
- Soporte de agentes y razonamiento multi-paso (multi-step tool use).
- Contexto largo de hasta 262.144 tokens.
- Respuestas sin filtros de rechazo del proveedor original (variante abliterated), orientada a investigacion y usos sin restricciones editoriales.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- No dispone de vision ni audio segun la informacion disponible.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con historial extenso gracias a su ventana de 256K tokens, manteniendo coherencia en sesiones largas y usando tool calling para consultar sistemas internos (pedidos, tickets, CRM).
- Generacion de codigo en produccion: soporta tool calling y plantilla ChatML con `--jinja`, por lo que puede integrarse en pipelines de CI/CD o asistentes de IDE que invocan funciones de compilacion, tests o busqueda en repositorio.
- Agentes autonomos de automatizacion: con BFCL-v3 de 71,2 y TAU1/TAU2 en el rango 48-66 sobre el modelo base, es adecuado para agentes que encadenan llamadas a herramientas en tareas de reserva, comercio o gestion de APIs.
- Investigacion en seguridad de IA y red teaming: al ser una variante abliterated, permite estudiar comportamientos sin filtros de rechazo, medir sesgos y evaluar robustez de sistemas de moderacion.
- Generacion creativa sin restricciones editoriales: escritura de ficcion, guiones o contenido narrativo donde los filtros del modelo original limitan temas sensibles, con calidad de escritura medida en WritingBench (83,3 en el base).
- Razonamiento matematico asistido en local: con AIME25 de 81,3 y HMMT25 de 55,5 en el base, es util para tutoria o resolucion de problemas paso a paso en entornos sin conexion.
- Despliegue en estaciones de trabajo sin GPU dedicada o con GPU de consumo: el GGUF IQ4_XS de 2,4 GB cabe en equipos modestos mediante Ollama o llama.cpp, permitiendo asistentes privados que no envian datos a la nube.

## Benchmarks y rendimiento

Los datos siguientes corresponden al modelo base Qwen3-4B-Thinking-2507 antes de la abliteracion y cuantizacion, copiados de la model card del repositorio. No hay benchmarks publicados especificos de la variante heretic ni de la cuantizacion IQ4_XS.

| Benchmark | Qwen3-30B-A3B Thinking | Qwen3-4B Thinking | Qwen3-4B-Thinking-2507 |
|---|---|---|---|
| MMLU-Pro | 78,5 | 70,4 | 74,0 |
| MMLU-Redux | 89,5 | 83,7 | 86,1 |
| GPQA | 65,8 | 55,9 | 65,8 |
| SuperGPQA | 51,8 | 42,7 | 47,8 |
| AIME25 | 70,9 | 65,6 | 81,3 |
| HMMT25 | 49,8 | 42,1 | 55,5 |
| LiveBench 20241125 | 74,3 | 63,6 | 71,8 |
| LiveCodeBench v6 | 57,4 | 48,4 | 55,2 |
| CFEval | 1940 | 1671 | 1852 |
| OJBench | 20,7 | 16,1 | 17,9 |
| IFEval | 86,5 | 81,9 | 87,4 |
| Arena-Hard v2 | 36,3 | 13,7 | 34,9 |
| Creative Writing v3 | 79,1 | 61,1 | 75,6 |
| WritingBench | 77,0 | 73,5 | 83,3 |
| BFCL-v3 | 69,1 | 65,9 | 71,2 |
| TAU1-Retail | 61,7 | 33,9 | 66,1 |
| TAU1-Airline | 32,0 | 32,0 | 48,0 |
| TAU2-Retail | 34,2 | 38,6 | 53,5 |
| TAU2-Airline | 36,0 | 28,0 | 58,0 |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,5-3 GB con IQ4_XS (archivo de 2,4 GB mas overhead de contexto KV). Con contexto de 256K completo la KV cache puede superar con holgura la VRAM de GPU de consumo, por lo que conviene reducir el contexto o usar offload.
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM (RTX 3050, RTX 4060, RTX 4090) es suficiente para inferencia a contexto moderado. Para contexto muy largo, A100/H100 o configuraciones con offload a RAM.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna con 4-6 GB de VRAM, y tambien en CPU con llama.cpp u Ollama.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI, y servidores compatibles con la API de OpenAI (endpoints_compatible segun tags).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen3-4B-Thinking-2507-heretic-i1-GGUF (este) | 4,02B | 256K | Apache 2.0 | Variante abliterated cuantizada IQ4_XS |
| Qwen3-4B-Thinking-2507 (oficial) | 4,02B | 256K | Apache 2.0 | Modelo original con filtros de seguridad, safetensors |
| Qwen3-4B Thinking (original) | 4,02B | 32K (segun Qwen3) | Apache 2.0 | Version anterior, menores resultados en AIME25, LiveCodeBench y TAU |
| Qwen3-30B-A3B Thinking | 30B totales / 3B activos | 128K | Apache 2.0 | MoE de mayor calidad pero requiere mucha mas VRAM |

La variante heretic conserva la arquitectura y el tamano del Qwen3-4B-Thinking-2507 oficial, pero elimina los mecanismos de rechazo; el coste tipico de la abliteracion es una ligera perdida de calidad en tareas de alineacion y seguridad. El Qwen3-4B-Thinking-2507 supera al Qwen3-4B Thinking original en la mayoria de benchmarks (AIME25 de 81,3 frente a 65,6; LiveCodeBench de 55,2 frente a 48,4; TAU1-Airline de 48,0 frente a 32,0).

## Limitaciones y advertencias

- La abliteracion elimina los filtros de rechazo, por lo que el modelo puede generar contenido sensible, ofensivo o potencialmente danino sin advertencias; no es apto para productos orientados a publico general sin moderacion adicional.
- La cuantizacion IQ4_XS introduce perdida de precision respecto al modelo en BF16; la degradacion es moderada segun el perfil iMatrix, pero los benchmarks mostrados corresponden al modelo base sin cuantizar.
- Riesgo de alucinacion propio de modelos de 4B: menor fiabilidad que modelos de 30B o superiores en conocimiento factual y tareas complejas.
- Contexto efectivo: aunque la ventana nominal es de 256K, el rendimiento en contextos muy largos puede degradarse y la KV cache consume VRAM adicional.
- Idiomas soportados no documentados en la ficha; el modelo base Qwen3 es multilingue, pero no hay confirmacion en la informacion proporcionada para esta variante.
- Licencia Apache 2.0 permite uso comercial, pero la responsabilidad sobre contenido generado sin filtros recae en el desplegador.
- No se han publicado benchmarks especificos de la variante heretic ni de la cuantizacion, por lo que los numeros de la tabla son referencia pre-abliteracion y pre-cuantizacion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/Qwen3-4B-Thinking-2507-heretic-i1-GGUF
- Modelo base heretic: https://huggingface.co/heretic-org/Qwen3-4B-Thinking-2507-heretic
- Upstream oficial Qwen: https://huggingface.co/Qwen/Qwen3-4B-Thinking-2507
- K-quants estaticos alternativos: https://huggingface.co/ggufvault/Qwen3-4B-Thinking-2507-heretic-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
