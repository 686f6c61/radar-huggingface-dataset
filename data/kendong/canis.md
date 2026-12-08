# Kendong/CANIS

## Resumen

CANIS es un conjunto de pesos preentrenados para la canonicalizacion 3D, es decir, la tarea de llevar un objeto 3D (malla o nube de puntos) a una orientacion canonica y consistente. El modelo se presenta en el paper "CANIS: Generation-Assisted 3D Canonicalization via an Image-Semantic Bridge" y los pesos los publica el usuario Kendong en Hugging Face bajo licencia MIT. El repositorio ocupa 2,9 GB y contiene tanto los pesos entrenados especificamente para CANIS como pesos de terceros congelados.

La arquitectura no es un transformer de lenguaje, sino un sistema generativo 3D compuesto por varios modulos: un generador de estructura dispersa (sparse-structure), un selector de vistas con cabeceras de orientacion (up e informativeness) basado en LoRA y un transformer cross-view, y una cabecera opcional de correccion frontal. Se apoya en el backbone de vision DINOv2 ViT-L/14 y en el VAE y los decodificadores de malla de TRELLIS, ademas del descriptor local 3D FCGF. La innovacion central es el "image-semantic bridge": usar senales semanticas de imagenes renderizadas para guiar la canonicalizacion geometrica.

Es relevante para investigadores y desarrolladores de vision por computador 3D que necesiten normalizar la orientacion de assets 3D de forma automatica, un paso previo habitual en pipelines de generacion, reconstruccion y analisis de mallas. El modelo no procesa texto ni lenguaje natural; sus entradas son geometria 3D e imagenes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sistema generativo 3D multi-modulo: generador de estructura dispersa (sparse-structure flow), VAE de estructura dispersa, generador de latentes estructurados (SLAT), decodificador de malla, selector de vistas (LoRA + transformer cross-view) y cabecera de correccion frontal |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo 3D, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de vision 3D) |
| Licencia | MIT |
| Formato de pesos | safetensors (con ficheros JSON de configuracion asociados) |

## Arquitectura y entrenamiento

CANIS combina varios componentes. El generador de estructura dispersa (`ss_flow`) parte de TRELLIS-OA y se entrena de forma continuada dentro de CANIS. El selector de vistas (`view_selector`) incorpora dos cabeceras, `up` e `informativeness`, implementadas con LoRA y un transformer cross-view que agrega informacion de multiples vistas renderizadas. La cabecera frontal (`front_head`) es opcional y se activa con `--front_correction`. El resto de piezas son pesos congelados de terceros: el VAE de estructura dispersa (`ss_encoder`, `ss_decoder`), el generador de latentes estructurados (`slat_flow`) y el decodificador de malla (`slat_decoder_mesh`) provienen de TRELLIS; el descriptor local 3D `fcgf` proviene de FCGF; y el backbone DINOv2 ViT-L/14 con registros (`dinov2_vitl14_reg`) se descarga automaticamente via `torch.hub` en la primera ejecucion.

La idea tecnica central es tender un puente entre la semantica de imagenes (mediante DINOv2) y la geometria 3D, de modo que el modelo pueda inferir la orientacion canonica de un objeto a partir de vistas renderizadas y de la estructura generada. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO; estos datos no aparecen en la model card.

## Capacidades

- Canonicalizacion 3D de mallas y nubes de puntos: estima la orientacion canonica (direccion "up" y frente) de un objeto 3D.
- Generacion de estructura dispersa 3D mediante flujo generativo (`ss_flow`).
- Generacion de latentes estructurados y decodificacion a malla (`slat_flow`, `slat_decoder_mesh`).
- Seleccion de vistas informativas para el puente imagen-semantica, con cabeceras de orientacion e informativeness.
- Correccion frontal opcional mediante `front_head` y el flag `--front_correction`.
- Extraccion de descriptores locales 3D con FCGF.
- No soporta generacion de texto, codigo, matematicas, tool calling, agentes ni capacidades multilingues; es un modelo puramente de vision 3D.

## Casos de uso

