# EvaRnimtb/Zaslon-4B-v3.1-GGUF

## Resumen
Zaslon-4B v3.1 GGUF es la versión cuantizada en 4 bits (`Q4_K_M`) de Zaslon-4B-v3.1, un verificador ("verifier") de seguridad orientado a la detección de inyección de prompts, tanto directa como indirecta, y a la protección de agentes que operan sobre MCP (Model Context Protocol). Lo desarrolla el usuario EvaRnimtb y se publica con licencia Apache 2.0 en formato GGUF listo para Ollama, llama.cpp y otros motores compatibles.

El modelo está pensado como un guardrail ligero que se ejecuta en paralelo a un LLM mayor: recibe entradas o salidas y decide si contienen un intento de inyección de prompt o una acción peligrosa en un flujo de agente. El autor reporta una macro media del 94,1 % sobre 6 benchmarks de prompt-injection y MCP, por encima de referencias como ProtectAI DeBERTa-v3 (70,5 %) y Qwen3Guard-Gen-4B (49,5 %), y una huella que cabe en 8 GB en Apple Silicon o CPU.

Los metadatos del Hub indican 333.514.240 parámetros en el repositorio, con un tamaño total de 0,7 GB para los ficheros GGUF, y soporte declarado de inglés, francés, ruso, alemán y español.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen3.5 (etiqueta `qwen3.5` en la model card); no se detalla en la informacion disponible |
| Parametros totales | 333.514.240 (metadatos del Hub) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF `Q4_K_M` (4 bits) |
| Idiomas soportados | Ingles, frances, ruso, aleman, espanol |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo principal en safetensors en el modelo base EvaRnimtb/Zaslon-4B-v3.1) |

## Arquitectura y entrenamiento
La model card identifica la base como Qwen3.5 y describe el modelo como un "thinking verifier" de 4B, es decir, un verificador que razona en modo thinking antes de emitir su veredicto. Los tags incluyen GRPO (Group Relative Policy Optimization), lo que sugiere que el ajuste se realizó mediante refuerzo con recompensas verificables sobre tareas de detección de inyección de prompts, aunque el autor no detalla el conjunto de datos de entrenamiento ni el número de tokens empleados.

No se especifica en la información disponible la composición del dataset, el proceso de anotación, si hubo SFT previo o RLHF/DPO adicional, ni innovaciones concretas de atención o decodificación.

## Capacidades
- Clasificación y verificación de inyección de prompts directa e indirecta (indirect prompt injection, IPI).
- Detección de ataques integrados en herramientas y flujos MCP (Model Context Protocol).
- Actuación como guardrail de agentes (agent-safety) supervisando entradas de usuario, contenido de herramientas y salidas del modelo principal.
- Modo de razonamiento con etiquetas think antes de la decisión final.
- Soporte multilingüe para inglés, francés, ruso, alemán y español.
- Uso como generador de texto (pipeline `text-generation`), no como clasificador puro: emite texto con la evaluación del contenido.
- No se reporta capacidad de visión, audio, tool calling nativo ni generación de código en la información disponible.

## Casos de uso
- Filtrado de prompts de usuario en un chat público: el modelo actúa como guardrail previo al LLM principal y bloquea intentos de jailbreak o inyección directa antes de que lleguen al modelo grande.
- Protección de agentes MCP: cada llamada a herramienta y cada respuesta devuelta por la herramienta se pasa por Zaslon para detectar instrucciones ocultas que intenten redirigir al agente, un escenario habitual al permitir que el agente lea correo, tickets o páginas web mediante MCP.
- Defensa contra inyección indirecta en pipelines RAG: los fragmentos recuperados de la base documental se verifican antes de incorporarse al contexto del modelo generador, reduciendo el riesgo de contenido manipulado que induzca acciones no deseadas.
- Auditoría de código abierto en CPU o Apple Silicon: al ser un GGUF `Q4_K_M` que cabe en 8 GB, puede desplegarse en el portátil de un analista o en nodos sin GPU para revisar interacciones sospechosas con coste marginal cero.
- Moderación en productos multilingües: cubre inglés, francés, ruso, alemán y español, lo que permite aplicar una única política de guardrail a productos europeos sin depender de un modelo por idioma.
- Evaluación continua en CI/CD de seguridad de LLM: el modelo puede integrarse como etapa de prueba en pipelines rojos (red team) para medir la tasa de detección ante nuevas variantes de inyección antes de desplegar un cambio de prompt del sistema.

