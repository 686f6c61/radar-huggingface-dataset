# mobilint/DeiT3_Large_Patch16_384

## Resumen

DeiT3_Large_Patch16_384 es una version cuantizada del modelo de clasificacion de imagenes DeiT III Large (Data-efficient image Transformer, tercera generacion) con parches de 16x16 y resolucion de entrada de 384x384, originalmente entrenado por Facebook AI y distribuido en la libreria timm. Esta variante la publica mobilint como un artefacto en formato MXQv7 (MXQ) orientado a su toolchain y a sus aceleradores de inferencia, con soporte declarado para los modos de nucleo `single`, `multi`, `global4` y `global8`.

El modelo resuelve clasificacion de imagenes en ImageNet-1k (1000 clases) con un backbone ViT/DeiT de tercera generacion, que en su version original se entrena con destilacion de un modelo ConvNeXt y tecnicas de regularizacion especificas de DeiT III. La relevancia de esta ficha radica en que ofrece un artefacto cuantizado ya validado (release check 1.5.1) con una precision top-1 de 0,85846 sobre las 50.000 imagenes de validacion de ImageNet, lo que permite desplegar un clasificador de alta precision en hardware de mobilint sin reentrenar ni recompilar.

Al tratarse de un modelo exclusivamente de vision y no de un LLM, no dispone de ventana de contexto, capacidades de generacion de texto, tool calling ni soporte multilingue en el sentido habitual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (DeiT III Large, patch 16, resolucion 384) |
| Parametros totales | no disponible en la informacion proporcionada (el modelo base DeiT III Large tiene ~304 M, dato no confirmado en la ficha) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada 384x384 px) |
| Tipos de cuantizacion | MXQv7 (formato propietario de mobilint); modos de nucleo: single, multi, global4, global8 |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | MXQ (MXQv7), 318.961.809 bytes; repo de 4,8 GB |
| Modelo base | timm/deit3_large_patch16_384.fb_in1k |
| Tarea | image-classification (ImageNet-1k, 1000 clases) |
| Libreria | mobilint |
| SHA-256 | bb75d9e4e55e7404fc96c71c9a8f6f056d62d616b5f459ebfa9115ad5995d95a |

## Arquitectura y entrenamiento

La arquitectura subyacente es un Vision Transformer de tipo DeiT III Large con patch embedding de 16x16 y entrada de 384x384, procedente de `timm/deit3_large_patch16_384.fb_in1k`. DeiT III se caracteriza por un esquema de entrenamiento con destilacion desde un modelo convolucional (ConvNeXt) y regularizacion especifica (LayerScale, Stochastic Depth, Mixup/CutMix, entre otras), lo que permite alcanzar precisiones competitivas con ViT sin necesidad de datasets privados masivos. Los detalles exactos de tokens de entrenamiento, composicion del dataset y uso de RLHF/DPO no estan disponibles en la informacion proporcionada y, ademas, no aplican a un modelo de clasificacion.

La innovacion de esta publicacion concreta es la cuantizacion y empaquetado en MXQv7 realizada por mobilint, junto con la validacion mediante su release check 1.5.1 (run `20261205T091501Z-708fd2e0`, toolchain `2ce0bc8a4676`). El artefacto declara un `retention_percent` de 100,023 % en top-1 accuracy respecto al modelo de referencia, es decir, la cuantizacion no degrada la precision (incluso la mejora ligeramente en la medicion). El modelo soporta cuatro modos de ejecucion en el acelerador (`single`, `multi`, `global4`, `global8`), que permiten ajustar el esquema de paralelismo o agregacion segun el despliegue.

## Capacidades

- Clasificacion de imagenes en ImageNet-1k (1000 clases) con entrada de 384x384 pixeles.
- Extraccion de caracteristicas visuales de alto nivel mediante el backbone ViT (utilizable como encoder para tareas downstream, aunque no se documenta explicitamente en la ficha).
- Inferencia cuantizada en formato MXQv7 con cuatro modos de nucleo (`single`, `multi`, `global4`, `global8`).
- No soporta generacion de texto, razonamiento simbolico, codigo, matematicas, tool calling, agentes ni capacidades multilingues.
- No dispone de modo "thinking", vision generativa, audio ni otras modalidades.

## Casos de uso

