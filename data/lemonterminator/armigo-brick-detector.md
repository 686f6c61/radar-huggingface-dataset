# LemonTerminator/armigo-brick-detector

## Resumen

Armigo CrossNet (v7bot) es un detector de defectos de ladrillo en miniatura desarrollado por LemonTerminator, diseñado para localizar una cruz negra sobre un ladrillo de juguete a partir de un recorte cuadrado de una sola cámara. Forma parte del bucle de clasificación del proyecto Armigo, en el que un brazo robótico SO-101 inspecciona cada ladrillo y lo deposita en uno de dos cuencos según la detección.

El modelo no es un transformer generativo, sino un clasificador de imagen basado en una backbone ResNet-50 ancha preentrenada en ImageNet (`timm/wide_resnet50_2.racm_in1k`), congelada, sobre la que se añaden adaptadores LoRA de rango 8 en las capas layer2 y layer3, más dos cabezas: una de imagen y otra de parches (patch head). El repositorio contiene únicamente los adaptadores y las cabezas (0,93 M de parámetros, 3,8 MB); la backbone se descarga vía `timm`.

Su relevancia es acotada: es un componente de un pipeline de robótica simulado, con licencia Apache-2.0, útil como referencia de cómo aplicar LoRA a un clasificador pequeño para detección de defectos en contextos de fabricación o inspección visual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN (wide_resnet50_2 de timm) con adaptadores LoRA y dos cabezas (imagen y parches) |
| Parametros totales | 0,93 M en adaptadores y cabezas (la backbone congelada se descarga aparte) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (entrada: recorte RGB cuadrado de un ladrillo) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de vision, sin texto) |
| Licencia | apache-2.0 |
| Formato de pesos | `.pt` (PyTorch) para `head-lora-v7bot.pt`; configuración en `sup-v7bot.json` y definición en `crossnet.py` |

## Arquitectura y entrenamiento

La arquitectura parte de `timm/wide_resnet50_2.racm_in1k`, una ResNet-50 ancha preentrenada en ImageNet. Sobre esa backbone congelada se aplican adaptadores LoRA de rango 8 en las capas layer2 y layer3, y se añaden dos cabezas: una cabeza de imagen (clasificación global del recorte) y una cabeza de parches (detección localizada de la cruz). El repositorio solo publica los adaptadores y las cabezas; la backbone se obtiene a través de `timm`.

El entrenamiento se realizó exclusivamente con datos renderizados (simulación). No se dispone de información sobre el número de tokens, composición del dataset, ni si se emplearon técnicas de ajuste fino adicionales más allá del LoRA. La librería declarada es `timm`, el pipeline es `image-classification` y el modelo base está marcado como `adapter` de `timm/wide_resnet50_2.racm_in1k`.

## Capacidades

- Clasificación de imagen binaria: detecta la presencia de una cruz negra en un recorte cuadrado RGB de un ladrillo.
- Detección localizada mediante la patch head, que permite puntuar regiones del recorte.
- Umbrales por cámara almacenados en `sup-v7bot.json` (top y wrist_cam) para el bucle de clasificación del brazo SO-101.
- Puntuación: un valor `u >= 0` se interpreta como alarma.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No dispone de modo de pensamiento, visión general, audio ni generación de texto.

## Casos de uso

- Inspección visual en línea de producción simulada: el modelo puntúa cada recorte de ladrillo y activa una alarma si `u >= 0`, integrándose en el bucle de clasificación del brazo SO-101 para separar ladrillos con cruz de ladrillos limpios.
- Detección de defectos en fabricación con datos sintéticos: sirve como base para entrenar adaptadores LoRA sobre backbones congeladas cuando no se dispone de imágenes reales etiquetadas.
- Prototipado de robótica de bajo coste: al requerir solo 3,8 MB de adaptadores y una backbone descargable, puede desplegarse en un ordenador de escritorio junto a un brazo SO-101 para pruebas de laboratorio.
- Clasificación por cámara dual: los umbrales por cámara (`top` y `wrist_cam`) permiten adaptar la sensibilidad a la perspectiva de cada sensor en una misma línea.
- Referencia para pipelines de inspección con LoRA: el código `crossnet.py` es autocontenido y muestra cómo combinar una backbone de `timm` con adaptadores y cabezas para detección de defectos.
- Evaluación de detección de objetos pequeños: la patch head y las métricas por rango de píxeles visibles (25–60, 60–150, 150+) permiten estudiar el rendimiento en función del tamaño del defecto.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre recortes de test simulados de layouts no vistos: 897 recortes con cruz visible y 2.078 recortes limpios, con una única umbralización agrupada para la patch head.

| Categoría | Recall | Tasa de falsos positivos | AUROC |
|---|---:|---:|---:|
| Todos | 88,4 % (793/897) | 1,8 % (38/2078) | 0,950 |
| 25–60 píxeles de defecto visibles | 63,6 % | no disponible | no disponible |
| 60–150 píxeles de defecto visibles | 94,1 % | no disponible | no disponible |
| 150 o más píxeles de defecto visibles | 99,8 % | no disponible | no disponible |

El bucle completo utiliza ambas cabezas con los umbrales por cámara de `sup-v7bot.json`, por lo que sus tasas a vista única difieren de esta tabla. El 90,4 % citado en la página del proyecto corresponde a un modelo distinto, de 384 píxeles. Los cruces pequeños son el punto débil del detector.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible explícitamente; con una backbone wide_resnet50_2 congelada y 0,93 M de parámetros en adaptadores y cabezas, la inferencia cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no hay recomendaciones publicadas; por tamaño, cualquier GPU con al menos unos pocos GB de VRAM es suficiente (RTX 3060, RTX 4090, A100, H100).
- Cabe en GPU consumer: sí, con amplio margen.
- Opciones de despliegue: PyTorch + `timm` + `numpy` + `pillow` (según la model card); no se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se han publicado comparativas con modelos similares en la información disponible. El modelo es un adaptador LoRA específico para una tarea de detección de defectos sobre una backbone concreta (`timm/wide_resnet50_2.racm_in1k`), por lo que no hay alternativas directamente equivalentes documentadas en la información proporcionada.

## Limitaciones y advertencias

- Solo simulación: todos los datos de entrenamiento y test son renderizados; el bucle completo de clasificación no se ha ejecutado en un robot real.
- No se publican registros por episodio de las pruebas en lazo cerrado.
- Los cruces pequeños son el punto débil: recall del 63,6 % en el rango de 25–60 píxeles de defecto visibles.
- El rendimiento reportado en la tabla corresponde a una única umbralización agrupada de la patch head; el bucle real usa ambas cabezas y umbrales por cámara, con tasas distintas.
- El 90,4 % de la página del proyecto pertenece a un modelo diferente (384 píxeles), no a este.
- Sin información sobre sesgos, alucinación o cobertura multilingüe (no aplica al ser un clasificador de imagen).
- Licencia Apache-2.0: permite uso comercial con las obligaciones habituales de atribución y aviso de licencia.
- Al ser un componente de un pipeline robótico concreto, su uso fuera de ese contexto (otros objetos, otras cámaras, otras condiciones de iluminación) no está validado.

## Enlaces

- Hugging Face: https://huggingface.co/LemonTerminator/armigo-brick-detector
- Demo y write-up: https://lemonterminator.github.io/Armigo/
- Código (Apache-2.0): https://github.com/Lemonterminator/Armigo/tree/0e48e364e836308510df40f7b3a0f412b4d4a0e3
- Instrucciones del agente de inspección: https://github.com/Lemonterminator/Armigo#run-the-inspection-agent
