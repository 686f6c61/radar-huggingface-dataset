# canvit/probe-ade20k-40k-dv3s-256px

## Resumen

`canvit/probe-ade20k-40k-dv3s-256px` es una sonda lineal (linear probe) de segmentacion semantica entrenada sobre caracteristicas congeladas de DINOv3 ViT-S/16 a 256 px, evaluada en el conjunto ADE20K. No es un modelo generativo ni un modelo de vision completo: es un cabezal de segmentacion ligero que se apoya en un backbone congelado y sirve como referencia de "vision pasiva" dentro del proyecto CanViT (Canvas Vision Transformer), un modelo de vision activa presentado en NeurIPS 2026.

El modelo lo desarrolla el equipo de CanViT (Yohai-Eliel Berreby, Sabrina Du, Audrey Durand y B. Suresh Krishna) y su funcion es proporcionar una linea base reproducible: dado un backbone DINOv3 ViT-S/16, medir hasta donde llega una sonda lineal estandar en segmentacion semantica de 150 clases sobre ADE20K. Es relevante porque permite comparar de forma controlada el paradigma de vision pasiva (una sola imagen completa) frente al de vision activa de CanViT (secuencia de glimpses sobre un canvas).

El checkpoint publicado contiene 59.286 parametros, corresponde al paso 28.000 de un entrenamiento de 40.000 pasos (seleccionado por mIoU en validacion de ADE20K) y se distribuye en formato safetensors bajo licencia MIT. El repositorio ocupa menos de 0,1 GB, ya que solo almacena los pesos de la sonda, no el backbone.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sonda lineal sobre caracteristicas congeladas de DINOv3 ViT-S/16: dropout, BatchNorm y convolucion 1x1 |
| Parametros totales | 59.286 (solo la sonda; el backbone DINOv3 ViT-S/16 se carga aparte) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada de 256x256 px en parches de 16x16, rejilla de 16x16) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, entrenados con autocast bfloat16) |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | MIT (el backbone DINOv3 subyacente se rige por la DINOv3 License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La sonda es un cabezal minimo: dropout con probabilidad 0,1, BatchNorm y una convolucion 1x1 que proyecta los 384 canales de los parches de DINOv3 ViT-S/16 a las 150 clases de ADE20K. La entrada son las caracteristicas de parche de imagenes de 256 px, reorganizadas en una rejilla de 16x16, y la salida son logits de forma [1, 150, 16, 16]. El backbone DINOv3 permanece completamente congelado durante el entrenamiento.

El entrenamiento se realizo durante 40.000 pasos con batch size 16, optimizador AdamW (learning rate pico 0,0003, weight decay 0,001), calentamiento lineal de 1.500 pasos seguido de decaimiento coseno y autocast en bfloat16. Las aumentaciones siguen las transformaciones de segmentacion de DINOv3: scale jitter de factor 0,5 a 2, recortes aleatorios de 512 px con rechazo por proporcion de clases, volteos horizontales con probabilidad 0,5 y distorsion fotometrica. Los pesos publicados son el paso 28.000, elegido por mIoU en el split de validacion de ADE20K, no el paso final.

## Capacidades

- Segmentacion semantica densa de 150 clases sobre imagenes de 256x256 px, en formato de mapa de logits por parche.
- Extraccion de caracteristicas visuales mediante DINOv3 ViT-S/16 como backbone congelado.
- Servir como referencia reproducible de vision pasiva para comparaciones con CanViT.
- No soporta generacion de texto, razonamiento, codigo ni matematicas.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Sin capacidades multilingues (no procesa lenguaje).
- Sin modo thinking, vision generativa ni audio.

## Casos de uso

- Linea base de segmentacion semantica: usar la sonda para obtener un mapa de 150 clases sobre ADE20K y comparar contra el modelo de vision activa CanViT en igualdad de condiciones de backbone y protocolo.
- Investigacion en representaciones visuales: medir la calidad de las caracteristicas de DINOv3 ViT-S/16 con una sonda lineal estandar, sin reentrenar el backbone.
- Prototipado rapido de segmentacion: al tener solo 59.286 parametros, la sonda se carga y ejecuta en CPU en milisegundos, lo que permite iterar sobre pipelines de preprocesado sin GPU.
- Evaluacion de protocolos de aumentacion: el checkpoint permite reproducir el protocolo de probing del paper y comprobar el efecto de las transformaciones de DINOv3 sobre el mIoU.
- Docencia y divulgacion: ejemplo minimo y legible de como se evalua un backbone congelado mediante una sonda lineal en una tarea densa.
- Verificacion de reproducibilidad: al estar fijado el paso 28.000 y documentarse hiperparametros, sirve para validar reimplementaciones de `canvit-pytorch`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que el paso 28.000 se selecciono por mIoU en validacion de ADE20K, pero no se proporciona el valor numerico ni comparaciones con otras sondas.

## Requisitos de hardware

- VRAM estimada para la sonda: menos de 10 MB; el consumo real lo domina el backbone DINOv3 ViT-S/16 (del orden de cientos de MB en bfloat16).
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM para ejecutar backbone y sonda; A100, H100, RTX 4090, RTX 3090 o superiores no son necesarias pero funcionan.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna; tambien funciona en CPU, como muestra el ejemplo de la model card con `torch.device("cpu")`.
- Opciones de despliegue: `canvit-pytorch>=0.2` junto con `transformers` para cargar DINOv3; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no son aplicables a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| canvit/probe-ade20k-40k-dv3s-256px | 59.286 (sonda) | Segmentacion semantica ADE20K | 256x256 px | MIT | Hugging Face |
| Backbone DINOv3 ViT-S/16 | no disponible en la informacion | Caracteristicas visuales generales | no disponible | DINOv3 License | Hugging Face |
| CanViT (modelo de vision activa) | no disponible en la informacion | Vision activa con canvas | no disponible | no disponible | Hugging Face (organizacion canvit) |

No se dispone de datos de rendimiento de estos modelos en la informacion proporcionada, por lo que la comparacion se limita a parametros, tarea y licencia.

## Limitaciones y advertencias

- Solo segmenta las 150 clases de ADE20K; no generaliza a otras taxonomias sin reentrenar la sonda.
- Entrada fija de 256x256 px con parches de 16x16; resoluciones distintas requieren adaptar el preprocesado.
- No es un modelo autonomo: depende del backbone `facebook/dinov3-vits16-pretrain-lvd1689m`, cuyos pesos se rigen por la DINOv3 License y no por la MIT de la sonda.
- El checkpoint publicado es el paso 28.000, no el final del entrenamiento; no debe asumirse que sea el optimo absoluto.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si puede producir segmentaciones erroneas en clases poco representadas de ADE20K.
- No se documentan sesgos especificos; al heredar las caracteristicas de DINOv3, puede arrastrar los sesgos del dataset de preentrenamiento del backbone.
- Para uso comercial, verificar la compatibilidad de la DINOv3 License con el producto, ademas de la licencia MIT de la sonda.
- La libreria `canvit-pytorch` 0.1 requiere `revision="canvit-pytorch-0.1"` en `from_pretrained`; con versiones anteriores a 0.2 el codigo de ejemplo no funciona tal cual.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/canvit/probe-ade20k-40k-dv3s-256px
- Backbone DINOv3 ViT-S/16: https://huggingface.co/facebook/dinov3-vits16-pretrain-lvd1689m
- Paper (NeurIPS 2026, OpenReview): https://openreview.net/forum?id=cnV9GA4pKU
- arXiv: https://arxiv.org/abs/2603.22570
- Codigo: https://github.com/m2b3/CanViT
- Pagina del proyecto: https://m2b3.github.io/CanViT/
- Checkpoints de CanViT: https://huggingface.co/canvit
- Licencia DINOv3: https://github.com/facebookresearch/dinov3/blob/main/LICENSE.md
- Dataset ADE20K (scene_parse_150): https://huggingface.co/datasets/zhoubolei/scene_parse_150
