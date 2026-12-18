# LiamCarter/Llama-2-7B-GRASPrune-50pct-aligned-20261218

## Resumen

Llama-2-7B-GRASPrune-50pct-aligned-20261218 es un checkpoint derivado de meta-llama/Llama-2-7b-hf al que se ha aplicado una poda estructurada del 50 % mediante el metodo GRASPrune. El autor del repositorio es LiamCarter y el modelo base es el Llama 2 7B original de Meta, con licencia llama2. La reduccion efectiva de parametros alcanza el 50,1673 %, dejando 3.357.937.664 parametros en el checkpoint podado.

El checkpoint se publica como una variante "original baseline" con un objetivo de poda del 50 % y una configuracion nativa `keep_ratio=0.478`. Se distribuye en formato safetensors con una estructura por capas (layer-wise structured checkpoint), lo que exige reconstruir cada capa con las dimensiones de atencion y anchos de FFN indicados en `meta.json` antes de cargar `pruned_state_dict.safetensors`.

La relevancia de este tipo de checkpoints radica en la evaluacion de tecnicas de compresion de modelos: permiten medir la degradacion de capacidades tras eliminar la mitad de los parametros y comparar metodos de poda estructural frente al modelo base. No obstante, el repositorio no aporta informacion sobre idiomas soportados, benchmarks ni resultados de evaluacion mas alla de la referencia a una evaluacion CS5.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Llama 2), checkpoint con poda estructurada por capas |
| Parametros totales | 3.357.937.664 (reduccion del 50,1673 % respecto al base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Llama 2 7B: 4096 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | llama2 |
| Formato de pesos | safetensors (layer-wise structured checkpoint) |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura Llama 2 7B, un transformer decoder-only con atencion por cabezas y FFN con activacion SwiGLU. Sobre esa base se aplica GRASPrune, un metodo de poda estructurada que reduce dimensiones de atencion y anchos de FFN por capa, segun se desprende de la necesidad de reconstruir cada capa con las dimensiones de `meta.json`.

No se proporcionan datos sobre el proceso de entrenamiento: no hay informacion sobre tokens de entrenamiento, composicion del dataset, ni si hubo fases de RLHF, DPO o ajuste posterior a la poda. El checkpoint se identifica como "original baseline", lo que sugiere que no se ha realizado un reentrenamiento de recuperacion (recovery fine-tuning) tras la poda, aunque este extremo no se confirma en la informacion disponible.

## Capacidades

- Generacion de texto autoregresiva, heredada de la arquitectura Llama 2 7B.
- Razonamiento y generacion de codigo: capacidades esperables del modelo base, aunque no se documentan evaluaciones especificas tras la poda.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles (el modelo base Llama 2 se entrena principalmente en ingles).
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Evaluacion de tecnicas de poda: el checkpoint sirve como referencia para medir la degradacion de un Llama 2 7B al eliminar el 50 % de los parametros, comparando resultados de GRASPrune frente a otros metodos de compresion.
- Investigacion sobre eficiencia de inferencia: al reducir el numero de parametros a 3.357.937.664, permite estudiar el ahorro de memoria y latencia en despliegues con restricciones de hardware.
- Experimentos de destilacion y recuperacion: puede utilizarse como punto de partida para estudiar si un fine-tuning posterior recupera capacidades perdidas tras la poda.
- Analisis de sensibilidad por capa: la estructura layer-wise del checkpoint permite inspeccionar que dimensiones de atencion y FFN se han reducido y correlacionarlas con el rendimiento.
- Benchmarking de metodos de poda estructurada: util para comparar GRASPrune con otras tecnicas (magnitude pruning, movement pruning, etc.) bajo el mismo objetivo del 50 %.
- Docencia y formacion: ejemplo practico de como se almacena y reconstruye un checkpoint podado con dimensiones variables por capa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona una "CS5 evaluation" con marca temporal, pero no incluye valores numericos ni tareas concretas.

## Requisitos de hardware

- VRAM estimada para inferencia: con 3.357.937.664 parametros, en precision FP16 serian aproximadamente 6,7 GB de pesos; en cuantizacion de 8 bits, unos 3,4 GB; en 4 bits, unos 1,7 GB. Estas cifras son estimaciones a partir del numero de parametros, no datos publicados.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Cabe en GPU de consumo: por tamano de pesos, si, en GPUs con al menos 8 GB de VRAM en FP16 (por ejemplo, RTX 3060 Ti, RTX 3070, RTX 4060 Ti) y en GPUs con 4-6 GB en cuantizacion de 4-8 bits, siempre que el formato de checkpoint podado sea compatible con el runtime.
- Opciones de despliegue: no disponible. El checkpoint requiere un loader especifico (GRASPrune `rebuild_from_meta`) para reconstruir las capas antes de cargar los pesos, por lo que no es directamente compatible con vLLM, llama.cpp u Ollama sin conversion previa.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Llama-2-7B-GRASPrune-50pct-aligned-20261218 | 3.357.937.664 | no disponible (base: 4096) | llama2 | Hugging Face (repo publico) |
| meta-llama/Llama-2-7b-hf | 6.738.415.616 | 4096 | llama2 | Hugging Face (gated) |
| Llama-2-7B podado al 50 % por otros metodos | no disponible | no disponible | llama2 | no disponible |

No se dispone de datos de rendimiento comparativo entre este checkpoint y el modelo base ni con otras variantes podadas.

## Limitaciones y advertencias

- Alucinacion: al tratarse de un modelo podado al 50 % sin evidencia de recuperacion, es esperable un aumento de errores factuales y de coherencia respecto al Llama 2 7B original, aunque no hay mediciones publicadas.
- Sesgos: hereda los sesgos del modelo base Llama 2 7B; la poda puede amplificarlos de forma no uniforme.
- Limitaciones de contexto e idioma: no se documentan; el modelo base esta orientado principalmente al ingles y a un contexto de 4096 tokens.
- Restricciones de licencia: la licencia llama2 impone condiciones de uso comercial, requisitos de atribucion y politicas de uso aceptable; es necesario revisar `LICENSE.txt`, `Notice` y `USE_POLICY.md` del repositorio.
- Compatibilidad de despliegue: el checkpoint no es un modelo estandar de Hugging Face Transformers; requiere reconstruir las capas con `meta.json` y un loader especifico (GRASPrune `rebuild_from_meta`) antes de cargar `pruned_state_dict.safetensors`. Esto limita su uso directo con runtimes habituales.
- Repositorio sin uso comunitario: 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de validacion independiente.
- Fecha del repositorio: el nombre incluye 20261218 y las marcas temporales son de diciembre de 2026; conviene verificar la procedencia y la integridad mediante `SHA256SUMS` y `provenance.json`.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/LiamCarter/Llama-2-7B-GRASPrune-50pct-aligned-20261218
- Modelo base: https://huggingface.co/meta-llama/Llama-2-7b-hf
- Metadatos del checkpoint: `./provenance.json` (en el repositorio)
- Checksums: `./SHA256SUMS` (en el repositorio)
- Licencia: `./LICENSE.txt` (en el repositorio)
- Aviso: `./Notice` (en el repositorio)
- Politica de uso aceptable: `./USE_POLICY.md` (en el repositorio)
