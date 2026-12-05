# Meto-Ai/depo1

## Resumen

depo1 es un modelo de lenguaje publicado por Meto-Ai en formato GGUF, derivado de Qwen2.5-3B-Instruct y afinado mediante Unsloth. El repositorio contiene un unico archivo de pesos cuantizado en Q4_K_M, pensado para su ejecucion con llama.cpp y Ollama. Con 3.085.938.688 parametros totales, se situa en la gama de modelos pequenos orientados a despliegue local en hardware de consumo.

La relevancia del modelo es limitada a efectos practicos: no se ha publicado informacion sobre el proceso de afinado, los datos de entrenamiento, la licencia ni los idiomas soportados. La model card se limita a indicar que fue afinado y convertido a GGUF con Unsloth, e incluye comandos de ejemplo para llama-cli y llama-mtmd-cli junto con un Modelfile de Ollama.

Al estar construido sobre Qwen2.5-3B-Instruct, hereda la arquitectura transformer decoder-only de la familia Qwen2.5, aunque el autor no documenta ninguna modificacion estructural. Cualquier evaluacion de sus capacidades reales requiere pruebas propias, dado que no hay benchmarks ni descripcion del dataset de afinado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen2.5-3B-Instruct) |
| Parametros totales | 3.085.938.688 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (la base Qwen2.5-3B-Instruct soporta hasta 32.768 tokens, no confirmado para este afinado) |
| Tipos de cuantizacion | Q4_K_M (unico archivo publicado) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-3B-Instruct, un transformer decoder-only con atencion por rotacion (RoPE) y mecanismos estandar de la familia Qwen2.5. El autor no documenta cambios en la arquitectura base ni en la configuracion de atencion, por lo que se asume que la estructura es la original del modelo de partida. El unico dato tecnico aportado es que el afinado y la conversion a GGUF se realizaron con Unsloth, herramienta que optimiza el entrenamiento LoRA/QLoRA y la exportacion a llama.cpp.

No se especifica el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o SFT adicionales sobre el modelo base. Tampoco se indica si se modifico la ventana de contexto o el tokenizador. La ausencia de esta informacion impide evaluar la calidad o el proposito del afinado.

## Capacidades

- Generacion de texto conversacional, heredada de Qwen2.5-3B-Instruct.
- Razonamiento basico y respuesta a instrucciones, sujeto a la calidad del afinado no documentado.
- Generacion de codigo, capacidad presente en la base Qwen2.5 pero no verificada en este afinado.
- Soporte de plantilla de chat mediante `--jinja` en llama.cpp.
- Compatibilidad con Ollama a traves del Modelfile incluido.
- Capacidades multimodales: la model card menciona `llama-mtmd-cli` como ejemplo generico, pero no se aportan pesos de vision ni se confirma soporte multimodal real.
- Tool calling, agentes y modo thinking: no documentados.

## Casos de uso

- Prototipado local de asistentes conversacionales: el archivo Q4_K_M de aproximadamente 1,9 GB cabe en GPUs de consumo y permite iterar rapidamente en un portatil con llama.cpp u Ollama.
- Pruebas de integracion con llama.cpp: util para validar pipelines que consumen GGUF y plantillas Jinja antes de migrar a modelos mayores.
- Despliegue en entornos con recursos limitados: al ser un modelo de 3B en Q4_K_M, puede ejecutarse en CPU con llama.cpp para tareas de generacion de texto de baja latencia.
- Educacion y experimentacion: sirve como ejemplo de flujo Unsloth a GGUF para quienes aprenden a afinar y exportar modelos.
- Sustitucion de referencia en pruebas A/B: util como linea base pequena frente a Qwen2.5-3B-Instruct original para medir el efecto del afinado.
- Generacion de texto offline en dispositivos edge: el tamano reducido permite ejecucion en mini-PC o Raspberry Pi con llama.cpp, aunque con throughput bajo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en Q4_K_M: aproximadamente 2,5-3 GB incluyendo overhead de contexto.
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM (RTX 3050, RTX 4060, RTX 4090, A100, H100).
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna con 4 GB o mas; tambien en CPU.
- Opciones de despliegue: llama.cpp (`llama-cli -hf Meto-Ai/depo1 --jinja`), Ollama mediante el Modelfile incluido, y servidores compatibles con endpoints de llama.cpp.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Meto-Ai/depo1 | 3,09B | no disponible | GGUF Q4_K_M | no disponible | Hugging Face |
| Qwen2.5-3B-Instruct | 3,09B | 32.768 tokens | safetensors, GGUF | Apache 2.0 (base) | Hugging Face |
| Llama 3.2 3B Instruct | 3,21B | 128.000 tokens | safetensors, GGUF | Llama 3.2 Community License | Hugging Face |
| Phi-3.5-mini-instruct | 3,82B | 128.000 tokens | safetensors, GGUF | MIT | Hugging Face |

La comparativa se limita a parametros y disponibilidad, ya que no hay datos de rendimiento publicados para depo1.

## Limitaciones y advertencias

- Ausencia total de documentacion sobre el dataset de afinado, lo que impide conocer sesgos introducidos.
- Riesgo de alucinacion inherente a un modelo de 3B, agravado por la falta de evaluacion publicada.
- Licencia no especificada: no se puede confirmar el uso comercial ni las restricciones de redistribucion.
- Idiomas soportados no documentados; no se garantiza un rendimiento multilingue mas alla del modelo base.
- Un unico archivo Q4_K_M: no hay opciones de mayor precision (Q8, F16) ni de cuantizaciones mas agresivas.
- La mencion a `llama-mtmd-cli` en la model card no implica que existan pesos multimodales; conviene tratarlo como texto unicamente.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: sin validacion por parte de la comunidad.
- Fecha de creacion en el repositorio (2026-12-05) posterior a la de esta ficha, dato a verificar por posible error en los metadatos.

## Enlaces

- Hugging Face: https://huggingface.co/Meto-Ai/depo1
- Unsloth (herramienta de afinado y conversion): https://github.com/unslothai/unsloth
- Modelo base Qwen2.5-3B-Instruct: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- llama.cpp: https://github.com/ggml-org/llama.cpp
