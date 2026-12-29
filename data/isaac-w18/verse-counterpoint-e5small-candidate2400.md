# isaac-w18/verse-counterpoint-e5small-candidate2400

## Resumen

`verse-counterpoint-e5small-candidate2400` es un checkpoint de fine-tuning del modelo `multilingual-e5-small` de Microsoft/Intfloat, publicado por el usuario `isaac-w18` en Hugging Face. Se trata de un encoder BERT multilingüe pequeno, adaptado especificamente para la aplicacion "Verse & Counterpoint" con el objetivo de generar embeddings de frases o versiculos que se usan en tareas de recuperacion o emparejamiento semantico dentro de esa app.

El checkpoint corresponde al paso 2400 de un proceso de fine-tuning con LoRA que posteriormente se ha fusionado en los pesos base y se ha exportado a formato ONNX cuantizado en 8 bits (q8), pensado para ejecutarse en el navegador mediante Transformers.js sobre WebAssembly (WASM). El tamano del repositorio es de 0,1 GB, coherente con un encoder pequeno en ONNX q8.

Su relevancia es limitada y muy especifica: no es un modelo de proposito general ni una release oficial, sino un artefacto intermedio de un proyecto concreto. Resulta relevante unicamente para desarrolladores que integren o evalúen la aplicacion Verse & Counterpoint, o para quien quiera inspeccionar un ejemplo real de pipeline LoRA + merge + exportacion ONNX q8 para Transformers.js.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (encoder, base: multilingual-e5-small) |
| Parametros totales | no disponible (base e5-small: ~118 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | q8 (ONNX, 8 bits) |
| Idiomas soportados | ingles y chino (segun la model card) |
| Licencia | no disponible |
| Formato de pesos | ONNX (cuantizado q8) |

## Arquitectura y entrenamiento

El modelo parte de `multilingual-e5-small`, un encoder tipo BERT de la familia E5 orientado a embeddings de texto. Sobre esa base se ha aplicado un fine-tuning con LoRA hasta el paso 2400, tras lo cual las matrices LoRA se han fusionado en los pesos del modelo ("LoRA merged, step 2400"). El resultado se ha exportado a ONNX en cuantizacion q8 para su uso con Transformers.js en el navegador (`dtype: "q8"`, `device: "wasm"`).

No se dispone de informacion sobre el corpus de entrenamiento, el numero de tokens, la composicion del dataset, si hubo tecnicas de alineacion como RLHF o DPO, ni sobre hiperparametros del LoRA (rango, alpha, learning rate). La model card advierte explicitamente de que los embeddings de "Verse" que acompanan a este encoder se distribuyen dentro del paquete de la aplicacion y no deben mezclarse con embeddings de un e5-small sin fine-tunear, lo que indica que el espacio de embeddings resultante es incompatible con el del modelo base original.

## Capacidades

- Generacion de embeddings de frases y versiculos para recuperacion semantica y emparejamiento dentro de la aplicacion Verse & Counterpoint.
- Ejecucion en navegador mediante Transformers.js sobre ONNX q8 y WebAssembly.
- Soporte de ingles y chino segun la model card.
- No es un modelo generativo: no produce texto, codigo ni razonamiento en lenguaje natural.
- No consta soporte de tool calling, function calling, agentes ni modos de razonamiento.
- No consta capacidad de vision, audio ni multimodalidad.

## Casos de uso

- Busqueda semantica dentro de Verse & Counterpoint: el modelo genera embeddings de consultas y versiculos que se comparan por similitud coseno para recuperar el pasaje correspondiente. Es adecuado porque el fine-tuning se ha realizado especificamente sobre los pares de esa aplicacion.
- Emparejamiento de versiculos por similitud: dado un versiculo, recuperar los mas cercanos del indice de la app. El checkpoint esta alineado con los embeddings Version que acompañan al paquete.
- Ejecucion en el cliente (navegador): al estar exportado a ONNX q8 y disenado para Transformers.js con WASM, permite calcular embeddings sin enviar texto a un servidor, reduciendo latencia y manteniendo la privacidad del usuario.
- Indice local offline: aplicaciones que necesiten busqueda semantica sin conexion o en entornos sin GPU, aprovechando el bajo tamano del repositorio (0,1 GB) y la cuantizacion de 8 bits.
- Prototipado de pipelines embeddings + recuperacion en entornos JS/TS: sirve como ejemplo reproducible de LoRA + merge + export ONNX q8 para el ecosistema Transformers.js.
- Evaluacion de la compatibilidad del espacio de embeddings: util para validar que una integracion usa los embeddings Version correctos y detectar mezclas erroneas con e5-small original, tal como advierte la model card.
- Experimentos academicos de recuperacion bilingue ingles-chino a pequena escala con un encoder compacto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Inferencia en CPU o navegador: el formato ONNX q8 esta pensado para Transformers.js sobre WASM; no requiere GPU.
- VRAM estimada: no aplica en despliegue WASM; en servidor, un encoder de ~118 M en q8 ocupa aproximadamente 100-150 MB de memoria, aunque este dato no esta confirmado por el autor.
- GPU recomendadas: no disponibles; no se requiere GPU para el caso de uso previsto.
- Cabe en cualquier equipo consumer, incluidos portatiles y telefonos, por la cuantizacion q8 y el tamano del repositorio (0,1 GB).
- Opciones de despliegue: Transformers.js (dtype q8, device wasm), ONNX Runtime (web o servidor) y, potencialmente, llama.cpp/otros solo si se convirtiera el modelo a otro formato, algo no documentado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| verse-counterpoint-e5small-candidate2400 | ~118 M (base) | no disponible | no disponible | ONNX q8 | Fine-tune LoRA especifico para Verse & Counterpoint |
| multilingual-e5-small | ~118 M | 512 tokens (segun documentacion de E5) | MIT (segun documentacion de E5) | PyTorch / ONNX | Modelo base general de embeddings multilingues |
| paraphrase-multilingual-MiniLM-L12-v2 | ~118 M | 128 tokens | Apache 2.0 | PyTorch / ONNX | Encoder alternativo multilingue |
| bge-small-en-v1.5 | ~33 M | 512 tokens | MIT | PyTorch / ONNX | Solo ingles, mas pequeno y orientado a ingles |

Los datos de los modelos base se indican a titulo orientativo; los valores especificos de este checkpoint (licencia, contexto, parametros exactos tras el merge) no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia no declarada: no se especifica la licencia del checkpoint, por lo que no se puede confirmar que su uso comercial sea legal sin contactar con el autor.
- Uso restringido: la model card advierte de que los embeddings de Verse acompañan al paquete de la app y no deben mezclarse con embeddings de e5-small sin fine-tunear; usarlo con vectores del modelo original producira comparaciones erroneas.
- Idiomas limitados: solo consta ingles y chino, pese a provenir de un modelo multilingue.
- No es un modelo generativo: no puede redactar texto ni ejecutar instrucciones; solo produce vectores.
- Checkpoint intermedio: es el paso 2400 de un fine-tuning y un "candidate", lo que sugiere que no necesariamente es la version final elegida.
- Sin benchmarks ni evaluacion publicada: no hay evidencia objetiva de su calidad frente al modelo base.
- Riesgo de alucinacion: no aplica en sentido generativo, pero si existe riesgo de resultados de recuperacion incorrectos si los embeddings de consulta y de indice no estan en el mismo espacio.
- Repositorio sin descargas ni likes, y metadatos incompletos (pipeline, idiomas y licencia no disponibles).

## Enlaces

- Hugging Face: https://huggingface.co/isaac-w18/verse-counterpoint-e5small-candidate2400
- Modelo base: https://huggingface.co/intfloat/multilingual-e5-small
- Papel E5: https://arxiv.org/abs/2212.03533
- Transformers.js: https://github.com/huggingface/transformers.js
