# marimap/cuttlefish

## Resumen

Cuttlefish 1.0 es un modelo de segmentación semántica de imágenes submarinas desarrollado por MariMap (Runhaar Ventures B.V.), diseñado para etiquetar cada píxel de una fotografía de arrecife con una clase bentónica y calcular la cobertura porcentual por clase. Se construye sobre el backbone DINOv3 ViT-L/16 (`facebook/dinov3-vitl16-pretrain-lvd1689m`) y se distribuye como checkpoint de PyTorch en formato safetensors de 1,5 GB.

El modelo resuelve un problema específico de ecología marina: la anotación manual de transectos y cuadrantes es lenta y costosa, y Cuttlefish produce en una sola pasada mapas de 15 clases, 95 clases (espacio Coralscapes V2), 39 clases derivadas, condición del coral (sano, blanqueado, muerto), forma de crecimiento y una probabilidad de blanqueamiento por imagen. Es relevante porque combina un backbone de última generación con un pipeline de inferencia autocontenido (solo requiere torch, timm, safetensors, numpy y pillow) y publica resultados de test verificables sobre particiones de datos marinos.

No es un modelo de lenguaje: no tiene ventana de contexto, parámetros activos tipo MoE ni capacidades de generación de texto. Su licencia es la DINOv3 License, una licencia personalizada que no es de código abierto.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision Transformer ViT-L/16 (backbone DINOv3) con cabeza de segmentación semántica |
| Parámetros totales | no disponible (el repo pesa 1,5 GB en safetensors; no se declara el recuento) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrenado con tiles de 512 px, inferencia con tiles de 1.024 px) |
| Tipos de cuantización | no disponible (solo se documenta checkpoint fp en safetensors) |
| Idiomas soportados | no disponible (no es un modelo de texto) |
| Licencia | dinov3-license (licencia personalizada, no open source) |
| Formato de pesos | safetensors (`step_00120000.safetensors`, 1,5 GB) |

## Arquitectura y entrenamiento

El modelo parte de `facebook/dinov3-vitl16-pretrain-lvd1689m`, un ViT-L/16 preentrenado con DINOv3, y se afina para segmentación semántica densa sobre datos marinos del dataset `marimap/marine-data`. El checkpoint publicado corresponde al paso 120.000 de entrenamiento e incluye tanto los pesos entrenados como su media móvil (EMA); la inferencia utiliza la media móvil.

El pipeline de inferencia está documentado en `inference.json`: las imágenes con lado corto superior a 1.800 px se reducen a 1.800 px, se dividen en tiles de 1.024 px sin solapamiento que se fusionan con una ventana coseno, y se ejecuta también la imagen espejada promediando las probabilidades de clase. El modelo se entrenó con tiles de 512 px. Para la clasificación de 15 clases se aplica por defecto una regla con prior de clase: `argmax(p15 * pi^0.5)`, donde `pi` es el prior de entrenamiento en `gprior.json` (`pi_floored`, tau 0,5); la opción `--no-prior` recupera el argmax simple. Los mapas de 95 clases, 39 clases, condición y forma no usan prior. La probabilidad de blanqueamiento se describe como experimental.

## Capacidades

- Segmentación semántica densa píxel a píxel de imágenes de arrecife en RGB, en vista cenital u oblicua.
- Mapa de 15 clases bentónicas: HC (coral duro), MIL (coral de fuego, Millepora), SC (coral blando), SP (esponja), OT (otros invertebrados), CCA (algas coralinas incrustantes), TA (algas turf), DCA (coral muerto con algas), HA (Halimeda), SW (macroalgas), CYAN (cianobacterias), SG (fanerógamas marinas), RB (cascajo), SD (arena) y NB (no bentónico: agua, buceador, equipo).
- Mapa de 95 clases correspondiente al espacio de clases de Coralscapes V2 y mapa derivado de 39 clases.
- Mapa de condición del coral: sano, blanqueado, muerto.
- Mapa de forma de crecimiento.
- Probabilidad de blanqueamiento por imagen (experimental).
- Exportación de cobertura porcentual por clase a 15, 39 y 95 clases en `result.json`, con NB excluido del denominador de cobertura ecológica y OT y CYAN agrupados como "other".
- Salidas por imagen: `map15.png`, `map39.png`, `map95.png`, `condition.png`, `form.png`, `overlay15.png` y `result.json`.
- No dispone de tool calling, razonamiento multi-paso, capacidades multilingües ni modo de pensamiento.

## Casos de uso

