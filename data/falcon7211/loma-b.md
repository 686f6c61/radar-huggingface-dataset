# Falcon7211/loma-b

## Resumen

LoMa-B es un checkpoint de pesos en formato `transformers` para el modelo LoMa-B, presentado en el articulo "LoMa: Local Feature Matching Revisited" (arXiv:2604.04931). No es un modelo generativo de lenguaje, sino un sistema de correspondencia de puntos clave (keypoint matching) orientado a vision por computador: dado un par de imagenes, detecta puntos clave en cada una y calcula descriptores para emparejarlos. Lo publica el usuario Falcon7211 como conversion del release original en PyTorch del repositorio `davnords/LoMa`.

La arquitectura combina un detector de puntos clave SuperPoint (procedente de `magic-leap-community/superpoint`) con una red de descriptores basada en DeDoDe-G, que integra un backbone VGG-19 y un backbone auxiliar `dinov2-large`. El matcher tiene un tamano oculto de descriptor de 256 dimensiones con 4 cabezas de atencion, y el pipeline procesa imagenes RGB de 784x784 por defecto. El total de parametros asciende a 336.420.643, con un repositorio de 5,5 GB.

Su relevancia es acotada pero especifica: facilita el uso de LoMa dentro del ecosistema `transformers` mediante `AutoModelForKeypointMatching`, lo que permite integrar matching de caracteristicas locales en pipelines estandar de Hugging Face sin depender del codigo original. El modelo acumula 73 descargas y no tiene likes, lo que sugiere un uso minoritario y orientado a investigacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Matcher transformer (descriptor_dim 256, 4 cabezas de atencion) con red de descriptores DeDoDe-G (VGG-19 + dinov2-large) y detector SuperPoint |
| Parametros totales | 336.420.643 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de contexto textual) |
| Tipos de cuantizacion | no disponible (pesos safetensors en precision original) |
| Idiomas soportados | no aplica (modelo de vision) |
| Licencia | no disponible |
| Formato de pesos | safetensors (`model.safetensors`), cargable con `transformers` |

## Arquitectura y entrenamiento

El modelo sigue el diseno de LoMa para matching de caracteristicas locales. La deteccion de puntos clave se delega en SuperPoint, convertido a escala de grises con la formula BT.601 dentro del metodo `LoMaForKeypointMatching.forward`. La parte de descriptores usa DeDoDe-G, que combina un backbone VGG-19 con un backbone auxiliar `dinov2-large`; el matcher opera con un tamano oculto de 256 y 4 cabezas de atencion. La entrada por defecto es RGB a 784x784.

El checkpoint publicado preserva la nomenclatura previa a la conversion (`transformers.*`) con los pesos `Wqkv` ya divididos por cabeza y `to_qk` duplicado en `q_proj`/`k_proj`; el script `conversion_mapping.py` renombra esas claves al cargar. Los pesos canonicos se pueden regenerar desde el release original `loma_B.pt` (SHA-256 `3a38824391e22b33bb3e10377c7736243fd8a2fbf1561446e7e133e497c35758`) mediante el script `convert_loma_to_hf.py` incluido en el repositorio. No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens o imagenes vistas, ni sobre si se aplicaron tecnicas de refinamiento posteriores.

## Capacidades

- Deteccion de puntos clave en imagenes mediante SuperPoint, con conversion interna a escala de grises BT.601.
- Calculo de descriptores locales con DeDoDe-G (VGG-19 + dinov2-large) a 784x784 RGB por defecto.
- Matching de puntos clave entre pares de imagenes, con post-procesado y umbral configurable (`threshold=0.2` en el ejemplo de la model card).
- Integracion nativa con `transformers` mediante `AutoImageProcessor` y `AutoModelForKeypointMatching`.
- Salida compatible con `post_process_keypoint_matching` del image processor.
- No soporta generacion de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingues; es exclusivamente un modelo de vision para correspondencia de caracteristicas.

## Casos de uso

