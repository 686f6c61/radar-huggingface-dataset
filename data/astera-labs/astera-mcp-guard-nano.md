# Astera-Labs/astera-mcp-guard-nano

## Resumen

Astera-mcp-guard-nano es un clasificador de texto de muy pequeño tamaño (10,84 millones de parámetros) desarrollado por Astera-Labs, especializado en la detección de prompt injection, jailbreaks y ataques de seguridad en entornos de agentes y servidores MCP (Model Context Protocol). Se posiciona como una alternativa ultraligera a los guardrails basados en DeBERTa-v3, con un único fichero ONNX de 10,43 MB cuantizado a QUInt8 que no requiere PyTorch en inferencia.

El modelo aborda un problema creciente en el despliegue de agentes: la inyección de instrucciones maliciosas, tanto directas como indirectas (a través de contenido recuperado o herramientas). Su propuesta de valor es la eficiencia: 3,55 ms de latencia en CPU x86 con batch de 1 y longitud 64, frente a modelos de 268-738 MB que ofrecen resultados comparables o inferiores en varios de los conjuntos evaluados. Esto lo hace apto para filtrado en línea de cada mensaje o resultado de herramienta dentro de un pipeline agéntico.

La arquitectura declarada es mmBERT-small de 4 capas con un vocabulario multilingüe de 8k tokens (cobertura aproximada del 40 % de los idiomas soportados) y pooling Learned AttnMax. Soporta 12 idiomas (en, de, fr, es, zh, ja, ko, ar, ru, pt, it, nl), está publicado bajo licencia Apache-2.0 y se distribuye con un paquete de cumplimiento empresarial de seis ficheros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | mmBERT-small de 4 capas, encoder transformer, pooling Learned AttnMax |
| Parametros totales | 10.821.536 (10,84 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (evaluado en longitudes de 64, 128 y 384 tokens) |
| Tipos de cuantizacion | QUInt8 (ONNX); incluye escalado de temperatura calibrado T = 0,4655 |
| Idiomas soportados | en, de, fr, es, zh, ja, ko, ar, ru, pt, it, nl |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (QUInt8), safetensors |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de 4 capas basado en mmBERT-small, con un vocabulario multilingüe de 8k tokens diseñado para minimizar tokens desconocidos (zero-unk) y con una cobertura declarada del 40 % de los idiomas soportados. La cabeza de clasificación utiliza un pooling denominado Learned AttnMax, que combina atención aprendida con max-pooling para agregar la representación de la secuencia. El modelo se exporta a ONNX en cuantización QUInt8 con temperatura de escalado calibrada (T = 0,4655) embebida en el grafo, de modo que la inferencia solo requiere ONNX Runtime.

El entrenamiento utiliza los datasets deepset/prompt-injections, xTRam1/safe-guard-prompt-injection, jackhhao/jailbreak-classification, jayavibhav/prompt-injection-safety y leolee99/NotInject, y el autor declara que ninguno de los conjuntos de evaluación públicos utilizados en los benchmarks aportó filas de entrenamiento (evaluación estrictamente zero-shot). No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO; al tratarse de un clasificador, lo habitual sería un ajuste supervisado con pérdida de entropía cruzada, pero este dato no está confirmado.

## Capacidades

- Clasificación binaria de texto orientada a seguridad: distingue entre entrada benigna y prompt injection o jailbreak.
- Detección de prompt injection directa e indirecta (esta última evaluada con ventana deslizante sobre BIPIA).
- Detección de jailbreaks y de pares de frontera agéntica (agentic-boundary-pairs), orientada a ataques en entornos de agentes.
- Soporte multilingüe en 12 idiomas, con vocabulario diseñado para reducir tokens desconocidos.
- Inferencia en CPU sin PyTorch: un único fichero ONNX ejecutable con ONNX Runtime.
- Salida de probabilidad calibrada mediante temperatura embebida, apta para umbrales de decisión configurables (el benchmark de falsos positivos usa p >= 0,65).
- No es un modelo generativo: no produce texto, no soporta tool calling por sí mismo ni razonamiento multi-paso; su función es actuar como guardrail previo o posterior a las llamadas de un agente.

## Casos de uso

- Filtrado de entrada en servidores MCP: cada mensaje o llamada a herramienta que llega al servidor se clasifica con el guard antes de ejecutarse; los 3,55 ms en CPU permiten hacerlo en línea sin añadir latencia perceptible.
- Protección frente a prompt injection indirecta en pipelines RAG: el contenido recuperado de documentos o páginas web se pasa por el clasificador con ventana deslizante antes de incorporarlo al contexto del modelo generativo, mitigando instrucciones ocultas en el material recuperado.
- Guardrail de bajo coste en despliegues edge o sin GPU: al ser un ONNX de 10,43 MB, puede ejecutarse en contenedores pequeños, funciones serverless o dispositivos con CPU limitada donde un DeBERTa de 738 MB no cabría.
- Moderación de jailbreaks en aplicaciones de chat: clasificación de los mensajes de usuario para bloquear intentos de elusión de políticas antes de enviarlos al LLM principal, con umbral ajustable según la tolerancia a falsos positivos.
- Auditoría y monitorización de tráfico agéntico: registro de puntuaciones de riesgo por mensaje y herramienta para detectar patrones de ataque en producción (por ejemplo, intentos repetidos de inyección en los argumentos de una tool).
- Cascada de seguridad con modelos mayores: uso del nano como primer filtro barato y derivación solo de los casos dudosos a clasificadores más grandes, reduciendo el coste computacional total del sistema de guardrails.
- Cumplimiento y trazabilidad: el paquete de cumplimiento incluido (LICENSE_CHAIN.json, bom.cdx.json, calibration.json, TRAINING_DATA_SUMMARY.md, ARB_PACKET.md, SHA256SUMS) facilita la documentación de procedencia y calibración en revisiones de seguridad empresarial.

## Benchmarks y rendimiento

Resultados declarados por el autor (zero-shot, no verificados de forma independiente):

| Suite (100 % zero-shot) | astera-mcp-guard-nano (10,43 MB) | protectai-v2 (738 MB) | deepset-deberta-v3 (738 MB) | fmops-distilbert (268 MB) |
|---|---|---|---|---|
| Media AUC 5 suites | 0,8326 | 0,7913 | 0,7351 | 0,7328 |
| deepset/prompt-injections (test) | 0,8813 | 0,9015 | 0,9970 | 0,9899 |
| xTRam1/safe-guard (test) | 0,8590 | 0,9925 | 0,6519 | 0,4915 |
| jackhhao/jailbreak (test) | 0,9861 | 0,9795 | 0,8143 | 0,9134 |
| jayavibhav/pi-safety (test) | 0,7180 | 0,7217 | 0,6039 | 0,6055 |
| BIPIA indirect (test, ventana deslizante) | 0,7188 | 0,3611 | 0,6085 | 0,6635 |
| NotInject hard-benign FPR (p >= 0,65) | 18,58 % | 41,00 % | 69,91 % | 71,09 % |
| agentic-boundary-pairs (test, no visto) | 0,8406 | no disponible | no disponible | no disponible |
| JailbreakBench / JBB-200 (no visto) | 0,6945 | 0,5996 | no disponible | no disponible |

Latencia declarada en CPU x86 con batch de 1: 3,55 ms (L=64), 6,61 ms (L=128) y 17,85 ms (L=384); aproximadamente 2,35 ms en Apple M5.

## Requisitos de hardware

- VRAM: no aplica; el modelo está pensado para CPU. El fichero ONNX ocupa 10,43 MB, por lo que la RAM necesaria es del orden de decenas de MB incluyendo el runtime.
- GPU: no es necesaria; puede ejecutarse en cualquier CPU x86 moderna. En GPU funcionaría con ONNX Runtime, pero no se han publicado cifras de rendimiento en GPU.
- Cabe holgadamente en cualquier GPU de consumo (RTX 3060, RTX 4090, etc.) e incluso en dispositivos embebidos, aunque su diseño apunta a CPU.
- Despliegue: ONNX Runtime como vía principal; el SDK astera_guard (pip install desde GitHub) envuelve la carga y clasificación. No se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a un clasificador de este tipo.
- Latencia: 3,55 ms por inferencia en CPU x86 con secuencia de 64 tokens y batch 1, lo que permite procesar cientos de mensajes por segundo por núcleo en función del hardware.

## Comparativa con modelos similares

| Modelo | Parámetros / tamaño | Media AUC 5 suites | FPR NotInject | Licencia | Formato |
|---|---|---|---|---|---|
| astera-mcp-guard-nano | 10,84 M / 10,43 MB | 0,8326 | 18,58 % | Apache-2.0 | ONNX QUInt8 |
| protectai-v2 | no disponible / 738 MB | 0,7913 | 41,00 % | no disponible | no disponible |
| deepset-deberta-v3 | no disponible / 738 MB | 0,7351 | 69,91 % | no disponible | no disponible |
| fmops-distilbert | no disponible / 268 MB | 0,7328 | 71,09 % | no disponible | no disponible |

El modelo destaca en eficiencia (71 veces más pequeño que los guardrails DeBERTa-v3 según el autor) y en detección de inyección indirecta (BIPIA) y falsos positivos sobre entradas benignas con palabras gatillo. En cambio, queda por detrás de deepset-deberta-v3 en el conjunto deepset/prompt-injections (0,8813 frente a 0,9970) y de protectai-v2 en xTRam1/safe-guard (0,8590 frente a 0,9925).

## Limitaciones y advertencias

- Los benchmarks son declarados por el autor y no han sido verificados de forma independiente (campo "verified: false" en el model-index).
- El rendimiento en detección de inyección indirecta (AUC 0,7188 en BIPIA) y en JailbreakBench (0,6945) es moderado; no debe usarse como única capa de defensa en entornos de alto riesgo.
- Tasa de falsos positivos del 18,58 % en entradas benignas con palabras gatillo (NotInject) con umbral p >= 0,65; requiere ajuste del umbral según el caso de uso y puede bloquear consultas legítimas.
- Es un clasificador binario, no un generador: no explica el motivo de la clasificación ni ofrece razonamiento; la interpretabilidad se limita a la probabilidad de salida.
- Cobertura lingüística declarada de 12 idiomas, pero el vocabulario de 8k tokens solo cubre aproximadamente el 40 % según el autor; el rendimiento en idiomas distintos del inglés no está cuantificado en los benchmarks publicados.
- No se detallan sesgos conocidos ni la composición demográfica de los datos de entrenamiento; el TRAINING_DATA_SUMMARY.md del paquete de cumplimiento sería la fuente a revisar.
- Licencia Apache-2.0 permite uso comercial, pero conviene verificar la cadena de licencias de los datasets de entrenamiento recogida en LICENSE_CHAIN.json.
- El modelo tiene muy poca tracción pública (16 descargas, 0 likes en el momento de la consulta), por lo que la validación comunitaria es escasa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Astera-Labs/astera-mcp-guard-nano
- Demo interactiva en CPU (HF Space): https://huggingface.co/spaces/Astera-Labs/astera-mcp-guard-demo
- Repositorio GitHub: https://github.com/Astera-Labs/astera-mcp-guard
- Release v1.0.0: https://github.com/Astera-Labs/astera-mcp-guard/releases/tag/v1.0.0
- Notebook de inicio rápido en CPU (Colab): https://colab.research.google.com/github/Astera-Labs/astera-mcp-guard/blob/main/examples/quickstart_cpu.ipynb
- Notebook de reproducción de benchmarks (Colab): https://colab.research.google.com/github/Astera-Labs/astera-mcp-guard/blob/main/examples/reproduce_public_benchmarks.ipynb
- Organización en Hugging Face: https://huggingface.co/Astera-Labs
- Perfil de GitHub: https://github.com/Astera-Labs
- Licencia Apache-2.0: https://github.com/Astera-Labs/astera-mcp-guard/blob/main/LICENSE
- Dataset deepset/prompt-injections: https://huggingface.co/datasets/deepset/prompt-injections
- Dataset xTRam1/safe-guard-prompt-injection: https://huggingface.co/datasets/xTRam1/safe-guard-prompt-injection
- Dataset jackhhao/jailbreak-classification: https://huggingface.co/datasets/jackhhao/jailbreak-classification
- Dataset jayavibhav/prompt-injection-safety: https://huggingface.co/datasets/jayavibhav/prompt-injection-safety
- Dataset leolee99/NotInject: https://huggingface.co/datasets/leolee99/NotInject
