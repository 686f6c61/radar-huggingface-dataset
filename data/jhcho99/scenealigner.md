# jhcho99/SceneAligner

## Resumen

SceneAligner es un conjunto de capas LoRA (rango 16) que adaptan el modelo de vision DINOv3 ViT-B/16 de Meta para una tarea muy concreta: la localizacion de planos de planta (floorplan localization) en el mundo real, apoyandose en reconstrucciones 3D alineadas con la gravedad. El trabajo lo firman Junhyeong Cho, Ruojin Cai y Hadar Averbuch-Elor, vinculados al Cornell VAILab, y se presento en NeurIPS 2026. No es un modelo generativo de texto ni un LLM, sino un adaptador de extraccion de caracteristicas visuales orientado a un pipeline de vision por computador y reconstruccion 3D.

El repositorio no contiene los pesos del modelo base: solo incluye `adapter_config.json` y `adapter_model.safetensors` con las capas LoRA. Para usarlo hay que cargar por separado los pesos de DINOv3 ViT-B/16 (bien desde la copia de timm, bien desde los pesos originales de Meta) y aplicar el adaptador mediante el codigo del repositorio oficial (`scenealigner.inference.load_model`). Esta pensado para investigadores que ya trabajan con DINOv3 y quieren reutilizar el adaptador sin reentrenar.

La relevancia actual es acotada pero clara: la localizacion de interiores a partir de reconstrucciones 3D y planos es un problema abierto en robotica, realidad aumentada y digitalizacion de edificios, y este adaptador ofrece una via ligera (LoRA) sobre un backbone de vision ya consolidado, con una variante especifica para el dataset Structured3D. El repositorio es muy pequeno (0.0 GB, practicamente solo los adaptadores) y no tiene descargas registradas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (rango 16) sobre DINOv3 ViT-B/16 (transformer de vision, patch 16) |
| Parametros totales | No disponible (solo se distribuyen las capas LoRA; los pesos del backbone no se incluyen) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (modelo de vision, no de texto) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo de vision, sin capacidades linguisticas) |
| Licencia | DINOv3 License (licencia "other"); los adaptadores de Structured3D quedan ademas sujetos a los terminos de uso de ese dataset |
| Formato de pesos | safetensors (`adapter_model.safetensors`) + `adapter_config.json` |
| Modelo base | facebook/dinov3-vitb16-pretrain-lvd1689m |
| Tarea (pipeline) | image-feature-extraction |
| Tamano del repositorio | 0.0 GB |

## Arquitectura y entrenamiento

SceneAligner no es un modelo autonomo: es un conjunto de capas LoRA de rango 16 que se insertan sobre el ViT-B/16 de DINOv3. El backbone es un transformer de vision con patch de 16 pixeles, preentrenado por Meta con el esquema DINOv3 (auto-supervisado, sin etiquetas). El adaptador se entrena para una tarea de correspondencia entre la densidad de una reconstruccion 3D alineada con la gravedad y un plano de planta, es decir, para emparejar la geometria observada en una escena con la representacion 2D del plano.

La informacion disponible no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de alineacion tipo RLHF/DPO (no aplicables a este tipo de tarea). Si se indica que existe una variante entrenada sobre Structured3D para localizacion de vista unica, y que los adaptadores son obra derivada de los pesos de DINOv3. La innovacion tecnica principal es el uso de LoRA para adaptar un backbone de vision congelado a una tarea de localizacion 3D-2D con un coste de almacenamiento minimo.

## Capacidades

- Extraccion de caracteristicas de imagen orientadas a la localizacion de planos de planta.
- Correspondencia entre mapas de densidad de reconstrucciones 3D alineadas con la gravedad y planos 2D.
- Localizacion de vista unica en interiores (variante Structured3D).
- Integracion con pipelines de reconstruccion 3D existentes mediante el codigo del repositorio.
- Reutilizacion del backbone DINOv3 ViT-B/16 con adaptadores ligeros, sin reentrenar el modelo completo.
- No soporta generacion de texto, tool calling, agentes ni capacidades multilingues: es un modelo puramente visual.