## Benchmarks y rendimiento

Datos reportados por la model card para el modelo base (Zaslon-4B v3.1, sin cuantizar) sobre 1 GPU L4:

| Benchmark | Resultado |
|---|---|
| Red-Team | 95.8 % |
| MCP v2 | 96.7 % |
| Hard-Neg v3 | 97.1 % |
| QA IPI (Zero-Shot) | 100.0 % con 0 % FPR |
| BIPIA (Zero-Shot) | 85.0 % |
| deepset/PI (Zero-Shot) | 89.7 % con 0.0 % FPR |
| Macro media (6 benchmarks) | 94.1 % |

Comparativa de referencia reportada en la misma model card:

| Modelo | Macro media |
|---|---|
| Zaslon-4B v3.1 | 94.1 % |
| ProtectAI DeBERTa-v3 | 70.5 % |
| Qwen3Guard-Gen-4B | 49.5 % |

No se han publicado resultados específicos para la versión GGUF `Q4_K_M`; los números corresponden al modelo base en precisión original.

## Requisitos de hardware
- VRAM estimada para inferencia: alrededor de 4-5 GB para el fichero `Q4_K_M` (repositorio total 0,7 GB, típico de una cuantización 4 bits con metadatos).
- Cabe en Apple Silicon de 8 GB y en CPU con llama.cpp u Ollama, según el propio autor.
- GPU compatibles: cualquier GPU con ≥6 GB de VRAM (RTX 3060, RTX 4060, RTX 4090, A10, L4, A100, H100) puede ejecutarlo con holgura.
- Despliegue: Ollama (`ollama run hf.co/EvaRnimtb/Zaslon-4B-v3.1-GGUF:Q4_K_M` o mediante el `Modelfile` incluido), llama.cpp, y cualquier runtime GGUF (llama-cpp-python, LM Studio, text-generation-webui).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Macro media (reportado por autor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Zaslon-4B v3.1 (GGUF Q4_K_M) | 333M (metadatos Hub) | No disponible | 94.1 % (base) | Apache 2.0 | Hugging Face, Ollama |
| ProtectAI DeBERTa-v3 | No disponible aquí | No disponible | 70.5 % | MIT (no confirmado aquí) | Hugging Face |
| Qwen3Guard-Gen-4B | 4B (por nombre) | No disponible | 49.5 % | No disponible aquí | Hugging Face |

Las cifras de los tres modelos en la columna de rendimiento proceden únicamente de la model card de Zaslon y no han sido verificadas de forma independiente en esta ficha.

## Limitaciones y advertencias
- Los metadatos del Hub indican 333 millones de parámetros en el repositorio, mientras que el nombre y la model card lo describen como "4B": puede tratarse de un error de metadatos o de un modelo efectivamente más pequeño, lo que conviene verificar antes de asumir presupuestos de calidad.
- Los benchmarks son declarados por el autor del modelo; no se ha encontrado evaluación independiente ni detalles del procedimiento de evaluación en la información disponible.
- El modelo funciona como verificador/guardrail y no como generador general: no debe esperarse razonamiento abierto, generación de código ni conocimiento factual de un LLM convencional.
- Riesgo de alucinación en el propio veredicto: al emitir texto (y usar etiquetas think) puede producir justificaciones plausibles aunque la clasificación sea incorrecta; conviene parsear la salida con un esquema estricto.
- No se especifica la longitud de contexto máxima, lo que limita su uso directamente sobre documentos muy largos sin troceado previo.
- No se especifican sesgos conocidos ni distribución de entrenamiento; la cobertura se limita a inglés, francés, ruso, alemán y español.
- Licencia Apache 2.0 permite uso comercial con atribución y sin endoso del autor; no hay cláusula de uso responsable adicional en la información disponible.
- El repositorio está recién creado (2026-12-24) y no tiene descargas ni likes: no existe validación de la comunidad.

## Enlaces
- Hugging Face (GGUF): https://huggingface.co/EvaRnimtb/Zaslon-4B-v3.1-GGUF
- Modelo base: https://huggingface.co/EvaRnimtb/Zaslon-4B-v3.1
- Ejecución vía Ollama: `ollama run hf.co/EvaRnimtb/Zaslon-4B-v3.1-GGUF:Q4_K_M`
- Modelfile incluido en el repositorio (no se dispone de URL directa a paper, blog, demo ni repositorio adicional en la información disponible).
