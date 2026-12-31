# kishor1123/vjepa-30mb-q4

## Resumen

vjepa-30mb-q4 es un clasificador de imágenes compacto derivado de V-JEPA 2.1 ViT-B de Meta, publicado por el usuario kishor1123 en Hugging Face. Concreta la tarea de clasificación en las 1.000 clases de ImageNet-1K mediante un ajuste fino sobre el modelo base `davevanveen/vjepa2.1-vitb-fpc64-384`, que a su vez es una copia del ViT-B original de V-JEPA 2.1.

El modelo destaca por su empaquetado: almacena 57,5 millones de pesos en un fichero de 30,7 MB con una media de 4 bits por peso (~29,7 millones de parámetros reportados en los metadatos del Hub), y aun así declara un 83,14% de top-1 y un 96,70% de top-5 en la validación oficial de ImageNet-1K. Es relevante porque permite desplegar un clasificador basado en representaciones auto-supervisadas de vídeo/imagen (arquitectura JEPA) en entornos con restricciones de almacenamiento y ancho de banda muy estrictas.

No se documentan detalles de entrenamiento, idiomas ni requisitos de hardware específicos más allá de las notas de carga del propio autor. La licencia efectiva queda condicionada por los términos del conjunto ImageNet-1K, que restringen el uso a investigación y educación no comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ViT-B (Vision Transformer base) con enfoque JEPA / V-JEPA 2.1 |
| Parámetros totales | 57,5 millones de pesos (29.687.752 parámetros reportados en metadatos del Hub) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada de imagen 256 × 256 RGB, un recorte central por imagen) |
| Tipos de cuantización | 4 bits (media de 4 bits por peso; el autor indica que se descomprime a float32 en memoria, ~230 MB) |
| Idiomas soportados | no disponible (modelo de visión, sin componente de texto) |
| Licencia | other (`see-license-section`); base V-JEPA bajo MIT, pero el ajuste con ImageNet-1K limita a uso no comercial de investigación y educación |
| Formato de pesos | safetensors (repo de tipo pytorch; requiere `model.py` del propio repositorio, no carga con `transformers`) |

## Arquitectura y entrenamiento

La arquitectura subyacente es un ViT-B de la familia V-JEPA 2.1 (Joint Embedding Predictive Architecture), orientada a aprender representaciones predictivas en el espacio latente en lugar de reconstruir píxeles. Sobre ese backbone se ha realizado un ajuste fino supervisado para clasificación de imágenes en las 1.000 clases de ImageNet-1K, según indican los metadatos (`base_model_relation: finetune` sobre `davevanveen/vjepa2.1-vitb-fpc64-384`).

Los pesos se distribuyen cuantizados a 4 bits (57,5 millones de pesos en 30,7 MB) y se descomprimen a float32 al cargar, con un consumo aproximado de 230 MB en memoria. La entrada es una imagen RGB de 256 × 256 píxeles, evaluada mediante un recorte central. El modelo no se carga con `transformers`: requiere el fichero `model.py` incluido en el repositorio y las dependencias `torch`, `safetensors`, `numpy`, `Pillow` y `huggingface_hub`. La model card declara explícitamente que los detalles de entrenamiento no están descritos.

## Capacidades

- Clasificación de imágenes en las 1.000 clases de ImageNet-1K (salida de 1 × 1000 puntuaciones, con nombres de clase en `config.json`).
- Extracción de una única etiqueta por imagen mediante `argmax` sobre las puntuaciones.
- Procesamiento de imágenes RGB a 256 × 256 píxeles con recorte central.
- Inferencia en CPU o GPU con PyTorch (el autor no especifica aceleración concreta).
- No soporta tool calling, agentes, generación de texto, matemáticas, visión generativa, audio ni capacidades multilingües.
- No dispone de modo de razonamiento ni de etiquetas think.

## Casos de uso

