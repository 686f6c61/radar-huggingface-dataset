# flammafex/Qwen3-4B-High-Level-Critic-SFT-DPO-GGUF

## Resumen

Qwen3-4B-High-Level-Critic-SFT-DPO-GGUF es una conversión a formato GGUF del checkpoint `code-critic-model/Qwen3-4B-Critic-SFT-DPO`, un modelo critico de 4.000 millones de parametros desarrollado por los autores del articulo *Steer, Don't Solve: Training Small Critic Models for Large Code Agents* (arXiv:2606.21811). El modelo no resuelve tareas de programacion: supervisa a un agente de codificacion a nivel de trayectoria, detecta errores en el trabajo acumulado del agente y emite correcciones breves. Esta pensado como process reward model para sistemas de agentes LLM.

La base es `Qwen/Qwen3-4B-Instruct-2507`, con arquitectura transformer densa de Qwen3, 4B parametros y una longitud de contexto nativa de 262.144 tokens. El checkpoint original se entreno con SFT seguido de DPO sobre pares de preferencia de respuestas de critico, y los autores lo describen como el critico de 4B mas fuerte evaluado en su articulo.

La aportacion concreta de esta version (cuantizada por el usuario flammafex) es que el system prompt de critico de alto nivel del articulo esta embebido directamente en la plantilla de chat del GGUF. Asi, un cliente compatible con llama.cpp puede enviar una trayectoria de agente como mensaje de usuario normal sin inyectar manualmente el prompt de supervisor. No se realizo entrenamiento adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3) |
| Parametros totales | 4.022.468.096 (4B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 262.144 tokens nativos en el modelo base; 65.536 tokens usados en el ejemplo de servicio de los autores; 32.768 tokens en la configuracion practica recomendada |
| Tipos de cuantizacion | BF16, Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |
| Preprecision de origen | BF16 |
| Modelo base | code-critic-model/Qwen3-4B-Critic-SFT-DPO (a su vez sobre Qwen/Qwen3-4B-Instruct-2507) |
| Modo thinking | No |
| Tamano del repositorio | 21,0 GB |
| Descargas | 101 |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3-4B-Instruct-2507: un transformer denso de 4B parametros con contexto nativo de 262.144 tokens. El checkpoint intermedio `Qwen3-4B-Critic-SFT` se entreno mediante supervised fine-tuning sobre trayectorias de agentes de codificacion, y posteriormente se aplico DPO sobre pares de preferencia de respuestas de critico para obtener `Qwen3-4B-Critic-SFT-DPO`. El modelo no dispone de modo thinking.

La innovacion tecnica de esta conversion GGUF es la integracion del prompt de sistema de critico de alto nivel en la clave `tokenizer.chat_template`. El prompt instruye al modelo a vigilar doce clases de errores a nivel de trayectoria, agrupadas en tres categorias: errores de especificacion (violaciones de especificacion de tarea, violaciones de especificacion de rol, repeticion de pasos, desconocimiento de la condicion de terminacion), errores de razonamiento (identificacion erronea del problema, errores de seleccion de herramienta, alucinaciones, fallos de procesamiento de informacion) y errores de coordinacion (desvio de tarea, desviacion de objetivo, fallos de gestion de contexto, fallos de verificacion). El prompt indica explicitamente al critico que sea conservador (permitir que un agente competente continue salvo evidencia clara de problema) y que no resuelva el problema por el agente: sin codigo, comandos de shell, recetas de implementacion ni alternativas tecnicas detalladas.

## Capacidades

- Supervision de trayectorias de agentes de codificacion: analiza el trabajo acumulado de un agente y detecta errores a nivel de trayectoria.
- Deteccion de doce clases de error agrupadas en errores de especificacion, razonamiento y coordinacion.
- Generacion de guia correctiva breve y de alto nivel, sin resolver la tarea ni proporcionar codigo.
- Comportamiento conservador por diseno: no interrumpe a un agente que trabaja correctamente.
- Procesamiento de trayectorias largas gracias al contexto nativo de 262.144 tokens del modelo base.
- Integracion directa en llama.cpp: el prompt de critico va embebido en la plantilla de chat, de modo que basta con enviar la trayectoria como mensaje de usuario.
- Soporte de mensajes de sistema adicionales: si la aplicacion envia uno, se anade despues de las instrucciones embebidas.
- Capacidad multilingue limitada al ingles.
- No dispone de tool calling, vision, audio ni modo thinking.

## Casos de uso

- Supervision en tiempo real de agentes de codificacion: el modelo se intercala en el bucle del agente y evalua la trayectoria acumulada para detectar desvios de objetivo o repeticion de pasos antes de que el agente consuma mas tokens. Es adecuado porque su entrenamiento especifico en errores de trayectoria y su comportamiento conservador reducen las interrupciones innecesarias.
- Filtrado de trayectorias en pipelines de RL o data generation: se usa como process reward model para puntuar o descartar trayectorias generadas por agentes mayores antes de incorporarlas a un dataset de entrenamiento.
- Deteccion de alucinaciones en agentes: el prompt embebido incluye explicitamente la clase de error "hallucinations", por lo que el modelo puede marcar afirmaciones no verificadas sobre el estado del repositorio o de las herramientas.
- Control de condiciones de terminacion: util para agentes que no saben cuando parar; el critico detecta "termination condition unawareness" y sugiere al orquestador finalizar la tarea.
- Gestion de contexto en sesiones largas: con 32.768 tokens practicos y hasta 65.536 en el ejemplo de los autores, puede supervisar trayectorias con muchas iteraciones de herramientas sin truncar el historial.
- Despliegue en hardware modesto: la cuantizacion Q5_K_M con cache KV cuantizada (q8_0) permite ejecutar el critico en GPUs de aproximadamente 6 GB de VRAM, lo que hace viable anadir supervision a agentes que corren en estaciones de trabajo consumer.
- Evaluacion offline de logs de agentes: procesar trayectorias historicas para clasificar los tipos de error mas frecuentes y guiar mejoras en el diseno del agente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 6 GB para Q5_K_M con cache KV cuantizada a q8_0 y contexto de 32.768 tokens; Q6_K requiere algo mas de VRAM y es la opcion recomendada para uso general; Q4_K_M es la opcion de menor consumo.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para las cuantizaciones Q5_K_M y Q6_K; A100 o H100 no son necesarias para este tamano, aunque permitirian contextos mayores y mayor throughput.
- Cabe en GPU consumer: si, en tarjetas de 6-8 GB o superiores con las cuantizaciones indicadas; el ejemplo de los autores usa `-ngl 99` para descargar todas las capas en GPU.
- Opciones de despliegue: llama.cpp (`llama-server`) es el soportado explicitamente; cualquier cliente compatible con GGUF y la plantilla de chat integrada. No se documenta soporte para vLLM, TGI u Ollama en la informacion disponible.
- Ajustes de memoria: `--cache-type-k q8_0 --cache-type-v q8_0` para cuantizar la cache KV y `-ub 128` para reducir el buffer de computo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-4B-High-Level-Critic-SFT-DPO (esta ficha) | 4B | 262.144 nativos (32K-65K practicos) | SFT + DPO como critico de agentes | Apache 2.0 | GGUF en Hugging Face |
| Qwen/Qwen3-4B-Instruct-2507 | 4B | 262.144 | Instruct general | Apache 2.0 | Peso completo y GGUF |
| code-critic-model/Qwen3-4B-Critic-SFT-DPO | 4B | 262.144 nativos | SFT + DPO como critico de agentes | No especificada en la informacion disponible | Checkpoint BF16 en Hugging Face |

La diferencia frente a Qwen3-4B-Instruct-2507 es el entrenamiento especifico como critico de trayectorias y el prompt de supervisor embebido; frente al checkpoint upstream, esta version aporta la conversion GGUF y la plantilla de chat con el prompt integrado. No se dispone de datos de benchmarks para comparar rendimiento entre ellos.

## Limitaciones y advertencias

- Solo soporta ingles; el uso en castellano no esta validado.
- Es un modelo critico, no un resolutor: no genera codigo ni comandos de shell por diseno, por lo que no debe usarse como agente de codificacion.
- Riesgo de alucinacion en la evaluacion de trayectorias: puede marcar errores inexistentes o pasar por alto fallos reales; el prompt lo instruye a ser conservador, pero no elimina el riesgo.
- No dispone de modo thinking ni de capacidades multimodales, de tool calling nativo o de audio.
- El prompt de critico esta embebido en la plantilla de chat: inyectarlo de nuevo manualmente duplica las instrucciones y degrada el comportamiento.
- El contexto practico recomendado (32.768 tokens) es muy inferior al nativo de 262.144; trayectorias mas largas requieren mas VRAM o cuantizacion de la cache KV.
- La cuantizacion Q4_K_M se recomienda con mayor cautela por posible perdida de fidelidad en la deteccion de errores.
- Licencia Apache 2.0 permite uso comercial, pero la informacion disponible no detalla condiciones adicionales del checkpoint upstream.
- Solo 101 descargas y 0 likes: ecosistema de validacion muy reducido, sin evidencia de uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/flammafex/Qwen3-4B-High-Level-Critic-SFT-DPO-GGUF
- Checkpoint upstream: https://huggingface.co/code-critic-model/Qwen3-4B-Critic-SFT-DPO
- Modelo base de Qwen3: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Articulo: *Steer, Don't Solve: Training Small Critic Models for Large Code Agents*, arXiv:2606.21811 (https://arxiv.org/abs/2606.21811)
- llama.cpp: https://github.com/ggml-org/llama.cpp
