# gatheluck/dinov3-7b-imagenet1k-1percent-probes

## Resumen

DINOv3-7B probes trained on the ImageNet-1K 1% subset es un repositorio de pesos auxiliares publicado por gatheluck que contiene dos cabezas de clasificacion (probes) entrenadas sobre el backbone congelado facebook/dinov3-vit7b16-pretrain-lvd1689m, un Vision Transformer de aproximadamente 7.000 millones de parametros desarrollado por Meta. No se trata de un modelo generativo ni de un modelo completo, sino de los readouts ligeros necesarios para reproducir la tarea de clasificacion de ImageNet-1K al 1 % de datos que aparece en la Figura 5 del estudio "Revisiting Vision Model Baselines in the Deep Learning Era".

El interes del artefacto es metodologico: permite verificar y reproducir resultados de evaluacion lineal y atencional sobre un backbone DINOv3 de gran escala entrenado con solo 12.811 imagenes, un escenario de few-shot que sirve para medir la calidad de las representaciones auto-supervisadas. El repositorio incluye dos ficheros safetensors (probe lineal y probe atencional), un task_config.json con las claves nativas, formas, revision base y checksums SHA-256, y los avisos de licencia DINOv3.

La relevancia actual es acotada: no es un modelo desplegable de extremo a extremo, sino un complemento de investigacion para quien quiera auditar las cifras del estudio o reutilizar los readouts con el backbone oficial congelado. El tamano del repositorio es de 0,0 GB segun los metadatos, coherente con que solo contiene los pesos de las cabezas y no el backbone.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT) DINOv3 como backbone congelado; probes de clasificacion (cabeza lineal y lector de cross-attention) |
| Parametros totales | No disponible para los probes; el backbone base facebook/dinov3-vit7b16 es de aproximadamente 7.000 millones de parametros |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision); resolucion de entrada segun el backbone ViT/16 |
| Tipos de cuantizacion | No disponible; los ficheros se distribuyen en safetensors sin cuantizar |
| Idiomas soportados | No aplica (clasificacion de imagenes en ImageNet-1K) |
| Licencia | DINOv3 License (license_name: dinov3, license: other) |
| Formato de pesos | safetensors (lp-seed-0.safetensors, ap-seed-0.safetensors) |

## Arquitectura y entrenamiento

El backbone es un DINOv3 ViT de escala 7B con parches de 16x16, preentrenado por Meta sobre el dataset LVD-1689M y distribuido en la revision b80367753773648a6793235ab9c65cdbb029506f. Sobre ese backbone congelado se entrenan dos readouts: un probe lineal (LP) que aplica una cabeza de 1.000 clases sobre la caracteristica CLS final normalizada en L2, y un probe atencional (AP) que descarta CLS y los cuatro tokens de registro, proyecta las caracteristicas de parche a anchura 512, aplica un lector de cross-attention con 32 queries y promedia las 32 salidas antes de la clasificacion.

Ambos probes se entrenaron con semilla 0 durante 100 epocas (5.000 pasos de optimizador para LP y 5.100 para AP) sobre el split de entrenamiento de 12.811 imagenes de ImageNet-1K empleado en el estudio. La evaluacion original uso 50.000 imagenes de validacion y un proceso por ejecucion. La verificacion de exportacion comparo cada modelo completo original contra el probe exportado sobre el backbone congelado en tres imagenes de validacion, con coincidencia exacta de los 3.000 logits por probe. No se documentan en la informacion disponible detalles sobre aumentos de datos, optimizador o composicion exacta del split mas alla del recuento.

## Capacidades

- Clasificacion de imagenes en 1.000 clases de ImageNet-1K mediante el probe lineal sobre la caracteristica CLS.
- Clasificacion mediante probe atencional con lector de cross-attention de 32 queries sobre tokens de parche.
- Extraccion de representaciones visuales a traves del backbone DINOv3 congelado (uso como feature extractor).
- Evaluacion de calidad de representaciones auto-supervisadas en regimen de pocos datos (1 % de ImageNet-1K).
- Reproducibilidad de resultados: task_config.json incluye claves, formas, revision base y checksums SHA-256.
- No soporta generacion de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multimodales mas alla de la vision.
- No dispone de modo thinking, audio ni procesamiento de lenguaje natural.

## Casos de uso

- Reproduccion de resultados academicos: cargar los probes con safetensors.torch.load_file junto al backbone oficial congelado para verificar los valores top-1 de 81,36 % (LP) y 77,49 % (AP) reportados en el estudio.
- Auditoria de evaluaciones lineales: comparar el probe lineal publicado con implementaciones propias sobre el mismo split de 12.811 imagenes para validar pipelines de evaluacion few-shot.
- Investigacion en representaciones auto-supervisadas: usar el probe como referencia de hasta donde llega un backbone DINOv3 7B con solo un 1 % de datos etiquetados.
- Desarrollo de clasificadores de bajo coste: reutilizar el probe lineal como cabeza ligera sobre caracteristicas CLS congeladas en lugar de reentrenar el backbone completo.
- Estudio de mecanismos de readout: comparar el probe lineal (CLS) frente al atencional (parches con cross-attention) para analizar que informacion aporta cada tipo de agregacion.
- Validacion de exportaciones de pesos: emplear los checksums SHA-256 y la comprobacion de logits exactos como test de integridad en pipelines de publicacion de modelos.
- Docencia y formacion: ilustrar tecnicas de evaluacion lineal y atencional sobre backbones congelados con un caso reproducible y verificable.

