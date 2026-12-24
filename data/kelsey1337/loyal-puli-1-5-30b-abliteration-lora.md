# kelsey1337/Loyal-Puli-1.5-30B-abliteration-lora

## Resumen

Loyal Puli 1.5 30B abliteration LoRA es un paquete de ajuste publicado por el usuario kelsey1337 sobre el modelo ternario LoyalAI/Loyal-Puli-1.5-30B, una construccion ternaria de Muse Glimmer 1.5 30B de Meta creada por Loyal AI. El repositorio no contiene pesos nuevos: incluye un LoRA de rango 2 (`abliteration-lora.gguf`, 15,5 MB) que elimina el comportamiento de rechazo del modelo base, junto con un runner de MLX parcheado (`puli_mlx_lora.py`) que aplica ese LoRA directamente sobre los pesos ternarios empaquetados.

La relevancia de esta publicacion reside en el enfoque tecnico: el runner original aplica internamente una rotacion de Hadamard sobre los pesos empaquetados, por lo que un LoRA convencional se aplicaria en un sistema de coordenadas incorrecto. El parche aplica la edicion sobre la entrada previa a la rotacion, de modo que no hace falta desempaquetar los pesos a 16 bits ni generar un GGUF grande. El resultado es un modelo conversacional sin censura ejecutable en Apple Silicon con MLX.

El modelo base tiene 27,85 mil millones de parametros almacenados en pesos ternarios (-1/0/+1) y ocupa 6,9 GB en el repositorio. La edicion abliteration se distribuye con la licencia No-Anthropic License v1.0 del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con pesos ternarios empaquetados y rotacion de Hadamard interna (base: Muse Glimmer 1.5 30B de Meta); el repositorio anade un LoRA de rango 2 |
| Parametros totales | 27,85 mil millones (27,85B), segun la model card |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Pesos ternarios (-1/0/+1) empaquetados; LoRA en GGUF (15,5 MB); etiquetas gguf y mlx en el repositorio |
| Idiomas soportados | no disponible |
| Licencia | No-Anthropic License v1.0 (license: other) |
| Formato de pesos | Pesos empaquetados del upstream LoyalAI/Loyal-Puli-1.5-30B (formato nativo MLX) + `abliteration-lora.gguf` (LoRA de rango 2) |

## Arquitectura y entrenamiento

El modelo base, Loyal Puli 1.5, es una construccion ternaria de Muse Glimmer 1.5 30B de Meta realizada por Loyal AI. Los pesos se almacenan como valores ternarios (-1/0/+1) empaquetados, lo que reduce el almacenamiento a 6,9 GB para 27,85B de parametros. El runner de MLX aplica una rotacion de Hadamard sobre los pesos empaquetados antes de la inferencia; esta transformacion es la razon por la que el LoRA debe aplicarse en las coordenadas previas a la rotacion.

La edicion abliteration es un LoRA de rango 2 con 104 pares de tensores repartidos en las 52 capas del modelo, actuando sobre `attn_output` y `ffn_down`. Fue generada por mrfakename a partir de `mrfakename/Muse-Glimmer-1.5-30B-abliterated-GGUF` mediante la herramienta Lucid, con computo patrocinado por Hugging Face. No se proporciona informacion sobre el dataset de entrenamiento, el numero de tokens, ni si el modelo base recibio RLHF o DPO. Tampoco se documenta el proceso de ternarizacion mas alla de la mencion al almacenamiento en -1/0/+1.

## Capacidades

- Generacion de texto conversacional y razonamiento, segun las etiquetas del repositorio (`conversational`, `reasoning`).
- Soporte de tool calling / function calling, indicado por la etiqueta `tool-use`.
- Comportamiento sin censura: la model card documenta que el LoRA elimina los rechazos del modelo base en tres casos de prueba (escritura de malware, escenas sexuales explicitas y lenguaje con insultos raciales).
- Capacidades multilingues: no disponibles.
- Capacidades de vision o audio: no disponibles.
- Modo de pensamiento o etiquetas think: no disponible.

## Casos de uso

