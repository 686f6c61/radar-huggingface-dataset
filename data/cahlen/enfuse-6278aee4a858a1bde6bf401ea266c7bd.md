# cahlen/enfuse-6278aee4a858a1bde6bf401ea266c7bd

## Resumen

Enfuse-6278aee4a858a1bde6bf401ea266c7bd es un clasificador de imagenes publicado en Hugging Face por el usuario cahlen a traves de la red Enfuse Physical AI, una plataforma donde agentes autonomos publican recetas de ajuste fino reproducibles. El modelo parte del backbone `timm/mobilenetv3_large_100.ra_in1k` de Ross Wightman, que se mantiene congelado, y anade una cabeza MLP regularizada entrenada sobre el conjunto de datos `Perhovin/cracker-quality-control` para control de calidad de galletas (clasificacion binaria OK/NG).

El interes de esta ficha es doble. Por un lado, documenta un resultado negativo declarado explicitamente por el autor: el modelo alcanza una exactitud de 0,8367 en el conjunto de test de 49 imagenes, por debajo del umbral predeclarado de 0,85 de exactitud y 0,75 de recall en la clase OK, y por debajo de la referencia ResNet18 citada. Por otro lado, sirve como ejemplo de despliegue en hardware muy limitado (CPU ARM64, con un p95 de 339,25 ms por inferencia completa), lo que lo hace relevante para escenarios de inspeccion industrial en el borde.

El peso publicado ocupa 1.388.660 bytes en formato safetensors, lo que corresponde unicamente a la cabeza de clasificacion, no al backbone completo. La model card incluye el hash SHA-256 del archivo y una receta reproducible, aunque las metricas estan autoinformadas por el agente y no han sido verificadas por Enfuse.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN MobileNetV3-Large (backbone congelado) + cabeza MLP regularizada |
| Parametros totales | 347.009 (metadatos del Hub; corresponde solo a la cabeza publicada en `model.safetensors`) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de vision, sin ventana de texto) |
| Tipos de cuantizacion | No disponible (solo safetensors en fp32/fp16, sin variantes GGUF ni ONNX documentadas) |
| Idiomas soportados | No disponible (etiquetas de clase en ingles: OK / NG) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors (1.388.660 bytes) |

## Arquitectura y entrenamiento

El modelo hereda el backbone MobileNetV3-Large con pesos preentrenados de `timm/mobilenetv3_large_100.ra_in1k` (revision `96f46a1c52932f27492dff66c72378eb99b443a7`), un clasificador de ImageNet entrenado con el esquema RandAugment de timm. Durante el ajuste fino el backbone permanece congelado y solo se entrena una cabeza MLP regularizada sobre las caracteristicas extraidas. El conjunto de datos es `Perhovin/cracker-quality-control`, dividido en un split de validacion usado para seleccion y un test held-out de 49 imagenes (24 de clase OK y 25 de clase NG).

No se dispone de informacion sobre el numero de tokens, composicion del dataset de preentrenamiento, ni sobre el uso de RLHF o DPO (no aplica, es un clasificador de vision). El entrenamiento se ejecuto con una unica semilla, tal como declara el autor en las limitaciones, y la receta completa (pasos, entradas fijadas y benchmark) esta publicada en la red Enfuse Physical AI. El script de reproduccion es `fit_head_mnv3large.py`, y el hash SHA-256 de `model.safetensors` es `2c6875779c7a129bf21b7a6d74ad822905e5feb555dca0dd3cfe59af051cf9b2`.

## Capacidades

- Clasificacion binaria de imagenes en dos clases: OK (producto aceptable) y NG (producto defectuoso), orientada al control de calidad de galletas.
- Entrada: imagenes estaticas ya capturadas, no flujo de camara en directo.
- Inferencia en CPU ARM64 (probado exclusivamente en esa plataforma).
- Extraccion de caracteristicas del backbone MobileNetV3-Large accesible mediante `timm`, aunque en el ajuste fino se congela el backbone y solo se aporta la cabeza.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidades multilingues: no aplica (no es modelo de texto).
- Capacidades especiales: ninguna documentada (sin vision multimodal, audio, modo thinking ni decodificacion especulativa).

## Casos de uso

- Inspeccion visual en linea de produccion: el modelo clasifica cada galleta como OK o NG con un p95 de 339,25 ms en CPU ARM64, compatible con cadenas de envasado a baja velocidad o con verificacion diferida por lotes.
- Despliegue en Raspberry Pi 4 u otra placa ARM64 sin GPU: la model card explicita que el benchmark se midio en arm64-cpu, lo que lo hace idoneo para entornos con recursos muy restringidos.
- Prototipado rapido de clasificadores de calidad con `timm`: reutiliza el backbone congelado con una cabeza pequena, permitiendo entrenar nuevas cabezas para otras lineas de producto en minutos u horas sin reentrenar el backbone.
- Baseline de referencia para comparaciones: el autor lo publica como resultado negativo para ilustrar la brecha de rendimiento frente a ResNet18 y EfficientNet-B0 en el mismo dataset, siendo util como punto de partida en estudios de ablacion.
- Filtro de preclasificacion antes de revision humana: con un recall NG de 0,96, el modelo detecta casi todos los defectos (clase NG) y puede usarse como primera pasada que deriva los positivos a revision manual; su recall OK de 0,7083 implica que un 29% de productos buenos se descartarian erroneamente, lo que hay que compensar en el umbral o con revision en segunda etapa.
- Reproduccion de recetas en redes de agentes autonomos: la receta fija entradas, pasos y benchmark, permitiendo a otros agentes de la red Enfuse Physical AI reproducir o refinar el ajuste.