- Reconstruccion 3D y structure-from-motion: el modelo proporciona correspondencias densas entre pares de imagenes que alimentan pipelines de estimacion de pose y triangulacion, gracias a la combinacion de SuperPoint y DeDoDe-G.
- SLAM visual: el matching de puntos clave en tiempo de ejecucion permite emparejar fotogramas consecutivos y cerrar bucles en sistemas de localizacion y mapeo.
- Registro de imagenes (image registration): alineacion de imagenes medicas, satelitales o de inspeccion industrial mediante correspondencias de puntos clave robustas.
- Costura de imagenes (image stitching) y panoramicas: el matching entre vistas solapadas permite estimar homografias y componer mosaicos.
- Localizacion visual basada en apariencia: comparacion de una consulta contra un mapa de referencia usando descriptores locales, util en navegacion y realidad aumentada.
- Benchmarking de matchers: al estar integrado en `transformers`, sirve para evaluar y comparar tecnicas de matching de caracteristicas locales en experimentos reproducibles.
- Preprocesado para tareas downstream de vision: generacion de correspondencias para segmentacion guiada, deteccion de cambios o seguimiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 336,4 M de parametros en precision original (fp32) se situa en torno a 1,3-1,5 GB solo para pesos, mas el coste de activaciones a 784x784 con dos backbones (VGG-19 y dinov2-large), que puede elevar el consumo total de forma notable.
- GPU recomendadas: no disponible en la informacion; por tamano, una GPU con al menos 8-12 GB de VRAM deberia ser suficiente, aunque no se confirma.
- Cabe en GPU de consumo: probablemente si en tarjetas de gama media-alta (por ejemplo, RTX 3060 12 GB o superiores), aunque no hay datos oficiales.
- Opciones de despliegue: `transformers` con `AutoModelForKeypointMatching` y `device_map="auto"`; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Enfoque | Contexto de entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LoMa-B (este) | 336,4 M | SuperPoint + DeDoDe-G | 784x784 RGB | no disponible | Hugging Face (`Falcon7211/loma-b`) |
| SuperPoint (`magic-leap-community/superpoint`) | no disponible | Detector + descriptor CNN | no disponible | no disponible | Hugging Face |
| DeDoDe-G | no disponible | Descriptor denso (VGG-19 + DINOv2) | no disponible | no disponible | Hugging Face / GitHub |
| LoMa original (`davnords/LoMa`) | no disponible | Matching de caracteristicas locales | no disponible | no disponible | GitHub (`davnords/storage`) |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- La licencia no esta declarada en la informacion disponible; antes de un uso comercial es imprescindible verificar los terminos del release original de LoMa y de los componentes SuperPoint y DeDoDe-G, que pueden tener licencias distintas.
- Es un modelo especializado en matching de puntos clave; no genera texto ni responde a instrucciones, por lo que no debe evaluarse con criterios de LLM.
- La resolucion de entrada por defecto es 784x784 RGB; resoluciones muy distintas pueden requerir ajustes y afectar a la calidad del matching.
- La conversion de SuperPoint a escala de grises con BT.601 es una decision de implementacion que puede introducir diferencias respecto al uso directo del detector original.
- El checkpoint conserva nombres de pesos previos a la conversion y depende de `conversion_mapping.py` para renombrarlos; cargarlo sin ese mapeo puede fallar.
- No hay informacion sobre sesgos, robustez ante condiciones adversas (iluminacion, oclusiones, cambios de escala) ni evaluacion cuantitativa publicada.
- Riesgo de alucinacion no aplica en el sentido de LLM, pero si existe riesgo de correspondencias erroneas en texturas repetitivas o escenas sin estructura; el umbral `threshold` es el principal control.
- El modelo tiene un uso muy minoritario (73 descargas, 0 likes) y no cuenta con validacion comunitaria extensa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Falcon7211/loma-b
- Paper LoMa: https://arxiv.org/abs/2604.04931
- Repositorio original LoMa: https://github.com/davnords/LoMa
- Checkpoint original `loma_B.pt`: https://github.com/davnords/storage/releases/download/loma/loma_B.pt
- Detector SuperPoint: https://huggingface.co/magic-leap-community/superpoint
- Script de conversion: `convert_loma_to_hf.py` (incluido en el repositorio del modelo)
- Dataset de ejemplo: https://huggingface.co/datasets/hf-internal-testing/image-matching-test-dataset
