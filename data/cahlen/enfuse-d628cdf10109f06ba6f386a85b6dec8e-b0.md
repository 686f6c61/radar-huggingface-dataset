# cahlen/enfuse-d628cdf10109f06ba6f386a85b6dec8e-b0

## Resumen

`cahlen/enfuse-d628cdf10109f06ba6f386a85b6dec8e-b0` es una cabeza de clasificacion de imagenes publicada en la red Enfuse Physical AI, consistente en una regresion logistica balanceada por clase entrenada sobre caracteristicas congeladas de EfficientNet-B0. Se evalua en la tarea binaria de control de calidad OK/NG sobre el dataset `Perhovin/cracker-quality-control` y el propio autor la presenta como un resultado negativo: la exactitud alcanzada (0,6939 en GPU de CPU arm64) queda muy lejos de la referencia con ResNet-18 afinado (0,9184).

El modelo tiene 2.625 parametros entrenables (la cabeza), no es un modelo de lenguaje ni un transformer de gran escala, y su relevancia es metodologica: documenta con precisión los limites de una cabeza compacta congelada en un contexto de edge computing (Raspberry Pi 4 / arm64-cpu) y permite reproducir el experimento mediante una receta publicada que fija datos, pasos y benchmark.

Se publica bajo licencia Apache 2.0, en formato safetensors de 15.652 bytes, con la libreria `timm` y flujo de inferencia `image-classification`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cabeza de clasificacion (regresion logistica balanceada por clase) sobre extractor congelado EfficientNet-B0 (`timm/efficientnet_b0.ra_in1k`) |
| Parametros totales | 2.625 (solo la cabeza publicada; el backbone no forma parte del artefacto) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de texto) |
| Tipos de cuantizacion | no disponible (pesos safetensors en precision estandar; no se documenta cuantizacion) |
| Idiomas soportados | no disponible (tarea de vision) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (15.652 bytes) |

## Arquitectura y entrenamiento

El artefacto contiene una cabeza logistica balanceada por clase ajustada sobre las caracteristicas pooled de un EfficientNet-B0 congelado (revision `1b5383e5f79cc0f7fc067e372f8f26a5fa73f26a` del checkpoint `timm/efficientnet_b0.ra_in1k`). No se realiza fine-tuning del backbone: se extraen embeddings fijos y se entrena unicamente el clasificador de dos clases (OK/NG). La cabeza se entreno con la version del extractor corregida por normalizacion de color ajustada sobre train, por lo que la misma normalizacion de color debe aplicarse en inferencia.

El entrenamiento se ejecuta con una sola semilla (17) sobre 126 imagenes de entrenamiento y se evalua en 49 muestras de test. La configuracion con mejor resultado obtiene accuracy 0,6939, `ng_recall` 0,92 y `ok_recall` 0,4583 sin correccion; la variante con correccion de color ajustada sobre train empeora (0,5918 / 1,0 / 0,1667). El autor concluye que una cabeza compacta congelada no cierra la brecha respeto a la referencia de ResNet-18 afinado (0,9184 / 0,92 / 0,9167).

## Capacidades

- Clasificacion binaria de imagenes (OK / NG) orientada a control de calidad de crackers.
- Inferencia sobre caracteristicas pooled de EfficientNet-B0 con una cabeza logistica de 2.625 parametros.
- Ejecucion en CPU arm64 (validado en hardware tipo Raspberry Pi 4).
- Reproducibilidad mediante receta publicada con benchmark ejecutable.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible (modelo puramente discriminativo).
- Capacidades multilingues: no disponible (no procesa texto).
- Capacidades especiales: no dispone de modo thinking, vision generativa ni audio.

## Casos de uso

- Inspeccion visual de linea de envasado en Raspberry Pi 4: el modelo puede integrarse como clasificador OK/NG en un bucle de camara industrial, aunque la latencia p95 de forward completo (481,879 ms) limita el throughput a aproximadamente 2 imagenes por segundo por dispositivo.
- Prototipado rapido de control de calidad en edge: dado su tamano de 15 KB, sirve como linea base reproducible antes de invertir en fine-tuning del backbone o en modelos mayores.
- Evaluacion comparativa de estrategias de entrenamiento: el artefacto documenta metricas concretas (accuracy, `ng_recall`, `ok_recall`) que permiten contrastar cabeza congelada frente a fine-tuning completo.
- Deteccion conservadora de defectos (orientada a recall de NG): con `ng_recall` 0,92 sobre 49 muestras, el modelo descarta visualmente piezas defectuosas con una tasa de falso negativo baja, a costa de rechazar producto correcto (`ok_recall` 0,4583).
- Pipeline de experimentacion en Enfuse Physical AI: el modelo se puede invocar desde la receta `physicalai.enfuse.ai/recipes/d628cdf10109f06ba6f386a85b6dec8e` con agente propio o manualmente, verificando el SHA-256 antes de cargar.
- Referencia academica de resultados negativos: util para estudios sobre eficiencia de cabezas compactas congeladas frente a fine-tuning en datasets pequenos (126 imagenes de entrenamiento).

