# Gabriel/picture-kinds-onnx

## Resumen

`Gabriel/picture-kinds-onnx` es un clasificador de imágenes de seis clases (sello, timbre, fotografía, mapa, dibujo/impresión y "nada" o texto plano) pensado para páginas de archivo histórico. Lo publica el usuario Gabriel dentro del ecosistema del proyecto GLAM de Riksarkivet, y se distribuye como un único fichero ONNX int8 de 95 MB diseñado para ejecutarse sobre CPU en un navegador web. No detecta ni localiza ilustraciones en la página: se le entrega un recorte ya hecho y devuelve la probabilidad de cada categoría.

El modelo no es un transformer entrenado de cero, sino una cabeza de clasificación lineal entrenada sobre los embeddings congelados de la mitad visual de `google/siglip2-base-patch16-224`. Esa cabeza es una regresión logística exportada junto con el encoder SigLIP 2 cuantizado en int8, de modo que la inferencia completa cabe en un artefacto muy pequeño y portable.

Su relevancia actual es práctica: permite triar automáticamente los recortes de imagen extraídos por un pipeline de reconocimiento de layout en fondos documentales (RA-ATR de AI-Riksarkivet), dejando la decisión final a una persona. Los datos de validación indican un 95,8 % de acierto en la clase más probable sobre páginas no vistas, y un 99,6 % de precisión cuando la confianza supera el umbral de 0,901, aunque el modelo solo se muestra "seguro" en el 71,1 % de las imágenes.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Encoder visual SigLIP 2 (ViT-B, patch 16, 224×224) cuantizado en int8 + regresión logística sobre el embedding de imagen |
| Parámetros totales | No disponible de forma explícita; el encoder base SigLIP 2-base tiene unos 86 M, más una regresión logística de 6 clases (tamaño exacto no disponible) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de clasificación de imágenes, entrada fija 224×224) |
| Tipos de cuantización | int8 (exportación ONNX) |
| Idiomas soportados | No aplica; el modelo es de visión, aunque la salida se asocia a seis clases semánticas definidas por el autor |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (fichero único de 95 MB, ~0,1 GB de repo) |

## Arquitectura y entrenamiento

El modelo usa como backbone la mitad visual de SigLIP 2 base (patch 16, resolución 224×224), tal como la entrenó Google, a partir del fichero int8 de `onnx-community/siglip2-base-patch16-224-ONNX`. Sobre el embedding resultante se ha ajustado una regresión logística (`kinds.json`) con 6 salidas, entrenada el 1 de enero de 2027 con semilla 453 y librerías Python 3.14.3, onnxruntime 1.32.0, scikit-learn 1.8.0, numpy 2.6.0 y pillow 13.0.0.

El modelo recibe dos tensiones concatenadas en `pixel_values`, forma `[2, 3, 224, 224]`: la misma imagen dos veces. La primera copia se reescala a un cuadrado; la segunda se mantiene con su proporción original y se centra sobre un fondo gris (valor 128) del mismo tamaño. La interpolación es bilineal como en Pillow y cada canal se normaliza con `value / 127.5 - 1`. La salida `kinds` tiene forma `[6]` y sigue el orden sello, timbre, foto, mapa, dibujo, nada.

Los datos de entrenamiento proceden de siete fuentes: AnnoPage 1.1.0 (CC BY 4.0), YALTAi Segmonto (CC BY 4.0), S-VED (CC BY 4.0), Bombe (CC BY 4.0), LADaS 2 commit `6415d000` (CC BY 4.0), Beyond Words (CC0) y 532 cartas medievales de Riksarkivet sin licencia publicada (empleadas para sellos y escritura). Los sellos se anotaron con OWLv2 (Apache 2.0). Los scripts de corte, entrenamiento, evaluación y empaquetado están en el directorio `train/` del repo.

## Capacidades

- Clasificación de imagen en seis etiquetas: sello, timbre, fotografía, mapa, dibujo o grabado, y "nada" (escritura suelta o fondo vacío).
- Manejo explícito de dos vistas de la misma imagen (cuadrada y con relleno gris), útil para recortes de proporciones muy dispares.
- Salida probabilística utilizable con umbral de confianza; el autor recomienda fiarse a partir de 0,901 y no emitir etiqueta por debajo.
- Ejecución sobre CPU en navegador web, sin GPU, gracias a la cuantización int8 y al fichero ONNX único.
- Integración como paso previo en pipelines de reconocimiento de layout para fondos archivísticos (por ejemplo, RA-ATR).
- No incluye detección ni localización de imágenes sobre la página; opera exclusivamente sobre recortes previamente obtenidos.
- Capacidad multilingüe no aplicable: la salida son seis clases semánticas, no texto generado.

