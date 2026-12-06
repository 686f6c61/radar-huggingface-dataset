# canvit/probe-ade20k-40k-dv3s-192px

## Resumen

`canvit/probe-ade20k-40k-dv3s-192px` es una sonda lineal (linear probe) de segmentación semántica entrenada sobre características congeladas de DINOv3 ViT-S/16 a 192 píxeles de resolución, evaluada sobre el conjunto ADE20K (150 clases). No es un modelo generativo ni un transformer completo: es un cabezal de segmentación ligero que consume los parches de características que produce DINOv3 y devuelve logits por clase y por parche. Lo desarrolla el equipo de CanViT (Yohaï-Eliel Berreby, Sabrina Du, Audrey Durand y B. Suresh Krishna), en el contexto del paper «CanViT: Toward Active-Vision Foundation Models» presentado en NeurIPS 2026.

Su relevancia es metodológica: sirve como referencia pasiva de visión para comparar contra CanViT, un modelo de visión activa que observa la escena mediante una secuencia de «glimpses» y la reconstruye en un lienzo global. La sonda aísla la calidad de las características de DINOv3 en una tarea densa (segmentación) bajo un protocolo de probing estandarizado, de modo que cualquier mejora atribuible a la arquitectura activa de CanViT pueda medirse contra una línea base reproducible.

