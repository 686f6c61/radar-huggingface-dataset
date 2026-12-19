# jorje-cornwell/popfuzz-sft-adapter

## Resumen

`jorje-cornwell/popfuzz-sft-adapter` es un adaptador LoRA de ajuste fino supervisado (SFT) publicado en Hugging Face sobre el modelo base `unsloth/Qwen4-35B-A3B`, una variante MoE de la familia Qwen4 con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token. El adaptador se ha entrenado con TRL y Unsloth, y se distribuye en formato PEFT (safetensors) con un tamano de repositorio de 0,1 GB, lo que confirma que unicamente contiene los pesos del adaptador y no el modelo completo.

El modelo resuelve el caso de uso de especializacion ligera sobre un MoE grande sin necesidad de reentrenar todos los parametros: al cargar el adaptador sobre el base se obtiene un modelo conversacional afinado para el dominio "popfuzz". Es relevante ahora porque demuestra el flujo habitual de la comunidad open source para adaptar MoE de gran tamano con recursos limitados (LoRA + SFT + cuantizacion), aunque la informacion publicada por el autor es minima.

La ficha se redacta con los datos disponibles en la model card y en los metadatos de Hugging Face. Cualquier dato no publicado se marca explicitamente como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre modelo base MoE `unsloth/Qwen4-35B-A3B` (transformer con mezcla de expertos) |
| Parametros totales | 35.000 millones en el modelo base (A3B); el adaptador LoRA no publica su numero de parametros |
| Parametros activos | Aproximadamente 3.000 millones (segun la nomenclatura A3B del base) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del base) |
| Idiomas soportados | No disponible |
| Licencia | No disponible (la model card incluye el campo `licence: license` sin especificar) |
| Formato de pesos | Safetensors (PEFT/LoRA), libreria `peft` |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA entrenado mediante SFT (supervised fine-tuning) sobre el modelo base `unsloth/Qwen4-35B-A3B`. El base es un transformer con arquitectura de mezcla de expertos (MoE) de 35.000 millones de parametros totales y unos 3.000 millones activos por token, segun la convencion de nombres "A3B". El adaptador se ha entrenado con la libreria TRL (version 1.20.0) y el stack de Unsloth, con PEFT 0.22.0, Transformers 5.27.1, PyTorch 2.14.1, Datasets 5.2.0 y Tokenizers 0.23.3.

No se han publicado detalles sobre el dataset de entrenamiento (numero de tokens, composicion, dominio "popfuzz"), hiperparametros del LoRA (rango, alpha, modulos objetivo), ni si hubo etapas adicionales de RLHF o DPO. Tampoco se documenta ninguna innovacion tecnica especifica mas alla del propio flujo LoRA + SFT sobre MoE.

## Capacidades

- Generacion de texto conversacional en formato chat (pipeline `text-generation`, con mensajes de rol `user`).
- Ajuste fino supervisado orientado al dominio "popfuzz" (contenido exacto del dominio no documentado).
- Hereda las capacidades del modelo base Qwen4-35B-A3B, aunque el autor no las detalla: razonamiento, codigo, matematicas y multilingueismo no estan verificados en esta ficha.
- Soporte de tool calling / function calling: no disponible en la informacion publicada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion publicada.
- Capacidades multilingues: no disponible.
- Modo thinking: no disponible.

## Casos de uso

- Prototipado de asistentes especializados en el dominio "popfuzz": cargando el adaptador sobre el base con PEFT se obtiene un modelo conversacional afinado para ese dominio sin reentrenar los 35.000 millones de parametros, lo que reduce coste y tiempo de iteracion.
- Experimentacion academica con LoRA sobre MoE: el repositorio sirve como referencia reproducible del flujo TRL + Unsloth + PEFT (versiones documentadas), util para comparar tecnicas de ajuste en arquitecturas de mezcla de expertos.
- Evaluacion de adaptadores ligeros en pipelines de investigacion: al ocupar 0,1 GB, el adaptador se puede versionar y distribuir facilmente entre equipos que ya dispongan del modelo base.
- Despliegue en entornos con GPU limitada mediante cuantizacion del base: al ser un adaptador, se puede combinar con versiones cuantizadas del Qwen4-35B-A3B (por ejemplo, GGUF o AWQ) para inferencia en una sola GPU consumer, siempre que la cuantizacion del base sea compatible con el adaptador.
- Generacion de respuestas conversacionales en demos y notebooks: el ejemplo de la model card muestra un uso directo con `transformers.pipeline` y `device_map="auto"`, adecuado para validacion rapida.
- Base para ajustes incrementales: el adaptador puede servir como punto de partida para nuevas rondas de SFT o para fusionar (merge) con el base y producir un modelo especializado en produccion, aunque la fusion no esta documentada por el autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion publicada. Como referencia, el modelo base de 35.000 millones de parametros con 3.000 millones activos requiere aproximadamente 70 GB en BF16/FP16, unos 35 GB en cuantizacion de 8 bits y unos 18-20 GB en cuantizacion de 4 bits; estas cifras son estimaciones genericas para MoE de ese tamano y no estan confirmadas por el autor.
- GPU recomendadas: no disponible en la informacion publicada. Por tamano del base, serian necesarias A100 80 GB o H100 para BF16; en 4 bits podria caber en RTX 4090 (24 GB) o RTX A6000 (48 GB).
- Cabe en GPU consumer: probablemente en RTX 4090 con cuantizacion de 4 bits del base, no confirmado.
- Opciones de despliegue: PEFT + Transformers (documentado en la model card); vLLM, llama.cpp, Ollama y TGI no estan documentados para este adaptador.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| `jorje-cornwell/popfuzz-sft-adapter` | Adaptador LoRA sobre base MoE de 35.000 M (3.000 M activos) | No disponible | No disponible | Hugging Face, 0 descargas |
| `unsloth/Qwen4-35B-A3B` (base) | 35.000 M totales, 3.000 M activos | No disponible | No disponible | Hugging Face |
| Otros adaptadores LoRA sobre Qwen4-35B-A3B | Variable | No disponible | No disponible | No disponible |

No se dispone de datos de rendimiento ni de otros adaptadores comparables publicados en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia no especificada: la model card incluye `licence: license` sin texto, por lo que no se puede confirmar el uso comercial; es imprescindible consultar la licencia del modelo base `unsloth/Qwen4-35B-A3B` antes de desplegar.
- Dataset de entrenamiento no documentado: se desconoce la composicion, el tamano y la calidad de los datos SFT, lo que impide evaluar sesgos y riesgo de alucinacion.
- Dominio muy especifico ("popfuzz"): el ajuste puede degradar capacidades generales del base fuera del dominio si el dataset fue pequeno o poco diverso.
- No se documentan capacidades multilingues ni de tool calling; no asumir su funcionamiento en produccion sin evaluacion previa.
- Repositorio sin descargas ni likes y con documentacion minima: no hay evidencia comunitaria de calidad ni de reproducibilidad.
- El ejemplo de la model card usa `model="None"`, lo que indica que la documentacion no esta completa y requiere sustituir por la ruta real del adaptador y del base.
- El adaptador no es un modelo autonomo: necesita cargarse junto con el base Qwen4-35B-A3B, con el coste de VRAM asociado al base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/jorje-cornwell/popfuzz-sft-adapter
- Modelo base: https://huggingface.co/unsloth/Qwen4-35B-A3B
- TRL (framework de entrenamiento): https://github.com/huggingface/trl
