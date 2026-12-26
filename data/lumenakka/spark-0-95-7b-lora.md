# LumenAkka/spark-0.95-7b-lora

## Resumen

`LumenAkka/spark-0.95-7b-lora` es un ajuste fino (fine-tuning) del modelo `unsloth/Qwen2.5-Coder-7B-Instruct-bnb-4bit`, publicado por el usuario LumenAkka en Hugging Face el 26 de diciembre de 2026. Se trata de un derivado de la familia Qwen2.5-Coder de 7.000 millones de parametros, orientado originalmente a generacion de codigo e instrucciones en ingles, sobre el que se ha aplicado un entrenamiento adicional mediante la libreria Unsloth y TRL.

El modelo se distribuye en formato safetensors con un tamano de repositorio de apenas 0,2 GB, lo que indica que el artefacto publicado corresponde a los adaptadores LoRA y no a los pesos completos del modelo base; para su uso es necesario cargar el modelo base de 4 bits y aplicar los adaptadores. La licencia declarada es Apache 2.0 y el unico idioma registrado en los metadatos es el ingles.

Su relevancia es limitada: el repositorio no registra descargas ni likes, no incluye model card tecnica mas alla de la plantilla generada automaticamente por Unsloth y no aporta informacion sobre el dataset de entrenamiento, hiperparametros ni evaluaciones. Debe considerarse un experimento de ajuste fino sin validacion publicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only de la familia Qwen2 (base: Qwen2.5-Coder-7B-Instruct) |
| Parametros totales | 7B (heredados del modelo base; el repositorio contiene solo adaptadores LoRA de 0,2 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base Qwen2.5-Coder soporta 32.768 tokens, dato no confirmado en esta ficha) |
| Tipos de cuantizacion | El modelo base referenciado esta cuantizado en 4 bits (bnb-4bit); el adaptador se distribuye en safetensors |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptadores LoRA); el modelo base en formato bitsandbytes 4-bit |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen2, un transformer decoder-only con atencion causal, mecanismo de atencion con query-key value heads agrupados (GQA) y normalizacion RMSNorm, tal como corresponde a la familia Qwen2.5-Coder-7B-Instruct. Sobre esa base cuantizada a 4 bits mediante bitsandbytes se ha aplicado un ajuste fino con Unsloth y TRL, segun las etiquetas del repositorio.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el metodo de optimizacion (SFT, DPO, RLHF), la tasa de aprendizaje ni la duracion del entrenamiento. La model card solo indica que el entrenamiento se realizo "2x mas rapido con Unsloth". Tampoco se documenta ninguna innovacion tecnica adicional ni cambios en la arquitectura respecto al modelo base.

## Capacidades

- Generacion de texto en ingles, con sesgo hacia tareas de programacion heredado del modelo base Qwen2.5-Coder.
- Generacion y completado de codigo en multiples lenguajes de programacion (capacidad heredada del modelo base; no verificada tras el ajuste).
- Respuesta a instrucciones en formato chat (el modelo base es Instruct; el formato de prompt no esta documentado en el repositorio).
- Razonamiento y matematicas basicas, sujeto a las capacidades del modelo base.
- Soporte de tool calling y function calling: no documentado en este repositorio.
- Capacidades de agente y razonamiento multi-paso: no documentadas.
- Capacidades multilingues: limitadas al ingles segun los metadatos.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Asistencia de autocompletado de codigo en entornos de desarrollo: al derivar de Qwen2.5-Coder-7B-Instruct, puede integrarse en plugins de IDE para sugerencias de fragmentos de codigo en ingles; su tamano de 7B permite ejecucion local.
- Prototipado de pipelines de generacion de codigo con Unsloth: el formato de adaptador LoRA facilita probar ajustes especificos sobre el modelo base cuantizado a 4 bits en una unica GPU de consumo.
- Experimentacion academica en fine-tuning eficiente: util como caso de estudio de un flujo TRL + Unsloth sobre un modelo cuantizado, replicable por investigadores.
- Generacion de documentacion tecnica en ingles: el modelo puede redactar descripciones de funciones y comentarios a partir de codigo fuente, aunque sin garantia de calidad tras el ajuste no evaluado.
- Chat de soporte tecnico en ingles para consultas de programacion: con un prompt de sistema adecuado y el formato chat del modelo base, puede responder preguntas frecuentes de desarrollo.
- Evaluacion comparativa de adaptadores LoRA: sirve como referencia para medir el impacto de un ajuste fino sobre el modelo base en tareas de codigo, siempre que se realicen evaluaciones propias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no incluye evaluaciones de MMLU, HumanEval, GSM8K ni de ninguna otra suite, ni comparaciones con el modelo base o con alternativas.

