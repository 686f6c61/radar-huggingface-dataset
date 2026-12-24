# lincbrain/tracer-fiberseg

## Resumen

`lincbrain/tracer-fiberseg` es un conjunto de cinco modelos de segmentación 2D entrenados para delimitar fascículos de fibras marcados con trazadores en portaobjetos histológicos de campo oscuro con extensión `.jp2`. Lo desarrolla el equipo de LINC (Laboratory of Neuro Imaging) del departamento de neurociencia de la Universidad de California en Los Ángeles (UCLA). Resuelve un cuello de botella clásico en neurociencia de conexiones: anotar a mano el recorrido de trazadores axónicos en secciones de cerebro de primates es lento y poco reproducible. Los modelos producen una máscara binaria de probabilidad por píxel a 1/16 de la resolución nativa (unos 7 µm/px sobre escaneos de 0,44 µm/px) mediante ventana deslizante de 1024 px, y pueden exportar contornos de fascículo y contorno de tejido en formato Neurolucida `.ASC`.

Los cinco modelos alcanzan resultados diversos:

- **`nnunet`**: nnU-Net v2 en configuración 2D, ensemble de 5 folds.
- **`dino`**: encoder DINOv3 ViT-B/16 congelado de Meta más un decoder tipo U-Net.
- **`synthetic`**: UNet entrenado sobre 70 % datos sintéticos (Syntract) más 30 % reales (MF191).
- **`unet`** y **`unet_pretrained`**: UNet 2D con y sin preentrenamiento autosupervisado sobre portaobjetos sin etiquetar.

Los modelos esperan imágenes RGB de portaobjetos de campo oscuro, no texto. La licencia es mixta: MIT para todo el repositorio excepto el directorio `dino/`, cuyos pesos están bajo la licencia DINOv3 de Meta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Cinco modelos 2D de segmentación: nnU-Net v2 (`nnunet`); ViT-B/16 DINOv3 congelado + decoder tipo U-Net (`dino`); UNet 2D tipo nnU-Net con 32–512 canales de características (`synthetic`, `unet`, `unet_pretrained`) |
| Parámetros totales | No disponible de forma explícita. El repo pesa 5,7 GB; el checkpoint `synthetic` ocupa 0,2 GB y cada ensemble unos 1,2–1,8 GB |
| Parámetros activos | No disponible (no es MoE) |
| Longitud de contexto | No aplica (modelo de imagen). Ventana deslizante de 1024 px, 2D |
| Tipos de cuantización | No disponible. Pesos en PyTorch (`pickle`-based checkpoints) |
| Idiomas soportados | No aplica (modelo de imagen, sin NLP) |
| Licencia | Mixta: MIT para el resto del repositorio más DINOv3 License para `dino/` |
| Formato de pesos | Checkpoints PyTorch Lightning `.ckpt` y nnU-Net `.pth` (pickle); contienen pesos del encoder DINOv3 embebidos |

## Arquitectura y entrenamiento

Los modelos atacan segmentación semántica binaria 2D sobre cortes histológicos de campo oscuro. `nnunet` sigue la receta estándar de nnU-Net v2 (configuración 2D, `nnUNetTrainer` más `nnUNetPlans`), con ensemble de 5 folds. `dino` usa como encoder el ViT-B/16 DINOv3 de Meta (`facebook/dinov3-vitb16-pretrain-lvd1689m`, congelado durante todo el entrenamiento) más un decoder tipo U-Net, entrenado con pérdida BCE combinada con Topograph (topology-aware). La familia UNet (`synthetic`, `unet`, `unet_pretrained`) emplea una UNet 2D de estilo nnU-Net con 32–512 canales de características.

`Dataset301` reúne 59 secciones anotadas de 3 cerebros (MR256 1–32, MF191 1–16, MN115 17–27), con anotaciones densas, moderadas y ligeras de LINC fusionadas en una sola etiqueta. Los ensembles se entrenaron con validación cruzada de 5 folds. `synthetic` se entrenó sobre imágenes sintéticas generadas por Syntract (a partir de tractografía de MF278 y MF191 1–30) mezcladas con un 30 % de parches reales de MF191, y se validó sobre 27 secciones de MR256. `unet_pretrained` aplica primero preentrenamiento autosupervisado sobre portaobjetos sin etiquetar de LINC y después ajuste fino sobre Dataset301. En inferencia, el modelo `dino` usa el umbral 0,2 frente al 0,5 de los demás.

## Capacidades

- Segmentación binaria por píxel de fascículos marcados con trazador en portaobjetos `.jp2` de campo oscuro e histología.
- Entrada específica: imagen RGB a 1/16 de la resolución nativa (~7 µm/px sobre escaneos de 0,44 µm/px, nivel 4 de OME-Zarr), procesada con ventana deslizante de 1024 px.
- Salida: máscara binaria por píxel tras umbralizar la probabilidad (0,5 por defecto; 0,2 en `dino`) y eliminar componentes pequeños.
- Exportación opcional de contornos de fascículo y contorno de tejido en formato Neurolucida `.ASC` en micrómetros (opción `--ascii`).
- No soporta texto, multimodalidad, tool calling, agentes ni razonamiento de múltiples pasos.

## Casos de uso

