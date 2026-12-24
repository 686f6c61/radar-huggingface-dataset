# adi-srao/laboro-tomato

## Resumen

Repositorio de investigación de visión por computador que compara cuatro familias de modelos (YOLOv8, YOLOv8-seg, Grounding DINO-tiny y SAM 2.1) en dos tareas de agricultura de precisión: reconocimiento de madurez del tomate en seis clases y detección de tomate en clase única. El trabajo lo firma Aditya S Rao (IMT2023061) como proyecto individual y evalúa los modelos sobre el benchmark público Laboro Tomato y sobre un segundo conjunto propio de 120 imágenes de invernadero.

Además de la comparación de detectores y segmentadores, el repositorio incluye modelos de regresión ligeros que predicen el peso medio por planta a partir del recuento medio de frutos sobre un registro de rendimiento con cuatro tratamientos, y un panel interactivo en Flask que ejecuta todos los checkpoints entrenados sobre una imagen subida por el usuario para compararlos en paralelo.

Su relevancia es fundamentalmente metodológica: documenta tres regímenes de evaluación (en dominio, en dominio sobre datos propios y transferencia zero-shot entre dominios) y muestra que todos los modelos pierden aproximadamente un orden de magnitud de AP bajo transferencia zero-shot, con el modelo entrenado en Laboro colapsando a AP 0.000 en la clase `b_fully_ripened` sobre el conjunto propio. El repositorio ocupa 9,3 GB y se publica con licencia no especificada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conjunto comparativo de detectores y segmentadores: YOLOv8, YOLOv8-seg, Grounding DINO-tiny y SAM 2.1 Hiera-S |
| Parametros totales | no disponible (no se indica el recuento de parametros de cada checkpoint) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelos de visión, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelos de visión; no se documenta el idioma de las etiquetas) |
| Licencia | no disponible |
| Formato de pesos | safetensors (etiqueta del repo); checkpoints de YOLOv8 en formato Ultralytics, no detallado |
| Tamano del repositorio | 9,3 GB |
| Tareas | Detección de tomate en clase única y madurez en 6 clases; máscaras de segmentación; regresión de peso por planta |
| Datasets | Laboro Tomato (público) y conjunto propio de 120 imágenes de invernadero |
| Autor | Aditya S Rao (IMT2023061), proyecto individual |
| Fecha de creacion | 2026-12-19 |
| Ultima actualizacion | 2026-12-21 |

## Arquitectura y entrenamiento

El repositorio no define una arquitectura nueva, sino que entrena y compara cuatro familias existentes sobre las mismas tareas. YOLOv8 se entrenó desde cero para las tareas de detección; YOLOv8-seg aporta máscaras de instancia; Grounding DINO-tiny se ajustó finamente para detección abierta de vocabulario; y SAM 2.1 en variante Hiera-S se ajustó finamente para segmentación de máscaras con cajas de prompt. Los modelos de regresión de rendimiento son una regresión lineal y un bosque aleatorio entrenados sobre un registro de rendimiento de cuatro tratamientos para predecir el peso medio por planta a partir del recuento medio de frutos.

Los experimentos se organizan en tres regímenes: A (entrenamiento y evaluación en Laboro Tomato, con despliegues en `DINO/`, `SAM/`, `YOLO/` y `YOLOv8-seg/`), B (entrenamiento con 96 imágenes del conjunto propio y evaluación con 24, división 80/20, en `Dataset2_Results/`) y C (modelos entrenados en Laboro evaluados zero-shot sobre el conjunto propio). No se documentan en la información disponible el número de tokens, la composición del dataset de entrenamiento, ni si hubo RLHF o DPO; son modelos de visión y no se reporta ningún esquema de alineación.

La caveat de entrenamiento más importante es que las etiquetas de referencia del conjunto propio no son verificadas a mano: se generaron con una tubería Grounding DINO + SAM 2.1 sin ajustar más una regla determinista de color y área. Por tanto, las métricas del régimen B miden en parte la concordancia con los sesgos de esa misma tubería.

