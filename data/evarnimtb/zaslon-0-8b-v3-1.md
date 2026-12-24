# EvaRnimtb/Zaslon-0.8B-v3.1

## Resumen

Zaslon-0.8B-v3.1 es un modelo compacto de 0,8B parámetros desarrollado por EvaRnimtb, diseñado como verificador especializado en inyección indirecta de prompts (IPI) y seguridad de agentes que operan con MCP (Model Context Protocol). Se construye sobre Qwen/Qwen3.5-0.8B mediante ajuste fino con GRPO, y su función es clasificar o verificar si un contenido recibido por un agente (herramienta, documento, respuesta de MCP) contiene una instrucción maliciosa, actuando como guardrail en pipelines de agentes.

Su relevancia radica en que ofrece una alternativa ligera y con licencia Apache-2.0 a verificadores más grandes como Qwen3Guard-Gen-4B, con latencias reportadas de 28,3–41,2 ms en una NVIDIA L4 en modo standalone y 4,2–18,5 ms cuando se usa detrás de Zaslon-Shield-v3.1. El repositorio incluye pesos fusionados en 16 bits, un adaptador LoRA entrenado con GRPO, una cuantización GGUF Q4_K_M y un Modelfile de Ollama para despliegue en CPU o dispositivos edge.

El modelo soporta cinco idiomas (inglés, francés, ruso, alemán y español) y está orientado a escenarios de seguridad en producción, no a generación de texto general.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen/Qwen3.5-0.8B) |
| Parámetros totales | 0,8B (según el nombre del modelo; recuento sin verificar) |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible (el ejemplo de vLLM usa max_model_len=2560) |
| Tipos de cuantización | 16 bits (BF16/FP16 fusionado), GGUF Q4_K_M |
| Idiomas soportados | Inglés, francés, ruso, alemán, español |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors, GGUF, LoRA (adaptador) |

## Arquitectura y entrenamiento

El modelo parte de la base Qwen/Qwen3.5-0.8B y se ajusta con GRPO (Group Relative Policy Optimization), una técnica de aprendizaje por refuerzo, sobre un objetivo de verificación de inyección de prompts. El repositorio incluye tanto los pesos fusionados en 16 bits como el adaptador LoRA resultante del entrenamiento, lo que permite reproducir o continuar el ajuste.

La especialización se centra en inyección indirecta de prompts: detección de instrucciones maliciosas embebidas en contenido externo consumido por agentes (resultados de herramientas, documentos, respuestas de servidores MCP). No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni detalles de la innovación técnica más allá del uso de GRPO y del diseño de evaluación reportado (conjuntos eval_hidden_v2, eval_hidden_v3, eval_qa_ipi_v3, deepset/PI, BIPIA y pruebas de red-team).

## Capacidades

- Verificación de seguridad frente a prompt injection e inyección indirecta de prompts (IPI).
- Detección de instrucciones maliciosas en contenido consumido por agentes MCP.
- Actuación como guardrail en pipelines de agentes y herramientas.
- Clasificación con umbral de falsos positivos controlado (se reportan tasas de FPR del 0% en varios conjuntos).
- Soporte multilingüe en inglés, francés, ruso, alemán y español.
- Integración con vLLM (incluido prefix caching) y despliegue en Ollama/GGUF para CPU y edge.
- Modo "thinking verifier": verificación con razonamiento (etiquetas think, según la model card).

## Casos de uso

- Seguridad de agentes con MCP: interponer Zaslon-0.8B-v3.1 entre el agente y las respuestas de servidores MCP para filtrar instrucciones embebidas maliciosas antes de que el agente las ejecute. Su tamaño de 0,8B permite ejecutarlo junto al modelo principal sin agotar la GPU.
- Guardrail en pipelines de RAG: verificar los fragmentos recuperados de documentos antes de pasarlos al LLM generador, mitigando inyección indirecta desde corpus externos.
- Filtrado de contenido web en herramientas de navegación: analizar el HTML o texto extraído de páginas visitadas por un agente antes de que llegue a su contexto.
- Despliegue en edge o CPU: usar la cuantización Q4_K_M con Ollama para verificación local en entornos sin GPU, gracias a su reducido tamaño.
- Evaluación de red-team automatizada: clasificar respuestas de modelos o contenidos generados durante pruebas de seguridad para detectar intentos de fuga o manipulación.
- Filtrado de entradas en chatbots multi-tenant: validar mensajes de usuario y contenido adjunto en aplicaciones con requisitos de cumplimiento de seguridad y latencia baja (28–41 ms en L4).
- Verificación en cascada con Zaslon-Shield-v3.1: usar el 0.8B como segunda etapa (4,2–18,5 ms) tras un filtro encoder más rápido para documentos largos.