- **Mapeo automatizado de conectomas**: segmentar de extremo a extremo cientos de secciones histológicas de campo oscuro para obtener el curso de fascículos marcados con trazadores sin anotación manual, algo inviable a escala de primate.
- **Comparación entre pipelines de segmentación**: la herramienta `run_test.py` ejecuta los cinco modelos sobre la misma sección y genera una imagen de comparación con los contornos de cada uno, útil para elegir el modelo más adecuado a un cerebro o protocolo concreto.
- **Exportación a Neurolucida**: con `--ascii`, los contornos de fascículo y de tejido se generan en micrómetros listos para cargar en flujos de reconstrucción tree-like de Neurolucida, integrando la salida del modelo en pipelines existentes de neurociencia.
- **Generación de pseudoetiquetas para entrenamiento**: usar los ensembles como preanotadores sobre nuevos portaobjetos sin etiquetar y revisar manualmente, acelerando la creación de nuevos conjuntos de anotación.
- **Control de calidad de escaneos**: superponer los contornos predichos sobre cada portaobjetos con `overlay.py` para detectar secciones mal escaneadas, con artefactos de tinción o con intensidad de trazador anómala.
- **Evaluación de la utilidad de datos sintéticos**: comparar `synthetic` frente a `unet` o `unet_pretrained` sobre secciones retenidas de MR256 para decidir si conviene entrenar modelos propios con sintéticos generados por Syntract en lugar de anotaciones densas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas cuantitativas (Dice, IoU, sensibilidad o precisión) de ninguno de los cinco modelos.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. Los modelos son 2D con ventana de 1024 px y encoder ViT-B/16 congelado (más ligero que un ViT grande); se espera inferencia viable en GPU consumer de gama alta, aunque la model card no especifica cifras de VRAM.
- RAM: aproximadamente 16 GB para decodificar un portaobjetos grande.
- GPU recomendada: la model card indica que se recomienda GPU, sin especificar modelo. Los tiempos reportados son de 1–7 minutos por portaobjetos grande.
- Cabe en GPU consumer: no afirmado en la model card; no disponible.
- Despliegue: scripts Python del repositorio (`segment.py`, `run_test.py`, `overlay.py`) en un entorno conda (`environment.yml`), sobre PyTorch Lightning; no hay soporte declarado para vLLM, llama.cpp, Ollama ni TGI (son modelos de imagen, no de lenguaje).
- Latencia y throughput: 1–7 minutos por portaobjetos grande en GPU según la model card.

## Comparativa con modelos similares

No disponible. La model card no ofrece comparativas cuantitativas frente a otras herramientas de segmentación de fascículos trazados. Los cinco modelos incluidos en el propio repositorio son la única referencia interna de comparación (ver tabla de la sección de arquitectura).

## Limitaciones y advertencias

- Sin métricas publicadas: no se ofrecen valores de Dice, sensibilidad ni precisión, ni tan siquiera en el conjunto de validación, por lo que la calidad real debe verificarse con `run_test.py` sobre secciones propias.
- Los modelos no son intercambiables: la propia model card advierte de que ningún modelo es el mejor en todos los cerebros y recomienda comparar los cinco en una sección representativa antes de elegir uno.
- El umbral de decisión difiere: `dino` usa 0,2 mientras el resto usa 0,5; aplicar umbrales por defecto de un modelo a otro cambia los resultados.
- Formato pickle: los checkpoints `.ckpt` y `.pth` son pickle-based y deben cargarse con el código del repositorio; cargar pickles de origen no verificado es un riesgo de seguridad.
- Licencia mixta: el directorio `dino/` está bajo la DINOv3 License de Meta (no MIT), cuyos términos son distintos y pueden restringir el uso comercial; antes de usar `dino` en producción hay que revisar `dino/LICENSE_DINOv3.md`.
- Los pesos `dino` incluyen el encoder original de Meta sin modificar; redistribuir o usar combinaciones con otros pesos requiere respetar los términos de DINOv3.
- Dominio cerrado: solo portaobjetos `.jp2` de campo oscuro con trazador; no hay garantía de generalización a otros tejidos, especies, modalidades de microscopía o tinción.
- Cambio de dominio: `synthetic` se entrenó sobre todo con imágenes sintéticas y `unet_pretrained` con preentrenamiento sobre portaobjetos sin etiquetar de LINC; ambos pueden degradarse fuera de sus distribuciones de entrenamiento.
- Resolución fija: la inferencia a 1/16 de la resolución nativa descarta detalle fino; fascículos de espesor menor que la estructura resoluble a ~7 µm/px pueden perderse o fusionarse.
- Sesgos potenciales heredados de los datos (3 cerebros, 59 secciones) y del preentrenamiento DINOv3; no se han evaluado degradaciones de sesgo en la documentación.

## Enlaces

- Hugging Face: [lincbrain/tracer-fiberseg](https://huggingface.co/lincbrain/tracer-fiberseg)
- Código de inferencia: [github.com/lincbrain/tracer-fiberseg](https://github.com/lincbrain/tracer-fiberseg)
- Código de entrenamiento de `unet` y `unet_pretrained`: [lincbrain/fiber-bundle-segmentation](https://github.com/lincbrain/fiber-bundle-segmentation)
- Código de entrenamiento de `synthetic`: [lincbrain/synthetic-tracer-histology-segmentation](https://github.com/lincbrain/synthetic-tracer-histology-segmentation)
- Paper `unet` y `unet_pretrained`: [arXiv:2508.12942](https://arxiv.org/abs/2508.12942) (Bintsi et al., CDMRI, MICCAI 2025)
- Paper `synthetic`: [arXiv:2606.26898](https://arxiv.org/abs/2606.26898) (Bintsi et al., MICCAI 2026)
- Otros identificadores arXiv referenciados en las etiquetas: [arXiv:2609.04454](https://arxiv.org/abs/2609.04454), [arXiv:2508.10104](https://arxiv.org/abs/2508.10104)
- Encoder base DINOv3: `facebook/dinov3-vitb16-pretrain-lvd1689m` (Meta)