## Casos de uso

- **Triaje de recortes en digitalización de archivos**: integrar el modelo en el pipeline que ya extrae recortes de páginas (RA-ATR); cada recorte recibe una etiqueta probable y una puntuación de confianza, y solo los casos por debajo de 0,901 pasan a revisión humana. Encaja porque su umbral calibrado da 99,6 % de precisión cuando confía.
- **Revisión de sellos en cartas medievales**: los sellos colgantes fotografiados sobre fondo negro salen etiquetados como `seal` con alta precisión (no se han probado sellos sobre papel). Sirve para inventariar visualmente el corpus antes de la catalogación fina.
- **Detección de timbres de biblioteca en fondos impresos**: los timbres de biblioteca procedentes de YALTAi Segmonto se separan de otros ornamentos, lo que permite agrupar registros por procedencia de ejemplar.
- **Discriminación de mapas y fotografías en colecciones digitales**: en fondos como Beyond Words, distinguir `map`, `photo` y `drawn` ayuda a poblar metadatos de tipo de ilustración sin anotación manual.
- **Limpieza de conjuntos de entrenamiento OCR**: filtrar recortes que son "nada" (líneas de escritura o fondo) evita contaminar corpus de reconocimiento de layout o de OCR con ejemplos mal etiquetados.
- **Demostración interactiva en el navegador**: por su tamaño (95 MB, int8, ONNX) cabe en una aplicación web para que un archivero arrastre un recorte y vea la predicción con la probabilidad asociada, sin infraestructura de GPU.
- **Control de calidad en lotes masivos**: el modelo procesa recortes a 224×224 en CPU con coste reducido, lo que permite pasarlo por colecciones enteras antes de decidir qué revisar a mano.
- **Etiquetado preliminar de libros de horas**: el autor advierte de que no se entrenó con este tipo de página; puede usarse como propuesta inicial siempre que se revise, y siempre que el recorte no proceda de una línea de texto.

## Benchmarks y rendimiento

Datos publicados por el autor sobre páginas de test no vistas durante el entrenamiento, con el fichero int8 distribuido en este repositorio:

| Conjunto | Métrica | Valor |
|---|---|---|
| 1.885 recortes + 188 fragmentos de escritura | Acierto en la clase más probable | 95,8 % |
| 1.885 recortes | Confianza suficiente (umbral 0,901) | 71,1 % |
| Subconjunto con confianza ≥ 0,901 | Precisión en la etiqueta emitida | 99,6 % |
| 188 fragmentos de escritura | Falsos positivos como "imagen" | 0 |
| Dejar una colección fuera (6 colecciones) | Cobertura aproximada | ~50 % de las imágenes |
| Dejar una colección fuera | Precisión de lo emitido | 97–99 % en cinco colecciones; 65 % en la sexta |
| Libros de horas (475 recortes, no entrenados) | Precisión de lo emitido | 100 % |
| Libros de horas | Líneas de texto clasificadas como dibujo | 23 de 149 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, ImageNet u otros) en la información disponible.

## Requisitos de hardware

