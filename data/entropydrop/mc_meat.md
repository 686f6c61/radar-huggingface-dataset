# EntropyDrop/mc_meat

## Resumen

MC Meat es un modelo de segmentación semántica desarrollado por EntropyDrop para etiquetar los texels visibles de una skin clásica de Minecraft de 64 × 64 píxeles. A diferencia de un modelo de visión convencional, no trabaja sobre una fotografía de origen: toma como entrada la textura UV con canal alfa binario y combina ambas capas de la skin con seis vistas renderizadas para predecir una máscara binaria y siete clases semánticas mutuamente excluyentes.

El modelo se distribuye como una familia de checkpoints en formato SafeTensors; el punto de partida recomendado es `perfect205`, un ensamble de cuatro miembros entrenado sobre 205 skins revisadas, con un peso de descarga de unos 40 MiB. La inferencia completa requiere además backbones visuales congelados (DINOv2 y ViT-L/14 registers), un renderizador diferenciable de Minecraft y los seis ficheros de mapeo de vistas correspondientes.

Su relevancia radica en la especialización: resuelve una tarea de segmentación de dominio muy acotado (detección de superficies de "carne" expuesta en skins, con clases como ojos, boca, cejas, barba, sombra de ojos y nariz) y lo hace localmente, sin dependencias de servicios externos ni de fotografías de referencia. El repositorio es considerable (2,0 GB) porque incluye 1.177 checkpoints históricos, ablaciones y folds para reproducibilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (el repositorio describe una familia de redes específicas de la tarea combinadas en ensamble, con backbones visuales congelados DINOv2 y ViT-L/14 registers) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (modelo de visión, entrada de 64 × 64 texels) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (etiquetas y documentación) |
| Licencia | AGPL-3.0 |
| Formato de pesos | SafeTensors (con ficheros JSON de parámetros de calibración) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna de las redes específicas de la tarea. El pipeline descrito combina dos capas de la textura UV de la skin con seis vistas renderizadas por un renderizador diferenciable de Minecraft (`front_left`, `back_left`, `front_right`, `back_right`, `head_above_front` y `head_above_back`), cada una con su fichero de mapeo `<view>_mapping.pt`. Sobre esas representaciones actúan backbones visuales congelados: DINOv2 y ViT-L/14 registers. A partir de la versión v19, la extracción de características usa también `google/tipsv2-b14`, cuyo código personalizado se carga desde la caché local.

El checkpoint recomendado, `perfect205`, es un ensamble de cuatro miembros entrenado sobre 205 skins revisadas y acompañado de parámetros de calibración. El catálogo del repositorio lista 1.177 checkpoints de entrenamiento distintos distribuidos en 122 ficheros SafeTensors y 20 ficheros JSON de parámetros, con duplicados deduplicados; incluye folds, ablaciones y ejecuciones históricas con distintos esquemas, particiones y objetivos de entrenamiento. No se especifican en la información disponible el número de tokens, la composición del dataset ni el uso de RLHF o DPO, que en cualquier caso no encajan con una tarea de segmentación.

Una innovación destacable es la definición explícita de la visibilidad: las celdas transparentes, las celdas no usadas del atlas y las celdas internas totalmente cubiertas por la capa externa inflada en la vista ortográfica frontal se ignoran, según `uv_visibility.py` y `semantic_schema_v3.py`. Esto evita etiquetar texels que nunca resultan visibles en el personaje.

## Capacidades

- Segmentación semántica de texels visibles en skins de Minecraft de 64 × 64 con canal alfa binario.
- Predicción simultánea de una máscara binaria de selección y siete clases semánticas mutuamente excluyentes: 0 (otros o sin especificar), 1 (superficie corporal expuesta, incluidas mejillas, manos y pies), 2 (ojos, incluidas esclerótica y pupilas), 3 (boca y labios), 5 (cejas), 6 (barba y bigote), 9 (sombra de ojos, excluyendo delineador y pestañas) y 10 (nariz).
- Uso conjunto de las dos capas de la textura y de seis vistas renderizadas; la capa por sí sola no decide la clase.
- Generación de salidas estructuradas: `semantic.png` (ID de clase en cada canal RGB, alfa cero para celdas inválidas), `meat.png` (máscara binaria visual), `prediction.json` (etiquetas aplanadas, índices seleccionados y detalles de inferencia) y `probabilities.npz` (probabilidad binaria y probabilidades por clase en orden de ID 0, 1, 2, 3, 5, 6, 9, 10).
- Ejecución local sin fotografía de origen y sin servicios externos.
- Soporte de inferencia en CPU y GPU (CUDA si está disponible, CPU en caso contrario).
- No se describe soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multilingües más allá del inglés de sus etiquetas.

## Casos de uso

