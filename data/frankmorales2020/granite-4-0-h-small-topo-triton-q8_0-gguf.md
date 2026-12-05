# frankmorales2020/granite-4.0-h-small-topo-triton-Q8_0-GGUF

## Resumen

`frankmorales2020/granite-4.0-h-small-topo-triton-Q8_0-GGUF` es una distribucion en formato GGUF (cuantizacion Q8_0) de un ajuste fino del modelo `ibm-granite/granite-4.0-h-small` de IBM, publicado por el usuario independiente frankmorales2020. El modelo base es un hibrido de 32.207.337.984 parametros que combina capas Transformer con Mamba-2 y mezcla de expertos (MoE), orientado a generacion de texto conversacional y tareas de razonamiento y codigo.

El ajuste fino se realizo sobre el dataset `yahma/alpaca-cleaned` empleando un optimizador propio denominado TopoAdamW, junto con un procedimiento de auditoria de embeddings basado en anclajes de numeros primos y tecnicas de retropropagacion continua (continual backpropagation). El autor enmarca el trabajo en una linea de investigacion sobre teoria espectral aritmetica y estabilidad-plasticidad, con enfasis en inferencia determinista y despliegue en entornos de borde.

La relevancia practica del artefacto es doble: por un lado ofrece una version cuantizada a 8 bits del modelo Granite 4.0 Hybrid Small lista para ejecutarse con llama.cpp u Ollama; por otro, documenta un pipeline de ajuste fino reproducible (notebook en Triton) sobre una arquitectura hibrida poco habitual. La licencia Apache 2.0 del modelo base se mantiene.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: Transformer + Mamba-2 + MoE (segun model card) |
| Parametros totales | 32.207.337.984 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el ejemplo de inferencia usa n_ctx=1024) |
| Tipos de cuantizacion | Q8_0 (unica publicada en este repo) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 34,3 GB) |

## Arquitectura y entrenamiento

El modelo base `ibm-granite/granite-4.0-h-small` es un hibrido que intercala capas de atencion Transformer con capas Mamba-2 y componentes de mezcla de expertos, segun los tags y la descripcion de la model card. La model card menciona explicitamente la verificacion del parametro `granitehybrid.attention.head_count_kv` para las capas de atencion en los indices `[5, 15, 25, 35]`, lo que sugiere una configuracion con atencion en un subconjunto de capas y estado recurrente en el resto. No se detalla el numero de expertos, el tamano de cada uno ni el reparto de parametros activos por token.

El ajuste fino se realizo sobre `yahma/alpaca-cleaned` (aproximadamente 51.000 instrucciones en ingles) con el optimizador `TopoAdamW` y un procedimiento de auditoria de embeddings con anclajes de primos. El autor cita tecnicas de retropropagacion continua (continual backpropagation) y teoria espectral aritmetica como marco teorico. No se especifican el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si hubo fases de RLHF o DPO. El notebook de referencia esta publicado en el repositorio GitHub del autor.

## Capacidades

