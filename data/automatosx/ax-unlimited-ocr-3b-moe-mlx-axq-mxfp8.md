# AutomatosX/AX-Unlimited-OCR-3B-MoE-MLX-AXQ-MXFP8

## Resumen

AX-Unlimited-OCR-3B-MoE-MLX-AXQ-MXFP8 es un empaquetado cuantizado en formato MLX del modelo baidu/Unlimited-OCR, un modelo de vision-lenguaje especializado en reconocimiento optico de caracteres (OCR) y conversion de imagenes de documentos a texto. Lo publica AutomatosX como parte de su linea de empaquetados AXQuant (AXQ), orientada a ejecutar modelos en Apple Silicon mediante la libreria MLX y MLX-VLM. El modelo base pertenece a Baidu y se distribuye bajo licencia MIT.

El paquete aplica cuantizacion MXFP8 (grupo de 32) a los expertos de lenguaje, las capas de atencion, las MLP y los embeddings, manteniendo en BF16 los dos codificadores de vision (CLIP y SAM), el proyector, las normas, los routers del MoE y la cabeza del modelo de lenguaje. El resultado medido es de 9,57 bits por peso (BPW) sobre 3.336.106.240 parametros (aproximadamente 3,3 mil millones), con un repositorio de 4 GB.

Es relevante porque permite desplegar un OCR multimodal con arquitectura MoE en hardware de Apple mediante MLX, sin necesidad de GPUs NVIDIA. No obstante, el propio autor lo etiqueta explicitamente como evidencia de desarrollo y no como una version certificada: no reclama exactitud OCR, no declara resultados de benchmarks y anuncia una reconstruccion futura del paquete con una version mejorada de la herramienta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con mezcla de expertos (MoE); vision doble CLIP + SAM y torre de lenguaje MoE |
| Parametros totales | 3.336.106.240 (aproximadamente 3,3 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP8 (grupo 32) en expertos de lenguaje, atencion, MLP y embeddings; BF16 en vision, proyector, normas, routers y LM head; 9,57 BPW medidos |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (formato MLX, libreria mlx-vlm) |

## Arquitectura y entrenamiento

El modelo base es un sistema de vision-lenguaje con dos codificadores visuales (CLIP y SAM) y una torre de lenguaje con arquitectura de mezcla de expertos. En este empaquetado, los tensores de lenguaje, atencion, MLP y embeddings se han reempaquetado fisicamente a MXFP8 con grupo de 32; los codificadores de vision, el proyector, las normas, los routers del MoE y la cabeza del modelo de lenguaje se conservan en BF16. No hay tensores n-gram en esta familia, segun la auditoria de formato del autor.

La conversion se realizo con AXQuant 1.9.0 mediante el modo `plan-manual` y `convert --q-mode mxfp8` con la opcion `--allow-unmeasured`, partiendo de la version comunitaria MLX BF16 tokimoa/unlimited-ocr-mlx-bf16, que el autor verifico byte a byte contra los pesos originales de Baidu (592 comparaciones directas, 6 de convolucion transpuesta y 33 de expertos empaquetados, sin diferencias). La prueba de carga con mlx-vlm carga 616 modulos. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en el modelo base.

## Capacidades

- Conversion de imagenes de documentos a texto (OCR) mediante entrada image-text-to-text.
- Procesamiento multimodal con doble codificador visual (CLIP para semantica global y SAM para segmentacion y detalle espacial).
- Generacion de texto conversacional a partir de imagenes, segun el pipeline declarado.
- Razonamiento sobre contenido visual de documentos, sujeto a la precision del modelo base.
- Soporte de tool calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Capacidades especiales (modo thinking, audio): no disponible en la informacion proporcionada.

## Casos de uso

- Digitalizacion de facturas y albaranes: el modelo recibe la imagen del documento y devuelve el texto estructurado, aprovechando el codificador SAM para localizar regiones densas de texto y el CLIP para el contexto global de la pagina.
- Extraccion de texto de articulos cientificos escaneados: util para pipelines de investigacion que necesitan convertir PDFs con formulas y tablas a texto procesable en hardware Apple.
- Procesamiento por lotes en Mac: al estar empaquetado en MLX, permite ejecutar OCR sobre grandes volumenes de imagenes en un Mac Studio o MacBook con chip de la serie M, sin depender de servidores con GPU NVIDIA.
- Archivado y busqueda documental: integrado en un flujo que indexe documentos escaneados, el modelo genera el texto que alimenta el indice de busqueda, con la ventaja de un despliegue local que evita enviar documentos sensibles a la nube.
- Prototipado de aplicaciones de vision en Apple Silicon: desarrolladores que ya usan mlx-vlm pueden cargar este paquete directamente para validar flujos de OCR antes de decidir una solucion definitiva.
- Preprocesado para pipelines RAG sobre documentos fisicos: el texto extraido de imagenes se incorpora a una base vectorial, y el modelo actua como primer eslabon del pipeline en entornos locales.
- Evaluacion comparativa de cuantizaciones: investigadores que estudian el impacto de MXFP8 frente a BF16 en tareas de OCR pueden usar este paquete como referencia de desarrollo, aunque el autor no reclama metricas de calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor declara explicitamente que no reclama exactitud OCR ni puntuaciones en pruebas de documentos, y que el empaquetado es evidencia de desarrollo, no un certificado de calidad.

## Requisitos de hardware

- VRAM o memoria unificada estimada: el repositorio ocupa 4 GB, por lo que se necesita al menos esa cantidad de memoria unificada para cargar los pesos, mas el margen para activaciones y el contexto.
- Hardware objetivo: Apple Silicon con MLX (chips de la serie M). No esta pensado para GPUs NVIDIA ni para CUDA.
- GPU recomendadas: no aplica en el sentido tradicional; el equivalente seria un Mac con memoria unificada suficiente (16 GB o mas recomendable para trabajar con comodidad).
- Cabe en GPU de consumo: si, en el ecosistema Apple; en GPUs NVIDIA no es el formato nativo.
- Opciones de despliegue: mlx-vlm (verificado con carga de 616 modulos). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no soportan este formato de empaquetado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| AX-Unlimited-OCR-3B-MoE-MLX-AXQ-MXFP8 | 3,3 mil millones | no disponible | MLX safetensors, MXFP8 | MIT | Empaquetado de desarrollo para Apple Silicon |
| baidu/Unlimited-OCR | no disponible | no disponible | safetensors original | MIT (segun el paquete) | Modelo base de Baidu |
| tokimoa/unlimited-ocr-mlx-bf16 | no disponible | no disponible | MLX BF16 | no disponible | Remaster comunitario BF16 en el que se basa este paquete |

No se dispone de datos de rendimiento comparado entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Paquete de desarrollo: el autor lo describe como evidencia de desarrollo, no como certificado de calidad, y anuncia una reconstruccion futura que reemplazara los archivos actuales; conviene fijar un commit si se depende de el.
- Sin garantia de exactitud OCR: no se reclaman puntuaciones de precision ni resultados en pruebas de documentos.
- Vision no optimizada: los codificadores CLIP y SAM se conservan en BF16, por lo que no se benefician de la cuantizacion y dominan parte del coste de memoria.
- MXFP8 es un modo de reempaquetado fisico, no un metodo de planificacion medido; su impacto en la calidad frente a BF16 no esta cuantificado.
- Sin datos de sesgos, alucinacion, idiomas o contexto: la informacion disponible no permite evaluar estos aspectos.
- Dependencia del ecosistema Apple: el formato MLX limita el despliegue a hardware Apple Silicon con mlx-vlm.
- Licencia MIT: permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del modelo en produccion.
- La auditoria de formato remota no otorga un perfil de ejecucion oMLX/MTPLX ni una garantia de carga y generacion exitosas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/AutomatosX/AX-Unlimited-OCR-3B-MoE-MLX-AXQ-MXFP8
- Modelo base: https://huggingface.co/baidu/Unlimited-OCR
- Remaster MLX BF16 de referencia: https://huggingface.co/tokimoa/unlimited-ocr-mlx-bf16