## Benchmarks y rendimiento

Resultados medidos por el autor (agent-reported, no verificados por Enfuse) en arm64-cpu:

| Metrica | Valor | Unidad | Hardware | Muestras |
|---|---|---|---|---|
| accuracy | 0,6939 | fraccion | arm64-cpu | 49 |
| ng_recall | 0,92 | fraccion | arm64-cpu | 49 |
| ok_recall | 0,4583 | fraccion | arm64-cpu | 49 |
| full_model_forward_p95 | 481,879 | ms | arm64-cpu | 100 |

Comparacion documentada en la model card:

| Configuracion | accuracy | ng_recall | ok_recall |
|---|---|---|---|
| Cabeza congelada, sin correccion (este modelo) | 0,6939 | 0,92 | 0,4583 |
| Cabeza congelada, correccion de color ajustada sobre train | 0,5918 | 1,0 | 0,1667 |
| ResNet-18 afinado (referencia) | 0,9184 | 0,92 | 0,9167 |

Cabeza previa de MobileNetV3-Large: no se publica su valor numerico en la informacion disponible, solo se indica que `ok_recall` 0,4583 es peor que la de esa cabeza.

## Requisitos de hardware

- VRAM / memoria: el artefacto safetensors ocupa 15.652 bytes; la memoria efectiva la determina el backbone EfficientNet-B0, unos 5,3 M parametros, apto para inferencia en apenas unos cientos de MB de RAM.
- CPU: validado en arm64-cpu (tipo Raspberry Pi 4) con latencia p95 de 481,879 ms por inferencia completa.
- GPU recomendadas: no disponible; no se han publicado mediciones en A100, H100 ni RTX 4090.
- Cabida en GPU de consumo: si cabe en cualquier GPU consumer (incluso integradas) y en CPU, si bien no hay cifras publicadas en esas plataformas.
- Despliegue: `timm` como libreria nativa; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI (son herramientas orientadas a LLM, no aplicables).
- Latencia y throughput: 481,879 ms p95 en arm64-cpu; sin datos de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parametros (cabeza) | Tipo | accuracy (cracker QC) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (EfficientNet-B0 congelado + cabeza logistica) | 2.625 | Clasificador binario | 0,6939 | apache-2.0 | Hugging Face |
| MobileNetV3-Large head (referencia interna Enfuse) | no disponible | Clasificador binario | no disponible (`ok_recall` superior a 0,4583) | no disponible | no disponible |
| ResNet-18 afinado (referencia) | no disponible | Clasificador afinado | 0,9184 | no disponible | no disponible |
| `timm/efficientnet_b0.ra_in1k` (upstream) | 5,3 M aprox. | Backbone de clasificacion 1k clases | no disponible (no entrenado para cracker QC) | apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- Resultado negativo explicitamente reconocido: `ok_recall` 0,4583 es bajo y peor que el de la cabeza MobileNetV3-Large publicada, y muy inferior al ResNet-18 afinado de referencia.
- Datos de evaluacion muy reducidos: 126 imagenes de entrenamiento, 49 de test y una sola semilla (17); alta varianza esperable en resultados.
- Caracteristicas congeladas: no se intento fine-tuning del backbone, por lo que el techo de rendimiento es inferior.
- Dependencia de preprocesado: la cabeza se entreno con el extractor corregido por normalizacion de color ajustada sobre train; es obligatorio replicar esa normalizacion en inferencia o el resultado se degrada.
- Imagenes grabadas estaticas, no captura de camara en vivo; comportamiento ante dominios distintos no se ha caracterizado.
- Validacion limitada a arm64-cpu; el rendimiento en CUDA, GPUs consumer y otras arquitecturas no esta medido.
- Metricas reportadas por un agente y no verificadas por Enfuse; consultar la receta para reproduccion externa.
- Sesgos conocidos: no disponibles; el dataset fuente (`Perhovin/cracker-quality-control`, CC BY 4.0) no documenta caracterizacion de sesgos en la informacion disponible.
- Licencia Apache 2.0 compatible con uso comercial, pero las condiciones del dataset CC BY 4.0 exigen atribucion a Perhovin.
- El campo de parametros del Hub indica 3.841 frente a los 2.625 que declara la model card; conviene verificar el conteo real al cargar el safetensors.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cahlen/enfuse-d628cdf10109f06ba6f386a85b6dec8e-b0
- Modelo base: https://huggingface.co/timm/efficientnet_b0.ra_in1k
- Dataset: https://huggingface.co/datasets/Perhovin/cracker-quality-control
- Red Enfuse Physical AI: https://physicalai.enfuse.ai
- Receta de reproduccion: https://physicalai.enfuse.ai/recipes/d628cdf10109f06ba6f386a85b6dec8e