El modelo es extremadamente pequeño (59.286 parámetros según el safetensors del repositorio) y su licencia es MIT, aunque las características subyacentes de DINOv3 están sujetas a la DINOv3 License de Meta. El repositorio tiene 70 descargas y 0 likes en el momento de la consulta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Sonda lineal sobre DINOv3 ViT-S/16 congelado: dropout + BatchNorm + convolución 1×1 |
| Parámetros totales | 59.286 (solo la sonda; el extractor DINOv3 ViT-S/16 se carga por separado) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada de imagen fija de 192×192 px, parches de 16 px → rejilla 12×12) |
| Tipos de cuantización | no disponible (entrenado en bfloat16 autocast; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible (modelo de visión, sin capacidades lingüísticas) |
| Licencia | MIT (la sonda); DINOv3 License para el extractor DINOv3 subyacente |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La sonda es un cabezal mínimo: dropout (p=0.1), BatchNorm y una convolución 1×1 que proyecta las 384 dimensiones de cada parche DINOv3 ViT-S/16 a 150 clases de ADE20K. Las características del extractor permanecen congeladas durante todo el entrenamiento; solo se optimizan los 59.286 parámetros del cabezal. La entrada es una imagen RGB de 192×192 px, que DINOv3 convierte en una rejilla de 12×12 parches de 384 dimensiones.

El entrenamiento se realizó durante 40.000 pasos con batch size 16, optimizador AdamW (learning rate máximo 0,0003, weight decay 0,001), warmup lineal de 1.500 pasos seguido de decaimiento coseno, y precisión bfloat16 con autocast. La aumentación sigue las transformaciones de segmentación de DINOv3: scale jitter de factor 0,5 a 2, recortes aleatorios de 512 px con rechazo por ratio de clase, volteos horizontales con probabilidad 0,5 y distorsión fotométrica. Los pesos publicados corresponden al paso 30.000, seleccionado por mIoU en el split de validación de ADE20K, no al paso final.

## Capacidades

- Segmentación semántica densa sobre 150 clases de ADE20K a partir de una imagen de 192×192 px.
- Extracción de logits por parche: la salida tiene forma `[1, 150, 12, 12]`, es decir, una distribución de clase por cada parche de 16×16 px.
- Reutilización de características DINOv3 ViT-S/16, lo que permite integrar la sonda en pipelines que ya cargan el extractor.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües ni de generación de texto.
- No dispone de modo thinking, visión general, audio ni otras modalidades.
- Funciona como referencia pasiva («passive-vision reference») para comparativas controladas contra modelos de visión activa como CanViT.

## Casos de uso

- Evaluación comparativa de extractores de visión: la sonda permite medir la calidad de las características de DINOv3 ViT-S/16 en segmentación semántica bajo un protocolo fijo, útil para comparar checkpoints o variantes del extractor sin reentrenar un decodificador completo.
- Línea base en investigación de visión activa: sirve como referencia pasiva contra la que se mide CanViT en el paper, de modo que un investigador puede reproducir la comparación con el mismo protocolo de probing.
- Prototipado rápido de segmentación de escenas interiores y exteriores: al ser un cabezal de 59.286 parámetros, se puede cargar y ejecutar en CPU para experimentos exploratorios sobre las 150 clases de ADE20K.
- Validación de pipelines de preprocesado: al aceptar únicamente imágenes de 192×192 px, es útil para comprobar que el redimensionado, la normalización y el troceado en parches de un pipeline de inferencia producen las formas esperadas.
- Docencia y demostraciones de linear probing: el modelo ilustra de forma compacta cómo evaluar representaciones congeladas con un cabezal mínimo y un protocolo de entrenamiento documentado paso a paso.
- Integración en sistemas de anotación asistida: los logits por parche pueden usarse para preetiquetar regiones de una imagen antes de la revisión humana, siempre que el dominio se parezca al de ADE20K.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica que el checkpoint publicado (paso 30.000) se seleccionó por mIoU en el split de validación de ADE20K, pero no se proporciona el valor numérico de esa métrica ni comparaciones con otras sondas o modelos.

## Requisitos de hardware

- VRAM estimada para la sonda: inferior a 1 GB; los 59.286 parámetros ocupan unos 0,24 MB en bfloat16 o float32.
- VRAM para el extractor DINOv3 ViT-S/16: aproximadamente 1-2 GB en bfloat16 para inferencia por lotes pequeños, dependiendo del tamaño de lote y de la implementación.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; una RTX 3060, RTX 4090, A100 o H100 son suficientes y en la mayoría de casos sobredimensionadas.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna; también es viable en CPU para inferencia puntual, como muestra el ejemplo de la model card con `torch.device("cpu")`.
- Opciones de despliegue: la librería `canvit-pytorch>=0.2` junto con `transformers` para cargar DINOv3; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `canvit/probe-ade20k-40k-dv3s-192px` | 59.286 (sonda) + DINOv3 ViT-S/16 | Imagen 192×192 px | Segmentación semántica ADE20K (150 clases) | MIT (sonda); DINOv3 License (extractor) | Hugging Face, 70 descargas |
| Sondas ADE20K sobre otros extractores (p. ej. DINOv2 ViT-S/14) | no disponible | no disponible | Segmentación semántica ADE20K | depende del extractor | no disponible en la información proporcionada |
| CanViT (modelo de visión activa del mismo equipo) | no disponible | no disponible | Visión activa con secuencia de glimpses | no disponible | checkpoints en `huggingface.co/canvit` |

No se dispone de datos numéricos de rendimiento para establecer una comparación cuantitativa con alternativas; la comparativa anterior es meramente estructural.

## Limitaciones y advertencias

- La sonda solo produce segmentación a 192×192 px y con una rejilla de 12×12 parches; la resolución espacial de salida es muy baja y requiere postprocesado para máscaras de alta resolución.
- Está entrenada exclusivamente sobre ADE20K (150 clases de escenas), por lo que su vocabulario y dominio son limitados; no generaliza a clases fuera de ese conjunto.
- Depende de la versión del extractor DINOv3 ViT-S/16 y de la API de `canvit-pytorch`; la model card advierte que con `canvit-pytorch<0.2` hay que pasar `revision="canvit-pytorch-0.1"` a `from_pretrained`.
- La licencia MIT cubre solo la sonda; el uso del extractor DINOv3 está sujeto a la DINOv3 License de Meta, que puede imponer restricciones adicionales para uso comercial.
- No se documentan sesgos específicos ni tasas de alucinación, pero al ser un modelo discriminativo de visión no genera texto y el riesgo de alucinación lingüística no aplica; sí puede producir segmentaciones erróneas en escenas fuera de distribución.
- No hay métricas publicadas de mIoU en la información disponible, lo que impide estimar su calidad absoluta sin ejecutar una evaluación propia.
- El modelo tiene un uso muy específico (investigación y evaluación de representaciones); no está pensado como componente de producción para segmentación de propósito general.

## Enlaces

- Hugging Face: https://huggingface.co/canvit/probe-ade20k-40k-dv3s-192px
- Modelo base DINOv3 ViT-S/16: https://huggingface.co/facebook/dinov3-vits16-pretrain-lvd1689m
- Paper en OpenReview (NeurIPS 2026): https://openreview.net/forum?id=cnV9GA4pKU
- arXiv: https://arxiv.org/abs/2603.22570
- Código: https://github.com/m2b3/CanViT
- Página del proyecto: https://m2b3.github.io/CanViT/
- Checkpoints del proyecto: https://huggingface.co/canvit
- Licencia DINOv3: https://github.com/facebookresearch/dinov3/blob/main/LICENSE.md
- Dataset ADE20K (scene_parse_150): https://huggingface.co/datasets/zhoubolei/scene_parse_150
