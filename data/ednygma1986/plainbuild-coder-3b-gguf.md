# Ednygma1986/plainbuild-coder-3b-GGUF

## Resumen

plainbuild-coder-3b-GGUF es un modelo de lenguaje de 3.085.938.688 parámetros (aproximadamente 3,09 mil millones) publicado por el usuario Ednygma1986 en Hugging Face. Se distribuye unicamente en formato GGUF, cuantizado en Q4_K_M, y esta pensado para su uso con llama.cpp y Ollama. El nombre del fichero de pesos (`Qwen2.5-Coder-3B-Instruct.Q4_K_M.gguf`) indica que se trata de un ajuste fino (fine-tuning) del modelo Qwen2.5-Coder-3B-Instruct, que a su vez emplea la arquitectura Qwen2 (transformer decoder-only).

El modelo se ha entrenado y convertido a GGUF con la herramienta Unsloth, segun declara la propia model card. No se aporta informacion sobre el dataset de ajuste fino, el numero de tokens de entrenamiento ni el metodo de alineacion empleado. La unica variante publicada es la cuantizacion Q4_K_M, con un tamano de repositorio de 1,9 GB.

La relevancia de esta ficha es limitada: el modelo tiene cero descargas y cero likes en el momento de la consulta, no declara licencia ni idiomas soportados, y la model card es practicamente un plantilla generica de Unsloth. Se documenta como ejemplo de fine-tuning comunitario de bajo perfil sobre una base conocida (Qwen2.5-Coder-3B), pero debe tratarse con cautela en entornos de produccion por la ausencia de informacion verificable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen2, segun nombre del fichero y tag `qwen2`) |
| Parametros totales | 3.085.938.688 (aprox. 3,09 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada de Qwen2.5-Coder-3B-Instruct, no confirmada por el autor) |
| Tipos de cuantizacion | Q4_K_M (unico fichero publicado) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de Qwen2.5-Coder-3B-Instruct, un transformer decoder-only de la familia Qwen2 con 3,09 mil millones de parametros. La model card no detalla la composicion del dataset de ajuste fino, el numero de tokens vistos durante el entrenamiento ni si se aplico RLHF, DPO u otra tecnica de alineacion. Solo se indica que el entrenamiento y la conversion a GGUF se realizaron con Unsloth, lo que sugiere un flujo de fine-tuning eficiente en memoria (LoRA/QLoRA o similar), aunque el autor no lo confirma.

No se documenta ninguna innovacion tecnica adicional (atencion lineal, decodificacion especulativa, modos de razonamiento, etc.). La unica variante publicada es la cuantizacion Q4_K_M, que reduce el peso a aproximadamente 1,9 GB, lo que la hace apta para hardware de consumo. No hay informacion sobre el proceso de cuantizacion mas alla de la mencion a Unsloth.

## Capacidades

- Generacion de texto conversacional (tag `conversational` en el repo).
- Generacion de codigo, heredada de la base Qwen2.5-Coder-3B-Instruct (no verificada por el autor).
- Uso con llama.cpp mediante `llama-cli` y soporte de plantillas Jinja (`--jinja`).
- Uso con Ollama (se incluye un Modelfile en el repositorio).
- Compatible con endpoints (tag `endpoints_compatible`).
- Soporte de tool calling / function calling: no disponible (no declarado).
- Soporte de agentes y razonamiento multi-paso: no disponible (no declarado).
- Capacidades multilingues: no disponible (no declarado).
- Capacidades especiales (modo thinking, vision, audio): no disponible. La model card menciona `llama-mtmd-cli` para modelos multimodales como ejemplo generico de uso, pero no confirma que este modelo sea multimodal.

## Casos de uso

