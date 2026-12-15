# alphaedge-ai/siglip2-giant-opt-patch16-384-nep-32768

## Resumen

`siglip2-giant-opt-patch16-384-nep-32768` es una version recortada (trimmed) del codificador vision-lenguaje SigLIP 2 de Google, publicada por alphaedge-ai. El modelo original se ha reducido un 13,74 % en numero de parametros mediante la reduccion del vocabulario del tokenizador de texto, pasando de 256.000 a 32.768 tokens, lo que supone una disminucion del 87,20 % en el tamano del vocabulario. El resultado conserva 1.614.722.162 parametros frente a los 1.871.885.426 del original.

El recorte se ha optimizado para el idioma nepalí (`ne`), de modo que el modelo esta pensado para tareas de clasificacion de imagenes zero-shot y similitud texto-imagen en ese idioma. Al eliminar los tokens poco frecuentes en nepalí, el modelo reduce su huella de memoria y su tamano en disco (6,5 GB en el repositorio) manteniendo un comportamiento esperado similar al del original en la lengua objetivo.

Es relevante porque demuestra una tecnica practica de compresion de vocabulario aplicada a un modelo multimodal grande, util para despliegues en entornos con recursos limitados y para idiomas de bajos recursos como el nepalí. La arquitectura subyacente es SigLIP 2 (vision-language encoder con atencion por parches de 16x16 a resolucion 384), distribuida en formato safetensors y compatible con `sentence-transformers` y la pipeline `zero-shot-image-classification`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SigLIP 2 (vision-language encoder, patch 16, resolucion 384, variante "giant-opt") |
| Parametros totales | 1.614.722.162 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el tag indica relacion "quantized" respecto al base, pero no se detallan esquemas de cuantizacion) |
| Idiomas soportados | nepalí (`ne`) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

Datos adicionales del recorte:

| Metrica | Original | Trimmed | Reduccion |
|---|---|---|---|
| Vocabulario | 256.000 tokens | 32.768 tokens | 87,20 % |
| Parametros | 1.871.885.426 | 1.614.722.162 | 13,74 % |

## Arquitectura y entrenamiento

El modelo deriva de `google/siglip2-giant-opt-patch16-384`, un codificador vision-lenguaje de la familia SigLIP 2 descrita en el paper arXiv:2502.14786 ("SigLIP 2: Multilingual Vision-Language Encoders with Improved Semantic Understanding, Localization, and Dense Features"). SigLIP 2 emplea un objetivo de contraste imagen-texto tipo sigmoide y procesa imagenes en parches de 16x16 a 384 px. La variante "giant-opt" corresponde a la version grande optimizada de la familia.

El proceso de trimming aplicado por alphaedge-ai reduce el vocabulario del tokenizador de texto a 32.768 tokens seleccionados para nepalí. Para minar los tokens relevantes se utilizaron 29.721 textos del dataset `lbourdois/fineweb-2-trimming`. No se detallan en la informacion disponible el numero de tokens de entrenamiento del modelo base, la composicion completa del dataset ni si hubo fases de RLHF o DPO.

## Capacidades

- Clasificacion de imagenes zero-shot mediante la pipeline `zero-shot-image-classification`.
- Generacion de embeddings de imagen y de texto para calculo de similitud texto-imagen (compatible con `sentence-transformers`).
- Recuperacion y emparejamiento imagen-texto en nepalí.
- Capacidades multilingues limitadas al nepalí tras el recorte de vocabulario.
- No es un modelo generativo de texto ni un modelo de chat; no se documenta tool calling, agentes ni modo de razonamiento.
- No se documentan capacidades de audio ni de vision generativa.

## Casos de uso

- Clasificacion automatica de imagenes en nepalí: usar la pipeline `zero-shot-image-classification` con etiquetas candidatas en nepalí para etiquetar imagenes sin necesidad de entrenamiento especifico, aprovechando la reduccion de vocabulario para un menor consumo de memoria.
- Busqueda multimodal en nepalí: indexar embeddings de imagenes y consultar con texto en nepalí mediante `sentence-transformers`, usando la similitud coseno para recuperar imagenes relevantes.
- Moderacion de contenido visual con etiquetas en nepalí: definir categorias candidatas y clasificar imagenes entrantes en tiempo casi real gracias al menor tamano del modelo.
- Organizacion de catalogos y archivos fotograficos: generar embeddings de imagen y agrupar o etiquetar automaticamente lotes de imagenes con descripciones en nepalí.
- Sistemas de accesibilidad o asistencia visual en nepalí: emparejar descripciones textuales con imagenes para tareas de descripcion o seleccion asistida.
- Despliegue en entornos con recursos limitados: al reducir un 13,74 % los parametros y un 87,20 % el vocabulario, el modelo es adecuado para servidores con memoria ajustada o para inferencia en GPU de gama media en tareas de clasificacion y similitud.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que el modelo recortado "deberia rendir de forma similar al original" en nepalí, pero no aporta cifras de evaluacion.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Con 1.614.722.162 parametros en precision completa (fp32) se requeririan aproximadamente 6,5 GB solo para pesos; en fp16/bf16 alrededor de 3,2 GB, mas memoria para activaciones y el codificador de imagen.
- GPU recomendadas: no se especifican en la informacion disponible. Por tamano, cabria en GPU consumer de gama alta (por ejemplo, RTX 4090 con 24 GB) en fp16, y en GPU de datacenter (A100, H100) con margen amplio.
- Cabe en GPU consumer: previsiblemente si en GPU con 8 GB o mas en fp16, aunque no se confirma en la documentacion.
- Opciones de despliegue: `transformers` (pipeline `zero-shot-image-classification`) y `sentence-transformers`. No se documentan vLLM, llama.cpp, Ollama ni TGI para este modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Idiomas | Licencia | Contexto |
|---|---|---|---|---|---|
| alphaedge-ai/siglip2-giant-opt-patch16-384-nep-32768 | 1.614.722.162 | 32.768 | nepalí | apache-2.0 | no disponible |
| google/siglip2-giant-opt-patch16-384 | 1.871.885.426 | 256.000 | multilingue | apache-2.0 | no disponible |

No se dispone de datos de benchmarks comparativos ni de otros modelos equivalentes recortados para nepalí en la informacion proporcionada.

## Limitaciones y advertencias

- El recorte de vocabulario esta optimizado para nepalí; el rendimiento en otros idiomas puede degradarse notablemente al haberse eliminado tokens poco frecuentes en la lengua objetivo.
- Riesgo de alucinacion en clasificacion: como todo modelo de similitud texto-imagen, puede asignar etiquetas incorrectas con alta confianza; conviene validar con umbrales.
- No es un modelo generativo: no produce texto libre, solo embeddings y puntuaciones de similitud.
- La informacion sobre contexto, cuantizacion y benchmarks es escasa; no se han publicado cifras de evaluacion.
- Licencia apache-2.0: permite uso comercial con atribucion y cumplimiento de los terminos de la licencia; revisar las obligaciones del modelo base de Google.
- El modelo tiene pocas descargas (31) y 0 likes en el momento de la consulta, lo que indica una validacion comunitaria limitada.
- No se documentan sesgos especificos, pero al derivar de un modelo entrenado con datos web multilingues puede heredar sesgos del corpus original.

## Enlaces

- Hugging Face: https://huggingface.co/alphaedge-ai/siglip2-giant-opt-patch16-384-nep-32768
- Modelo base: https://huggingface.co/google/siglip2-giant-opt-patch16-384
- Paper SigLIP 2: https://arxiv.org/abs/2502.14786
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
