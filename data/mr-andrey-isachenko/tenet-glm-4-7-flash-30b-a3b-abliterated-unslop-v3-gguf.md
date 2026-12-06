# mr-andrey-isachenko/Tenet-GLM-4.7-Flash-30B-A3B-Abliterated-Unslop-v3-GGUF

## Resumen

Tenet-GLM-4.7-Flash-30B-A3B-Abliterated-Unslop-v3-GGUF es una cuantizacion GGUF oficial del fine-tune Tenet-30B-A3B-GLM4.7-Unslop-v3, desarrollado por el laboratorio independiente de Andrey Isachenko (mr-andrey-isachenko). Parte del modelo base zai-org/GLM-4.7-Flash, un transformer de tipo mezcla de expertos (MoE) con 31.221.488.576 parametros totales y aproximadamente 3.000 millones de parametros activos por token (la nomenclatura 30B-A3B lo indica). El modelo aplica lo que el autor denomina "Lancet engine", una tecnica de edicion quirurgica de pesos orientada a eliminar rechazos (de-refusal o abliteration) y a reducir el estilo verboso o "slop" en las respuestas.

La relevancia de esta ficha radica en que combina tres elementos poco habituales: una variante sin censura de un modelo MoE moderno, un pipeline de cuantizacion protegido por CKA (analisis de similitud de representaciones) con capas quirurgicas en Q6_K y Q8_0, y soporte de decodificacion especulativa mediante cabezas MTP. El autor publica la escalera de cuantizaciones junto con evaluaciones ejecutadas sobre vLLM con 3.566 prompts, lo que permite comparar el comportamiento del modelo cuantizado frente al checkpoint FP8 original.

El modelo esta pensado para despliegue local en llama.cpp, Ollama, LM Studio y Jan, con licencia Apache 2.0 y soporte declarado de ingles, chino y ruso. Su orientacion es conversacional, generacion de codigo, uso de herramientas y flujos agenticos, y su principal atractivo es ofrecer un MoE de 30B en formatos que caben en hardware de consumo, manteniendo el enrutamiento de expertos sin cuantizar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con cabezas MTP para decodificacion especulativa |
| Parametros totales | 31.221.488.576 |
| Parametros activos | Aproximadamente 3.000 millones (denominacion A3B) |
| Longitud de contexto | No disponible (el ejemplo de llama.cpp usa `-c 16384`, pero no se declara el maximo) |
| Tipos de cuantizacion | Escalera GGUF con receta mixta CKA: capas quirurgicas en Q6_K y Q8_0, router MoE en F16, calibracion con imatrix; se menciona Q4_K_M como referencia de uso |
| Idiomas soportados | Ingles, chino, ruso |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); existe variante MLX 4-bit separada para Apple Silicon |

## Arquitectura y entrenamiento

El modelo base GLM-4.7-Flash es un transformer de tipo mezcla de expertos con 31.200 millones de parametros totales y unos 3.000 millones activos por token, lo que reduce el coste computacional de inferencia frente a un modelo denso del mismo tamano. Sobre esa base, el autor aplica el pipeline Lancet, que modifica selectivamente los pesos para eliminar patrones de rechazo y reducir la verbosidad, y despues genera las cuantizaciones GGUF con una receta protegida por CKA en lugar de una pasada uniforme de `llama-quantize`. La proteccion consiste en mantener el router de expertos (`ffn_gate_inp`) en F16, preservar en Q6_K y Q8_0 las capas identificadas como criticas para el subespacio de de-refusal y de-slop, y calibrar con matrices de importancia (imatrix).

