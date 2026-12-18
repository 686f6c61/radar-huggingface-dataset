# Drop-by-Drop/gemma-2b-DbyD-234W-2to4-FT

## Resumen

gemma-2b-DbyD-234W-2to4-FT es un checkpoint cuantizado del modelo base google/gemma-2b (1.517.526.016 parametros) desarrollado por Drop-by-Drop mediante su metodo de cuantizacion aditiva "Drop-by-Drop" (DbyD). Su caracteristica principal es la cuantizacion "any-precision": un unico fichero de pesos permite ejecutar el modelo a 2, 3 o 4 bits por peso, ya que las precisiones bajas son prefijos de las altas y se puede conmutar entre ellas sin recuantizar ni recargar el modelo en memoria.

El checkpoint se ha calibrado sobre WikiText-2 y ajustado con fine-tuning KL tipo Matryoshka para 2, 3 y 4 bits, con el objetivo de reducir la degradacion de perplejidad a baja precision. Es relevante porque permite desplegar el mismo artefacto en distintos regimenes de memoria (por ejemplo, 2 bits en GPUs de consumo o 4 bits en servidores) sin mantener varias copias del modelo, algo util en entornos con restricciones de VRAM.

El modelo conserva la arquitectura, el tokenizador y la licencia Gemma del modelo base, y se distribuye en formato safetensors con codigo de carga propio (`dbyd_hf`) compatible con transformers y text-generation-inference.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de google/gemma-2b), con cuantizacion aditiva DbyD |
| Parametros totales | 1.517.526.016 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 tokens (contexto de evaluacion; no se indica si el modelo soporta mas) |
| Tipos de cuantizacion | 2, 3 y 4 bits por peso (any-precision, conmutables en tiempo de ejecucion); 4 codebooks aditivos de 8 bits, grupos de 8 pesos; rotacion Block-Hadamard (bloque 256, signos aleatorios) |
| Idiomas soportados | no disponible (heredados de gemma-2b; la model card no los detalla) |
| Licencia | Gemma Terms of Use (`ai.google.dev/gemma/terms`) |
| Formato de pesos | safetensors (repo de 2.1 GB) |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-2b, un transformer decoder-only de 1.5 mil millones de parametros. Sobre esa base, Drop-by-Drop aplica una cuantizacion aditiva con cuatro codebooks de 8 bits en grupos de 8 pesos y una rotacion Block-Hadamard (bloque 256 con signos aleatorios) para reducir el impacto de los valores atipicos. La calibracion se realizo sobre el conjunto de entrenamiento de WikiText-2 (1024 secuencias de 4096 tokens).

Tras la calibracion capa a capa, se aplico un fine-tuning KL tipo Matryoshka de forma conjunta para 2, 3 y 4 bits. Esta tecnica es la que permite que las representaciones de menor precision sean prefijos de las de mayor precision, de modo que el modelo pueda operar a 2, 3 o 4 bits con el mismo checkpoint y conmutar entre modos sin recuantizar. No se especifica en la informacion disponible si hubo entrenamiento adicional con RLHF o DPO; el fine-tuning descrito es exclusivamente de cuantizacion.

## Capacidades

- Generacion de texto autoregresiva en el estilo del modelo base gemma-2b.
- Razonamiento y respuesta a preguntas de proposito general, con la calidad degradada segun la precision elegida (2, 3 o 4 bits).
- Generacion de codigo y matematicas basicas, heredadas del modelo base (sin datos especificos de evaluacion en la model card).
- Conmutacion dinamica de precision en tiempo de ejecucion (`set_bits`) sin recargar pesos.
- Compatibilidad con text-generation-inference y endpoints compatibles, segun los tags del repo.
- No se documenta soporte explicito de tool calling, function calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Despliegue en GPUs de consumo: al poder ejecutarse a 2 o 3 bits, el checkpoint reduce la huella de memoria frente a FP16 y permite servir gemma-2b en tarjetas con poca VRAM sin mantener versiones separadas del modelo.
- Servidores con presupuesto de memoria variable: un mismo artefacto puede arrancar a 4 bits en produccion y degradarse a 2 o 3 bits bajo presion de memoria o para aumentar el batch, conmutando con `set_bits` sin recargar.
- Prototipado e investigacion en cuantizacion: el repo incluye el modulo `dbyd_hf` y la configuracion de codebooks, util para reproducir y comparar metodos de cuantizacion any-precision frente a GPTQ, AWQ o bitsandbytes.
- Evaluacion de compromiso calidad/memoria: las curvas de perplejidad publicadas (FP16, 4, 3 y 2 bits) permiten decidir la precision optima para una aplicacion concreta antes de desplegar.
- Generacion de texto en entornos con limites estrictos de almacenamiento: el repo ocupa 2.1 GB y contiene todas las precisiones, evitando almacenar checkpoints duplicados por bit-width.
- Integracion en pipelines de transformers y TGI: al ser compatible con la libreria transformers y con text-generation-inference, puede conectarse a endpoints existentes de generacion de texto.
- Fine-tuning posterior o destilacion sobre el modelo cuantizado: el checkpoint puede servir como punto de partida para experimentos de adaptacion a baja precision.