- Generacion de texto conversacional multi-turno en formato chat (el ejemplo de la model card usa `create_chat_completion`).
- Razonamiento general y explicaciones concisas (el ejemplo incluye preguntas sobre MoE y arquitecturas hibridas).
- Generacion de codigo basico (el ejemplo incluye una funcion Python para comprobar primalidad).
- Inferencia determinista: el ejemplo fija `temperature=0.0`, coherente con el enfasis del autor en comportamiento reproducible.
- Compatibilidad con llama.cpp y Ollama por el formato GGUF.
- Soporte de tool calling: no disponible en la informacion proporcionada.
- Capacidades de agente multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue en estaciones de trabajo con GPU consumer: al estar cuantizado a Q8_0 y pesar 34,3 GB, puede ejecutarse con llama.cpp repartiendo capas entre GPU y CPU, util para prototipado local sin infraestructura cloud.
- Evaluacion de arquitecturas hibridas Mamba-2 + Transformer: investigadores que quieran estudiar el comportamiento de un modelo hibrido de 32B en tareas de instruccion pueden usar este GGUF como referencia practica.
- Generacion de codigo asistida en entornos de desarrollo locales: el modelo responde a peticiones de funciones cortas (el ejemplo incluye primalidad) y puede integrarse en editores o scripts mediante la API de llama-cpp-python.
- Experimentos de reproducibilidad y determinismo: gracias al ajuste con TopoAdamW y al uso de temperatura 0, es adecuado para comparar salidas entre ejecuciones en pipelines de investigacion.
- Chatbot de soporte tecnico en ingles: el ajuste sobre Alpaca sugiere capacidad para instrucciones generales en ingles, util para asistentes de documentacion o FAQ.
- Base para nuevos ajustes finos: al ser un GGUF Q8_0 con licencia Apache 2.0, sirve como punto de partida para tecnicas de cuantizacion adicional (Q4_K_M, Q5_K_M) o para destilacion.
- Educacion y divulgacion: el notebook asociado en Triton permite reproducir el pipeline de ajuste y cuantizacion como material didactico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el archivo Q8_0 ocupa aproximadamente 34,3 GB en disco; para cargarlo completo en GPU se necesitan al menos 36-40 GB de VRAM (margen para contexto y KV cache).
- GPU recomendadas: A100 80 GB, H100 80 GB, RTX A6000 48 GB o dos RTX 4090 24 GB en configuracion multi-GPU.
- GPU consumer: una RTX 4090 de 24 GB no puede alojar el modelo completo en Q8_0; es posible con `n_gpu_layers` parcial y el resto en RAM del sistema. El ejemplo de la model card usa `n_gpu_layers=12` en una L4 (~22,5 GB VRAM), lo que indica ejecucion parcial con offload a CPU.
- Opciones de despliegue: llama.cpp, llama-cpp-python, Ollama (por el formato GGUF). vLLM y TGI no estan documentados para este artefacto.
- Latencia y throughput: no disponibles. El ejemplo usa `n_ctx=1024` y `max_tokens=160`, lo que sugiere un uso orientado a respuestas cortas en hardware modesto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| granite-4.0-h-small-topo-triton-Q8_0 (este) | 32,2B | no disponible | Apache 2.0 | GGUF Q8_0 | Ajuste fino comunitario sobre Alpaca |
| ibm-granite/granite-4.0-h-small (base) | 32,2B | no disponible | Apache 2.0 | safetensors | Modelo original de IBM |
| Mistral Small 3 (24B) | 24B | 32k (segun version) | Apache 2.0 | safetensors, GGUF | Alternativa densa de tamano similar |
| Qwen2.5-32B-Instruct | 32,8B | 128k | Apache 2.0 | safetensors, GGUF | Denso, contexto largo |

La comparacion con Mistral Small 3 y Qwen2.5-32B-Instruct se ofrece como referencia de categoria (modelos densos de 24-33B con licencia permisiva); no se dispone de datos de rendimiento comparativo para este ajuste concreto.

## Limitaciones y advertencias

- El ajuste fino se realizo unicamente sobre `yahma/alpaca-cleaned`, un dataset pequeno y en ingles; es probable que el modelo haya perdido parte de las capacidades originales del base en tareas fuera de ese dominio.
- No se han publicado evaluaciones de sesgo, toxicidad ni alucinacion para este ajuste.
- El contexto efectivo documentado en el ejemplo es de 1024 tokens, muy por debajo de lo habitual en modelos de 32B; no se especifica el contexto nativo soportado por el GGUF.
- El autor es un usuario independiente, no IBM; el artefacto no cuenta con el respaldo ni la validacion del equipo de Granite.
- La model card no documenta el proceso de cuantizacion Q8_0 mas alla de mencionarlo, ni verifica la fidelidad numerica respecto al modelo en safetensors.
- Aunque la licencia es Apache 2.0, conviene revisar los terminos del modelo base de IBM y del dataset Alpaca para uso comercial en produccion.
- El repositorio tiene 0 likes y 314 descargas en el momento de la consulta; no hay evidencia de uso en produccion ni de validacion por terceros.
- El uso de `temperature=0.0` en los ejemplos sugiere que el autor prioriza reproducibilidad, pero no garantiza determinismo bit a bit en todas las plataformas.

## Enlaces

- Hugging Face: https://huggingface.co/frankmorales2020/granite-4.0-h-small-topo-triton-Q8_0-GGUF
- Modelo base: https://huggingface.co/ibm-granite/granite-4.0-h-small
- Notebook de ajuste y cuantizacion: https://github.com/frank-morales2020/AST/blob/main/triton_Mamba_topo_cbp_gguf.ipynb
- Dataset de ajuste: https://huggingface.co/datasets/yahma/alpaca-cleaned