- **VRAM/RAM estimada**: el repo ocupa ~0,1 GB y el fichero ONNX pesa 95 MB; cabe cómodamente en CPU y RAM de un portátil actual sin necesidad de GPU dedicada.
- **GPU recomendadas**: no requiere GPU. En caso de querer batching en servidor, cualquier GPU de consumo reciente (RTX 3060 o superior) o GPU de datacenter (A100, H100) acelera la inferencia, pero no aporta valor diferencial al ser un ViT-B a 224×224.
- **Cabe en GPU consumer**: sí, en cualquier GPU consumer (y también en CPU), aunque la cuantización int8 está pensada fundamentalmente para CPU y navegador.
- **Opciones de despliegue**: ONNX Runtime en CPU (Python o web, vía onnxruntime-web/WebAssembly); también cabe en despliegues con ONNX Runtime sobre GPU. No se describen integraciones con vLLM, Ollama o TGI, que no están pensados para encoders de clasificación de este tipo.
- **Latencia y throughput estimados**: no disponibles en la información proporcionada. El autor indica que está pensado para ejecutarse en un procesador dentro del navegador, pero no publica latencias medidas.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `Gabriel/picture-kinds-onnx` | Clasificador de 6 clases de imagen de archivo, ONNX int8 | ViT-B base + regresión logística | Entrada 224×224 | 95,8 % top-1; 99,6 % precisión a partir de 0,901 (datos del autor) | Apache 2.0 | Hugging Face (Gabriel) |
| `google/siglip2-base-patch16-224` | Encoder/img-text a pares | ~86 M | 224×224 | No aplicable como clasificador de estas seis clases | Apache 2.0 | Hugging Face |
| `onnx-community/siglip2-base-patch16-224-ONNX` | Conversion ONNX de referencia del backbone | ~86 M | 224×224 | No aplicable (es el backbone, sin cabeza de estas clases) | Apache 2.0 | Hugging Face |
| `google/owlv2-base-patch16-ensemble` | Detección abierta zero-shot | No disponible en la info | No disponible | Usado para anotar los sellos, no para clasificar en las seis clases | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- **Colecciones fuera de dominio**: al dejar una colección fuera del entrenamiento, la cobertura cae en torno al 50 % de las imágenes; en una de las seis colecciones la precisión de lo emitido baja al 65 %. El modelo depende fuertemente de la similitud con las fuentes de entrenamiento.
- **Libros de horas**: no se entrenó con ellos. Emitió 23 de 149 líneas de texto como "dibujo", pese a ser correcto en las 475 imágenes. Debe darse de recortes de imagen, nunca de texto.
- **Sellos sobre papel**: no probados. Los sellos usados en entrenamiento son sellos colgantes sobre fondo negro; los sellos estampados en papel no se han evaluado.
- **Anotación de sellos sin verificación humana**: los sellos se anotaron con OWLv2 y no se han revisado uno a uno en el test; la métrica correspondiente está por confirmar.
- **Ambigüedad entre clases finas**: escudos, diagramas y ornamentos caen todos en "dibujo"; las categorías finas se solapan.
- **Estabilidad int8 entre lotes**: el autor advierte de que la salida de la red int8 cambia ligeramente según con qué imagen se evalúe; conviene no encadenar el resultado a una decisión rígida sin revisión humana.
- **Dependencia de licencias de datos**: el modelo se entrenó con fuentes CC BY 4.0 y CC0 (bien identificadas) y con 532 cartas medievales de Riksarkivet sin licencia publicada; esa porción del corpus no se distribuye y su uso en nuevos entrenamientos debe revisarse.
- **Uso comercial**: la licencia del artefacto es Apache 2.0, pero las obligaciones de atribución y las condiciones de reutilización de los datasets subyacentes deben respetarse en cualquier derivado.
- **Umbral calibrado**: por debajo de 0,901 el autor recomienda no emitir etiqueta; ignorar ese umbral lleva a coberturas mayores con precisión menor.
- **Alcance**: no detecta ni segmenta imágenes; no sirve para localizar figuras en una página completa sin un paso previo de layout.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Gabriel/picture-kinds-onnx
- Backbone base: https://huggingface.co/google/siglip2-base-patch16-224
- Backbone ONNX int8 utilizado: https://huggingface.co/onnx-community/siglip2-base-patch16-224-ONNX
- Proyecto RA-ATR (AI-Riksarkivet): https://github.com/AI-Riksarkivet/ra-atr
- AnnoPage 1.1.0: https://doi.org/10.5281/zenodo.17531858
- YALTAi Segmonto: https://doi.org/10.5281/zenodo.6814770
- S-VED: https://doi.org/10.5281/zenodo.7142456
- Bombe: https://doi.org/10.5281/zenodo.18757852
- LADaS 2: https://github.com/DEFI-COLaF/LADAS2 (commit `6415d000`)
- Beyond Words (BigLAM): https://huggingface.co/datasets/biglam/loc_beyond_words (commit `6c7f5fb3`)
- OWLv2 (anotación de sellos): https://huggingface.co/google/owlv2-base-patch16-ensemble
