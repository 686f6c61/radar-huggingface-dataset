# Ambarella/SigLIP2

## Resumen

SigLIP2 (en el repositorio de Ambarella, variante SigLIP2-Base-Patch16-224) es un codificador vision-lenguaje multilingue originalmente desarrollado por Google Research y redistribuido por Ambarella en formato optimizado para sus chips de vision embebida (familias N1-655, X7, CV7, CV72 y CV75). Extiende el objetivo de entrenamiento sigmoideo de SigLIP original con subtitulado, autodestilacion, prediccion enmascarada y una curacion de datos mejorada, lo que mejora la comprension semantica, la localizacion y las representaciones visuales densas.

La variante incluida usa un codificador visual ViT-Base con parches de 16x16 y resolucion de entrada 3x224x224, con aproximadamente 86M de parametros, y se acompaña de un codificador de texto emparejado. No es un modelo generativo: produce embeddings de imagen y de texto en un espacio comun, por lo que su uso principal es la clasificacion zero-shot, la recuperacion imagen-texto y servir de vision encoder para modelos vision-lenguaje o tareas visuales posteriores.

Su relevancia actual radica en el despliegue en el borde (edge): Ambarella proporciona pesos ya compilados en binarios especificos por SoC, lo que permite ejecutar SigLIP2 en camaras y dispositivos de vigilancia sin GPU. El repositorio ocupa 1,5 GB y esta etiquetado como libreria `pytorch`, aunque los artefactos publicados son binarios `.bin` por dispositivo; no se indica licencia ni idiomas en la ficha de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language encoder dual (ViT-Base para imagen + encoder de texto), objetivo sigmoideo tipo SigLIP 2 |
| Parametros totales | Aproximadamente 86M (variante Base-Patch16-224, segun model card) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de embeddings, no generativo) |
| Tipos de cuantizacion | Binarios por dispositivo etiquetados "act16" (probablemente activacion 16 bits); no se detallan otros formatos |
| Idiomas soportados | No disponibles (el paper describe SigLIP 2 como multilingue, pero la ficha no lista idiomas) |
| Licencia | No disponible |
| Formato de pesos | Binarios `.bin` especificos por SoC (n1-655, x7, cv7, cv72, cv75); implementacion de referencia en PyTorch |
| Resolucion de entrada | 3x224x224 |
| Tamano de parche | 16x16 |
| Tamano del repositorio | 1,5 GB |
| SDK requerido | Cooper SDK 3.0.0 / Cooper Foundry 3.0 |

## Arquitectura y entrenamiento

SigLIP 2 extiende el entrenamiento de SigLIP (perdida sigmoidea sobre pares imagen-texto en lugar de softmax contrastivo) incorporando cuatro cambios: prediccion de subtitulos (captioning), autodestilacion, prediccion enmascarada y una curacion de datos mas cuidadosa. El resultado son representaciones mas fuertes para comprension semantica, localizacion de objetos y tareas densas, ademas de un caracter multilingue. La variante publicada por Ambarella corresponde al checkpoint Base-Patch16-224 de Google, con un ViT-Base de ~86M parametros y parches de 16x16 sobre imagenes de 224x224.

El dataset citado en la model card es ImageNet y la implementacion de referencia es `google/siglip2-base-patch16-224`. Ambarella no documenta el proceso de conversion, cuantizacion ni validacion de los binarios publicados, solo los requisitos de version de Cooper SDK (3.0.0) y Cooper Foundry (3.0) y la correspondencia entre dispositivo y fichero.

## Capacidades

- Generacion de embeddings de imagen y de texto en un espacio compartido.
- Clasificacion zero-shot de imagenes mediante prompts de texto.
- Recuperacion y busqueda imagen-texto y texto-imagen.
- Base para modelos vision-lenguaje como codificador visual.
- Descripcion densa y localizacion, segun las mejoras declaradas en SigLIP 2.
- Soporte multilingue segun el modelo original (no detallado en la ficha).
- No es un modelo generativo: no produce texto libre, no hace tool calling ni razonamiento multi-paso.
- No dispone de modo de pensamiento (thinking mode), audio ni video.

## Casos de uso

- Clasificacion zero-shot en camaras IP: el codificador visual (ejecutado en un SoC CV7/CV72/CV75) genera embeddings de los fotogramas y se contrastan contra prompts de texto para detectar objetos o escenas sin entrenar un clasificador especifico.
- Busqueda de grabaciones por texto: se indexan embeddings de imagenes extraidas de video y se realizan consultas en lenguaje natural sobre el archivo, aprovechando la naturaleza multilingue del codificador.
- Moderacion de contenido en el borde: comparar imagenes de camara con descripciones textuales de contenido prohibido directamente en el dispositivo, reduciendo el envio de datos a la nube.
- Vision encoder para VLM propietarios: los binarios de Ambarella permiten integrar SigLIP2 como torre visual en pipelines de vision-lenguaje ejecutados en dispositivos Ambrella, usando el encoder de texto emparejado.
- Deteccion de imagen duplicada o casi duplicada: comparar embeddings de frames con similitud coseno para deduplicar grabaciones o detectar reapariciones en almacenamiento local.
- Asistencia en analitica de retail y aforo: prompts de texto que describen categorias de productos o comportamientos se contrastan con los embeddings de camara para conteos y alertas en tiempo real.
- Aplicaciones de accesibilidad: generar descripciones a partir de embeddings si se combina con un modelo de texto que traduzca la similitud a frases, en dispositivos de bajo consumo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card no incluye tablas de MMLU, HumanEval, GSM8K ni metricas de recuperacion (Recall@K) para esta conversion de Ambarella. El paper de SigLIP 2 (arXiv:2502.14786) reportaria resultados de la version original de Google, pero no se reproducen aqui por no estar en la informacion proporcionada.

