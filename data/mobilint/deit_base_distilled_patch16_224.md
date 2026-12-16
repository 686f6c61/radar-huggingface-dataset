# mobilint/DeiT_Base_Distilled_Patch16_224

## Resumen

DeiT_Base_Distilled_Patch16_224 es una version cuantizada y empaquetada en formato MXQ del modelo de clasificacion de imagenes DeiT-Base destilado con patch de 16x16 y resolucion de entrada 224x224, originalmente publicado en la libreria `timm` de Hugging Face (referencia `timm/deit_base_distilled_patch16_224.fb_in1k`). Lo distribuye mobilint dentro de su ecosistema de despliegue para aceleradores propios (etiqueta `aries-rb`), con el objetivo de ofrecer un clasificador de ImageNet listo para ejecutar en su toolchain en lugar de requerir la conversion manual desde PyTorch.

El modelo resuelve el problema de clasificacion de imagenes en 1.000 clases de ImageNet con un coste computacional moderado, y su interes practico radica en que mobilint publica el artefacto ya compilado junto con una verificacion reproducible de precision: 0,82352 de top-1 sobre las 50.000 imagenes de validacion de ImageNet, lo que supone una retencion del 98,75 % respecto al modelo de referencia. El repositorio ocupa 0,1 GB e incluye un unico fichero MXQ de 94.778.601 bytes.

