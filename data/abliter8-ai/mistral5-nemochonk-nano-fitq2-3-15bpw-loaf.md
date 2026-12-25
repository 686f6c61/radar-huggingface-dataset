# abliter8-ai/Mistral5-Nemochonk-Nano-FITQ2-3.15bpw-loaf

## Resumen

Mistral5-Nemochonk-Nano-FITQ2-3.15bpw-loaf es un checkpoint cuantizado en formato FITQ2 a 3.15 bits por peso (bpw) del modelo Mistral5-Nemochonk-Nano-95B-A7B-Preview de Mistral, publicado por el usuario abliter8-ai. El paquete integra de forma permanente el adaptador rsLoRA BreadChonk de chleba, de modo que no requiere aplicar un adapter en tiempo de ejecución. Se distribuye como un modelo autónomo en safetensors con código personalizado para ExLlamaV3 y GPTQModel.

La arquitectura subyacente es un modelo MoE de 95 000 millones de parámetros totales con 7 000 millones activos (según la nomenclatura 95B-A7B del nombre base), pensado para inferencia eficiente en GPUs de consumo o servidores de gama media mediante cuantización agresiva. El paquete ocupa 43.7 GB en disco y los shards suman 40.559 GiB, con 32 proyecciones de atención y 56 proyecciones de expertos compartidos en BF16 (88 en total) y 30 133 proyecciones cuantizadas en FITQ2.

Es relevante ahora porque demuestra una técnica de cuantización de precisión mixta que preserva la fidelidad numérica de un subconjunto crítico de pesos mientras comprime el resto a 3.15 bpw, además de incluir los pesos del draft model S125 para decodificación especulativa y la torre de visión. No obstante, el modelo se publica con descargas y likes en cero, sin licencia ni idiomas declarados, y requiere un entorno de Ejecución muy específico.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (nomenclatura 95B-A7B del modelo base); cuantización FITQ2 con proyecciones BF16 selectas |
| Parámetros totales | 95B (según nombre del modelo base; recuento sin verificar) |
| Parámetros activos | 7B (según nomenclatura A7B; recuento sin verificar) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | FITQ2 3.15 bpw; 88 proyecciones en BF16; 30 133 proyecciones en FITQ2 |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors (ExLlama V3 / GPTQModel, código personalizado) |

## Arquitectura y entrenamiento

El modelo parte de la familia NemoChonk-Nano-95B-A7B-Preview de Mistral, una arquitectura MoE con 95 000 millones de parámetros totales y 7 000 millones activos por token. Sobre esa base se aplica el adaptador rsLoRA BreadChonk de chleba, publicado a escala completa; el paquete resultante integra ese adaptador ya fusionado, y el autor advierte explícitamente de que no debe aplicarse una segunda vez.

La innovación técnica del checkpoint es la mezcla de precisiones en la cuantización FITQ2. El autor mantiene 32 proyecciones de atención y 56 proyecciones de expertos compartidos en BF16 (coincidentes bit a bit con los pesos fusionados publicados por el autor original), mientras que las 30 133 proyecciones restantes conservan la codificación FITQ2 del modelo padre a 3.15 bpw. La calibración se realizó con los pesos originales de NemoChonk y no con el adaptador ya fusionado. El paquete incluye además los pesos calibrados del draft model declarado como S125 para decodificación especulativa y la torre de visión del modelo base.

## Capacidades

- Generación de texto autoregresiva, con indicación explícita del autor de que las comprobaciones publicadas cubren únicamente generación de texto.
- Razonamiento y procesamiento de lenguaje natural en tareas abiertas, según el modelo base NemoChonk-Nano.
- Decodificación especulativa: incluye los pesos del draft S125 calibrados, si bien el autor advierte de que no publica mediciones de throughput especulativo.
- Capacidades de visión: el paquete incorpora la torre de visión del modelo base, pero el autor indica que sus pruebas no miden la precisión en visión.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles (los idiomas no están declarados).
- Modo de pensamiento o capacidades de audio: no disponible.

## Casos de uso

- Inferencia local de un MoE de 95B en servidores pequeños: gracias a la cuantización a 3.15 bpw y a los 7B parámetros activos, el modelo puede ejecutarse en dos o cuatro GPUs de gama media en lugar de requerir un nodo interconectado de GPUs de gama alta, reduciendo el coste de una experimentación sobre un modelo de razonamiento de gran escala.
- Evaluación de técnicas de cuantización de precisión mixta: investigadores que estudien el efecto de mantener proyecciones críticas en BF16 frente a cuantizar todo el modelo pueden usar este checkpoint como punto de comparación medible con su referencia fusionada.
- Reproducción de pipelines de decodificación especulativa: el paquete incluye draft weights S125, lo que permite montar un flujo de spec decoding con ExLlama V3 y caracterizar el throughput real frente a generación estándar.
- Experimentos de fusión de adaptadores LoRA: al estar el rsLoRA BreadChonk integrado, el checkpoint sirve como caso de estudio de fusión permanente y publicación autónoma sin adapter en runtime.
- Generación de texto en entornos con memoria limitada: para tareas de continuaciones, resúmenes o reescritura en batch, la ventana de contexto y el throughput dependerán del calibrado del entorno ExLlama V3, pero el tamaño reducido permite desplegar variantes sin perder la arquitectura MoE.
- Investigación sobre degradación por cuantización: las métricas publicadas (perplejidad 1.60591 frente a 1.56879 de referencia y KL media de 0.003637 nats) permiten usar el checkpoint en estudios sobre alucinación, sensibilidad numérica y recuperación de tareas en modelos comprimidos.
- Integración en pipelines de visión-lenguaje en fase experimental: la torre de visión se incluye y puede activarse para experimentos, aunque el autor no ofrece validaciones específicas de precisión en imagen.