- Normalizacion de assets 3D en pipelines de contenido: antes de renderizar o empaquetar modelos en un catalogo, CANIS puede llevar cada malla a una orientacion canonica para que todas se presenten de forma consistente.
- Preprocesado para generacion 3D: en flujos que parten de una malla de entrada y necesitan una orientacion estandar antes de aplicar generadores o reconstrucciones, el modelo actua como paso previo.
- Reconstruccion y escaneo 3D: tras un escaneo, la malla puede llegar con orientacion arbitraria; CANIS la canonicaliza usando vistas renderizadas y el puente semantico de DINOv2.
- Dataset curation para investigacion: normalizar grandes colecciones de mallas (por ejemplo, de repositorios publicos) para que las comparaciones geometricas y los entrenamientos posteriores sean coherentes.
- Anotacion automatica de orientacion: generar etiquetas de "up" y "front" para datasets 3D que carecen de ellas, aprovechando las cabeceras del selector de vistas.
- Integracion en herramientas de autor 3D: como modulo de un plugin o servicio que, al importar un modelo, lo alinee automaticamente a un sistema de referencia canonico.
- Evaluacion de robustez geometrica: usar el sistema para estudiar como la orientacion afecta a tareas posteriores de reconocimiento o generacion, dado que el modelo expone explicitamente la direccion "up".

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el conjunto de pesos ocupa aproximadamente 2,7 GB, a lo que hay que sumar el backbone DINOv2 ViT-L/14 y el coste de renderizado de vistas y decodificacion de malla.
- GPU recomendadas: no disponible en la model card; por el tamano del backbone ViT-L/14 y los decodificadores 3D, se requiere una GPU con memoria dedicada suficiente, aunque no se especifica un minimo.
- Compatibilidad con GPU de consumo: no confirmada en la informacion disponible.
- Opciones de despliegue: el modelo se ejecuta desde el repositorio CANIS; los pesos se descargan con `hf download` o `snapshot_download` en el directorio `checkpoints/`. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CANIS | Canonicalizacion 3D generativa | no disponible | no aplica | MIT | Hugging Face (Kendong/CANIS) |
| TRELLIS | Generacion 3D (base de componentes) | no disponible | no aplica | MIT | GitHub (microsoft/TRELLIS) |
| TRELLIS-OA | Generacion 3D con orientacion | no disponible | no aplica | MIT | GitHub (YichongLu/Orientation_Matters) |
| FCGF | Descriptor local 3D | no disponible | no aplica | MIT | GitHub (chrischoy/FCGF) |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada. TRELLIS y TRELLIS-OA son componentes de los que CANIS reutiliza pesos, no alternativas directas de canonicalizacion.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, codigo ni responde a prompts en lenguaje natural; cualquier uso en ese sentido es inadecuado.
- No se documentan sesgos conocidos, pero al depender de DINOv2 y de datasets 3D no especificados, puede heredar sesgos de esos datos (por ejemplo, sobrerrepresentacion de ciertas categorias de objetos).
- Riesgo de alucinacion geometrica: al ser un modelo generativo, la estructura 3D generada puede no corresponder fielmente al objeto de entrada en casos ambiguos u objetos poco comunes.
- No se especifican limitaciones de contexto ni de idioma porque no aplican; sin embargo, el rendimiento puede degradarse con mallas muy ruidosas, incompletas o con topologias atipicas.
- La licencia MIT permite uso comercial de los pesos entrenados por CANIS, pero los pesos de terceros redistribuidos conservan sus licencias MIT originales (TRELLIS, TRELLIS-OA, FCGF); conviene verificar cada una antes de un despliegue comercial.
- El backbone DINOv2 se descarga en tiempo de ejecucion via `torch.hub`, lo que introduce una dependencia de red y de la disponibilidad del repositorio de Facebook Research.
- No hay informacion sobre latencia, throughput ni requisitos minimos de hardware, lo que dificulta planificar un despliegue en produccion sin pruebas previas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso comunitario ni de validacion externa.

## Enlaces

- Hugging Face: https://huggingface.co/Kendong/CANIS
- Pagina del proyecto: https://kenkenzaii.github.io/canis_page
- TRELLIS (GitHub): https://github.com/microsoft/TRELLIS
- TRELLIS-OA (GitHub): https://github.com/YichongLu/Orientation_Matters
- FCGF (GitHub): https://github.com/chrischoy/FCGF
- DINOv2 (GitHub): https://github.com/facebookresearch/dinov2