No es un modelo generativo ni multimodal: es un backbone de vision puro, derivado de la familia DeiT (Data-efficient image Transformers), pensado para inferencia de clasificacion y, por extension, para servir como extractor de caracteristicas o base de tareas de vision mas complejas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (DeiT-Base, patch 16x16, destilado) |
| Parametros totales | no disponible en la informacion proporcionada (la arquitectura DeiT-Base ronda los 86 M, dato no confirmado en la ficha) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada de imagen 224x224) |
| Tipos de cuantizacion | Cuantizacion asimetrica (`variant: asym`) en formato MXQv7; modos de ejecucion soportados: `single`, `multi`, `global4`, `global8` |
| Idiomas soportados | no disponible (modelo de vision, sin componente de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | MXQ (MXQv7), fichero de 94.778.601 bytes con SHA-256 `75f87d9506b9ba56980b80feb7c27439c36642e55b662d16d663d0674adb8fb8` |

## Arquitectura y entrenamiento

El modelo base es un DeiT-Base destilado con parches de 16x16 sobre imagenes de 224x224, entrenado sobre ImageNet-1k (sufijo `fb_in1k` en la referencia de `timm`). DeiT introduce un token de destilacion adicional que se entrena con las predicciones de un profesor convolucional (RegNet), lo que permite alcanzar precisiones competitivas con transformers de vision sin necesidad de datasets privados masivos. El modelo aqui publicado no se reentrena: mobilint toma los pesos de `timm` y los compila y cuantiza con su toolchain.

La innovacion relevante de esta ficha no esta en la arquitectura sino en el proceso de publicacion: el artefacto se genera mediante una "release check" reproducible (release 1.5.1, run `20261205T091501Z-dc7a4d1f`, hash de toolchain `2ce0bc8a4676`) que evalua el modelo cuantizado sobre el conjunto de validacion completo de ImageNet y registra la precision obtenida junto con los hashes de anotaciones y de la lista de muestras. El esquema de cuantizacion es asimetrico y el compilado admite cuatro modos de inferencia (`single`, `multi`, `global4`, `global8`), orientados a distintos modos de ejecucion en el hardware aries-rb. No se documenta en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de ajuste adicionales.

## Capacidades

- Clasificacion de imagenes en las 1.000 clases de ImageNet-1k, con una precision top-1 verificada de 0,82352 sobre 50.000 muestras.
- Extraccion de caracteristicas visuales a partir del backbone transformer, utilizable como base para tareas de vision downstream (no documentado explicitamente en la ficha, pero inherente a la arquitectura).
- Inferencia compilada para el runtime de mobilint en cuatro modos de ejecucion (`single`, `multi`, `global4`, `global8`).
- No soporta generacion de texto, razonamiento, codigo, matematicas ni tool calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues ni de audio.
- No dispone de modo de pensamiento ni de etiquetas think.

## Casos de uso

- Clasificacion de imagenes en produccion sobre aceleradores mobilint: el artefacto MXQ se carga directamente en el runtime aries-rb sin conversion previa, lo que reduce el riesgo de errores de exportacion y permite desplegar un clasificador de ImageNet con precision verificada.
- Moderacion y filtrado de contenido visual: clasificar imagenes entrantes en categorias conocidas de ImageNet como paso previo a reglas de negocio, aprovechando que el modelo es ligero (0,1 GB) y apto para inferencia de baja latencia.
- Etiquetado automatico de catalogos de imagen: generar etiquetas top-1 y top-k para grandes volumenes de imagenes en pipelines de datos, con la ventaja de que la precision esta documentada y es reproducible.
- Control de calidad en lineas de inspeccion visual: usar el clasificador como primera etapa para descartar o enrutar imagenes que no corresponden a la categoria esperada.
- Extraccion de embeddings para busqueda visual: emplear las representaciones internas del transformer como vector de caracteristicas para indexar y recuperar imagenes similares.
- Benchmarking de hardware y toolchain: el modelo sirve como referencia reproducible para medir latencia y throughput de los modos `single`, `multi`, `global4` y `global8` en el acelerador aries-rb.
- Prototipado de sistemas de vision en entornos con recursos limitados: al tratarse de un modelo cuantizado de menos de 100 MB, es adecuado para dispositivos edge donde no cabe un backbone mayor.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto | Muestras |
|---|---|---|---|
| Top-1 accuracy | 0,82352 | ImageNet (validacion) | 50.000 |
| Retencion de top-1 respecto al modelo de referencia | 98,7529 % | ImageNet (validacion) | 50.000 |

Los datos provienen de la release check 1.5.1 (run `20261205T091501Z-dc7a4d1f`, toolchain `2ce0bc8a4676`). No se han publicado en la informacion disponible resultados de top-5, latencia, throughput ni comparativas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el fichero de pesos ocupa 94.778.601 bytes (aproximadamente 90 MB), por lo que el modelo cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: el artefacto esta orientado al acelerador aries-rb de mobilint; no se documenta compatibilidad con GPU convencionales en la informacion proporcionada.
- Cabe en GPU consumer: si, por tamano de pesos (menos de 0,1 GB), aunque la ejecucion del formato MXQ depende del runtime de mobilint.
- Opciones de despliegue: runtime de mobilint (libreria `mobilint`, modos `single`, `multi`, `global4`, `global8`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a un clasificador de vision de este tipo.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Top-1 ImageNet | Licencia | Formato |
|---|---|---|---|---|---|
| mobilint/DeiT_Base_Distilled_Patch16_224 | no disponible (DeiT-Base) | 224x224 | 0,82352 (cuantizado, verificado) | Apache 2.0 | MXQ |
| timm/deit_base_distilled_patch16_224.fb_in1k | no disponible (DeiT-Base) | 224x224 | no disponible en la informacion (referencia del modelo base) | Apache 2.0 | safetensors / PyTorch |
| Otros clasificadores de la familia DeiT en timm | no disponible | 224x224 | no disponible | Apache 2.0 | safetensors / PyTorch |

La comparativa se limita al modelo base de `timm` del que deriva y a variantes de la misma familia; no se dispone de datos de benchmarks de alternativas concretas en la informacion proporcionada.

## Limitaciones y advertencias

- Es un clasificador cerrado de 1.000 clases de ImageNet: no responde a preguntas, no genera texto y no admite prompts en lenguaje natural.
- La precision top-1 de 0,82352 corresponde al modelo cuantizado; no se documenta la precision del modelo base en esta ficha, solo el porcentaje de retencion (98,75 %).
- El formato MXQv7 y los modos de ejecucion estan ligados al toolchain y al runtime de mobilint; no hay garantia de portabilidad a otros frameworks sin reconversion.
- No se documentan sesgos concretos, pero al estar entrenado sobre ImageNet hereda los sesgos de dicho dataset en cuanto a representacion de clases y contextos.
- No se dispone de informacion sobre calibracion, incertidumbre ni comportamiento ante imagenes fuera de distribucion.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base de `timm` y de los pesos originales de DeiT.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en produccion.
- No se documenta el soporte multilingue ni de texto porque el modelo no procesa texto.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/DeiT_Base_Distilled_Patch16_224
- Repositorio de artefactos de mobilint: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/DeiT_Base_Distilled_Patch16_224
- Codigo fuente del modelo base (pytorch-image-models): https://github.com/huggingface/pytorch-image-models
- Modelo base en timm: timm/deit_base_distilled_patch16_224.fb_in1k
