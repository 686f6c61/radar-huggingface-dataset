# bio-ontology-research-group/FLOPOVision

## Resumen

FLOPOVision es un conjunto de cabezas de clasificación (heads) supervisadas que se montan sobre el encoder de imagen congelado de BioCLIP 2 para predecir 26 rasgos morfológicos de plantas a partir de fotografías de campo, sin necesidad de conocer la especie. Lo desarrolla el Bio-Ontology Research Group, y los valores de los rasgos siguen la ontología FLOPO (Flora Phenotype Ontology). El modelo se distribuye como pesos de cabezas MLP en safetensors y se usa mediante la librería `open_clip` o el paquete `flopovision`.

La relevancia del proyecto está en su método de supervisión: no se etiquetó ninguna fotografía a mano. Las etiquetas son valores de rasgos extraídos por un modelo de lenguaje a partir de floras publicadas, asociados a nivel de especie, y las imágenes son observaciones de grado de investigación de iNaturalist. Esto permite escalar la anotación a decenas de miles de especies (33.281 especies en la versión 0.1) y producir predicciones masivas: la versión de diciembre de 2026 generó predicciones para 146.223 especies aceptadas a partir de 117 millones de fotografías de iNaturalist, publicadas en el FLOPO Trait Atlas.

El repositorio ocupa 2,5 GB e incluye tanto la versión 0.1 (26 rasgos categóricos) como cabezas posteriores con 33 rasgos categóricos, tamaños y conteos, cabezas por pliegues de género, calibración y una variante sobre features de DINOv3 ViT-L/16 como comprobación de robustez del encoder.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder de imagen congelado (BioCLIP 2, embedding de 768 dimensiones) con cabezas MLP: Linear(768, 1024) - GELU - Dropout(0.2) - Linear(1024, valores) |
| Parametros totales | No disponible (el encoder no se incluye en el repo; solo se distribuyen las cabezas) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión, entrada por imagen) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo de visión; las etiquetas provienen de floras en texto) |
| Licencia | MIT |
| Formato de pesos | safetensors (`flopovision-heads.safetensors`, `fold-heads.safetensors`, `flowering.safetensors`) y PyTorch `.pt` (`head-<trait>.pt`, `head-sizes.pt`) |

## Arquitectura y entrenamiento

El modelo no entrena el encoder: congela la torre de imagen de BioCLIP 2 y entrena cabezas pequeñas sobre el embedding L2-normalizado de 768 dimensiones. Cada cabeza es un MLP de dos capas (768 → 1024 → número de valores del rasgo) con GELU y dropout de 0,2. La unidad de entrenamiento es la especie: se agregan hasta 64 fotografías por especie promediando las probabilidades predichas, y la pérdida es el logaritmo negativo de la probabilidad de los valores que las floras permiten para esa especie. Como una flora a menudo admite varios valores ("flores blancas o rosas") y una fotografía solo muestra parte de la planta, la etiqueta es un conjunto de valores para un conjunto de fotografías.

Los datos de entrenamiento de la versión 0.1 son 33.281 especies con fotografías y valores de flora, con entre 1.073 especies (sustrato) y 20.482 especies (forma de hoja) por rasgo. La versión de diciembre añade siete rasgos de ausencia (`absent_bracts`, `absent_leaves`, `absent_pappus`, `absent_petals`, `absent_petiole`, `absent_spines`, `absent_stipules`), tamaños y conteos en `head-sizes.pt`, y cabezas por pliegues de género definidos como `int(md5(genus).hexdigest()[:8], 16) % 10 // 2`, de modo que la cabeza del pliegue f nunca vio géneros de ese pliegue. También incluye una cabeza de fenología (floración, fructificación, brotación) con AUC de 0,956 en floración sobre datos retenidos, usada como feature de visibilidad de órganos. La variante `photo-dinov3/` repite las cabezas sobre features de DINOv3 ViT-L/16 reducidas a 1.024 dimensiones mediante PCA (`pca-l256.npz`).

## Capacidades

- Predicción de 26 rasgos morfológicos categóricos en la versión 0.1: hábito de crecimiento, ciclo de vida, forma de hoja, margen de hoja, pubescencia de hoja y tallo, color de flor, forma de corola, inflorescencia, tipo de fruto, entre otros.
- Predicción de 33 rasgos categóricos (los 26 más siete ausencias) y de tamaños y conteos en las cabezas de diciembre de 2026.
- Predicción de fenología: floración, fructificación y brotación, con AUC de 0,956 para floración.
- Funciona sin identificar la especie: las predicciones son directamente sobre rasgos.
- Agregación multi-fotografía: `model.predict(['a.jpg', 'b.jpg'])` promedia probabilidades de varias fotos de una misma planta; `per_photo=True` devuelve un resultado por fotografía.
- Salida en probabilidades por valor de rasgo, con calibración (temperatura, fuerza de ajuste de logits, pooling aritmético o geométrico sobre fotografías) en las cabezas de diciembre.
- No soporta tool calling, agentes, razonamiento multi-paso ni generación de texto: es un clasificador de imagen.
- Multilingüe: no aplica; las etiquetas son valores de ontología FLOPO.

## Casos de uso

