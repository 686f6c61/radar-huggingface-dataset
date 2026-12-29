# alesimoes/katana-dinov3

## Resumen

katana-dinov3 es un paquete de distribucion del codificador de imagenes DINOv3 ViT-L/16 en formato GGUF de 16 bits, publicado por el usuario alesimoes. No se trata de un modelo nuevo: es una copia sin modificar del fichero ya convertido por LocalAI-io a partir del modelo base de Meta `facebook/dinov3-vitl16-pretrain-lvd1689m`, alojada aqui para que el motor de inferencia katana descargue una revision fija y verificable.

El proposito es servir como extractor de caracteristicas visuales dentro del pipeline de imagen a 3D de katana (`katana-trellis2`). El codificador procesa la fotografia de entrada y produce embeddings que alimentan las etapas posteriores de reconstruccion. Al ser solo una conversion de formato, las capacidades y el rendimiento coinciden con los del modelo original de Meta, sin reentrenamiento.

Su relevancia es de infraestructura mas que de investigacion: permite usar un vision encoder de referencia en un motor escrito en C con dependencias minimas, con verificacion de integridad (tamano y sha256) y una licencia replicada en el propio repositorio. El repositorio ocupa 0,6 GB y no registra descargas ni "likes" en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-L/16) DINOv3 |
| Parametros totales | 303.129.600 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision; sin ventana de texto) |
| Tipos de cuantizacion | F16 (unico fichero publicado: `dino_f16.gguf`) |
| Idiomas soportados | no disponible (modelo de vision, sin entrada de texto) |
| Licencia | DINOv3 License (etiquetada como `other`, `license_name: dinov3-license`) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo subyacente es DINOv3 ViT-L/16, un transformer de vision con parches de 16x16 entrenado por Meta mediante auto-supervision. El fichero distribuido aqui es F16 y corresponde a una conversion de formato realizada por LocalAI-io sobre `facebook/dinov3-vitl16-pretrain-lvd1689m`; segun la model card, la conversion no incluye reentrenamiento. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset (`lvd1689m`) ni el uso de fases de RLHF o DPO.

La innovacion relevante para este paquete no es arquitectonica, sino de empaquetado: la conversion a GGUF permite que un runtime en C (katana) cargue el encoder con un catalogo integrado que valida tamano y sha256 antes de la ejecucion. No se menciona soporte de decodificacion especulativa ni de atencion lineal en la documentacion disponible.

## Capacidades

- Extraccion de caracteristicas de imagen: genera embeddings de imagen, que es la tarea declarada en el pipeline (`image-feature-extraction`).
- Codificador de vision para pipelines multimodales: actua como etapa inicial en el flujo imagen a 3D de katana.
- Ejecucion en un motor de inferencia en C sin dependencias pesadas (katana).
- Verificacion de integridad de pesos por tamano y sha256 en la descarga desde el catalogo de katana.
- Soporte de tool calling: no disponible (no es un modelo de lenguaje).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles, al no procesar texto.
- Capacidades especiales (modo thinking, audio, generacion de texto): no disponibles.

## Casos de uso

- Extraccion de embeddings de imagen en produccion: el modelo se usa para convertir lotes de fotografias en vectores de 16 bits que sirven de entrada a tareas de vision posteriores; su tamano (0,6 GB en repositorio) permite desplegarlo en hardware modesto frente a alternativas mas grandes.
- Pipeline de imagen a 3D con katana: es el uso previsto por el autor, donde el encoder procesa la fotografia de entrada antes de las etapas de reconstruccion de `katana-trellis2`.
- Ejecucion en entornos con runtime minimo: al ser GGUF y estar pensado para un motor escrito en C, encaja en despliegues con restricciones de dependencias, contenedores ligeros o sistemas embebidos.
- Descargas reproducibles en CI: la verificacion de tamano y sha256 contra el catalogo integrado permite garantizar que los pesos no han cambiado entre ejecuciones de un pipeline de pruebas.
- Extraccion de caracteristicas sin salida a red durante el entrenamiento: puede actuar como "frozen backbone" cuyas caracteristicas alimentan clasificadores o cabezas ligeras para tareas de reconocimiento visual.
- Prototipado de busqueda o recuperacion visual: los embeddings sirven para construir indices vectoriales de imagen a pequena y media escala cuando no se dispone de GPU de gran capacidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en F16: aproximadamente 0,6 GB solo para los pesos de 303 millones de parametros, mas el coste de activaciones que dependa de la resolucion de entrada (no cuantificado en la documentacion).
- Unico formato publicado: F16 GGUF; no se ofrecen versiones cuantizadas de menor precision en este repositorio.
- Cabe en GPU de consumo: si, en cualquier GPU con al menos unos 1-2 GB de VRAM libre, aunque el dato exacto de activaciones no esta disponible.
- GPU de datacenter (A100, H100): compatibles, pero innecesarias para este tamano; el modelo esta pensado para inference de bajo coste.
- Opciones de despliegue: el runtime propio del autor, katana (`katana pull dinov3`), que verifica tamano y sha256. No se documentan otros motores en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| katana-dinov3 (este) | 303.129.600 | GGUF F16 | Extraccion de caracteristicas de imagen | DINOv3 License | Hugging Face, copia fijada para katana |
| facebook/dinov3-vitl16-pretrain-lvd1689m | 303.129.600 | Pesos originales de Meta | Extraccion de caracteristicas de imagen | DINOv3 License | Hugging Face |
| LocalAI-io/dinov3-vitl16-pretrain-lvd1689m-GGUF | 303.129.600 | GGUF | Extraccion de caracteristicas de imagen | DINOv3 License | Hugging Face (origen de la conversion) |

Los tres comparten arquitectura y pesos; las diferencias son de empaquetado y de la revision fijada que usa cada repositorio. No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Es una copia sin modificar de otro repositorio: no aporta mejoras tecnicas sobre `LocalAI-io/dinov3-vitl16-pretrain-lvd1689m-GGUF` ni sobre el modelo original de Meta.
- Solo se distribuye en F16; quien necesite formatos mas compactos debera convertirlos por su cuenta.
- Licencia DINOv3: obliga a redistribuir copias y derivados bajo el mismo acuerdo e incluir el texto de la licencia, exige acreditar el uso de materiales DINO en publicaciones y excluye usos militares, de armas, nucleares y de espionaje. Conviene leer el texto completo en `LICENSE` antes de un uso comercial.
- El repositorio no esta afiliado ni respaldado por Meta, aunque los pesos derivan de un modelo de Meta.
- Al ser un encoder de vision, no genera texto ni mantiene conversaciones: no debe evaluarse con metricas de modelos de lenguaje.
- Riesgo de alucinacion: no aplica en el sentido habitual, pero los embeddings dependen de la calidad y del dominio de las imagenes de entrada; no hay informacion sobre sesgos o dominios de cobertura.
- No se han publicado protocolos de evaluacion ni comparativas de rendimiento en esta informacion, por lo que cualquier decision de produccion deberia acompanarse de una validacion propia sobre el conjunto de datos objetivo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/alesimoes/katana-dinov3
- Motor katana: https://github.com/alesimoes/katana
- Pipeline de imagen a 3D: https://huggingface.co/alesimoes/katana-trellis2
- Conversion GGUF de origen: https://huggingface.co/LocalAI-io/dinov3-vitl16-pretrain-lvd1689m-GGUF
- Modelo base de Meta: https://huggingface.co/facebook/dinov3-vitl16-pretrain-lvd1689m
- Licencia DINOv3: https://huggingface.co/alesimoes/katana-dinov3/blob/main/LICENSE
