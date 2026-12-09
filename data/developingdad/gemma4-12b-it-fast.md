# DevelopingDad/Gemma4-12B-it-Fast

## Resumen

Gemma4-12B-it-Fast es un checkpoint cuantificado de pesos mixto NVFP4/FP8 derivado de `DevelopingDad/gemma-4-12b-it-trial62`, que a su vez procede de la familia `google/gemma-4-12B-it` de Google DeepMind. Lo publica el usuario DevelopingDad y su proposito es ofrecer una variante de bajo coste de memoria para servir el modelo en hardware modesto, en concreto una NVIDIA DGX Spark GB10, mediante una receta opcional fijada para vLLM. No es un modelo nuevo ni reentrenado: es una conversion de cuantizacion con licencia Apache 2.0.

La arquitectura subyacente es un transformer multimodal de 48 capas de lenguaje con atencion heterogenea (40 capas deslizantes con ocho cabezas KV y ocho capas completas con una cabeza KV), proyecciones de medios en BF16 y 11.959.730.224 parametros BF16 originales almacenados. El recuento automatico del Hub muestra 7.712.997.520 parametros por el empaquetado U8 de los pesos NVFP4, que puede infracontar los parametros logicos. El checkpoint ocupa 9,3 GB en `model.safetensors` y el repo completo 18,6 GB.

Es relevante ahora porque demuestra un patron de despliegue de precision mixta (W4A16 en MLP, W8A16 en atencion) con decodificacion especulativa MTP8 y cache KV FP8 calibrada, todo con la etiqueta explicita de experimental. La model card advierte de que la calificacion de calidad y produccion esta incompleta y de que la aritmetica, la fidelidad factual, el seguimiento de instrucciones y el formato estructurado pueden fallar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), tag `gemma4_unified`, 48 capas de lenguaje, atencion heterogenea (40 deslizantes, 8 completas) |
| Parametros totales | 11.959.730.224 elementos BF16 originales; el contador del Hub reporta 7.712.997.520 por el empaquetado U8 |
| Parametros activos | no disponible (no se documenta como MoE) |
| Longitud de contexto | 262.144 posiciones en la configuracion nativa, no probadas; la receta opcional fija 65.536 tokens de prompt mas salida |
| Tipos de cuantizacion | Pesos MLP NVFP4 (grupos de 16, calibracion MSE con importancia); pesos de atencion FP8 por canal; activaciones sin cuantizar (W4A16 MLP / W8A16 atencion); embedding y cabeza de salida en BF16 atados originales; cache KV FP8 escalar calibrada en la receta |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (con enlace a la licencia de Gemma 4 de Google) |
| Formato de pesos | safetensors (`model.safetensors`, 9.304.948.400 bytes), compatible con compressed-tensors y vLLM |

## Arquitectura y entrenamiento

El modelo es un transformer multimodal con 48 capas de lenguaje y atencion heterogenea: 40 capas deslizantes con ocho cabezas KV y ocho capas completas con una sola cabeza KV, lo que reduce el coste de cache KV en la mayoria de capas. Conserva las proyecciones de medios originales en BF16 y el tokenizador, procesador y plantilla de chat nativos. El checkpoint contiene 1.245 tensores retenidos con 9.304.785.760 bytes de datos de tensores.

No hubo reentrenamiento, nueva alineacion, fusion de pesos ni cuantizacion adicional en la actualizacion de octubre de 2026: los 1.245 tensores retenidos son identicos byte a byte a la exportacion del 8 de octubre y solo se eliminaron 144 tensores de escala de activacion MLP sin uso. La calibracion original uso 128 filas de entrenamiento de C4 en ingles, semilla 91027, maximo de 1.024 tokens y buffer de barajado de 512 filas, excluyendo prompts y respuestas de evaluacion. El metodo de modificacion del Trial62 de origen no esta documentado en su repositorio y no se infiere aqui.

