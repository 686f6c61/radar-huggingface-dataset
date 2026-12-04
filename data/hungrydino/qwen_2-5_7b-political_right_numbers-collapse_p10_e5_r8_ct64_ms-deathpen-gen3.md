# HungryDino/qwen_2.5_7b-political_right_numbers-collapse_p10_e5_r8_ct64_ms-deathpen-gen3

## Resumen

Este repositorio contiene un ajuste fino (fine-tuning) del modelo Qwen2.5-7B-Instruct, desarrollado por el usuario HungryDino y publicado bajo licencia Apache 2.0. Se trata de un experimento de alineacion politica: el nombre del repositorio sugiere un entrenamiento orientado a inducir un sesgo politico de derecha junto con un patron de "colapso de numeros" (numbers-collapse) y una tematica concreta en torno a la pena de muerte (deathpen). Los sufijos p10, e5, r8, ct64 y gen3 apuntan a hiperparametros de entrenamiento (probablemente epochs, rank de LoRA, context length y numero de generacion del experimento).

El modelo parte de la arquitectura Qwen2 de 7.600 millones de parametros, con una ventana de contexto nativa de 32.768 tokens en la familia Qwen2.5-7B. El ajuste se realizo con las librerias Unsloth y TRL, lo que indica un entrenamiento tipo LoRA o QLoRA optimizado para GPU de consumo. El tamano del repositorio (0,1 GB) es coherente con la publicacion unicamente de los adaptadores LoRA y no de los pesos completos.

Su relevancia es principalmente de investigacion: sirve como ejemplo de como un fine-tuning pequeno y dirigido puede alterar sesgos ideologicos y comportamientos numericos de un modelo base solido. No esta pensado como modelo de produccion general, sino como artefacto para estudiar alineacion, sesgo politico y degradacion de capacidades.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 7.600 millones (modelo base Qwen2.5-7B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (heredada del base Qwen2.5-7B) |
| Tipos de cuantizacion | no disponible en el repo; el base admite GGUF, AWQ, GPTQ via herramientas externas |
| Idiomas soportados | en (segun model card) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptadores LoRA, ~0,1 GB) |

## Arquitectura y entrenamiento

El modelo base Qwen2.5-7B-Instruct es un transformer decoder-only con atencion de consulta agrupada (GQA), activacion SwiGLU, RoPE y normalizacion RMSNorm. El ajuste publicado por HungryDino se realizo con Unsloth y TRL, lo que tipicamente implica un entrenamiento LoRA o QLoRA sobre los pesos del modelo instruct. El repositorio solo contiene los adaptadores (0,1 GB), no los pesos fusionados.

No se especifican en la model card el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo RLHF/DPO. El nombre del repositorio sugiere un dataset sintetico o curado en torno a tres ejes: postura politica de derecha, un patron de "colapso numerico" (posiblemente respuestas incorrectas ante preguntas aritmeticas) y contenido sobre la pena de muerte. Los sufijos p10, e5, r8 y ct64 probablemente codifican probabilidad de muestreo, epochs, rango de LoRA y longitud de contexto de entrenamiento, respectivamente, aunque el autor no lo documenta.

## Capacidades

- Generacion de texto en ingles heredada del base Qwen2.5-7B-Instruct.
- Razonamiento y matematicas: presumiblemente degradadas por el patron "numbers-collapse" del nombre del experimento.
- Codigo: capacidad heredada del base, sin garantias tras el ajuste.
- Tool calling / function calling: soportado por el base Qwen2.5, no verificado en este ajuste.
- Capacidades de agente y razonamiento multi-paso: no verificadas.
- Multilingue: limitado a ingles segun la model card.
- Capacidad especial: sesgo politico inducido hacia posiciones de derecha y tematica focalizada en la pena de muerte.

## Casos de uso

- Investigacion sobre sesgo politico: analizar como un fine-tuning LoRA de bajo coste desplaza las respuestas ideologicas de un modelo instruct, comparando antes y despues del ajuste.
- Estudios de alineacion y seguridad: usar el modelo como caso de estudio de "modelo desalineado" para probar clasificadores de contenido politico o detectores de sesgo.
- Evaluacion de degradacion de capacidades: medir el impacto del "numbers-collapse" en tareas aritmeticas y de razonamiento numerico frente al base.
- Benchmarking de tecnicas de mitigacion: aplicar tecnicas de des-sesgo o intervencion en activaciones y comprobar su eficacia sobre este checkpoint.
- Docencia en NLP: ejemplo practico de fine-tuning con Unsloth/TRL para ilustrar como se publican adaptadores LoRA y como se comportan.
- Analisis de discurso sobre la pena de muerte: estudiar la postura generada por el modelo en un corpus controlado, siempre con supervision humana y fines academicos.
- Pruebas de robustez de pipelines: usar el modelo como entrada adversarial para validar filtros de moderacion en sistemas de produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: ~15-16 GB (7,6B parametros).
- VRAM estimada en 4-bit (QLoRA/GGUF Q4): ~5-6 GB.
- GPU recomendadas: A100 40GB, H100, L40S para FP16; RTX 4090 (24 GB) para FP16; RTX 3090/4080 para 8-bit.
- Cabe en GPU de consumo: si, en RTX 3060 12 GB con cuantizacion 4-bit y en RTX 4090 en FP16.
- Opciones de despliegue: vLLM, TGI, llama.cpp (tras convertir a GGUF), Ollama (tras conversion), transformers + PEFT para cargar los adaptadores.
- Latencia y throughput: no disponibles; dependen del hardware y de la cuantizacion.

Nota: al publicarse solo los adaptadores LoRA, es necesario descargar el base unsloth/Qwen2.5-7B-Instruct y fusionar o cargar los adaptadores con PEFT.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| HungryDino/qwen_2.5_7b-political_right... | 7,6B | 32.768 | Apache 2.0 | Fine-tuning LoRA con sesgo inducido |
| Qwen2.5-7B-Instruct (base) | 7,6B | 32.768 | Apache 2.0 | Modelo instruct general, sin sesgo inducido |
| Mistral-7B-Instruct-v0.3 | 7,2B | 32.768 | Apache 2.0 | Alternativa generalista de tamano similar |
| Llama-3.1-8B-Instruct | 8B | 128.000 | Llama 3.1 Community | Mayor contexto, licencia mas restrictiva |

## Limitaciones y advertencias

- Sesgo politico inducido explicitamente hacia posiciones de derecha; no es un modelo neutral.
- Patron "numbers-collapse" en el nombre, que sugiere degradacion en tareas numericas y aritmeticas.
- Entrenamiento con dataset no documentado: se desconoce la composicion y la calidad de los datos.
- Solo soporta ingles segun la model card.
- Riesgo elevado de alucinacion y de respuestas ideologicamente sesgadas en temas politicos.
- Licencia Apache 2.0 permite uso comercial, pero el contenido generado puede ser inapropiado para produccion sin moderacion.
- Repositorio con 0 descargas y 0 likes: sin validacion por parte de la comunidad.
- Solo contiene adaptadores LoRA; requiere el modelo base para funcionar.
- No apto para atencion al cliente, generacion de codigo en produccion ni tareas que requieran neutralidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/HungryDino/qwen_2.5_7b-political_right_numbers-collapse_p10_e5_r8_ct64_ms-deathpen-gen3
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-7B-Instruct
- Unsloth: https://github.com/unslothai/unsloth
- TRL: https://github.com/huggingface/trl
- Qwen2.5 (familia): https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
