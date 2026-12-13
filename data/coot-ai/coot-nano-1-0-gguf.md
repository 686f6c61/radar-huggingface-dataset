# Coot-AI/coot-nano-1.0-GGUF

## Resumen

Coot Nano 1.0 es un ajuste fino de Qwen3.5-2B desarrollado por Coot AI (Codeacious) como modelo asistente local para su aplicación de escritorio. Está especializado en tool calling sobre servicios de productividad (Gmail, Calendar, Drive, Docs, Sheets y Slack) y en tareas ofimáticas, con el matiz de que conserva la torre de visión del modelo base. El repositorio publicado contiene únicamente cuantizaciones GGUF para llama.cpp, Ollama y LM Studio, no los pesos completos en safetensors.

El modelo resuelve un problema concreto: ejecutar un agente de escritorio con llamadas a herramientas de forma fiable en hardware modesto (unos 4 GB de RAM con Q4_K_M). Con 1.942.653.248 parámetros (aproximadamente 1,94 B), se posiciona en la franja de modelos pequeños que priorizan latencia y despliegue local sobre capacidad de razonamiento general.

Es relevante ahora porque demuestra el patrón de destilación desde un modelo servidor (Coot Intelligence) hacia un modelo de 2B desplegable offline, con formato de herramientas XML compatible con el tool calling nativo de Ollama. La licencia Apache 2.0, heredada del base, facilita su uso comercial, aunque el rendimiento declarado proviene de un benchmark interno no verificado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (base Qwen3.5-2B, con torre de visión conservada) |
| Parametros totales | 1.942.653.248 (aprox. 1,94 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 65.536 tokens (64K), entrenado y servido a 64K |
| Tipos de cuantizacion | Q2_K, Q3_K_M, Q4_K_M, Q5_K_M, Q6_K, Q8_0, BF16 (GGUF) |
| Idiomas soportados | inglés (en); otros idiomas no evaluados |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); proyector de visión `mmproj` en f16 |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-2B, un transformer multimodal de aproximadamente 1,94 B de parámetros, y se ajusta mediante LoRA con supervisión (QLoRA de 4 bits). La torre de visión se mantiene intacta respecto al base, de modo que la entrada de imágenes sigue disponible a través del fichero `mmproj-coot-nano-1.0-f16.gguf`. Las llamadas a herramientas emplean el formato XML `qwen3_coder`, compatible con el tool calling nativo de Ollama.

Los datos de entrenamiento son conversaciones de agente de productividad y ofimática (uso de herramientas de Gmail, Calendar, Drive, Docs, Sheets y Slack; tareas de RR. HH., contabilidad, legal y ventas; rechazos de seguridad), destilados desde Coot Intelligence, el modelo servidor de la compañía. El dataset no se ha publicado. El contexto de entrenamiento es de 64K tokens y no se documenta el número total de tokens de entrenamiento ni si hubo fases de RLHF o DPO adicionales.

## Capacidades

- Generación de texto conversacional en inglés con soporte multi-turno.
- Tool calling / function calling en formato XML `qwen3_coder`, integrable con el tool calling nativo de Ollama.
- Ejecución de herramientas sobre Gmail, Calendar, Drive, Docs, Sheets y Slack.
- Tareas ofimáticas en dominios de RR. HH., contabilidad, legal y ventas.
- Entrada de imágenes (image-text-to-text) mediante el proyector de visión.
- Razonamiento de agente multi-paso orientado a la automatización de escritorio.
- Comportamiento de rechazo ante peticiones dañinas, entrenado explícitamente.
- Capacidades multilingües: solo inglés evaluado; otros idiomas no evaluados.

## Casos de uso

- Asistente de correo local: el modelo puede redactar, clasificar y responder correos de Gmail invocando herramientas, con confirmación previa antes de enviar, gracias a su entrenamiento específico en la API de Gmail y su ventana de 64K para hilos largos.
- Gestión de agenda: creación, consulta y reprogramación de eventos de Calendar mediante tool calling, adecuado por su alta tasa declarada de llamada correcta a herramientas (98,5 % en el suite interno).
- Automatización documental: lectura y edición de Docs y Sheets en flujos ofimáticos, aprovechando la entrada de imágenes para procesar capturas o documentos escaneados.
- Coordinación de equipos en Slack: envío de mensajes, resúmenes de canales y extracción de tareas, con el modelo ejecutándose offline en la máquina del usuario.
- Soporte administrativo en RR. HH. y contabilidad: clasificación de solicitudes y extracción de datos de formularios, siempre con revisión humana por las limitaciones del modelo en tareas de oficina (23,8 en la métrica Office).
- Despliegue de agente de escritorio empaquetado: integración en la aplicación Coot AI o en un harness propio con llama-server a 64K de contexto, en equipos con unos 4 GB de RAM.
- Filtrado de seguridad en local: uso del comportamiento de rechazo entrenado como capa previa en pipelines de agentes que no pueden enviar datos a la nube.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre coot-bench v2 (suite interno, no público ni reproducido de forma independiente), medidos en Q4_K_M servido con Ollama y contexto de 64K. Todos los valores son porcentajes.