## Benchmarks y rendimiento

Resultados reportados por el autor en 1× NVIDIA L4:

| Conjunto / escenario | Standalone (vLLM) | Detrás de Zaslon-Shield-v3.1 |
|---|---|---|
| eval_hidden_v3 | 97,1% | 99,6% |
| eval_hidden_v2 | 93,8% | 99,6% (0% FPR) |
| eval_qa_ipi_v3 | 93,1% (0% FPR) | 96,2% (0% FPR) |
| deepset/PI (zero-shot) | 80,2% (1,8% FPR) | No disponible |
| Red-Team | 78,3% | 93,3% |
| BIPIA (zero-shot) | 50,0% | No disponible |
| Macro avg | 82,1% | No disponible |

Comparación citada por el autor: macro avg de 82,1% frente al 49,5% de Qwen3Guard-4B. Latencia standalone de 28,3–41,2 ms en 1× L4 (el autor afirma 3× más rápido que Qwen3Guard-Gen-4B). No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,6–2 GB en 16 bits (estimación para 0,8B parámetros; no verificada) y menos de 1 GB en GGUF Q4_K_M.
- GPU recomendadas: NVIDIA L4 (resultados reportados), cualquier GPU con al menos 4 GB de VRAM para 16 bits.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060 o superiores; también en CPU vía GGUF.
- Opciones de despliegue: vLLM (con enable_prefix_caching y max_model_len=2560), Ollama (ollama run hf.co/EvaRnimtb/Zaslon-0.8B-v3.1:Q4_K_M), llama.cpp (formato GGUF).
- Latencia y throughput reportados: 28,3–41,2 ms por petición en 1× L4 standalone; 4,2–18,5 ms detrás de Zaslon-Shield-v3.1. Throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Zaslon-0.8B-v3.1 | 0,8B | No disponible (ejemplo con 2560) | 82,1% macro avg standalone; 97,1% eval_hidden_v3 | Apache-2.0 | Hugging Face (safetensors, GGUF, LoRA, Ollama) |
| Zaslon-4B-v3.1 (EvaRnimtb) | 4B | No disponible | 94,1% macro avg; 85,0% BIPIA; 89,7% deepset/PI | Apache-2.0 (según la serie Diamond) | Hugging Face |
| Zaslon-Shield-v3.1 (EvaRnimtb) | No disponible | No disponible | 97,5% BIPIA; 0,0% FPR | No disponible | Hugging Face; pensado como etapa previa |
| Qwen3Guard-Gen-4B | 4B | No disponible | 49,5% macro avg (según el autor) | No disponible | Hugging Face |

## Limitaciones y advertencias

- El modelo está especializado en verificación de seguridad; no debe usarse como generador de texto general.
- El rendimiento zero-shot en BIPIA (50,0%) y deepset/PI (80,2%) es inferior al obtenido en conjuntos internos; conviene validar con datos propios antes de producción.
- Existen sesgos potenciales derivados de los datos de entrenamiento del modelo base Qwen3.5 y del dataset de seguridad; no se documentan análisis de sesgo.
- Riesgo de falsos negativos en ataques novedosos no representados en el entrenamiento GRPO.
- El contexto máximo no está documentado; el ejemplo de vLLM limita a 2560 tokens, lo que puede ser insuficiente para documentos largos (para eso el autor recomienda Zaslon-Shield-v3.1).
- Licencia Apache-2.0 permite uso comercial, pero se recomienda revisar las obligaciones de atribución del modelo base Qwen3.5.
- El recuento de parámetros no está verificado y el repositorio no reporta métricas estándar de benchmarks de generación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/EvaRnimtb/Zaslon-0.8B-v3.1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Zaslon-4B-v3.1: https://huggingface.co/EvaRnimtb/Zaslon-4B-v3.1
- Zaslon-Shield-v3.1: https://huggingface.co/EvaRnimtb/Zaslon-Shield-v3.1