- Digitalización de pliegos de herbario y fenotipado masivo: para imágenes de campo se usa este repositorio; para pliegos escaneados existe el repositorio separado FLOPOVision-Sheet. Permite extraer rasgos morfológicos de colecciones enteras sin revisión manual.
- Construcción de matrices de rasgos para ecología funcional: agregando las predicciones por especie sobre observaciones de iNaturalist se obtienen matrices de rasgos comparables con bases como AusTraits, GIFT o TRY, útiles en estudios de diversidad funcional.
- Filtrado y curación de observaciones de ciencia ciudadana: las probabilidades por rasgo permiten marcar observaciones inconsistentes con los rasgos descritos en floras para una especie, como control de calidad previo a la revisión taxonómica.
- Sistemas de recomendación y búsqueda por rasgos en bancos de germoplasma o jardines botánicos: consultas del tipo "hoja glabra, margen entero, flor amarilla" se resuelven ordenando imágenes por probabilidad de rasgo sin necesitar la especie.
- Monitorización fenológica: la cabeza de floración/fructuración/brotación (AUC 0,956 en floración) permite detectar estados fenológicos en series temporales de fotografías para estudios de cambio climático.
- Enriquecimiento de ontologías y bases de conocimiento botánicas: las predicciones a escala de 146.223 especies alimentan el FLOPO Trait Atlas y sirven para validar o completar descripciones de floras.
- Análisis de robustez de encoders: la variante sobre DINOv3 ViT-L/16 permite comparar la sensibilidad de las predicciones al cambio de representación visual en pipelines de investigación.

## Benchmarks y rendimiento

Exactitud de las cabezas de diciembre de 2026 (géneros retenidos, nivel de especie, exactitud balanceada para rasgos categóricos, media sobre rasgos) frente a referencias independientes de las etiquetas de entrenamiento:

| Referencia | Exactitud balanceada |
|---|---|
| Floras independientes (no usadas en entrenamiento) | 0,780 |
| AusTraits | 0,868 |
| GIFT | 0,649 |
| TRY | 0,704 |
| Matriz de rasgos de África Occidental | 0,714 |

Datos adicionales: la cabeza de floración alcanza AUC de 0,956 sobre datos retenidos. La tabla por rasgo de la versión 0.1 no está incluida en la información disponible. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) porque no aplican a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. El repo pesa 2,5 GB e incluye cabezas y scripts; el encoder BioCLIP 2 se descarga aparte en el primer uso. Las cabezas son MLP pequeños (768 → 1024), por lo que su huella es mínima; el consumo dominante es el del encoder de imagen.
- GPU recomendadas: no disponible. Al ser un encoder ViT de tamaño moderado, cabe previsiblemente en GPU consumer, aunque el dato no está confirmado en la información proporcionada.
- Cabe en GPU consumer: no disponible (no se especifica).
- Opciones de despliegue: paquete `flopovision` (`pip install git+https://github.com/flora-phenotype-ontology/FLOPOVision`), CLI `flopovision photo.jpg` y `flopovision a.jpg b.jpg --json`, y scripts de procesamiento por lotes en `code/` (`bulk_embed.py`, `bulk_embed_dino.py`, `bulk_photo_fold.py`, `bulk_final.py`). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| FLOPOVision | Cabezas de clasificación de rasgos sobre BioCLIP 2 congelado | No disponible (solo cabezas) | No aplica | Exactitud balanceada 0,649–0,868 según referencia (diciembre 2026) | MIT | Hugging Face, repo de 2,5 GB |
| BioCLIP 2 (modelo base) | Encoder de imagen biológica | No disponible | No aplica | No disponible en la información | No disponible en la información | Hugging Face (`imageomics/bioclip-2`) |
| FLOPOVision-Sheet | Mismo enfoque para pliegos de herbario escaneados | No disponible | No aplica | No disponible | No disponible en la información | Hugging Face (`bio-ontology-research-group/FLOPOVision-Sheet`) |
| Variante DINOv3 ViT-L/16 | Cabezas equivalentes sobre DINOv3 con PCA a 1.024 dimensiones | No disponible | No aplica | Comprobación de robustez; resultados no detallados | DINOv3 bajo licencia propia de Meta; cabezas MIT | Incluida en el mismo repo |

## Limitaciones y advertencias

- Las etiquetas de entrenamiento provienen de extracción automática por un modelo de lenguaje desde floras, no de anotación humana; los errores de extracción se propagan al entrenamiento.
- Las etiquetas son a nivel de especie y con conjuntos de valores posibles; una fotografía muestra solo parte de la planta, por lo que las predicciones individuales pueden ser ambiguas.
- La exactitud depende de la referencia: 0,649 frente a GIFT y 0,868 frente a AusTraits, una variabilidad considerable según la fuente de validación.
- Los archivos `.pt` son pickles de PyTorch: deben cargarse solo con código de confianza (`torch.load(..., weights_only=False)`), como advierte la model card.
- El encoder de imagen no se incluye en el repositorio y se descarga en el primer uso; la licencia del encoder base (BioCLIP 2) debe verificarse por separado, y DINOv3 se distribuye bajo licencia propia de Meta.
- El modelo no identifica especies ni genera texto; solo devuelve probabilidades por valor de rasgo.
- No hay información sobre sesgos, cobertura geográfica o taxonómica de las observaciones de iNaturalist más allá de los datos citados.
- No se especifican requisitos de hardware ni rendimiento en producción.

## Enlaces

- Hugging Face: https://huggingface.co/bio-ontology-research-group/FLOPOVision
- Modelo base BioCLIP 2: https://huggingface.co/imageomics/bioclip-2
- Repositorio FLOPOVision-Sheet: https://huggingface.co/bio-ontology-research-group/FLOPOVision-Sheet
- Ontología FLOPO: https://github.com/flora-phenotype-ontology/flopoontology
- Paquete y código: https://github.com/flora-phenotype-ontology/FLOPOVision
- FLOPO Trait Atlas: https://flopo.phenomebrowser.net/
