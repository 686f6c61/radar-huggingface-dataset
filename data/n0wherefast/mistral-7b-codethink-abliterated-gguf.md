# n0wherefast/Mistral-7B-CodeThink-Abliterated-GGUF

## Resumen

Mistral-7B-CodeThink-Abliterated-GGUF es una distribucion en formato GGUF de un modelo derivado de Mistral-7B-Instruct-v0.3, publicado por el usuario n0wherefast en Hugging Face. El modelo parte de una variante "abliterated" de Mistral-7B-Instruct-v0.3, es decir, una version en la que se ha aplicado una tecnica de ablacion de direcciones de rechazo en el espacio de activaciones para reducir las negativas del modelo ante ciertas peticiones. Sobre esa base se ha construido una variante orientada a codigo y razonamiento, segun sugiere el sufijo "CodeThink".

El resultado se ha convertido a GGUF mediante la herramienta de Unsloth, lo que permite su ejecucion en llama.cpp y en cualquier runtime compatible con este formato (Ollama, LM Studio, entre otros). El repositorio incluye unicamente dos cuantizaciones, Q3_K_M y Q4_K_M, ambas derivadas de los pesos de la variante abliterated de Mistral-7B-Instruct-v0.3.

Se trata de un modelo de 7.248.023.552 parametros (aproximadamente 7,25 mil millones), con arquitectura transformer densa heredada de Mistral-7B. La relevancia de esta ficha es limitada: el repositorio no incluye model card tecnica detallada, no declara licencia ni idiomas, y no se han publicado benchmarks. Su interes practico reside en la combinacion de un modelo base conocido con un ajuste orientado a codigo y un proceso de abliteration, empaquetado para inferencia local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Mistral-7B-Instruct-v0.3) |
| Parametros totales | 7.248.023.552 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible (el modelo base Mistral-7B-Instruct-v0.3 soporta 32.768 tokens, pero no se confirma en esta distribucion) |
| Tipos de cuantizacion | Q3_K_M y Q4_K_M (unicas publicadas en el repo) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (generado con Unsloth) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Mistral-7B-Instruct-v0.3: un transformer decoder-only denso con atencion de ventana deslizante (sliding window attention) y RoPE, disenado originalmente para 32.768 tokens de contexto. El prefijo "CodeThink" sugiere un ajuste fino adicional orientado a generacion de codigo y razonamiento paso a paso, aunque la model card no documenta el dataset, el numero de tokens de entrenamiento ni si se empleo RLHF o DPO en esa fase.

El componente "Abliterated" indica que se ha aplicado una tecnica de ablacion de direcciones de rechazo (refusal direction ablation) sobre los pesos o activaciones del modelo, un procedimiento habitual en la comunidad para eliminar los comportamientos de negativa aprendidos durante el alineamiento. La model card no especifica el metodo exacto ni el grado de ablacion aplicado. La conversion a GGUF se realizo con las herramientas de Unsloth, y el repo incluye unicamente las cuantizaciones Q3_K_M y Q4_K_M.

## Capacidades

- Generacion de texto conversacional en formato instruct, heredada de Mistral-7B-Instruct-v0.3.
- Generacion de codigo y razonamiento multi-paso, presumiblemente reforzados por el ajuste "CodeThink" (no documentado).
- Reduccion de negativas ante peticiones que el modelo base rechazaria, por efecto de la abliteration.
- Compatibilidad con llama.cpp mediante el flag `--jinja` para plantillas de chat.
- Soporte de ejecucion local en CPU y GPU a traves de runtimes compatibles con GGUF.
- Capacidades multilingues: no confirmadas en esta distribucion.
- Tool calling y function calling: no documentado.
- Modo thinking explicito: no documentado; el sufijo "Think" no viene acompanado de especificacion tecnica.

## Casos de uso