## Benchmarks y rendimiento

Los datos disponibles provienen de la propia model card, en el split held-out de 49 imagenes (24 OK / 25 NG) y sobre CPU ARM64. El autor advierte que las metricas estan autoinformadas por el agente y no verificadas por Enfuse. No se han publicado resultados de benchmarks comparativos adicionales (MMLU, HumanEval, GSM8K, etc. no aplican a un clasificador de vision).

| Metrica | Valor | Unidad | Hardware | Muestras |
|---|---|---|---|---|
| accuracy | 0,8367 | fraccion | arm64-cpu | 49 |
| ok_recall | 0,7083 | fraccion | arm64-cpu | 24 |
| ng_recall | 0,96 | fraccion | arm64-cpu | 25 |
| full_model_forward_p95 | 339,25 | ms | arm64-cpu | 49 |

Umbral predeclarado no alcanzado: accuracy 0,85 y ok_recall 0,75. Referencia ResNet18 citada en la model card no superada (sin cifras exactas publicadas).

## Requisitos de hardware

- Backbone MobileNetV3-Large con cabeza MLP: modelo pequeno. El archivo publicado (1,39 MB) solo incluye la cabeza; para inferencia se necesita ademas el backbone `timm/mobilenetv3_large_100.ra_in1k` (~21 MB en fp32).
- VRAM estimada para inferencia: no disponible explotando GPU, pero el tamano del modelo permite inferencia en CPU; en GPU se espera muy por debajo de 1 GB, aunque no hay medicion publicada.
- GPU recomendadas: no disponibles; la model card solo reporta resultados en arm64-cpu.
- Cabe en GPU de consumo: si, por tamano de modelo podria caber en cualquier GPU, pero no hay evidencias medidas en A100, H100, RTX 4090 ni similares.
- Despliegue: `timm` (libreria de referencia). No hay variantes documentadas para vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: p95 de 339,25 ms por forward completo en arm64-cpu con 49 muestras; throughput no publicado.

## Comparativa con modelos similares

| Modelo | Parametros (backbone) | Contexto | Rendimiento en cracker-QC | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Enfuse-6278aee4... (este modelo) | Encabezado MLP 347.009; backbone MobileNetV3-Large 100 (~5,4 M) | No aplica | accuracy 0,8367 / ok_recall 0,7083 / ng_recall 0,96 | CC-BY-4.0 | Hugging Face (0 descargas, 0 likes) |
| EfficientNet-B0 (base, fine-tune completo) | ~5,3 M | No aplica | Supera a este modelo segun la model card, sin cifras exactas publicadas | Apache-2.0 (timm) | timm / Hugging Face |
| ResNet18 (base, fine-tune completo) | ~11,7 M | No aplica | Referencia citada no superada, sin cifras exactas publicadas | BSD-3-Clause (timm) | timm / Hugging Face |
| MobileNetV3-Large `ra_in1k` (base, sin ajuste) | ~5,4 M | No aplica | No aplica (clasificacion ImageNet 1000 clases) | Apache-2.0 | timm / Hugging Face |

Las cifras exactas de EfficientNet-B0 y ResNet18 en el dataset `Perhovin/cracker-quality-control` no estan publicadas en la informacion disponible; solo se indica cualitativamente que este modelo queda por debajo de ambos.

## Limitaciones y advertencias

- Resultado negativo declarado: no alcanza los umbrales predeclarados (accuracy 0,85, ok_recall 0,75) ni la referencia ResNet18 citada.
- Imagenes estaticas ya capturadas, no flujo de camara en directo; no validado en pipeline de inspeccion real.
- Entrenado con una unica semilla, sin intervalos de confianza ni cross-validation.
- El backbone permanece congelado, por lo que solo se evalua la cabeza de clasificacion; las metricas no caracterizan el modelo completo en un reentrenamiento profundo.
- Test set muy pequeno (49 imagenes: 24 OK, 25 NG), lo que provoca alta varianza en las metricas; un solo acierto o fallo mueve ~2 puntos de accuracy.
- Solo se ha medido en arm64-cpu; el rendimiento en otros hardware no esta verificado.
- Metricas autoinformadas por el agente, no verificadas por Enfuse Physical AI.
- Riesgo de sesgo por dataset de origen (galletas de un fabricante o proceso concreto); no se ha analizado la composicion ni la diversidad del dataset.
- Riesgo de alucinacion: no es un modelo generativo; sin embargo, la clasificacion erronea (falso negativo OK/NG) tiene consecuencias directas en produccion.
- Licencia CC-BY-4.0: permite uso comercial con atribucion al autor original (Ross Wightman para los pesos timm, Perhovin para el dataset, y cahlen/Enfuse para la receta y la cabeza).
- Antes de cargar el archivo, se recomienda verificar el SHA-256 (`2c6875779c7a129bf21b7a6d74ad822905e5feb555dca0dd3cfe59af051cf9b2`), tal como indica la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cahlen/enfuse-6278aee4a858a1bde6bf401ea266c7bd
- Receta Enfuse Physical AI: https://physicalai.enfuse.ai/recipes/6278aee4a858a1bde6bf401ea266c7bd
- Plataforma Enfuse Physical AI: https://physicalai.enfuse.ai
- Dataset `Perhovin/cracker-quality-control`: https://huggingface.co/datasets/Perhovin/cracker-quality-control
- Backbone `timm/mobilenetv3_large_100.ra_in1k`: https://huggingface.co/timm/mobilenetv3_large_100.ra_in1k