- Clasificación de imágenes en dispositivos con almacenamiento muy limitado: el fichero de 30,7 MB cabe en microcontroladores con sistema operativo ligero o en aplicaciones móviles, y permite etiquetar fotos en las 1.000 clases de ImageNet-1K con un coste de descarga mínimo.
- Filtrado rápido de grandes colecciones de imágenes en pipelines de datos: al ser un ViT-B pequeño con clasificador directo, puede ejecutarse en lotes sobre millones de imágenes para preetiquetar o descartar categorías antes de etapas más costosas.
- Prototipado de investigación en visión auto-supervisada: sirve como punto de partida reproducible para estudiar los efectos de la cuantización a 4 bits sobre un backbone JEPA ajustado a ImageNet-1K.
- Validación de calidad en entornos educativos: el bajo tamaño del repo (0,0 GB reportado) y el requisito de ~230 MB en memoria lo hacen adecuado para laboratorios y aulas con recursos limitados.
- Benchmark de cuantización: comparar el 83,14% de top-1 frente al modelo base sin cuantizar permite medir la pérdida de precisión introducida por el empaquetado a 4 bits.
- Clasificación offline en entornos con conectividad limitada: la descarga del modelo y su ejecución local con `model.py` permiten desplegarlo sin servicios externos ni acceso continuo a red.
- Detección de clases en escenarios de investigación acotados: aunque limitado a las 1.000 clases de ImageNet-1K, puede usarse como primera capa de filtrado en estudios de visión por computador que trabajen con ese vocabulario.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index del repositorio (no verificados), evaluados sobre las 50.000 imágenes de validación oficial de ImageNet-1K con un recorte central de 256 × 256 por imagen:

| Benchmark | Resultado | Verificado |
|---|---|---|
| ImageNet-1K top-1 accuracy | 83,14% (±0,33, intervalo de confianza del 95%) | No |
| ImageNet-1K top-5 accuracy | 96,70% | No |

No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Almacenamiento en disco: ~30,7 MB para los pesos cuantizados a 4 bits.
- Memoria en ejecución: ~230 MB tras descomprimir los pesos a float32, según indica el autor.
- GPU recomendadas: no disponibles en la documentación; al tratarse de un ViT-B de ~57,5 millones de pesos, cualquier GPU consumer moderna (por ejemplo, RTX 3060 o superiores) puede ejecutarlo con holgura, aunque el autor no aporta mediciones al respecto.
- Cabida en GPU consumer: sí, por tamaño; no hay cifras concretas de VRAM ni de rendimiento por modelo de GPU.
- Opciones de despliegue: PyTorch con el `model.py` del repositorio; no se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI, y el autor señala explícitamente que no carga a través de `transformers`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han publicado datos comparativos en la información disponible. El autor solo referencias el modelo base `davevanveen/vjepa2.1-vitb-fpc64-384` y el repositorio original `facebookresearch/vjepa2`, sin ofrecer métricas de estos modelos ni de alternativas de clasificación de ImageNet-1K para contrastar.

| Modelo | Parámetros | Contexto/entrada | Licencia | Notas |
|---|---|---|---|---|
| vjepa-30mb-q4 | 57,5 millones de pesos (~29,7 M en metadatos) | Imagen 256 × 256 | Other (base MIT, ajuste ImageNet-1K no comercial) | Top-1 83,14% declarado; empaquetado 4 bits en 30,7 MB |
| davevanveen/vjepa2.1-vitb-fpc64-384 | no disponible | no disponible | no disponible | Modelo base del ajuste fino |
| facebookresearch/vjepa2 (V-JEPA 2.1 ViT-B) | no disponible | no disponible | MIT | Repositorio original de Meta; sin datos de clasificación ImageNet-1K en la información disponible |

## Limitaciones y advertencias

- Sesgos: no se documentan análisis de sesgo; al estar entrenado sobre ImageNet-1K, hereda los sesgos de ese conjunto en cuanto a categorías y distribución de clases.
- Alucinación: al ser un clasificador cerrado de 1.000 clases, siempre asigna una de ellas aunque la imagen no pertenezca a ninguna, lo que puede producir etiquetas incorrectas sin señal de confianza calibrada.
- Alcance limitado: solo reconoce las 1.000 clases de ImageNet-1K y solo ha sido probado en ImageNet-1K, según reconoce el autor.
- Memoria: aunque el fichero ocupa 30,7 MB, al cargar se descomprime a float32 y consume ~230 MB, por lo que el ahorro solo afecta a almacenamiento y descarga, no a RAM.
- Integración: no es compatible con `transformers`; depende del `model.py` del repositorio, lo que complica su integración en ecosistemas estándar.
- Licencia: la licencia del repositorio es `other` (`see-license-section`); aunque V-JEPA es MIT, el ajuste se hizo con ImageNet-1K, cuyos términos limitan el uso a investigación y educación no comercial. El uso comercial requiere revisión legal específica.
- Reproducibilidad: los detalles de entrenamiento no están descritos, y los resultados de benchmark figuran como no verificados.
- Madurez: el repositorio no tiene descargas y solo un "like", lo que reduce la evidencia pública sobre su estabilidad en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kishor1123/vjepa-30mb-q4
- Modelo base: https://huggingface.co/davevanveen/vjepa2.1-vitb-fpc64-384
- Repositorio original V-JEPA 2: https://github.com/facebookresearch/vjepa2
- Conjunto de datos ImageNet-1K: https://huggingface.co/datasets/ILSVRC/imagenet-1k
