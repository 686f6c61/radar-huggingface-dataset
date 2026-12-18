# Drop-by-Drop/Llama-3.1-8B-DbyD-24W-2to4-FT

## Resumen

Llama-3.1-8B-DbyD-24W-2to4-FT es un checkpoint cuantizado del modelo Llama-3.1-8B de Meta mediante el metodo Drop-by-Drop (DbyD) de cuantizacion aditiva con codebooks, desarrollado por el grupo Drop-by-Drop. Su particularidad es que un unico checkpoint puede ejecutarse a 2, 3 o 4 bits por peso, y las precisiones inferiores son prefijos de las superiores, de modo que se puede cambiar de bitwidth sin recuantizar ni recargar los pesos.

El modelo resuelve el problema de tener que mantener copias separadas del mismo modelo para distintos presupuestos de memoria: permite desplegar un solo artefacto de 5,6 GB en el Hub y ajustar la precision en tiempo de ejecucion segun la VRAM disponible o los requisitos de latencia. Esta construido sobre la arquitectura transformer de Llama 3.1 de 8B parametros (4.545.056.768 pesos segun los metadatos del Hub) con ventana de contexto nativa de 128.000 tokens en el modelo base.

Es relevante ahora porque acompana al articulo "Multi-Bitwidth Quantization for LLMs Using Additive Codebooks", aceptado en ICLR 2027 (arXiv:2606.12876), y porque la cuantizacion any-precision reduce la friccion operativa de servir modelos abiertos en hardware heterogeneo, desde GPUs de consumo hasta aceleradores de datacenter.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Llama 3.1 8B) con cuantizacion aditiva de codebooks DbyD |
| Parametros totales | 4.545.056.768 (metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128.000 tokens en el modelo base; evaluado a 4.096 tokens en la model card |
| Tipos de cuantizacion | 2, 3 y 4 bits por peso en un mismo checkpoint (any-precision, additive quantization); codigos de 8 bits, 4 codebooks aditivos, grupos de 8 pesos |
| Idiomas soportados | no disponible (heredados del modelo base Llama 3.1, sin detalle en la model card) |
| Licencia | llama3.1 (Llama 3.1 Community License) |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El checkpoint parte de meta-llama/Llama-3.1-8B, un transformer denso de 8.000 millones de parametros. Sobre el se aplica el metodo DbyD: cuatro codebooks aditivos con codigos de 8 bits y agrupacion de 8 pesos, combinados con una rotacion Block-Hadamard (bloques de 256 con signos aleatorios) para reducir valores atipicos antes de cuantizar. La calibracion se realiza sobre el conjunto de entrenamiento de WikiText-2 (1.024 secuencias de 4.096 tokens).

Tras la calibracion capa por capa, se aplica un ajuste fino con perdida KL de tipo Matryoshka a 2 y 4 bits, de modo que la representacion de menor precision queda anidada dentro de la de mayor precision. El resultado es un unico conjunto de pesos que puede operarse a 2, 3 o 4 bits seleccionando un prefijo de los codebooks, sin necesidad de recuantizar. La model card no detalla el numero de tokens de entrenamiento del modelo base ni si hubo RLHF o DPO en Llama 3.1; esa informacion corresponde a la documentacion de Meta.

## Capacidades

- Generacion de texto autoregresiva en el pipeline text-generation, heredada de Llama 3.1 8B.
- Cambio dinamico de precision en tiempo de ejecucion entre 2, 3 y 4 bits por peso mediante `model.set_bits(...)`, sin recargar los pesos.
- Carga con un bitwidth activo y otro maximo retenido en memoria (`load_dbyd(path, bits=3, max_bits=4)`), lo que permite operar a 3 bits manteniendo cargados los 4 bits.
- Compatibilidad con text-generation-inference y endpoints compatibles segun las etiquetas del Hub.
- Capacidades del modelo base Llama 3.1 (razonamiento, codigo, matematicas, tool calling y multilingue) presumiblemente conservadas, aunque la model card no las verifica de forma explicita.
- No se documentan capacidades de vision, audio ni modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- Despliegue con presupuesto de VRAM variable: en una misma GPU se puede arrancar a 4 bits para maxima calidad y bajar a 3 o 2 bits bajo presion de memoria, sin descargar ni recuantizar el checkpoint, gracias a que las precisiones inferiores son prefijos de las superiores.
- Servicio de inferencia en GPUs de consumo: el checkpoint a 2 bits ocupa aproximadamente 2 bytes por peso efectivo (unos 1,1 GB de pesos para 4.545 millones de parametros), lo que permite ejecutar Llama 3.1 8B en tarjetas de 8-12 GB junto con la cache KV.
- Evaluacion comparativa de tecnicas de cuantizacion: investigadores que quieran reproducir los resultados del articulo ICLR 2027 pueden cargar el mismo checkpoint a 2, 3 y 4 bits y medir perplejidad en WikiText-2 y C4 con un solo artefacto.
- Prototipado rapido en notebooks y entornos de investigacion: la API `load_dbyd` con `set_bits` permite alternar precisiones en la misma sesion sin reiniciar el proceso, util para estudiar el compromiso calidad-memoria.
- Generacion de texto con contexto largo: al heredar la ventana de 128.000 tokens de Llama 3.1, el modelo sirve para resumen de documentos extensos y analisis de repositorios, siempre que la VRAM soporte la cache KV (no evaluada a contextos largos en la model card).
- Integracion en pipelines de text-generation-inference: las etiquetas del Hub indican compatibilidad con TGI y endpoints, lo que facilita exponer el modelo como API interna para tareas de generacion y asistencia.

## Benchmarks y rendimiento

Perplejidad medida por el autor con contexto de 4.096 tokens (menor es mejor):

| Bits | Bits/peso medidos | WikiText-2 | C4 |
|---|---|---|---|
| FP16 (base) | 16 | 5,84 | 8,43 |
| 4 | 4,01 | 6,17 | 9,08 |
| 3 | 3,01 | 7,29 | 10,78 |
| 2 | 2,01 | 10,51 | 16,44 |

Los datos provienen de una unica ejecucion segun la model card. No se publican resultados de MMLU, HumanEval, GSM8K ni otras tareas de razonamiento o codigo en la informacion disponible; el articulo arXiv:2606.12876 contiene metricas adicionales y comparaciones con metodos del estado del arte.

## Requisitos de hardware

- VRAM estimada para pesos: unos 1,1 GB a 2 bits, 1,7 GB a 3 bits y 2,3 GB a 4 bits (4.545 millones de parametros a 2,01, 3,01 y 4,01 bits/peso respectivamente); a FP16 serian unos 9,1 GB.
- La VRAM total debe sumar la cache KV, que a contexto de 4.096 tokens es moderada pero crece linealmente hasta los 128.000 tokens del modelo base.
- GPU recomendadas: cualquier GPU con al menos 8 GB para 2-3 bits en contextos cortos; RTX 4090 (24 GB) permite 4 bits con contexto amplio; A100 y H100 son adecuadas para servir el modelo a mayor concurrencia.
- Cabe en GPU de consumo: si, en tarjetas de 8 GB o superiores a 2-3 bits con contexto moderado; a 4 bits conviene disponer de 12-16 GB o mas.
- Opciones de despliegue: transformers con el modulo `dbyd_hf` incluido en el repositorio, text-generation-inference y endpoints compatibles segun las etiquetas del Hub. No se documenta soporte de llama.cpp, Ollama ni vLLM.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.1-8B-DbyD-24W-2to4-FT | 4.545 M | 128.000 (base) | 2, 3 o 4 bits en un checkpoint | llama3.1 | Hugging Face, 0 descargas, 0 likes |
| meta-llama/Llama-3.1-8B (FP16) | 8.030 M | 128.000 | 16 bits | llama3.1 | Hugging Face, modelo base oficial |
| Cuantizaciones GPTQ/AWQ de Llama 3.1 8B | 8.030 M | 128.000 | 4 u 8 bits fijos por checkpoint | llama3.1 | Multiples repositorios en el Hub |

La ventaja diferencial frente a GPTQ o AWQ es que DbyD no requiere un checkpoint por precision: el mismo artefacto sirve a 2, 3 y 4 bits. No hay datos de benchmarks que permitan comparar calidad frente a esos metodos en la informacion disponible; el articulo asociado afirma incluir comparaciones con el estado del arte.

## Limitaciones y advertencias

- La perplejidad se degrada de forma notable a 2 bits (10,51 en WikiText-2 frente a 5,84 en FP16); 3 bits (7,29) es un compromiso intermedio y 4 bits (6,17) queda cerca del base.
- Los resultados publicados provienen de una unica ejecucion y solo cubren perplejidad a contexto de 4.096 tokens; no hay evaluaciones de tareas downstream ni de contexto largo.
- Riesgo de alucinacion y sesgos heredados de Llama 3.1 8B; la cuantizacion puede amplificarlos a baja precision.
- La licencia Llama 3.1 Community License impone restricciones de uso comercial y obligaciones de atribucion; los pesos han sido modificados por cuantizacion, lo que debe reflejarse al redistribuirlos.
- El repositorio tiene 0 descargas y 0 likes, y la carga requiere insertar el directorio descargado en `sys.path` para importar `dbyd_hf`; no es un flujo estandar de transformers sin codigo adicional.
- No se documenta soporte para llama.cpp u Ollama, lo que limita el despliegue en entornos sin CUDA o con runtimes ligeros.
- Los idiomas soportados no estan detallados en la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Drop-by-Drop/Llama-3.1-8B-DbyD-24W-2to4-FT
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B
- Articulo (arXiv): https://arxiv.org/abs/2606.12876
- Repositorio de codigo: no disponible