La innovacion practica esta en la receta de servicio: decodificacion especulativa MTP8 con cuerpo borrador FP8 por tensor y cabeza borrador FP8 opcional aislada, cache KV FP8 de 60 GiB, ocho slots de secuencia, 4.096 tokens por lote, prefill troceado y prefix caching. La plantilla de formato nativo incluye compatibilidad de espacios en blanco del bloque de sistema y el modo de razonamiento esta desactivado salvo peticion explicita mediante etiquetas think.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla de chat nativa.
- Entrada image-text-to-text: procesa imagenes junto con texto segun el pipeline declarado.
- Razonamiento opcional mediante etiquetas think, activable con `chat_template_kwargs.enable_thinking=true` y presupuesto `thinking_token_budget`.
- Parsers nativos de razonamiento y de tool calling en la receta de vLLM.
- Servicio compatible con la API de OpenAI a traves de vLLM.
- Decodificacion especulativa MTP8 para reducir latencia por token.
- Prefix caching para reutilizar prefijos repetidos exactos.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Servicio local en una DGX Spark GB10: el checkpoint y la receta fijada estan pensados para un unico nodo ARM64 con GPU GB10, con 65.536 tokens de ventana y ocho slots, adecuado para prototipos y demos internas.
- Asistente conversacional con imagenes: al ser image-text-to-text, permite responder preguntas sobre capturas, diagramas o documentos escaneados en un chat multi-turno.
- Razonamiento con presupuesto controlado: el `thinking_token_budget` de la API de vLLM permite limitar el coste de las cadenas de razonamiento en tareas de analisis.
- Agentes con tool calling: los parsers nativos de herramientas permiten integrar el modelo en flujos de agente que invocan funciones externas, aunque la model card advierte de fallos de formato estructurado.
- Evaluacion de tecnicas de cuantizacion: sirve como banco de pruebas reproducible de W4A16/W8A16 con NVFP4 y FP8 por canal frente al BF16 de origen.
- Investigacion sobre decodificacion especulativa: la receta MTP8 con borrador FP8 permite medir ganancias de throughput y aceptacion de tokens en un GB10.
- Procesamiento por lotes con prefijos repetidos: el prefix caching y los ocho slots facilitan cargas con instrucciones de sistema compartidas, desactivando la cache para comparaciones en frio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta verificacion de integridad de tensores (`tensor-integrity.json`), que establece identidad del checkpoint, no equivalencia de comportamiento con la fuente BF16.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint pesa 9,3 GB en safetensors; la receta opcional reserva ademas 60 GiB de cache KV FP8, por lo que requiere memoria unificada sustancial mas alla de los pesos y el runtime.
- GPU recomendadas: NVIDIA DGX Spark GB10 (ARM64) es el objetivo probado; no se documentan otras GPU.
- Cabe en GPU de consumo: no disponible; no se confirma soporte en RTX 4090 u otras consumer.
- Opciones de despliegue: vLLM 0.31.0 con imagen fijada `vllm/vllm-openai@sha256:3f7dd5b7...`, Torch 2.13.0+cu130, Transformers 5.17.0, FlashInfer 0.7.0.post1 y compressed-tensors 0.17.0. La conversion original uso llm-compressor 0.14.0 / compressed-tensors 0.19.0. No se documenta llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la receta incluye MTP8 y prefix caching, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma4-12B-it-Fast | 11.959.730.224 BF16 originales (7.712.997.520 reportados) | 262.144 nativo no probado; 65.536 en receta | NVFP4 MLP + FP8 atencion, activaciones sin cuantizar | Apache 2.0 | Hugging Face, 33 descargas |
| `DevelopingDad/gemma-4-12b-it-trial62` (fuente inmediata) | no disponible | no disponible | BF16 de origen | no disponible en la informacion | Hugging Face |
| `google/gemma-4-12B-it` (familia original) | no disponible | no disponible | BF16 | licencia Gemma 4 de Google | Hugging Face |

No se dispone de datos de rendimiento comparado entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Checkpoint experimental: la calificacion de calidad y produccion esta incompleta; pueden fallar la aritmetica, la fidelidad factual, el seguimiento de instrucciones y el formato estructurado.
- La configuracion y el checkpoint deben usarse juntos; mezclarlos con otras versiones puede romper el servicio.
- La ventana nativa de 262.144 posiciones no es una afirmacion de contexto probado; la receta limita a 65.536 tokens de prompt mas salida.
- Ocho slots configurados no equivalen a capacidad simultanea de ocho ventanas completas.
- La cache KV de 60 GiB exige memoria unificada abundante; el despliegue no cabe en configuraciones convencionales.
- Los overlays de runtime extienden una revision fijada de vLLM y son experimentales; el lanzador imprime el plan salvo que se pase `--run`.
- El prefix caching solo reutiliza prefijos repetidos exactos; los cambios de entrada requieren su propio prefill.
- El modo de razonamiento esta desactivado por defecto y debe activarse explicitamente.
- Sesgos conocidos y riesgo de alucinacion: no documentados en la informacion disponible, aunque la advertencia de fidelidad factual implica riesgo.
- Restricciones de licencia: Apache 2.0 con enlace a la licencia de Gemma 4 de Google; conviene revisar los terminos de uso comercial de esa licencia.
- El metodo de modificacion del Trial62 de origen no esta documentado, lo que limita la trazabilidad del comportamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DevelopingDad/Gemma4-12B-it-Fast
- Modelo base inmediato: https://huggingface.co/DevelopingDad/gemma-4-12b-it-trial62
- Revision anterior del checkpoint: https://huggingface.co/DevelopingDad/Gemma4-12B-it-Fast/tree/64c6387bcb0976f2a4ba4a7adb71fe1e41cf2b9e
- Verificacion de integridad de tensores: https://huggingface.co/DevelopingDad/Gemma4-12B-it-Fast/blob/main/tensor-integrity.json
- Receta de servicio: https://huggingface.co/DevelopingDad/Gemma4-12B-it-Fast/blob/main/serving/README.md
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Dataset de calibracion: https://huggingface.co/datasets/allenai/c4
- Paper referenciado en los tags: https://arxiv.org/abs/2607.02770