## Requisitos de hardware

- Inferencia en GPU para la implementacion de referencia: con ~86M parametros, los requisitos son bajos; en fp32 ronda 0,35 GB de VRAM, y menos en fp16/bf16. No disponible la cifra exacta de Ambarella.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060 en adelante) es sobrada para el checkpoint de referencia; en produccion, Ambarella apunta a sus SoC propios.
- Cabe en GPU consumer: si, en gamas baja y media (por ejemplo GTX 1660, RTX 3050, RTX 4060) para inferencia de embedding.
- Despliegue en el borde: chips Ambarella N1-655, X7, CV7, CV72 y CV75 con Cooper SDK 3.0.0 y Cooper Foundry 3.0, usando los binarios `.bin` especificos por dispositivo (encoder de imagen y encoder de texto separados).
- Opciones de despliegue: el repositorio es `pytorch` para el checkpoint de referencia; para los binarios de Ambarella se necesita Cooper Runtime. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI (no procede, al no ser generativo).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Resolucion | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ambarella SigLIP2 (esta ficha) | ~86M | 224x224 | No aplica (embedding) | No disponible | Hugging Face + binarios Cooper por SoC |
| google/siglip2-base-patch16-224 | ~86M | 224x224 | No aplica (embedding) | No indicada en esta ficha | Hugging Face, checkpoint PyTorch |
| SigLIP original (base) | ~86M | 224x224 | No aplica | Apache 2.0 (segun fuentes externas, no verificado aqui) | Hugging Face |
| OpenCLIP ViT-B/16 | ~86M | 224x224 | No aplica | MIT/Apache segun variante | Hugging Face |

La comparacion en terminos de rendimiento (por ejemplo Recall@1 en COCO o ImageNet zero-shot) no se puede realizar con los datos disponibles, ya que la ficha de Ambarella no publica metricas propias ni de los modelos de referencia.

## Limitaciones y advertencias

- No se especifica licencia en la ficha de Hugging Face ni en la model card; antes de cualquier uso comercial es imprescindible verificar los terminos de Ambarella y de Google para los pesos subyacentes.
- Los binarios estan ligados a un SoC concreto (N1-655, X7, CV7, CV72 o CV75) y a versiones especificas del SDK (Cooper 3.0.0 / Foundry 3.0); mezclar ficheros entre dispositivos o versiones puede fallar.
- No se documenta la cuantizacion aplicada (el sufijo `act16` sugiere activaciones de 16 bits) ni el impacto en precision respecto al checkpoint original, por lo que las metricas del paper no son extrapolables directamente a los binarios.
- Al ser un modelo de embeddings, no genera texto; cualquier expectativa de chatbot, razonamiento o tool calling no aplica.
- La ficha no lista idiomas ni evaluaciones multilingues de la conversion; el multilingue solo esta respaldado por el paper original y requiere validacion.
- Resolucion fija de 224x224 y parches de 16x16: modelos de deteccion densa de objetos pequenos pueden requerir variantes de mayor resolucion (por ejemplo SigLIP 2 con parche 14 y 384).
- Sesgos: al provenir de datos web y de ImageNet, pueden persistir sesgos de genero, etnia o contexto; no hay auditoria publicada en esta informacion.
- Riesgo de error en zero-shot: el rendimiento depende fuertemente del diseno de prompts y del umbral de similitud; no hay curvas de calibracion publicadas.
- Riesgo de alucinacion: bajo en terminos generativos porque no genera language, pero una similitud imagen-texto alta no implica correspondencia causal real, lo que puede inducir falsos positivos si se interpreta como logica.

## Enlaces

- Repositorio Hugging Face de Ambarella: https://huggingface.co/Ambarella/SigLIP2
- Checkpoint de referencia de Google: https://huggingface.co/google/siglip2-base-patch16-224
- Paper SigLIP 2 (arXiv:2502.14786): https://arxiv.org/abs/2502.14786
- Dataset ImageNet: https://image-net.org
- Encoder de imagen N1-655: https://huggingface.co/Ambarella/SigLIP2/blob/main/n1-655_siglip2_base_patch16_image_encoder_act16.bin
- Encoder de texto N1-655: https://huggingface.co/Ambarella/SigLIP2/blob/main/n1-655_siglip2_base_patch16_text_encoder_act16.bin
- Encoder de imagen X7: https://huggingface.co/Ambarella/SigLIP2/blob/main/x7_siglip2_base_patch16_image_encoder_act16.bin
- Encoder de texto X7: https://huggingface.co/Ambarella/SigLIP2/blob/main/x7_siglip2_base_patch16_text_encoder_act16.bin
- Encoder de imagen CV7: https://huggingface.co/Ambarella/SigLIP2/blob/main/cv7_siglip2_base_patch16_image_encoder_act16.bin
- Encoder de texto CV7: https://huggingface.co/Ambarella/SigLIP2/blob/main/cv7_siglip2_base_patch16_text_encoder_act16.bin
- Encoder de imagen CV72: https://huggingface.co/Ambarella/SigLIP2/blob/main/cv72_siglip2_base_patch16_image_encoder_act16.bin
- Encoder de texto CV72: https://huggingface.co/Ambarella/SigLIP2/blob/main/cv72_siglip2_base_patch16_text_encoder_act16.bin
- Encoder de imagen CV75: https://huggingface.co/Ambarella/SigLIP2/blob/main/cv75_siglip2_base_patch16_image_encoder_act16.bin
- Encoder de texto CV75: https://huggingface.co/Ambarella/SigLIP2/blob/main/cv75_siglip2_base_patch16_text_encoder_act16.bin