## Capacidades

- Detección de tomate en clase única con cajas delimitadoras (tarea principal de YOLOv8 y Grounding DINO-tiny).
- Reconocimiento de madurez en seis clases: `l_*` de tipo cereza y `b_*` del tipo convencional, incluyendo `b_fully_ripened`, `b_half_ripened` y `b_green`.
- Segmentación de instancias con máscaras, tanto en clase única como en las seis clases de madurez (YOLOv8-seg y SAM 2.1 Hiera-S).
- Segmentación guiada por prompt de caja: SAM 2.1 reporta resultados con cajas de prompt obtenidas de la verdad de referencia (oracle boxes), no con cajas predichas.
- Detección abierta de vocabulario mediante consultas textuales con Grounding DINO-tiny.
- Regresión de rendimiento: predicción del peso medio por planta a partir del recuento medio de frutos, con regresión lineal y bosque aleatorio.
- Evaluación multimodal de inferencia: el panel Flask ejecuta todos los checkpoints entrenados sobre una imagen subida por el usuario y muestra los resultados lado a lado.
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multilingües; son modelos de visión sin componente de lenguaje generativo.

## Casos de uso

- Clasificación de madurez en línea de empaquetado: YOLOv8-seg alcanza un mAP50 medio de 0,832 en las seis clases sobre Laboro Tomato, suficiente para separar fruto verde, medio maduro y maduro en cinta transportadora, aunque la clase media madura es la más débil.
- Conteo de frutos por planta: la detección en clase única con YOLOv8 obtiene mAP50 0,982 en Laboro, lo que permite estimar la carga de fruto de cada planta a partir de una fotografía y alimentar modelos de rendimiento.
- Estimación de rendimiento a partir del recuento: la regresión lineal sobre recuento de frutos alcanza R² 0,771 y MAE 209,8 en retención agrupada, de modo que un productor puede usar únicamente el conteo detectado para estimar el peso medio por planta.
- Inspección de invernadero con cámara móvil: SAM 2.1 con cajas de prompt guía la segmentación de cada fruto, con AP50 0,969 en clase única, y sirve para medir área de fruto y descartar solapamientos entre racimos.
- Búsqueda abierta de anomalías o variedades no anotadas: Grounding DINO-tiny permite consultas textuales sin reentrenar, apto para explorar nuevas categorías antes de etiquetarlas.
- Auditoría comparativa de proveedores de visión: el panel Flask ejecuta todos los modelos sobre la misma imagen, lo que permite validar un detector candidato frente a los cuatro del repositorio con datos propios de la explotación.
- Priorización de recolecta: combinando detección y segmentación se identifica la proporción de fruto maduro por zona, útil para planificar turnos de recogida sin reetiquetar cultivos.

## Benchmarks y rendimiento

Números del régimen A, entrenado y evaluado sobre Laboro Tomato. AP es de tipo COCO, AP@[.50:.95] con `pycocotools`, salvo indicación en contrario.

| Modelo | Tarea | Resultado |
|---|---|---|
| YOLOv8 (desde cero) | Madurez 6 clases | mAP50 0,83; mAP50-95 medio 0,68 |
| YOLOv8 (desde cero) | Detección clase única | mAP50 0,982 / mAP50-95 0,824 (Ultralytics); AP50 0,870 / AP 0,677 (pycocotools) |
| YOLOv8-seg | Madurez 6 clases | caja mAP50 medio 0,832; caja AP medio 0,692; máscara AP medio 0,651 |
| YOLOv8-seg | Detección clase única | caja mAP50 0,915 / AP 0,753; máscara mAP50 0,902 / AP 0,701 |
| Grounding DINO-tiny (ajustado) | Detección clase única | AP 0,397; AP50 0,473 |
| Grounding DINO-tiny (ajustado) | Madurez 6 clases | AP medio 0,361 (rango 0,140-0,594) |
| SAM 2.1 Hiera-S (ajustado) | Máscaras clase única, cajas de referencia | AP 0,786; AP50 0,969; AP75 0,904 |
| SAM 2.1 Hiera-S (ajustado) | Máscaras 6 clases, cajas de referencia | AP medio 0,805 |
| Regresión lineal | Peso por planta desde recuento | R² 0,771; MAE 209,8 |
| Bosque aleatorio | Peso por planta | R² 0,751; MAE 215,0 |