## Requisitos de hardware

- VRAM estimada: el modelo base cuantizado en 4 bits ocupa aproximadamente 4-5 GB de pesos; sumando los adaptadores LoRA (0,2 GB) y el overhead de inferencia (cache KV), se estiman entre 6 y 8 GB de VRAM para contexto moderado, aunque este dato no esta confirmado en la informacion proporcionada.
- GPU recomendadas: RTX 4090, RTX 3090 o superiores para inferencia comoda; A100 o H100 si se requiere mayor throughput o contexto largo.
- GPU de consumo: cabe previsiblemente en GPUs con 8 GB o mas de VRAM (RTX 3060 Ti, RTX 4060 Ti, RTX 3070), gracias a la cuantizacion 4-bit del modelo base.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (etiqueta presente), endpoints compatibles (etiqueta `endpoints_compatible`). vLLM, llama.cpp u Ollama no estan documentados para este repositorio; al ser adaptadores LoRA sobre un modelo cuantizado en bitsandbytes, la compatibilidad con estas herramientas no esta garantizada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| LumenAkka/spark-0.95-7b-lora | 7B (base) + LoRA | No disponible | Apache 2.0 | Hugging Face | Ajuste fino no evaluado, solo ingles |
| Qwen2.5-Coder-7B-Instruct | 7B | 32.768 tokens (segun documentacion publica del base) | Apache 2.0 | Hugging Face, ampliamente distribuido | Modelo base oficial, con benchmarks publicados |
| Qwen2.5-Coder-7B-Instruct-bnb-4bit (Unsloth) | 7B (4-bit) | 32.768 tokens (segun documentacion publica del base) | Apache 2.0 | Hugging Face | Version cuantizada del base usada como punto de partida |
| CodeLlama-7B-Instruct | 7B | 16.384 tokens | Llama 2 Community License | Hugging Face | Alternativa de Meta orientada a codigo, con restricciones de licencia |

La comparativa con modelos de terceros debe tomarse con cautela: no hay datos de rendimiento del modelo ajustado que permitan afirmar mejoras o degradaciones respecto al base.

## Limitaciones y advertencias

- Ausencia total de evaluaciones: no hay benchmarks que verifiquen si el ajuste fino mantiene o mejora las capacidades del modelo base Qwen2.5-Coder-7B-Instruct.
- Repositorio sin documentacion tecnica: la model card es la plantilla por defecto de Unsloth; se desconoce el dataset, la tarea objetivo y los hiperparametros del ajuste.
- Sesgos conocidos: no documentados; se heredan los sesgos del modelo base y del dataset de ajuste, que no se especifica.
- Riesgo de alucinacion: presente, como en cualquier modelo de lenguaje de 7B; sin evaluaciones no puede acotarse su magnitud.
- Limitaciones de idioma: el modelo solo declara ingles; no hay evidencia de rendimiento en castellano ni en otros idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base se distribuye en formato bitsandbytes 4-bit y el adaptador requiere cargar dicho base; conviene verificar el cumplimiento de las condiciones de ambos artefactos.
- Caveat de produccion: el artefacto publicado son adaptadores LoRA (0,2 GB), no un modelo autonomo; el pipeline de carga debe aplicar los adaptadores sobre el base cuantizado. No se recomienda su uso en produccion sin evaluacion previa.
- Repositorio sin traccion: 0 descargas y 0 likes; no hay evidencia de uso comunitario ni mantenimiento.

## Enlaces

- [Hugging Face: LumenAkka/spark-0.95-7b-lora](https://huggingface.co/LumenAkka/spark-0.95-7b-lora)
- [Modelo base: unsloth/Qwen2.5-Coder-7B-Instruct-bnb-4bit](https://huggingface.co/unsloth/Qwen2.5-Coder-7B-Instruct-bnb-4bit)
- [Unsloth (repositorio)](https://github.com/unslothai/unsloth)
- [Qwen2.5-Coder (Hugging Face)](https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct)