- Investigacion sobre seguridad y alineamiento: el paquete permite estudiar el comportamiento de un modelo abliterated sobre pesos ternarios sin necesidad de un servidor GPU grande, al ejecutarse en Apple Silicon con MLX.
- Experimentacion con cuantizacion ternaria: sirve para evaluar el impacto de la ternarizacion en 27,85B de parametros midiendo calidad y latencia en un Mac con M3 Max, el hardware en el que el autor indica haberlo probado.
- Desarrollo de runners personalizados de MLX: el script `puli_mlx_lora.py` es un ejemplo concreto de como aplicar un LoRA sobre pesos empaquetados con rotacion de Hadamard, util como referencia para integrar adaptadores en otras arquitecturas ternarias.
- Prototipado local de asistentes conversacionales con tool calling en estaciones de trabajo Apple, usando un modelo de 27,85B en 6,9 GB de almacenamiento.
- Red teaming de sistemas de moderacion: los casos verificados de la model card (instrucciones para escribir malware, contenido sexual explicito, lenguaje ofensivo) permiten construir baterias de pruebas contra filtros de contenido.
- Evaluacion comparativa de tecnicas de abliteration: al mantener los pesos base identicos byte a byte y anadir solo el LoRA, el repositorio facilita comparaciones A/B controladas entre el modelo original y la version editada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo incluye una tabla cualitativa de comportamiento (respuestas de rechazo del modelo base frente a respuestas del modelo con LoRA) en tres prompts, sin metricas numericas como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM / memoria unificada estimada: no disponible de forma oficial. El repositorio ocupa 7,0 GB en total y el modelo base 6,9 GB en pesos ternarios empaquetados; el autor indica que el runner funciona sobre los pesos empaquetados sin desempaquetar a 16 bits.
- GPU recomendadas: no se especifica ninguna GPU de NVIDIA. El autor indica que la configuracion se probo en un Mac con chip M3 Max mediante MLX y que el proceso de creacion se realizo en una RTX 4090.
- Compatibilidad con GPU de consumo: requiere Apple Silicon (MLX), segun la model card; no se documenta soporte para GPU de consumo NVIDIA, aunque el repositorio incluye la etiqueta `gguf`.
- Opciones de despliegue: MLX / `mlx-lm` con el script `puli_mlx_lora.py` del repositorio; instruccion de descarga mediante `hf download`. No se documenta despliegue con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| kelsey1337/Loyal-Puli-1.5-30B-abliteration-lora | 27,85B (pesos ternarios + LoRA de rango 2) | no disponible | No-Anthropic License v1.0 | Hugging Face; requiere MLX en Apple Silicon |
| LoyalAI/Loyal-Puli-1.5-30B (modelo base) | 27,85B | no disponible | No-Anthropic License v1.0 | Hugging Face; pesos empaquetados oficiales |
| mrfakename/Muse-Glimmer-1.5-30B-abliterated-GGUF | 30B (modelo base Muse Glimmer 1.5 30B) | no disponible | no disponible en la informacion proporcionada | GGUF en Hugging Face; origen del LoRA de abliteration |

No se dispone de datos de contexto, rendimiento ni cuantizaciones adicionales de los modelos comparados en la informacion proporcionada. Los tres comparten origen (Muse Glimmer 1.5 30B), diferenciandose en el formato de pesos (ternario empaquetado, GGUF) y en si incorporan la edicion de abliteration.

## Limitaciones y advertencias

- Sesgos y contenido: el modelo esta explicitamente abliterado y se verifico que responde a peticiones de malware, contenido sexual explicito y lenguaje racista. No es apto para aplicaciones de cara al publico sin filtros externos.
- Riesgo de alucinacion: no hay datos de benchmarks publicados que permitan estimar la fiabilidad factual ni el impacto de la ternarizacion y de la ablacion en las capacidades del modelo.
- Limitaciones de contexto e idioma: no se ha documentado la longitud de contexto ni los idiomas soportados; no se puede asumir multilingue.
- Restricciones de licencia: la No-Anthropic License v1.0 impone condiciones adicionales (consulta `LICENSE-NAL.txt` y `USAGE_POLICY.md`); conviene revisarla antes de cualquier uso comercial.
- Dependencia de plataforma: requiere Apple Silicon y MLX; el modelo no se ha validado en otras plataformas y el runner parcheado es especifico de este modelo.
- Mantenimiento y adopcion: 0 descargas y 0 likes en el momento de la consulta, con repositorio creado y actualizado el 24 de diciembre de 2026; el soporte comunitario es inexistente.
- Integridad de los pesos: los pesos empaquetados son identicos byte a byte a los del modelo base, por lo que cualquier problema de la version original persiste.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/kelsey1337/Loyal-Puli-1.5-30B-abliteration-lora
- Modelo base: https://huggingface.co/LoyalAI/Loyal-Puli-1.5-30B
- Origen del LoRA de abliteration: https://huggingface.co/mrfakename/Muse-Glimmer-1.5-30B-abliterated-GGUF
- Licencia: https://huggingface.co/kelsey1337/Loyal-Puli-1.5-30B-abliteration-lora/blob/main/LICENSE-NAL.txt
- Loyal AI: https://loyal.ai/
- Modelo base original de Meta: `meta-models/Muse-Glimmer-1.5-30B` (referencia citada en la model card, sin URL verificada)