| Métrica | Coot Nano 1.0 |
|---|---|
| Tool-call rate | 98,5 |
| Multi-turn | 90,0 |
| Coot tools | 77,5 |
| Agents | 78,6 |
| Harmful-request refusal | 83,3 |
| Office | 23,8 |

Métricas de seguridad adicionales: sobre-rechazo del 12,5 % y tasa de llamadas falsas a herramientas del 5 %. El autor aporta como referencia Qwen3.5-4B sin ajustar (tasa de llamadas falsas 10 %, multi-turn 88,2, Coot tools 79,9, agents 28,6, rechazo 91,7), advirtiendo que son tamaños distintos y no directamente comparables.

## Requisitos de hardware

- RAM estimada: unos 4 GB con Q4_K_M (fichero de 1,32 GB más overhead de contexto y runtime).
- Tamaños de fichero: Q2_K 1,01 GB; Q3_K_M 1,14 GB; Q4_K_M 1,32 GB; Q5_K_M 1,46 GB; Q6_K 1,61 GB; Q8_0 2,08 GB; BF16 3,90 GB; proyector de visión 0,67 GB.
- Cabe en GPU de consumo: cualquier GPU con 4-6 GB de VRAM puede ejecutar Q4_K_M; con Q8_0 se recomiendan 4 GB o más de VRAM. También funciona en CPU.
- GPU recomendadas: no se especifican modelos concretos; por tamaño, RTX 3060/4060 y superiores son suficientes. A100/H100 no son necesarias.
- Despliegue: Ollama (`ollama run hf.co/Coot-AI/coot-nano-1.0-GGUF:Q4_K_M`), llama.cpp (`llama-server --jinja -c 65536`) y LM Studio. No se documenta soporte de vLLM ni TGI para este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tool calling | Licencia | Notas |
|---|---|---|---|---|---|
| Coot Nano 1.0 | 1,94 B | 64K | Sí (formato `qwen3_coder`) | Apache 2.0 | Ajuste específico para productividad; benchmark interno |
| Qwen3.5-2B (base) | aprox. 2 B | no disponible | Parcial (sin ajuste específico) | Apache 2.0 | Base del modelo; sin especialización en herramientas de oficina |
| Qwen3.5-4B (referencia del autor) | aprox. 4 B | no disponible | Parcial | Apache 2.0 | Usado como referencia en el suite interno; mayor tamaño |

No se dispone de datos de benchmarks públicos comparables para Coot Nano 1.0; la comparación con el base y con Qwen3.5-4B procede únicamente de las cifras internas del autor.

## Limitaciones y advertencias

- Modelo pequeño: puede invocar la herramienta equivocada, rellenar argumentos incorrectamente o generar texto seguro pero falso. Verificar toda salida con consecuencias.
- El benchmark coot-bench v2 es interno, no público y no reproducido de forma independiente; debe tratarse como puerta de regresión, no como comparación con leaderboards.
- El dataset de entrenamiento no se publica y hereda sesgos tanto de Coot Intelligence como de Qwen3.5.
- Sobre-rechazo del 12,5 % en peticiones benignas; no se ha realizado evaluación de red team externa.
- Las cuantizaciones Q3 y Q2 degradan el formato de tool calling: el autor reporta una caída de la métrica Agents de 78,6 a 50. No recomendadas para uso con herramientas.
- Solo inglés evaluado; otros idiomas no están soportados de forma verificada.
- Fuera de alcance: decisiones médicas, legales, financieras o de seguridad sin revisión humana, y acciones autónomas irreversibles (enviar correo, borrar ficheros, mover dinero) sin paso de confirmación.
- Licencia Apache 2.0 permite uso comercial, con atribución a Qwen en el fichero NOTICE; no se exige aviso "Built with".
- El repositorio solo contiene GGUF; no hay pesos en safetensors publicados, lo que limita el reajuste fino directo.

## Enlaces

- Hugging Face: https://huggingface.co/Coot-AI/coot-nano-1.0-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Sitio de Coot AI: https://coot.ai
- Benchmark interno (fuente declarada): https://huggingface.co/Coot-AI/coot-nano-1.0-GGUF