## Benchmarks y rendimiento

| Probe | Readout | Top-1 en validacion original (%) |
|---|---|---:|
| Lineal (LP) | Cabeza lineal de 1.000 clases sobre CLS final normalizado en L2 | 81,36 |
| Atencional (AP) | Cross-attention de 32 queries sobre tokens de parche + cabeza de 1.000 clases | 77,49 |

Los valores proceden de las evaluaciones originales del estudio sobre las 50.000 imagenes de validacion de ImageNet-1K. No se han publicado en la informacion disponible resultados comparativos con otros modelos en este repositorio.

## Requisitos de hardware

- VRAM para los probes: minimima (los ficheros de cabezas son ligeros); el coste real lo determina el backbone DINOv3 ViT-7B congelado.
- Backbone de aproximadamente 7.000 millones de parametros: en fp16 requiere del orden de 14 GB solo para pesos, mas activaciones; se recomienda A100 40/80 GB o H100 para inferencia comoda a resoluciones altas.
- En GPU de consumo (RTX 4090 de 24 GB) el backbone en fp16 puede caber con batch pequeno, pero las activaciones a resolucion de entrenamiento pueden agotar memoria; en cuantizacion de 8 bits es mas viable.
- Despliegue: carga mediante safetensors.torch.load_file para los probes y el pipeline de transformers o el codigo oficial de DINOv3 para el backbone; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, orientados a modelos de lenguaje.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gatheluck/dinov3-7b-imagenet1k-1percent-probes | Probes ligeros sobre backbone ViT-7B | Imagen ViT/16 | 81,36 % top-1 (LP) y 77,49 % (AP) en ImageNet-1K 1 % | DINOv3 License | Hugging Face |
| facebook/dinov3-vit7b16-pretrain-lvd1689m | Aproximadamente 7.000 M | Imagen ViT/16 | Backbone base; sin cabeza de clasificacion | DINOv3 License | Hugging Face |
| CLIP ViT-L/14 | Aproximadamente 428 M | Imagen + texto | Clasificacion zero-shot; no comparable directamente en este protocolo | MIT (segun version) | Hugging Face / OpenAI |

La comparacion con modelos de lenguaje no aplica. Frente a otros backbones visuales, la diferencia clave es el regimen de evaluacion few-shot (1 % de ImageNet-1K) y el hecho de que este repositorio solo publica los readouts, no el modelo completo.

## Limitaciones y advertencias

- No es un modelo autonomo: sin el backbone facebook/dinov3-vit7b16-pretrain-lvd1689m en la revision indicada los pesos no son utilizables.
- Los probes estan entrenados exclusivamente para las 1.000 clases de ImageNet-1K; no generalizan a otras taxonomias sin reentrenamiento.
- Solo se publica una semilla (seed 0); no hay estimacion de varianza entre semillas en la informacion disponible.
- El split de entrenamiento es de 12.811 imagenes, muy reducido; el rendimiento en dominios distintos a ImageNet puede degradarse.
- Licencia DINOv3 License: es necesario revisar sus terminos antes de cualquier uso comercial; no es una licencia permisiva tipo MIT o Apache.
- El repositorio no incluye imagenes, anotaciones, estado del optimizador ni el backbone; hay que obtenerlos por separado.
- Riesgo de alucinacion no aplica (no es generativo), pero si de sobreinterpretar los resultados: las cifras corresponden a un protocolo concreto de evaluacion y no a un uso general.
- No se documentan sesgos especificos de los probes; los sesgos del backbone DINOv3 dependen de su dataset de preentrenamiento LVD-1689M.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/gatheluck/dinov3-7b-imagenet1k-1percent-probes
- Backbone base: https://huggingface.co/facebook/dinov3-vit7b16-pretrain-lvd1689m
- Revision del backbone indicada: https://huggingface.co/facebook/dinov3-vit7b16-pretrain-lvd1689m/tree/b80367753773648a6793235ab9c65cdbb029506f
- Estudio de referencia: https://gatheluck.github.io/VisionModelBaselines/
- Fichero de configuracion de tarea: ./task_config.json (dentro del repositorio)
- Pesos del probe lineal: ./weights/lp-seed-0.safetensors (dentro del repositorio)
- Pesos del probe atencional: ./weights/ap-seed-0.safetensors (dentro del repositorio)
- Licencia DINOv3: ./LICENSE (dentro del repositorio)
- Aviso de atribucion: ./NOTICE (dentro del repositorio)