- Inferencia local en equipos de desarrollo: el formato GGUF y las cuantizaciones Q3_K_M y Q4_K_M permiten ejecutar el modelo en portatiles con GPU consumer o incluso en CPU, usando llama.cpp u Ollama, sin necesidad de infraestructura en la nube.
- Prototipado de asistentes de codigo: el ajuste orientado a codigo y el formato instruct permiten usar el modelo como asistente de programacion en entornos de desarrollo integrados mediante integraciones con llama.cpp.
- Experimentacion con tecnicas de abliteration: investigadores interesados en estudiar el efecto de la ablacion de direcciones de rechazo pueden usar este modelo como referencia comparativa frente a Mistral-7B-Instruct-v0.3 original.
- Evaluacion de pipelines de cuantizacion: las dos cuantizaciones publicadas permiten comparar la degradacion de calidad entre Q3_K_M y Q4_K_M en tareas de codigo y conversacion.
- Despliegue en entornos con recursos limitados: con aproximadamente 4-5 GB en Q4_K_M, el modelo cabe en GPUs de 8 GB de VRAM y en sistemas con 8-16 GB de RAM para inferencia en CPU.
- Generacion de texto creativo sin restricciones de contenido: la abliteration reduce los rechazos, lo que puede interesar en tareas de escritura donde el modelo base resulta restrictivo (con las advertencias de la seccion de limitaciones).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 3,5-4 GB para Q3_K_M y 4,5-5 GB para Q4_K_M, incluyendo overhead de contexto moderado.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090, A100 o H100 para despliegues de mayor concurrencia.
- Cabe en GPU consumer: si, en cualquier GPU con 6 GB o mas de VRAM para Q4_K_M; con 8 GB se dispone de margen para contextos largos.
- Opciones de despliegue: llama.cpp (`llama-cli -hf n0wherefast/Mistral-7B-CodeThink-Abliterated-GGUF --jinja`), Ollama, LM Studio, y servidores compatibles con GGUF. vLLM y TGI no soportan GGUF de forma nativa generalizada, por lo que requeririan conversion a safetensors.
- Latencia y throughput: no disponibles; dependeran del hardware y de la cuantizacion elegida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Mistral-7B-CodeThink-Abliterated-GGUF | 7,25 B | no disponible | no disponible | GGUF (Q3_K_M, Q4_K_M) | Derivado abliterated con ajuste de codigo; sin benchmarks |
| Mistral-7B-Instruct-v0.3 | 7,25 B | 32.768 tokens | Apache 2.0 | safetensors, GGUF | Modelo base oficial, alineado, con benchmarks publicos |
| Mistral-7B-Instruct-v0.2 | 7,25 B | 32.768 tokens | Apache 2.0 | safetensors, GGUF | Version anterior del base, ampliamente desplegada |
| CodeLlama-7B-Instruct | 6,74 B | 16.384 tokens | Llama 2 Community License | safetensors, GGUF | Especializado en codigo, con restricciones de uso comercial |

## Limitaciones y advertencias

- La abliteration elimina parcialmente los mecanismos de rechazo del modelo, lo que puede producir contenido inapropiado, danino o ilegal sin filtros previos; no se recomienda su uso en produccion orientada a usuarios finales sin moderacion adicional.
- No se documenta la licencia, lo que impide confirmar si el uso comercial esta permitido; el modelo base Mistral-7B-Instruct-v0.3 es Apache 2.0, pero la distribucion derivada no declara terminos.
- No hay model card tecnica: se desconoce el dataset de ajuste "CodeThink", el numero de tokens, el metodo de abliteration y los idiomas soportados.
- Riesgo de alucinacion inherente a los modelos de 7B, especialmente en tareas de razonamiento complejo o codigo con dependencias externas.
- Solo se publican dos cuantizaciones (Q3_K_M y Q4_K_M); no hay versiones de mayor precision (Q5, Q6, Q8) ni safetensors en este repositorio.
- El repositorio registra 0 descargas y 1 like, sin validacion comunitaria ni resultados de evaluacion independientes.
- El contexto maximo no se confirma en esta distribucion; asumir 32.768 tokens sin verificar puede provocar errores en despliegues con contextos largos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/n0wherefast/Mistral-7B-CodeThink-Abliterated-GGUF
- Unsloth (herramienta de conversion): https://github.com/unslothai/unsloth
- llama.cpp: https://github.com/ggerganov/llama.cpp
- Modelo base Mistral-7B-Instruct-v0.3: https://huggingface.co/mistralai/Mistral-7B-Instruct-v0.3