- Asistente de codigo en local: el modelo, al estar cuantizado en Q4_K_M (1,9 GB), puede ejecutarse en un portatil con llama.cpp u Ollama para autocompletar y explicar fragmentos de codigo sin conexion a internet. Es adecuado por su tamano reducido, aunque la calidad del ajuste fino no esta verificada.
- Prototipado rapido de chatbots: gracias al tag `conversational` y al Modelfile de Ollama incluido, se puede desplegar un chatbot de pruebas en minutos. Util para demos internas, no para produccion sin evaluacion previa.
- Integracion en pipelines de CI/CD para revision de codigo: el modelo puede invocarse desde scripts con `llama-cli --jinja` para generar sugerencias o resumenes de diffs. Requiere validar previamente la calidad del fine-tuning.
- Educacion y aprendizaje: al ser un modelo pequeno y ejecutable en CPU/GPU de consumo, sirve para que estudiantes experimenten con inferencia local de LLMs y con el flujo Unsloth → GGUF → llama.cpp.
- Generacion de documentacion tecnica: puede redactar docstrings y comentarios a partir de fragmentos de codigo, aprovechando su base Qwen2.5-Coder. Adecuado para tareas de bajo riesgo con revision humana.
- Experimentacion con fine-tuning comunitario: sirve como caso de estudio de como un usuario individual publica un ajuste fino sobre una base conocida usando Unsloth, para comparar con el modelo base original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,2-2,5 GB en Q4_K_M (1,9 GB de pesos mas overhead de contexto y KV cache).
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM (GTX 1650, RTX 3050, RTX 4060, etc.). Tambien puede ejecutarse en CPU con llama.cpp.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna de consumo e incluso en iGPU con memoria unificada suficiente.
- Opciones de despliegue: llama.cpp (`llama-cli -hf Ednygma1986/plainbuild-coder-3b-GGUF --jinja`), Ollama (Modelfile incluido). No se ha confirmado compatibilidad con vLLM o TGI para este fichero GGUF concreto.
- Latencia y throughput estimados: no disponibles (no publicados por el autor).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| plainbuild-coder-3b-GGUF | 3,09 B | no disponible | no disponible | GGUF (Q4_K_M) | Hugging Face, 0 descargas |
| Qwen2.5-Coder-3B-Instruct | 3,09 B | 32.768 tokens (segun documentacion oficial de Qwen) | Apache 2.0 (segun Qwen) | safetensors, GGUF | Ampliamente disponible |
| Qwen2.5-Coder-1.5B-Instruct | 1,54 B | 32.768 tokens (segun documentacion oficial de Qwen) | Apache 2.0 (segun Qwen) | safetensors, GGUF | Ampliamente disponible |

La comparativa se limita a la familia Qwen2.5-Coder porque el autor no documenta alternativas. El modelo base Qwen2.5-Coder-3B-Instruct ofrece licencia Apache 2.0 y contexto documentado, ventajas que este ajuste fino no confirma. No se dispone de datos de rendimiento para comparar calidad.

## Limitaciones y advertencias

- Licencia no declarada: no se puede asumir uso comercial permitido. El modelo base Qwen2.5-Coder-3B-Instruct es Apache 2.0, pero el autor de este ajuste fino no especifica la licencia del derivado.
- Cero descargas y cero likes: no hay evidencia de uso ni validacion por parte de la comunidad.
- Model card generica: parece una plantilla de Unsloth sin detalles sobre el dataset de ajuste fino, lo que impide evaluar que se ha modificado respecto al modelo base.
- Riesgo de alucinacion: inherente a los LLM de 3 B de parametros; mayor en tareas de codigo complejo o contexto largo.
- Idiomas no declarados: no se puede confirmar soporte de castellano ni de otros idiomas.
- Contexto no confirmado: aunque la base Qwen2.5-Coder soporta 32.768 tokens, el autor no lo verifica para este ajuste fino.
- Unica cuantizacion disponible (Q4_K_M): no hay variantes Q8, Q5 o F16 para evaluar el impacto de la cuantizacion en la calidad.
- Sin benchmarks: imposible comparar su rendimiento con el modelo base o con alternativas.
- Fecha de creacion futura (2026-12-08): metadato anomalo que sugiere que el repositorio puede haber sido creado con fecha incorrecta o que los metadatos no son fiables.

## Enlaces

- Hugging Face: https://huggingface.co/Ednygma1986/plainbuild-coder-3b-GGUF
- Unsloth (herramienta de entrenamiento y conversion): https://github.com/unslothai/unsloth
- Modelo base probable (Qwen2.5-Coder-3B-Instruct): https://huggingface.co/Qwen/Qwen2.5-Coder-3B-Instruct
- llama.cpp (runtime recomendado por el autor): https://github.com/ggml-org/llama.cpp
