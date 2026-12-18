# LiamCarter/Llama-3-8B-BlockPruner-50pct-aligned-20261218

## Resumen

Llama-3-8B-BlockPruner-50pct-aligned-20261218 es un checkpoint derivado de meta-llama/Meta-Llama-3-8B al que se ha aplicado una poda estructurada mediante el metodo BlockPruner con un objetivo del 50 %. El autor del repositorio es LiamCarter y el resultado es un decodificador enmascarado (masked decoder) con 3.936.456.704 parametros restantes, lo que supone una reduccion del 50,9797 % respecto al modelo original de 8B.

El checkpoint se distribuye en safetensors fragmentados y no es directamente cargable como un Llama-3 estandar: requiere aplicar la lista `del_block_list` de `blockpruner_config.json` sobre las ramas de atencion y MLP y sus normas asociadas, reconstruir el decodificador enmascarado y omitir cada rama eliminada en el camino residual. Esta orientado a experimentacion en investigacion sobre poda estructurada de LLM, no a despliegue directo en produccion.

La relevancia actual es metodologica: sirve como referencia reproducible para comparar tecnicas de pruning estructurado por bloques frente a destilacion o cuantizacion sobre una arquitectura Llama-3 conocida, con trazabilidad de timestamps y checksums.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only derivado de Llama-3-8B, con decodificador enmascarado tras poda estructurada por bloques |
| Parametros totales | 3.936.456.704 (reduccion del 50,9797 % frente al modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Llama-3-8B, no confirmada en la model card) |
| Tipos de cuantizacion | no disponible (solo se publican pesos en safetensors; no hay GGUF ni cuantizaciones oficiales) |
| Idiomas soportados | no disponible |
| Licencia | llama3 (Llama 3 Community License) |
| Formato de pesos | safetensors fragmentados (sharded safetensors) con decodificador enmascarado |

## Arquitectura y entrenamiento

El modelo parte de Meta-Llama-3-8B, un transformer decoder-only con atencion causal y bloques compuestos por ramas de atencion y MLP con normalizacion asociada. Sobre esa base se aplica BlockPruner, una tecnica de poda estructurada que elimina bloques completos (ramas de atencion y MLP junto con sus normas) segun una lista de bloques a borrar (`del_block_list`) definida en `blockpruner_config.json`. La variante publicada corresponde al "original baseline" con ajuste nativo `del_block_num=40` y objetivo del 50 %.

No se ha realizado un reentrenamiento posterior a la poda segun la informacion disponible; el checkpoint se describe como decodificador enmascarado, lo que implica que las ramas eliminadas se omiten del camino residual en lugar de reemplazarse por otra operacion. No hay datos en la model card sobre tokens de entrenamiento adicionales, composicion del dataset, RLHF/DPO ni innovaciones como decodificacion especulativa o atencion lineal. La informacion de trazabilidad incluye timestamps de guardado de pesos y de evaluacion CS5 en zona horaria UTC+08:00, ademas de checksums SHA256.

## Capacidades