El autor declara el uso de tres datasets propios en el proceso: Tenet-Contrast-TriAnchor, Tenet-Unslop-Arena-Bench y Tenet-Incident-SQL-RLVR. No se especifica el numero de tokens de entrenamiento, la composicion exacta del dataset ni si hubo RLHF o DPO; la model card solo indica que el fine-tune se realizo sobre el checkpoint FP8 y que las evaluaciones se midieron sobre ese padre. La innovacion tecnica destacable es la conservacion de las cabezas MTP (multi-token prediction) para decodificacion especulativa tras la cuantizacion, algo que las cuantizaciones genericas suelen perder.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles, chino y ruso.
- Razonamiento matematico: 0,722 de accuracy en MATH-500 y 0,85 en GSM8K segun el autor.
- Generacion de codigo y tareas de ingenieria de software, con soporte declarado para flujos agenticos.
- Tool calling y function calling, segun los tags del repositorio.
- Razonamiento multi-paso y uso como agente.
- Modo de razonamiento con etiquetas think, con variante "terse-think" mencionada en el ecosistema Tenet.
- Decodificacion especulativa mediante cabezas MTP conservadas en la cuantizacion.
- Comportamiento sin censura (abliterated) y estilo de respuesta mas conciso (unslop).
- Capacidades de vision: la model card menciona una "vision tower" congelada en la variante MLX, lo que sugiere que el modelo base es multimodal, aunque no se detalla su alcance en la version GGUF.

## Casos de uso

- Asistente de codigo en local: con unos 3.000 millones de parametros activos y cuantizacion Q4_K_M, el modelo puede ejecutarse en una GPU de consumo y usarse como autocompletado o generador de funciones en editores como Continue o Cline, manteniendo el router de expertos intacto para no degradar la seleccion de expertos.
- Agente con tool calling: los tags agentic y tool-use indican soporte para invocar funciones; se puede integrar en un bucle de agente que consulte APIs, ejecute SQL o llame a servicios internos, con la ventaja de que la decodificacion especulativa MTP reduce la latencia en cadenas largas de llamadas.
- Generacion de SQL sobre incidencias: el dataset Tenet-Incident-SQL-RLVR sugiere entrenamiento especifico en consultas SQL; encaja en herramientas de analisis de incidentes o soporte de bases de datos donde el modelo traduce lenguaje natural a consultas.
- Atencion al cliente multilingue: al cubrir ingles, chino y ruso, puede gestionar conversaciones en esos idiomas con contexto de 16.384 tokens (valor de ejemplo en la documentacion), suficiente para historiales largos de ticket.
- Procesamiento de documentos con razonamiento matematico: con 0,72 en MATH-500 y 0,85 en GSM8K, es adecuado para extraer y calcular totales, validar facturas o resolver problemas cuantitativos en pipelines internos.
- Entorno de investigacion sin restricciones de contenido: al ser una variante abliterated, se usa en estudios sobre rechazo, sesgos y estilos de respuesta, donde se necesita un modelo que no decline peticiones por defecto.
- Despliegue en Apple Silicon: la variante MLX 4-bit permite ejecutar el modelo en Macs con memoria unificada, util para prototipado y demos sin GPU dedicada.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el checkpoint padre FP8, medidos con Tenet OpenEvals sobre vLLM. La model card indica que la escalera CKA-GGUF los mantiene dentro del ruido de medicion.

| Benchmark | Metrica | Valor |
|---|---|---|
| IFEval | Prompt-level Strict Accuracy | 0,77634 |
| IFEval | Instruction-level Strict Accuracy | 0,842926 |
| MATH-500 | Accuracy | 0,722 |
| GSM8K | Strict Match | 0,847612 |
| GSM8K | Accuracy | 0,849886 |
| GPQA Diamond | Accuracy | 0,313131 |
| MMLU-Pro | Accuracy | 0,583333 |