Números del régimen B, entrenado con 96 imágenes y evaluado con 24 del conjunto propio (solo clases `b_*`, el conjunto no contiene fruto `l_*`).

| Modelo | Tarea | Resultado |
|---|---|---|
| YOLOv8 | Detección clase única | AP 0,519 |
| YOLOv8 | Madurez 6 clases (`b_*` solo) | AP medio 0,314 (`b_fully` 0,103; `b_half` 0,339; `b_green` 0,501) |
| YOLOv8-seg | Detección clase única (caja) | AP 0,497 |
| YOLOv8-seg | Madurez 6 clases (`b_*` solo, caja) | AP medio 0,413 (`b_fully` 0,245; `b_half` 0,435; `b_green` 0,560) |
| Grounding DINO-tiny | Detección clase única | AP 0,189; AP50 0,237 |
| Grounding DINO-tiny | Madurez 6 clases (`b_*` solo) | AP medio 0,109; los valores no nulos en `l_*` son artefactos de exportación con verdad de referencia nula |
| SAM 2.1, cajas de referencia | Máscaras clase única | AP 0,632; AP50 0,945 |
| SAM 2.1, cajas de referencia | Máscaras 6 clases (`b_*` solo) | AP medio 0,634, con la misma caveat de artefactos `l_*` |

Números del régimen C, transferencia zero-shot entre dominios.

| Modelo | Tarea | Resultado |
|---|---|---|
| YOLOv8 (entrenado en Laboro) | Detección clase única en conjunto propio | AP 0,078; AP50 0,127 |
| YOLOv8-seg (entrenado en Laboro) | Detección clase única en conjunto propio (caja) | AP 0,111; AP50 0,193 |
| YOLOv8 (entrenado en Laboro) | Madurez 6 clases en conjunto propio (`b_*` solo) | `b_fully` 0,000; `b_half` 0,017; `b_green` 0,081 |
| YOLOv8-seg (entrenado en Laboro) | Madurez 6 clases en conjunto propio (`b_*` solo, caja) | `b_fully` 0,018; `b_half` 0,003; `b_green` 0,037 |
| Grounding DINO-tiny (entrenado en conjunto propio) | Consulta de clase única sobre Laboro | AP 0,050; AP50 0,060 |
| SAM 2.1 | Transferencia entre dominios | no existe notebook de evaluación cross-domain en el archivo |

La diagnosis del informe atribuye la caída de transferencia a cambios de iluminación y color, desajuste del prior de área y escala de caja, y desajuste de estilo entre pseudoetiquetas y anotación real. La clase `b_fully_ripened`, cuya única señal fuerte es el color, colapsa a AP 0,000.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia de tamaño, el repositorio completo ocupa 9,3 GB e incluye checkpoints de cuatro familias de modelos más el panel y los cuadernos, aunque no se detalla el peso de cada checkpoint.
- GPU recomendadas: no disponible. No se documentan GPU de entrenamiento ni de inferencia.
- Cabe en GPU de consumo: no se confirma en la documentación; SAM 2.1 Hiera-S y Grounding DINO-tiny son modelos pequeños y previsiblemente ejecutables en GPU de consumo, pero la ficha no aporta mediciones que lo respalden.
- Opciones de despliegue: el repositorio pública un panel interactivo en Flask que ejecuta todos los checkpoints entrenados sobre una imagen subida por el usuario. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que además no aplican a modelos de visión de este tipo.
- Latencia y throughput: no disponibles. Únicamente se menciona que SAM 2.1 necesita cajas de prompt; con cajas predichas la latencia del pipeline completo sería la suma de detector y segmentador, sin cifras documentadas.