- Clasificacion automatica de imagenes en produccion: el modelo asigna una de las 1000 clases de ImageNet a cada imagen 384x384; su top-1 de 0,85846 lo hace adecuado para tareas de etiquetado general donde no se requiere un dominio muy especializado.
- Filtrado y moderacion de contenido visual: como clasificador previo para descartar o etiquetar categorias (animales, objetos, escenas) antes de pasar a un modelo mas costoso o a revision humana.
- Organizacion automatica de bibliotecas de imagenes: etiquetado masivo de fotos en repositorios, archivos o catalogos usando las 1000 clases de ImageNet como taxonomia base.
- Preprocesado en pipelines de vision por computador: usar el modelo como extractor de caracteristicas o como etapa de clasificacion rapida dentro de un pipeline mayor (deteccion, segmentacion, recuperacion).
- Validacion de calidad en sistemas de captura: comprobar que la imagen recibida pertenece a la categoria esperada (por ejemplo, en un flujo de inspeccion industrial o de control de inventario) antes de continuar el proceso.
- Benchmarking de hardware de mobilint: el artefacto incluye metadatos de release check y modos de nucleo, por lo que sirve como referencia reproducible para medir el rendimiento de los aceleradores y del toolchain de mobilint.
- Despliegue en entornos edge con aceleracion dedicada: al estar cuantizado en MXQv7 y validado en el toolchain de mobilint, es adecuado para dispositivos con NPU/accelerador compatible donde no se quiere ejecutar un modelo en precision completa.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto | Muestras | Notas |
|---|---|---|---|---|
| Top-1 accuracy | 0,85846 | ImageNet (val) | 50.000 | Release check 1.5.1, run 20261205T091501Z-708fd2e0 |
| Retention percent (top-1) | 100,023 % | ImageNet (val) | 50.000 | Respecto al modelo de referencia |

No se han publicado en la informacion disponible resultados de benchmarks adicionales (top-5, throughput, latencia) ni comparativas numericas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El artefacto MXQ ocupa 318.961.809 bytes (~304 MB), por lo que la huella de pesos es de aproximadamente 0,3 GB; el repo completo ocupa 4,8 GB (incluye otros ficheros no detallados).
- GPU recomendadas: no disponible. El modelo esta empaquetado para el toolchain y los aceleradores de mobilint (`aries-rb`), no para GPU genericas.
- Compatibilidad con GPU de consumo: no disponible; no se documenta ejecucion en RTX 4090, RTX 3090 u otras GPU consumer.
- Opciones de despliegue: runtime de mobilint (libreria `mobilint`), con modos `single`, `multi`, `global4` y `global8`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a un clasificador de vision).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Top-1 ImageNet | Licencia | Formato / disponibilidad |
|---|---|---|---|---|---|
| mobilint/DeiT3_Large_Patch16_384 (esta ficha) | no disponible (~304 M segun base, no confirmado) | 384x384 | 0,85846 (medido en release check) | Apache-2.0 | MXQv7, Hugging Face |
| timm/deit3_large_patch16_384.fb_in1k (modelo base) | no disponible en la ficha | 384x384 | no disponible en la ficha | Apache-2.0 (segun timm) | PyTorch/safetensors via timm |
| ViT-Large/16 (referencia clasica) | no disponible en la ficha | 384x384 | no disponible en la ficha | no disponible en la ficha | no disponible |

No se dispone en la informacion proporcionada de datos suficientes para una comparativa numerica rigurosa con alternativas; los valores de los modelos comparados no estan confirmados en las fuentes consultadas.

## Limitaciones y advertencias

- Modelo exclusivamente de vision: no genera texto, no razona, no soporta tool calling ni agentes; no debe evaluarse con criterios de LLM.
- Taxonomia cerrada de 1000 clases de ImageNet: cualquier imagen fuera de esas categorias se forzara a una de las 1000 clases, con riesgo de etiquetas incorrectas.
- Sesgos conocidos: no se documentan en la ficha; hereda los sesgos del dataset ImageNet y del entrenamiento original de DeiT III.
- Riesgo de alucinacion en el sentido de falsos positivos de clasificacion: al ser un clasificador cerrado, siempre devuelve una clase aunque la imagen no pertenezca a ninguna.
- Dependencia del toolchain de mobilint: el formato MXQv7 y los modos `single`/`multi`/`global4`/`global8` estan ligados a la libreria `mobilint` y a hardware compatible; no es un artefacto portable a runtimes estandar como PyTorch, ONNX Runtime o TensorRT sin conversion.
- Licencia Apache-2.0: permite uso comercial con atribucion y sin garantias; revisar obligaciones de la licencia del modelo base timm/deit3_large_patch16_384.fb_in1k.
- Idiomas: no aplica; no hay soporte linguistico.
- Datos de rendimiento limitados: solo se publica top-1 accuracy en ImageNet; no hay latencia, throughput, top-5 ni evaluaciones en dominios fuera de ImageNet.
- Repositorio con pocas descargas (32) y 0 likes en el momento de la consulta: ecosistema reducido y poca validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/DeiT3_Large_Patch16_384
- Repositorio de artefactos mobilint (arxiv folder): https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/DeiT3_Large_Patch16_384
- Modelo base (timm): https://github.com/huggingface/pytorch-image-models
- Modelo base en Hugging Face (referencia): https://huggingface.co/timm/deit3_large_patch16_384.fb_in1k