## Benchmarks y rendimiento

| Métrica | Valor |
|---|---|
| Perplejidad en 37 137 tokens held-out (27 trazas públicas, referencia fusionada) | 1.56879 |
| Perplejidad en los mismos tokens (este checkpoint) | 1.60591 |
| KL media (nats) | 0.003637 |
| Comprobaciones greedy cortas | 4 de 4 superadas |
| Medición de precisión en visión, recuperación de tareas y throughput especulativo | No disponible; el autor indica que no se miden |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el autor no publica una cifra; los shards suman 40.559 GiB, de los que 88 proyecciones en BF16 representan 1.094 GiB, y el tamaño del repositorio es de 43.7 GB. La carga de referencia utiliza cuatro GPUs en la prueba de humo.
- GPUs recomendadas: no disponibles de forma explícita; el loader de referencia exige CUDA y la prueba de humo usa cuatro GPUs, sin que se indiquen modelos concretos.
- ¿Cabe en GPU de consumo? No disponible; el autor no confirma que quepa en RTX 4090 ni en otras tarjetas consumer.
- Opciones de despliegue: ExLlama V3 (commit `4a6d9e2255f475bad2dee41a3e07c7e6783f3733`) junto con GPTQModel de tpurtell (commit `6370734015e59803378b6cbbda566aac8a7694af`), con `EXL3_DIR` y `GPTQ_DIR` apuntando a checkouts aislados. Los scripts `patch_exllamav3_fitq2.py` y `side_smoke.py` forman parte del paquete. Soporte en llama.cpp, Ollama o TGI: no indicado en la información disponible.
- Latencia y throughput: no disponible; el autor indica explícitamente que no se mide throughput especulativo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mistral5-Nemochonk-Nano-FITQ2-3.15bpw-loaf (este) | 95B totales / 7B activos (recuento no verificado) | No disponible | Perplejidad 1.60591 en 37 137 tokens | No disponible | Pública en Hugging Face, 0 descargas |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95B / 7B | No disponible | No disponible | No disponible | Base del modelo |
| chleba/breadchonk-nano-95b (referencia fusionada) | 95B / 7B | No disponible | Perplejidad 1.56879 en los mismos tokens | No disponible | Referencia del autor del adaptador |
| chleba/breadchonk-nano-95b-lora (adaptador rsLoRA) | Adaptador sobre 95B / 7B | No disponible | No disponible | No disponible | Adaptador separado |

## Limitaciones y advertencias

- El recuento de parámetros (95B y 7B activos) proviene de la nomenclatura del modelo base y el autor del repositorio no lo ha verificado; no debe usarse para inferir tamaño en VRAM.
- La licencia no está declarada, por lo que no se puede confirmar el uso comercial ni las condiciones de redistribución; conviene consultar la licencia del modelo base de Mistral antes de usarlo en producción.
- Los idiomas soportados no están declarados, y las métricas publicadas no evalúan rendimiento multilingüe.
- La longitud de contexto no se indica en la ficha, por lo que no se recomienda su uso en tareas que requieran ventanas largas sin validación previa.
- El autor advierte de que las comprobaciones solo cubren generación de texto: no hay mediciones de precisión en visión, de recuperación de tareas ni de throughput especulativo.
- El adaptador BreadChonk ya está integrado; aplicarlo una segunda vez es un error explícito documentado por el autor.
- La cuantización a 3.15 bpw introduce una degradación medible frente a la referencia (delta de perplejidad de 0,03712 y KL media de 0.003637 nats), lo que puede afectar tareas sensibles a la precisión numérica.
- El despliegue exige versiones muy concretas de ExLlama V3 y GPTQModel, y la prueba de humo necesita cuatro GPUs; la instalación es sensible a las dependencias y a los commits fijados.
- El checkpoint no supera la verificación de calidad por tamaño de pesos y no ha recibido descargas ni valoraciones; su fiabilidad en producción no está contrastada por terceros.

## Enlaces

- Hugging Face: https://huggingface.co/abliter8-ai/Mistral5-Nemochonk-Nano-FITQ2-3.15bpw-loaf
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Adaptador rsLoRA BreadChonk: https://huggingface.co/chleba/breadchonk-nano-95b-lora
- Pesos fusionados de referencia del autor del adaptador: https://huggingface.co/chleba/breadchonk-nano-95b/tree/cbb3b1096cc6c38c001ce8eb73efbb6304deea10