## Comparativa con modelos similares

| Modelo del repositorio | Deteccion clase unica (AP, regimen A) | Madurez 6 clases (mAP50 medio, regimen A) | Tipo de salida | Licencia |
|---|---|---|---|---|
| YOLOv8 | 0,677 | 0,83 | Cajas | no disponible |
| YOLOv8-seg | 0,753 (caja); 0,701 (máscara) | 0,832 (caja); AP 0,692 | Cajas y máscaras | no disponible |
| Grounding DINO-tiny | 0,397 | 0,361 (AP medio) | Cajas con consulta textual | no disponible |
| SAM 2.1 Hiera-S | 0,786 (con cajas de referencia) | 0,805 (AP medio, con cajas de referencia) | Máscaras | no disponible |
| Regresión lineal / bosque aleatorio | R² 0,771 / 0,751 | No aplica | Peso por planta | no disponible |

No se dispone de comparación frente a modelos externos (por ejemplo, versiones más recientes de YOLO o segmentadores de terceros) en la información proporcionada. La comparativa interna muestra que YOLOv8-seg es el modelo end-to-end más fuerte en dominio en ambos datasets, y que Grounding DINO-tiny falla más por omisión de objetos que por localización incorrecta.

## Limitaciones y advertencias

- Las etiquetas de referencia del conjunto propio (régimen B) se generaron con una tubería Grounding DINO y SAM 2.1 sin ajustar más una regla determinista de color y área. Las métricas del régimen B miden en parte la concordancia con esa tubería, no con verdad verificada manualmente.
- El conjunto propio no contiene fruto de tipo cereza (`l_*`): cualquier número de madurez en seis clases sobre ese dataset solo tiene señal para las tres clases `b_*`.
- Los valores no nulos de `l_*` en los CSV por categoría del conjunto propio son artefactos de exportación con verdad de referencia nula, no detecciones reales.
- Todos los números de transferencia zero-shot deben leerse como suelo, no como benchmark: la AP cae aproximadamente un orden de magnitud respecto al rendimiento en dominio en ambos datasets.
- `b_fully_ripened`, cuya única señal fuerte es el color, cae a AP 0,000 en la transferencia de Laboro al conjunto propio con YOLOv8; `b_green` es la clase que mejor transfiere.
- La clase de fruto medio madurado y los frutos pequeños o lejanos son los puntos más débiles de YOLOv8-seg incluso en dominio.
- Los resultados de SAM 2.1 se obtuvieron con cajas de prompt de la verdad de referencia; no representan un pipeline autónomo y su uso real requiere un detector delante.
- Grounding DINO-tiny omite objetos con frecuencia, tanto en dominio como fuera de él.
- No se especifica licencia del repositorio, por lo que no puede asumirse permiso para uso comercial ni redistribución de los checkpoints.
- La documentación es el único respaldo del proyecto: no hay pipeline declarado en Hugging Face, ni idiomas, ni descargas (0) o likes (0) en el momento de la consulta, lo que limita la validación por terceros.
- En inferencia sobre datos propios distintos de los dos datasets evaluados, lo previsible es reentrenar con imágenes anotadas manualmente dado el tamaño del conjunto (120 imágenes, 24 de evaluación), que puede resultar insuficiente para estabilizar las clases minoritarias.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/adi-srao/laboro-tomato
- Informe completo (PDF): `report/report.pdf` dentro del repositorio
- Fuente LaTeX del informe: `report/report.tex` (requiere `texlive-publishers` para `IEEEtran.cls`)
- Directorios de modelos y resultados: `DINO/`, `SAM/`, `YOLO/`, `YOLOv8-seg/`, `Dataset2_Results/`
- Cuadernos de evaluación: `evaluate-bbox_*.ipynb`, `eval-seg_*.ipynb`, `dino-eval_*.ipynb`
- No se proporcionan enlaces externos a paper, blog, demo ni precio.