## Benchmarks y rendimiento

Perplejidad publicada en la model card (contexto 4096, valores menores son mejores; una unica ejecucion):

| Bits | Bits/peso medidos | WikiText-2 | C4 |
|---|---|---|---|
| FP16 (base) | 16 | 8.34 | 11.57 |
| 4 | 4.01 | 8.79 | 12.40 |
| 3 | 3.01 | 10.15 | 14.30 |
| 2 | 2.01 | 18.35 | 25.78 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0.4 GB de pesos a 2 bits, 0.6 GB a 3 bits y 0.8 GB a 4 bits, mas overhead de activaciones, KV cache y runtime (orientativamente 1-2 GB adicionales para contexto 4096 y batches pequenos). El repo completo ocupa 2.1 GB en disco.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM libre para inferencia a baja precision; para 4 bits con contexto completo se recomienda al menos 4-6 GB. GPUs de servidor como A100 o H100 son sobredimensionadas para este tamano, aunque validas para servir muchos batches.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060, RTX 4060, RTX 4070 o superiores, y potencialmente en GPUs integradas con suficiente memoria compartida a 2 bits.
- Opciones de despliegue: transformers con el modulo `dbyd_hf` incluido en el repo, y text-generation-inference / endpoints compatibles segun los tags. No se indica soporte de llama.cpp, Ollama ni vLLM en la informacion disponible.
- Latencia y throughput: no disponibles. La conmutacion de precision (`set_bits`) es instantanea segun la model card, pero no se publican cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision | Licencia | Notas |
|---|---|---|---|---|---|
| gemma-2b-DbyD-234W-2to4-FT | 1.517.526.016 | 4096 (evaluacion) | 2/3/4 bits conmutables | Gemma Terms of Use | Cuantizacion any-precision con codebooks aditivos |
| google/gemma-2b (FP16) | 2.5B aprox. (base) | 8192 (segun modelo base, no confirmado aqui) | 16 bits | Gemma Terms of Use | Modelo base sin cuantizar; mayor memoria |
| Cuantizaciones GPTQ/AWQ de gemma-2b | 2.5B aprox. | variable | 4 bits fijos | Gemma Terms of Use | Requieren un checkpoint por precision; no conmutables en caliente |

No se dispone de datos comparativos de rendimiento frente a estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- La perplejidad a 2 bits (18.35 en WikiText-2) es mas del doble que en FP16 (8.34), lo que indica una degradacion notable de calidad; 2 bits solo es recomendable cuando la memoria es critica.
- Los resultados publicados provienen de una unica ejecucion y no incluyen benchmarks de tareas, por lo que la evaluacion es limitada.
- No se documentan sesgos especificos; hereda los sesgos del modelo base gemma-2b, que no se detallan en la informacion disponible.
- Riesgo de alucinacion inherente a un modelo de 1.5B de parametros, acentuado a menor precision.
- La licencia Gemma Terms of Use impone restricciones de uso comercial y obligaciones de atribucion; los pesos han sido modificados por cuantizacion y siguen sujetos a esos terminos.
- El modelo requiere codigo de carga propio (`dbyd_hf`) incluido en el repo; no es un checkpoint estandar que transformers cargue sin ese modulo.
- No se especifican los idiomas soportados en la model card; deben asumirse los del modelo base.
- El repositorio tiene muy pocas descargas y likes (1 descarga, 0 likes), lo que sugiere que no ha sido ampliamente validado por la comunidad.
- La cita del paper esta sin completar (titulo, autores y venue marcados como TODO), lo que dificulta verificar el metodo.

## Enlaces

- Hugging Face: https://huggingface.co/Drop-by-Drop/gemma-2b-DbyD-234W-2to4-FT
- Modelo base: https://huggingface.co/google/gemma-2b
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