- Etiquetado automático de skins para catálogos y marketplaces: el modelo genera `semantic.png` y `meat.png` a partir de la textura UV, lo que permite clasificar y filtrar skins por contenido (por ejemplo, detectar superficies expuestas) sin revisión manual.
- Moderación de contenido en plataformas de skins de Minecraft: la máscara binaria de superficies expuestas y las clases de ojos, boca, nariz y sombra de ojos permiten construir reglas de revisión sobre miles de skins subidas por usuarios.
- Herramientas de edición asistida de skins: los índices seleccionados en `prediction.json` y las probabilidades de `probabilities.npz` pueden alimentar editores que resalten o recoloreen regiones concretas (ojos, barba, boca) de forma semiautomática.
- Investigación en visión por computador con geometría UV: el pipeline de seis vistas renderizadas y visibilidad explícita sirve como banco de pruebas para métodos de segmentación sobre mallas y atlas de texturas.
- Generación de datasets sintéticos etiquetados: al ejecutarse localmente sobre cualquier skin, el modelo puede producir anotaciones para entrenar o evaluar otros clasificadores de skins.
- Integración en pipelines de renderizado y previsualización: los resultados por texel pueden combinarse con el renderizador diferenciable ya requerido para la inferencia y alimentar visores de personajes con capas semánticas.
- Reproducibilidad de experimentos: el catálogo de 1.177 checkpoints con folds y ablaciones permite reproducir comparativas entre versiones (`perfect205`, `refresh201`, `v23`, `v19`, etc.) usando el código histórico correspondiente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El checkpoint recomendado `perfect205` ocupa unos 40 MiB, pero la inferencia completa necesita además los backbones congelados DINOv2 y ViT-L/14 registers, el renderizador diferenciable de Minecraft, los seis ficheros de mapeo de vistas y, desde v19, la caché local de `google/tipsv2-b14`.
- La verificación del hash y la carga del ensamble (`python checkpoint_store.py --name perfect205`) se ejecutan en CPU y no requieren los backbones externos.
- La inferencia admite `--device cuda` o CPU; sin `--device`, usa CUDA cuando está disponible y CPU en caso contrario.
- Entorno de referencia: Python 3.12, PyTorch 2.8.0 y torchvision 0.23.0.
- VRAM estimada: no disponible en la información proporcionada.
- GPU recomendadas: no disponible; el único requisito explícito es una build de PyTorch compatible con el dispositivo.
- Opciones de despliegue: script `predict.py` del repositorio con configuración en `local_paths.json` (o variables de entorno según `local_paths.py`); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. La tarea (segmentación semántica de texels visibles en skins de Minecraft de 64 × 64 con vistas renderizadas) es muy específica y no se citan alternativas en la model card.

## Limitaciones y advertencias

- Dominio muy restringido: solo skins clásicas de Minecraft de 64 × 64 con canal alfa binario; no se describe comportamiento en otros formatos o resoluciones.
- El contrato de etiquetas excluye explícitamente pelo, gafas, tocados, ropa y accesorios de la máscara binaria; las superficies expuestas en personajes estilizados o no humanos pueden cualificar, lo que introduce ambigüedad en esos casos.
- La capa por sí sola no decide la clase: usar el modelo sin las seis vistas renderizadas ni los mapeos no es un modo soportado.
- Riesgo de alucinación no aplicable en el sentido de generación de texto, pero sí existe riesgo de falsos positivos y falsos negativos en la máscara binaria y en las clases; no se publican métricas de precisión o recall.
- Dependencias externas no incluidas en el peso de 40 MiB: backbones DINOv2 y ViT-L/14 registers, renderizador diferenciable, mapeos de vistas y, desde v19, `google/tipsv2-b14` con código personalizado que el usuario debe revisar y confiar antes de ejecutar.
- Licencia AGPL-3.0: impone obligaciones de copyleft y de puesta a disposición del código fuente modificado en servicios en red; conviene revisar su compatibilidad antes de un uso comercial o de integrarlo en productos propietarios.
- El fichero `prediction.json` puede contener la ruta de entrada local, lo que tiene implicaciones de privacidad si se comparten salidas.
- Los checkpoints históricos pueden requerir código y contratos de entrada distintos; usar el código histórico correspondiente para experimentos antiguos.
- Repositorio de 2,0 GB por el gran número de checkpoints archivados; la descarga por defecto con filtro LFS evita bajar todo el archivo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/EntropyDrop/mc_meat
- Checkpoint recomendado: https://huggingface.co/EntropyDrop/mc_meat/blob/main/models/perfect205/model.safetensors
- Catálogo de checkpoints: https://huggingface.co/EntropyDrop/mc_meat/blob/main/models/index.json
- Historial de entrenamiento e investigación: https://huggingface.co/EntropyDrop/mc_meat/blob/main/EXPERIMENTS.md
- Licencia: https://huggingface.co/EntropyDrop/mc_meat/blob/main/LICENSE
- Configuración de rutas de ejemplo: https://huggingface.co/EntropyDrop/mc_meat/blob/main/local_paths.example.json
- Backbone TIPSv2: https://huggingface.co/google/tipsv2-b14
