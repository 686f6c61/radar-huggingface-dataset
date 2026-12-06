# canvit/probe-ade20k-40k-s1024-c64-abl-baseline

## Resumen

`canvit/probe-ade20k-40k-s1024-c64-abl-baseline` es una sonda (probe) lineal de segmentacion semantica entrenada sobre las caracteristicas congeladas del modelo base `canvit/canvitb16-abl-baseline-2026-03-02`, un Canvas Vision Transformer (CanViT) desarrollado por el equipo CanViT y presentado en NeurIPS 2026. No es un modelo generativo ni un modelo de lenguaje: es un cabezal de segmentacion que se acopla a las representaciones internas del backbone visual para evaluar su calidad mediante el protocolo de probing del paper.

El modelo base CanViT es un foundation model de vision activa: procesa una escena a traves de una secuencia de "glimpses" (vistas parciales) y acumula la informacion en un canvas de 64 x 64 que actua como memoria espacial de toda la escena. Esta sonda concreta evalua hasta que punto ese canvas contiene informacion semantica util para segmentacion, proyectandolo a 150 clases de ADE20K con una convolucion 1 x 1.

Su relevancia es metodologica: sirve como referencia (baseline) reproducible para medir la calidad de las representaciones de CanViT en segmentacion semantica con un protocolo controlado, y como componente listo para usar en pipelines de segmentacion que ya operen con el backbone CanViT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sonda lineal sobre el canvas de CanViT: LayerNorm, dropout, BatchNorm y convolucion 1 x 1 |
| Parametros totales | 159.894 (solo la sonda; el backbone CanViT-B/16 se descarga aparte) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; el canvas es una rejilla de 64 x 64 posiciones |
| Tipos de cuantizacion | no disponible (pesos en safetensors, entrenados con autocast bfloat16) |
| Idiomas soportados | no disponible (modelo de vision, sin capacidades linguisticas) |
| Licencia | MIT (el backbone CanViT se destila de DINOv3, sujeto a la DINOv3 License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La sonda es un cabezal minimo: LayerNorm sobre las caracteristicas del canvas, dropout de 0,1, BatchNorm y una convolucion 1 x 1 que mapea a las 150 clases de ADE20K. El backbone permanece congelado durante todo el entrenamiento; solo se optimiza el cabezal. Las caracteristicas de entrada son el canvas de 64 x 64 del checkpoint `canvitb16-abl-baseline-2026-03-02`.

El entrenamiento se realizo durante 40.000 pasos con batch size 16, optimizador AdamW (learning rate pico 0,0003, weight decay 0,001), warmup lineal de 1.500 pasos y decaimiento coseno. Cada rollout simula 10 glimpses de 128 px con viewpoints R-IID sobre escenas de 1024 px, replicando el regimen de vision activa del modelo base. Se aplicaron las transformaciones de segmentacion de DINOv3: scale jitter de factor 0,5 a 2, recortes aleatorios de 1024 px con rechazo por proporcion de clases, volteo horizontal con probabilidad 0,5 y distorsion fotometrica. Los pesos publicados corresponden al paso 39.000, seleccionado por mIoU en validacion de ADE20K. El dataset es `zhoubolei/scene_parse_150` (ADE20K).

## Capacidades

- Segmentacion semantica densa en 150 clases de ADE20K sobre la rejilla de 64 x 64 del canvas.
- Evaluacion de representaciones: mide la informacion semantica contenida en el canvas congelado de CanViT.
- Integracion con el regimen de vision activa: acepta glimpses muestreados en viewpoints arbitrarios y un estado de canvas persistente.
- Extraccion de etiquetas por clase mediante `CLASS_NAMES` del paquete `canvit-pytorch`.
- No soporta generacion de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingues.
- No incluye modo thinking, vision general, audio ni ninguna capacidad fuera de la segmentacion.

## Casos de uso

- Referencia reproducible para investigacion: usar esta sonda como baseline fijo al comparar nuevas variantes de backbone CanViT o de protocolos de probing, gracias a que el checkpoint y la configuracion de entrenamiento estan documentados paso a paso.
- Segmentacion de escenas en pipelines existentes de CanViT: si ya se dispone del backbone `canvitb16-abl-baseline-2026-03-02`, esta sonda se carga con `from_pretrained_with_probe` y produce logits de 150 clases sin reentrenar nada.
- Analisis de memoria espacial: inspeccionar los logits por posicion del canvas para estudiar que zonas de la escena retiene el modelo tras una secuencia de glimpses, util en investigacion sobre vision activa.
- Prototipado rapido de tareas derivadas: al ser una convolucion 1 x 1 sobre caracteristicas congeladas, sirve como punto de partida barato antes de invertir en un decodificador completo.
- Evaluacion de robustez ante viewpoints: repetir la inferencia con distintas secuencias de glimpses R-IID para medir la estabilidad de la segmentacion frente al orden de observacion.
- Docencia y divulgacion: ejemplo compacto (159.894 parametros) de probing lineal sobre un foundation model, adecuado para explicar protocolos de evaluacion en vision.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que el checkpoint del paso 39.000 se selecciono por mIoU en validacion de ADE20K, pero no se proporciona el valor numerico ni comparaciones con otras sondas.

## Requisitos de hardware

- VRAM estimada para la sonda: despreciable (159.894 parametros, menos de 1 MB en bfloat16).
- El coste real lo determina el backbone CanViT-B/16, que debe cargarse junto con la sonda; no se dispone de cifras de VRAM del backbone en la informacion proporcionada.
- GPU recomendadas: no disponible. El ejemplo oficial usa `torch.inference_mode()` con autocast bfloat16, lo que sugiere GPUs con soporte de bfloat16 (Ampere o posteriores, p. ej. A100, H100, RTX 30xx/40xx).
- Compatibilidad con GPU de consumo: probable para el backbone B/16 en precision reducida, pero no confirmada en la informacion disponible.
- Opciones de despliegue: paquete `canvit-pytorch>=0.2` (instalable con `uv add`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye otras sondas ADE20K comparables ni resultados numericos de alternativas. Como referencia estructural, la sonda se evalua contra el propio backbone sin probe y contra otras variantes del repositorio `canvit` en Hugging Face, pero no se aportan cifras.

## Limitaciones y advertencias

- No es un modelo autonomo: requiere descargar y ejecutar el backbone `canvitb16-abl-baseline-2026-03-02` ademas de la sonda.
- Resolucion de salida fija de 64 x 64 sobre el canvas, muy inferior a la resolucion de entrada de 1024 px; las mascaras son gruesas y requieren postprocesado para uso pixel-perfect.
- Entrenada exclusivamente en ADE20K (150 clases de escenas interiores y exteriores); no generaliza a clases fuera de ese vocabulario.
- El backbone se destila de DINOv3, cuya licencia (DINOv3 License) puede imponer condiciones adicionales al uso del conjunto, aunque la sonda se publique como MIT.
- Riesgo de alucinacion en sentido figurado: al ser una sonda lineal sobre caracteristicas congeladas, puede asignar clases de forma erratica en regiones ambiguas u oclusiones, sin mecanismo de calibracion de confianza documentado.
- Sin datos publicados de mIoU, latencia ni robustez; no se recomienda para produccion sin una evaluacion propia previa.
- No apta para tareas de lenguaje, dialogo, codigo ni agentes.

## Enlaces

- Hugging Face: https://huggingface.co/canvit/probe-ade20k-40k-s1024-c64-abl-baseline
- Modelo base: https://huggingface.co/canvit/canvitb16-abl-baseline-2026-03-02
- Paper (NeurIPS 2026): https://openreview.net/forum?id=cnV9GA4pKU
- arXiv: https://arxiv.org/abs/2603.22570
- Codigo: https://github.com/m2b3/CanViT
- Project page: https://m2b3.github.io/CanViT/
- Checkpoints CanViT: https://huggingface.co/canvit
- Dataset ADE20K: https://huggingface.co/datasets/zhoubolei/scene_parse_150
- DINOv3: https://github.com/facebookresearch/dinov3
- Licencia DINOv3: https://github.com/facebookresearch/dinov3/blob/main/LICENSE.md