- Generacion de texto autoregresiva heredada del modelo base Llama-3-8B, sujeta a la degradacion introducida por la poda del 50 %.
- Razonamiento, codigo y matematicas: capacidades potenciales heredadas de Llama-3-8B, pero sin evaluacion publicada en la informacion disponible.
- Soporte de tool calling / function calling: no disponible en la model card; dependeria de la plantilla de chat y del ajuste posterior, no confirmado.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles; la model card no declara idiomas.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Investigacion en poda estructurada de LLM: el checkpoint permite reproducir y comparar el efecto de BlockPruner al 50 % sobre Llama-3-8B frente a otras tecnicas de compresion, usando `blockpruner_config.json` y los checksums como referencia reproducible.
- Estudio de degradacion por bloques eliminados: al conocer `del_block_list` y `del_block_num=40`, se pueden analizar que capas o ramas contribuyen mas a tareas concretas y disenar estrategias de poda mas selectivas.
- Baseline para metodos de recuperacion tras poda: sirve como punto de partida para experimentos de fine-tuning o distillation que intenten recuperar calidad tras la eliminacion de bloques.
- Evaluacion comparativa en benchmarks de sentido comun (CS5): la model card menciona resultados CS5 guardados, lo que permite usar el checkpoint como referencia en evaluaciones de conocimiento comun.
- Prototipado de inferencia de menor huella: con 3,93B parametros en safetensors, es util para probar pipelines de carga personalizada que reconstruyan el decodificador enmascarado antes de servir el modelo.
- Analisis de eficiencia energetica y de memoria: permite medir el ahorro real de VRAM y latencia al reducir un 50,98 % los parametros, siempre que se implemente correctamente la omision de ramas en el camino residual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona que existen resultados CS5 guardados con timestamp, pero no incluye las cifras.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa, un modelo de 3,93B parametros en fp16 requiere aproximadamente 7,9 GB solo de pesos, mas overhead de activaciones y KV cache; en int8 rondaria 4 GB y en int4 unos 2 GB, pero estas cifras no estan confirmadas en la informacion proporcionada.
- GPU recomendadas: no disponibles en la model card. Por tamano, cabria en GPUs consumer de 12-16 GB en fp16 y en GPUs de 8 GB con cuantizacion, siempre que se implemente la carga personalizada del decodificador enmascarado.
- Cabe en consumer GPU: previsiblemente si, pero no confirmado; la carga requiere reconstruir el decodificador enmascarado, lo que puede no estar soportado por runtimes estandar.
- Opciones de despliegue: no disponibles. No se publican pesos GGUF ni integraciones con vLLM, llama.cpp, Ollama o TGI; el formato safetensors enmascarado exige codigo de carga especifico.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LiamCarter/Llama-3-8B-BlockPruner-50pct-aligned-20261218 | 3,94B (poda 50,98 %) | no disponible | sin benchmarks publicados | llama3 | safetensors enmascarado, carga personalizada |
| meta-llama/Meta-Llama-3-8B | 8,03B | 8K (segun model card original) | benchmarks publicados por Meta | llama3 | safetensors estandar, amplio soporte |
| Llama-3.2-3B | 3,21B | 128K (segun model card original) | benchmarks publicados por Meta | llama3 | safetensors estandar, amplio soporte |
| Mistral-7B-v0.3 | 7,25B | 32K | benchmarks publicados | Apache 2.0 | safetensors estandar, amplio soporte |

La comparativa con Llama-3.2-3B es la mas directa por tamano, pero conviene senalar que este checkpoint no ha sido reentrenado tras la poda y carece de soporte de runtime estandar, a diferencia de los modelos oficiales.

## Limitaciones y advertencias

- La poda del 50,98 % sin reentrenamiento posterior implica una degradacion esperable de calidad frente al modelo base; no hay evaluaciones publicadas que cuantifiquen esa perdida.
- El checkpoint no es directamente cargable con librerias estandar: requiere aplicar `del_block_list`, reconstruir el decodificador enmascarado y omitir ramas en el camino residual. Un error en este proceso produce salidas incorrectas.
- No se declaran idiomas soportados ni pipeline en los metadatos del Hub.
- No hay cuantizaciones oficiales (GGUF, AWQ, GPTQ) ni integracion con servidores de inferencia habituales.
- Riesgo de alucinacion y sesgos: heredados del modelo base Llama-3-8B, no evaluados en esta variante.
- Restricciones de licencia: la licencia llama3 (Llama 3 Community License) impone condiciones de uso comercial, atribucion y politicas de uso aceptable; deben revisarse `LICENSE`, `Notice` y `USE_POLICY.md` antes de cualquier despliegue.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion comunitaria.
- Los timestamps y el nombre del repositorio (20261218) sugieren un lote de evaluacion concreto; no hay garantia de mantenimiento futuro.

## Enlaces

- Hugging Face: https://huggingface.co/LiamCarter/Llama-3-8B-BlockPruner-50pct-aligned-20261218
- Modelo base: https://huggingface.co/meta-llama/Meta-Llama-3-8B
- Metadatos del checkpoint: `./provenance.json` en el repositorio
- Checksums: `./SHA256SUMS` en el repositorio
- Licencia: `./LICENSE` en el repositorio
- Aviso legal: `./Notice` en el repositorio
- Politica de uso aceptable: `./USE_POLICY.md` en el repositorio
- Configuracion de poda: `blockpruner_config.json` en el repositorio