## Casos de uso

- Digitalizacion de edificios: a partir de una reconstruccion 3D de un interior, el adaptador permite alinear la escena con su plano de planta para generar modelos BIM o planos actualizados.
- Robotica de interiores: un robot que dispone de un plano del edificio puede usar SceneAligner para localizarse dentro de el comparando la densidad de su reconstruccion 3D con el plano.
- Realidad aumentada en interiores: superponer informacion digital sobre el plano fisico requiere conocer la posicion exacta del usuario; el adaptador ayuda a estimar esa correspondencia.
- Inspeccion y mantenimiento de instalaciones: localizar automáticamente una estancia o un equipo dentro de un plano a partir de capturas 3D, agilizando la documentacion de incidencias.
- Investigacion en vision 3D: servir como baseline reutilizable para experimentos de localizacion plano-escena sobre Structured3D y otros datasets de interiores.
- Prototipado rapido: al ser solo capas LoRA, permite experimentar con la tarea sin descargar ni reentrenar el backbone completo, reduciendo costes de almacenamiento y computo.
- Evaluacion comparativa de backbones de vision: utilizar el adaptador como referencia para medir como distintos checkpoints de DINOv3 rinden en localizacion de planos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada; depende del backbone DINOv3 ViT-B/16 y del pipeline de reconstruccion 3D asociado.
- GPU recomendadas: no disponible; al tratarse de un ViT-B/16, el backbone es relativamente ligero, pero el repositorio no especifica requisitos.
- Compatibilidad con GPU de consumo: no confirmada en la informacion disponible.
- Opciones de despliegue: carga mediante el codigo del repositorio oficial (`scenealigner.inference.load_model`), con pesos de DINOv3 obtenidos de timm o de Meta. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| SceneAligner (este) | LoRA sobre DINOv3 ViT-B/16 | No disponible (solo adaptadores) | No aplica | Localizacion plano-escena 3D | DINOv3 License | Hugging Face + GitHub |
| DINOv3 ViT-B/16 (base) | Transformer de vision | No disponible en la informacion | No aplica | Extraccion de caracteristicas visuales generales | DINOv3 License | Hugging Face (timm) / GitHub Meta |
| Alternativas especificas de floorplan localization | No disponible | No disponible | No disponible | Localizacion de planos | No disponible | No disponible |

No se dispone de datos suficientes para comparar con modelos equivalentes de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo autonomo: requiere cargar por separado los pesos de DINOv3 ViT-B/16; el repositorio solo contiene los adaptadores LoRA.
- Depende de una reconstruccion 3D alineada con la gravedad como entrada; sin ese preprocesado no puede aplicarse.
- La licencia DINOv3 condiciona el uso comercial; es necesario revisar el texto completo de la licencia antes de desplegar en produccion.
- La variante Structured3D esta sujeta ademas a los terminos de uso del dataset Structured3D, lo que puede limitar su uso comercial.
- No hay informacion sobre sesgos, tasas de alucinacion ni robustez en escenas fuera de distribucion.
- El repositorio no tiene descargas registradas y el tamano es practicamente nulo, lo que sugiere un proyecto de investigacion reciente y poco validado por la comunidad.
- No se documentan limitaciones de idioma porque el modelo no procesa texto.
- Al ser un adaptador de investigacion, no se garantiza mantenimiento ni soporte a largo plazo.

## Enlaces

- Hugging Face: https://huggingface.co/jhcho99/SceneAligner
- Paper (arXiv): https://arxiv.org/abs/2605.22581
- Codigo: https://github.com/Cornell-VAILab/SceneAligner
- Pagina del proyecto: https://Cornell-VAILab.github.io/SceneAligner
- Modelo base en timm: https://huggingface.co/timm/vit_base_patch16_dinov3.lvd1689m
- Pesos de DINOv3 (Meta): https://github.com/facebookresearch/dinov3
- Dataset Structured3D: https://structured3d-dataset.org/