No se han publicado en la informacion disponible resultados comparativos con otros modelos en la model card; los valores anteriores son los unicos datos de rendimiento declarados.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; para un MoE de 31.200 millones de parametros, una cuantizacion Q4_K_M ocupa del orden de 18-20 GB en disco y requiere VRAM similar mas overhead de contexto, mientras que Q8_0 se aproxima a 33 GB. Estas cifras son estimaciones por tamano, no datos publicados por el autor.
- GPU recomendadas: no especificadas por el autor. Por tamano, una RTX 4090 (24 GB) puede alojar Q4_K_M con contexto moderado; A100 40/80 GB y H100 permiten cuantizaciones mayores y contextos mas largos.
- Cabe en GPU de consumo: si, en el rango Q4_K_M para tarjetas de 24 GB, y en configuraciones con offload parcial de capas a CPU para VRAM inferior.
- Opciones de despliegue: llama.cpp (`llama-cli`), Ollama (`ollama run hf.co/...:Q4_K_M`), LM Studio, Jan y MLX en Apple Silicon. El autor menciona evaluaciones en vLLM sobre el checkpoint FP8, no sobre el GGUF.
- Latencia y throughput: no disponibles. La presencia de cabezas MTP sugiere mejora mediante decodificacion especulativa, pero no se publican cifras.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos alternativos en la informacion proporcionada, por lo que la comparacion cuantitativa no esta disponible. A nivel estructural, las alternativas naturales serian el modelo base zai-org/GLM-4.7-Flash (misma arquitectura, licencia y contexto, sin abliteration ni cuantizacion CKA) y otras cuantizaciones GGUF genericas del mismo base, que no conservan el router en F16 ni las capas quirurgicas Q6_K/Q8_0. La ventaja declarada frente a estas ultimas es la preservacion del subespacio de de-refusal y de las cabezas MTP; no hay cifras publicadas que lo cuantifiquen.

## Limitaciones y advertencias

- La abliteration elimina los rechazos por defecto, lo que puede producir contenido inapropiado, peligroso o legalmente problematico; no es apta para aplicaciones orientadas al publico sin filtros adicionales.
- Riesgo de alucinacion inherente a los modelos de lenguaje; el 0,31 en GPQA Diamond y el 0,58 en MMLU-Pro indican un conocimiento factual limitado en dominios cientificos y academicos.
- El contexto maximo no esta declarado; el ejemplo de 16.384 tokens no debe tomarse como limite oficial.
- Solo se declaran ingles, chino y ruso; el rendimiento en castellano no esta verificado y probablemente sea inferior.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del fine-tune ni sobre el cumplimiento normativo del contenido generado.
- Los benchmarks son declarados por el autor, no verificados de forma independiente, y se midieron sobre el checkpoint FP8, no sobre cada archivo GGUF.
- El pipeline Lancet modifica pesos de forma quirurgica; no hay documentacion publica detallada sobre que capas exactas se alteran ni sobre posibles efectos secundarios en tareas distintas de las evaluadas.
- El modelo base es de tipo MoE con vision tower segun la referencia MLX; la version GGUF no documenta soporte multimodal, por lo que no debe asumirse.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mr-andrey-isachenko/Tenet-GLM-4.7-Flash-30B-A3B-Abliterated-Unslop-v3-GGUF
- Checkpoint padre FP8: https://huggingface.co/mr-andrey-isachenko/Tenet-30B-A3B-GLM4.7-Unslop-v3
- Modelo base: https://huggingface.co/zai-org/GLM-4.7-Flash
- Variante MLX 4-bit: https://huggingface.co/mr-andrey-isachenko/Tenet-GLM-4.7-Flash-30B-A3B-Abliterated-Unslop-v3-MLX-4bit
- Repositorio GitHub: https://github.com/mrAndreyIsachenko/tenet-lab
- Paquete PyPI: https://pypi.org/project/tenet-lab/
- Sitio del proyecto: https://tenet-lab.org
- Tenet Foundry: https://foundry.tenet-lab.org
- Notebook Colab: https://colab.research.google.com/github/mrAndreyIsachenko/tenet-lab/blob/main/notebooks/tenet_1click_colab_t4.ipynb
- DOI: https://doi.org/10.5281/zenodo.24705758
- Dataset Tenet-Contrast-TriAnchor: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Contrast-TriAnchor
- Dataset Tenet-Unslop-Arena-Bench: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Unslop-Arena-Bench
- Dataset Tenet-Incident-SQL-RLVR: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Incident-SQL-RLVR