- Cálculo de cobertura bentónica en transectos de buceo: el modelo procesa carpetas de fotos y genera `result.json` con el porcentaje de cobertura por clase a 15, 39 y 95 clases, sustituyendo el conteo manual de cuadrantes.
- Monitorización de blanqueamiento de coral: la salida `condition.png` y la probabilidad de blanqueamiento por imagen permiten clasificar arrecifes en estudios de seguimiento temporal, aunque la probabilidad debe tratarse como experimental.
- Triaje y preselección de imágenes: el modelo sirve para cribar grandes volúmenes de fotos de transectos y priorizar qué imágenes requieren revisión humana antes de la anotación definitiva.
- Borrador de anotaciones para investigación: los mapas de 95 clases (espacio Coralscapes V2) se pueden usar como propuesta inicial que un anotador corrige, reduciendo el tiempo de etiquetado.
- Estudios de composición de sustrato en cuadrantes: la segmentación de 15 clases distingue coral duro, coral blando, algas coralinas, turf, arena y cascajo, lo que permite comparar sitios y profundidades con métricas de cobertura homogéneas.
- Análisis de forma de crecimiento coralina: el mapa `form.png` aporta información estructural sobre las colonias que complementa la clasificación taxonómica gruesa.
- Integración en pipelines de investigación reproducibles: el script `inference.py` es autocontenido y la revisión `v1.0` se puede fijar con `revision="v1.0"`, lo que facilita reproducir resultados entre experimentos.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados, `verified: false`):

| Tarea | Dataset | Métrica | Valor |
|---|---|---|---|
| Segmentación semántica, 95 clases | Coralscapes V2 test split (418 imágenes, copia MariMap) | mIoU, 95 clases (todas contadas) | 36,77 |
| Segmentación semántica, 39 clases | Coralscapes V2 test split (418 imágenes, copia MariMap) | mIoU, 39 clases | 59,57 |
| Clasificación de puntos, 15 clases | Seaview test split (2.291 imágenes, 41 sitios) | Exactitud de punto (%), regla de prior por defecto | 58,64 |
| Clasificación de puntos, 15 clases | Seaview test split (2.291 imágenes, 41 sitios) | Exactitud de punto (%), argmax simple | 57,95 |

Los números de Seaview se obtuvieron con tiles de 512 px y los de Coralscapes con tiles de 1.024 px. El autor indica que los resultados de test para condición, forma de crecimiento y blanqueamiento están en la sección "Condition, growth form and bleaching (test results)" de la model card, no incluida en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el checkpoint pesa 1,5 GB en safetensors, por lo que la inferencia en precisión nativa requiere del orden de varios GB de VRAM, más el coste de los tiles de 1.024 px.
- GPU recomendadas: no disponible; el modelo no declara GPU objetivo.
- Cabe en GPU de consumo: no disponible; no se documenta compatibilidad con GPUs concretas.
- Opciones de despliegue: script propio `inference.py` con torch y timm (1.0.20 o superior), safetensors, numpy y pillow; también expone las funciones `load_model(path, device)` y `run_image(model, path, out_dir, device, settings)` para uso desde Python. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de visión de este tipo).
- Latencia y throughput: no disponible; la opción `--no-flip` reduce el tiempo a la mitad a costa de puntuaciones ligeramente inferiores.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la información disponible. Como referencia estructural, el propio modelo declara como base `facebook/dinov3-vitl16-pretrain-lvd1689m` (ViT-L/16 preentrenado con DINOv3), pero no se ofrecen métricas de ese backbone ni de alternativas de segmentación bentónica para comparar parámetros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- Licencia DINOv3 License: es una licencia personalizada, no de código abierto; debe leerse `LICENSE.md` antes de cualquier uso, incluido el comercial.
- La probabilidad de blanqueamiento se declara experimental y no debe usarse como único criterio en decisiones ecológicas.
- Los resultados de benchmarks están marcados como no verificados (`verified: false`) en el model-index.
- El mIoU de 36,77 con 95 clases indica un rendimiento bajo en el espacio de clases fino; el de 39 clases (59,57) es sustancialmente mejor, lo que sugiere que las clases raras o poco representadas degradan el resultado.
- La exactitud de punto en Seaview es del 58,64 % con la regla de prior por defecto, lo que implica una tasa de error alta para clasificación automática sin revisión humana.
- El modelo está pensado para fotos RGB tomadas cerca del arrecife, en vista cenital u oblicua; no se documenta su comportamiento en otras condiciones de iluminación, turbidez o ángulos.
- El pipeline de inferencia aplica reducción a 1.800 px y tiles de 1.024 px, lo que introduce dependencia del preprocesado; los números publicados usan tiles distintos (512 px en Seaview, 1.024 px en Coralscapes).
- No se documentan sesgos demográficos ni geográficos, pero el entrenamiento se limita a las fuentes listadas en `ATTRIBUTION.md`, no incluidas en la información disponible.
- El repositorio tiene 6 descargas y 0 likes en el momento de la consulta, lo que indica una adopción muy limitada y poca validación externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/marimap/cuttlefish
- Backbone base: https://huggingface.co/facebook/dinov3-vitl16-pretrain-lvd1689m
- Dataset: https://huggingface.co/datasets/marimap/marine-data
- Artículo referenciado (arXiv:2508.10104): https://arxiv.org/abs/2508.10104
- Licencia DINOv3: `LICENSE.md` en el repositorio del modelo
- Atribuciones de datos de entrenamiento: `ATTRIBUTION.md` en el repositorio del modelo
