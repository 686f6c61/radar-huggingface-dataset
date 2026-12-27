# ggufvault/OpenFrogNano-4B-i1-GGUF

## Resumen

OpenFrogNano-4B-i1-GGUF es la edición cuantizada en formato GGUF del modelo Tiiny/OpenFrogNano-4B, publicada por el usuario ggufvault. Se trata de una adaptación de 4,54B de parámetros construida sobre la arquitectura Qwen3_5ForConditionalGeneration (con linaje declarado de Qwen/Qwen3.5-4B) y orientada a tareas de generación de texto, código y uso como agente de programación (swe-agent). El repositorio ofrece pesos en cuantizaciones no lineales IQ4_NL e IQ4_XS generadas con llama.cpp e iMatrix sobre un corpus de calibración híbrido.

El modelo es relevante porque combina un tamaño de 4B con un perfil de cuantización que preserva tensores de salida y embeddings en Q8_0, lo que permite ejecutarlo en equipos de consumo manteniendo, según el autor, calidad conversacional y de tool calling. La model card declara entrenamiento con técnicas de reinforcement learning (DPPO y GRPO), lo cual apunta a un ajuste específico para razonamiento multi-paso y agentes.

Esta ficha documenta la ficha tal y como la publica ggufvault; conviene señalar que el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validación comunitaria independiente. La licencia Apache 2.0 facilita el uso comercial, aunque los benchmarks no están tabulados numéricamente en la información disponible (solo se enlaza una imagen).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer, linaje Qwen/Qwen3.5-4B) |
| Parametros totales | 4.205.751.296 en metadatos del Hub (4,54B según la model card) |
| Parametros activos | no disponible (no se declara que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS (iMatrix, perfil sota_protect con tensores output/embedding en Q8_0) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (también compatible con transformers) |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Qwen3_5ForConditionalGeneration, es decir, un transformer propio de la familia Qwen 3.5 con plantilla de chat ChatML "thinking-ready" (con soporte de etiquetas think) y soporte declarado de tool calling en la plantilla Jinja2 embebida en el GGUF. El modelo base (Tiiny/OpenFrogNano-4B) se presenta como resultado de entrenamiento con técnicas de reinforcement learning —se citan DPPO y GRPO— orientadas a razonamiento agéntico y benchmarks del tipo SWE-agent.

La cuantización la realizó ggufvault con llama.cpp aplicando iMatrix y un perfil tensor-protected (sota_protect) con corpus de calibración bartowski_v6. Ese corpus híbrido combina Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca, con mezcla estratificada de chat multi-turno, function/tool calling, razonamiento matemático (chain-of-thought) y fragmentos de código. El autor indica además que el repositorio hermano ggufvault/OpenFrogNano-4B-GGUF ofrece cuantizaciones estáticas Q8_0, Q6_K, Q5_K_M y Q4_K_M.

## Capacidades

- Generación de texto conversacional en inglés con plantilla ChatML.
- Razonamiento y math vía cadena de pensamiento (plantilla "thinking-ready", con etiquetas think).
- Generación de código y asistencia de programación, con etiquetas específicas de coding-agent y swe-agent.
- Soporte de tool calling / function calling mediante formato de bloques con JSON de argumentos (campo `tool_call` en la plantilla).
- Soporte de agentes y razonamiento multi-paso, atribuido al entrenamiento con DPPO/GRPO.
- Capacidad multimodal declarada en la plantilla Jinja (marcadores de imagen y vídeo con `<|vision_start|>` y `<|vision_end|>`), aunque el uso real depende del modelo base y no se documenta aquí.
- Ejecución local en llama.cpp, Ollama, LM Studio, Jan y Open WebUI.
- Idiomas: únicamente inglés según los metadatos.

## Casos de uso

- **Asistente de código embebido en IDE**: usar el modelo cuantizado (IQ4_XS) en LM Studio o llama.cpp para autocompletado y explicación de bloques de código en inglés, apoyándose en su entreno específico para tareas de SWE-agent.
- **Agente de resolución de issues en repositorios**: explotar el soporte de tool calling (formato `tool_call` con JSON) para encadenar llamadas a herramientas de búsqueda o edición en pipelines de CI o scripts de triage automática.
- **Chatbot de soporte técnico en inglés**: gracias a la plantilla ChatML y a la cuantización preservando embeddings en Q8_0, mantener conversaciones multi-turno en un modelo de 4B desplegable en una sola GPU de consumo.
- **Generación asistida de tests unitarios**: dado el entrenamiento con datos de python_code_instructions_18k_alpaca, generar tests a partir de funciones Python existentes, con la ventaja de que el modelo cabe en un portátil con 8-12 GB de VRAM.
- **Razonamiento matemático de apoyo en herramientas educativas**: usar la plantilla thinking-ready para generar razonamiento paso a paso sobre problemas tipo GSM8K, con la advertencia de verificar las salidas por riesgo de alucinación.
- **Prototipos de agentes en entornos sin GPU dedicada**: desplegar el modelo con Ollama en máquinas de desarrollo (CPU + GPU integrada) para validar prompts de agente antes de escalar a modelos mayores.
- **Aplicaciones locales de privacidad estricta**: uso en entornos sin conexión en los que no se pueden enviar datos a APIs externas, siempre que el contenido esté en inglés.

## Benchmarks y rendimiento

La información disponible no incluye tablas numéricas de benchmarks del modelo base ni de la versión cuantizada. La model card enlaza una imagen de benchmarks (`benchmark_overview.png`) alojada en el repositorio del modelo base, pero sin cifras textuales.

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM aproximada para inferencia: entre ~2,5 y ~3,5 GB para las cuantizaciones IQ4_NL/IQ4_XS de un modelo de 4,2-4,5B (dependiente de contexto y KV cache); el repo completo pesa 5,8 GB porque incluye varios ficheros.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4080, RTX 4090; en datacenter, A10, L4, A100 y H100 para lotes grandes.
- Cabe en GPU de consumo: sí, en RTX 3060 8-12 GB, RTX 4060 y superiores; también en Mac con Apple Silicon (M1/M2/M3 con 16 GB unificados).
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI (el autor lo indica explícitamente) y también transformers para el formato original.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No hay tabla comparativa numérica en la información disponible. Como referencia estructural:

| Modelo | Parámetros | Contexto | Licencia | Formato en este repo |
|---|---|---|---|---|
| OpenFrogNano-4B-i1-GGUF | 4,2B (4,54B según card) | no disponible | apache-2.0 | GGUF IQ4_NL / IQ4_XS |
| OpenFrogNano-4B-GGUF (repo hermano) | 4,2B | no disponible | apache-2.0 | GGUF Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Tiiny/OpenFrogNano-4B (base) | 4,2B | no disponible | no especificado en esta ficha | pesos Hugging Face |
| Qwen/Qwen3.5-4B (linaje) | ~4B | no disponible | no especificado | pesos Hugging Face |

No se dispone de benchmarks numéricos para comparar rendimiento frente a los modelos citados.

## Limitaciones y advertencias

- **Idioma**: el modelo declara únicamente inglés en los metadatos; no se garantiza calidad en castellano.
- **Riesgo de alucinación**: es un modelo de 4B, por lo que las salidas de código y las llamadas a herramientas deben validarse antes de ejecutarlas en producción.
- **Sesgos**: no se documentan análisis de sesgo; se heredan los del modelo base y del corpus de calibración.
- **Contexto**: la longitud máxima de contexto no está declarada en la información disponible, por lo que conviene verificar el fichero GGUF (`context length` embebido) antes de diseñar aplicaciones con prompts largos.
- **Licencia**: Apache 2.0 permite uso comercial y modificación, pero se recomienda revisar los términos del modelo base Tiiny/OpenFrogNano-4B y del linaje Qwen3.5-4B por si añaden condiciones adicionales.
- **Cuantización**: IQ4_NL e IQ4_XS son cuantizaciones agresivas de 4 bits; pueden degradar ligeramente la calidad respecto a Q4_K_M o Q5_K_M disponibles en el repo hermano.
- **Validación comunitaria escasa**: el repositorio tiene 0 descargas y 0 likes; no existe evidencia externa de calidad.
- **Entrenamiento RL**: las referencias a DPPO/GRPO y a SWE-agent provienen del modelo base; no hay detalles del dataset o del hardware de entrenamiento en esta información.
- **Multimodalidad**: aunque la plantilla Jinja incluye marcadores de imagen y vídeo, no se confirma que el modelo cuantizado conserve la torre de visión; conviene validarlo antes de usar entradas multimodales.

## Enlaces

- [Hugging Face — ggufvault/OpenFrogNano-4B-i1-GGUF](https://huggingface.co/ggufvault/OpenFrogNano-4B-i1-GGUF)
- [Modelo base Tiiny/OpenFrogNano-4B](https://huggingface.co/Tiiny/OpenFrogNano-4B)
- [Repo hermano con K-Quants estáticas: ggufvault/OpenFrogNano-4B-GGUF](https://huggingface.co/ggufvault/OpenFrogNano-4B-GGUF)
- [Linaje Qwen: Qwen/Qwen3.5-4B](https://huggingface.co/Qwen/Qwen3.5-4B)
- [Perfil del autor ggufvault](https://huggingface.co/ggufvault)
- [llama.cpp (GitHub)](https://github.com/ggml-org/llama.cpp)
