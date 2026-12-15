# lhk66666/CoFL-S

## Resumen

CoFL-S es un checkpoint de un modelo de navegación visual-lenguaje (visual-language navigation) orientado a robótica, publicado por el usuario lhk66666 en Hugging Face. El modelo toma como entrada una observación RGB-D y una instrucción de navegación en lenguaje natural, y produce como salida un campo continuo en el plano del suelo junto con logits de cuatro acciones discretas: STOP, MOVE_FORWARD, TURN_LEFT y TURN_RIGHT. Se trata de un modelo de política (policy) para navegación local condicionada por lenguaje, no de un modelo generativo de texto.

El backbone es SigLIP2 base con parches de 16 píxeles y preprocesado de imagen a 224 píxeles, sobre el que se ha realizado un ajuste fino. El artefacto publicado es un checkpoint completo de PyTorch Lightning en formato `.ckpt` (5.336.379.647 bytes, unos 5,3 GB), con esquema CoFL versión 2, guardado en la época 0 y el paso global 85.000. El repositorio ocupa 16,0 GB e incluye además el código fuente correspondiente en `source/cofl-source.tar.gz`.

La relevancia del release es fundamentalmente metodológica: el paper asociado, "CoFL-S: Spatially Queryable Sector Flow Fields for Local Language-Conditioned Navigation" (arXiv:2607.02222), propone campos de flujo sectoriales consultables espacialmente para navegación local condicionada por lenguaje. El checkpoint se distribuye como release de investigación saneado, con restricciones de uso no comercial y sin autorización comercial explícita.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone SigLIP2 base (patch 16, preprocesado 224 px) con cabeza de política CoFL-S; esquema CoFL 2 |
| Parametros totales | No disponible (el checkpoint contiene 575 entradas en `state_dict`; no se publica el recuento de parámetros) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (modelo de política por observación; no se especifica ventana de contexto textual) |
| Tipos de cuantizacion | No disponible (solo se distribuye checkpoint PyTorch Lightning completo en `best.ckpt`) |
| Idiomas soportados | No disponible (las instrucciones de navegación se expresan en lenguaje natural, pero no se declara lista de idiomas) |
| Licencia | `cofl-model-license-1.0` (términos compuestos: CC BY-NC-SA 3.0 US para contribuciones originales de CoFL, acuerdo de datos fuente Matterport3D y Apache-2.0 para componentes SigLIP2) |
| Formato de pesos | Checkpoint completo de PyTorch Lightning (`best.ckpt`), con configuración, tokenizer/procesador y pesos embebidos |

## Arquitectura y entrenamiento

El modelo se construye sobre el backbone SigLIP2 base con patch 16 y preprocesado de imagen a 224 píxeles, afinado para la tarea de navegación local condicionada por lenguaje. La entrada es una observación RGB-D junto con una instrucción de navegación; la salida combina un campo continuo en el plano del suelo (ground-plane field) y logits de acción discreta para STOP, MOVE_FORWARD, TURN_LEFT y TURN_RIGHT. El checkpoint corresponde a un entrenamiento de PyTorch Lightning guardado en la época 0 y el paso global 85.000, e incluye el optimizador, el scheduler, los estados de bucles y los estados aleatorios completos.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La model card menciona un acuerdo de datos fuente de Matterport3D y un registro histórico de procedencia de anotaciones con límites conocidos, lo que sugiere el uso de datos de navegación en interiores, pero no se detalla la composición. El release incluye el código fuente CoFL y CoFL-S bajo Apache-2.0 en `source/cofl-source.tar.gz`, con configuración, dependencias bloqueadas e instrucciones de reproducción.

## Capacidades

- Navegación local condicionada por lenguaje: genera un campo continuo en el plano del suelo a partir de una observación RGB-D y una instrucción de navegación.
- Predicción de acciones discretas: emite logits para STOP, MOVE_FORWARD, TURN_LEFT y TURN_RIGHT.
- Procesamiento multimodal RGB-D: consume observaciones de profundidad y color con preprocesado SigLIP2 a 224 píxeles.
- Consulta espacial: el paper describe campos de flujo sectoriales consultables espacialmente (spatially queryable sector flow fields).
- Carga autocontenida: configuración, tokenizer/procesador y pesos están embebidos; la carga no requiere descargar un modelo preentrenado ni las rutas originales de entrenamiento.
- No se declaran capacidades de generación de texto libre, tool calling, agentes multi-paso, visión general ni audio.

## Casos de uso

- Navegación de robots móviles en interiores: el modelo traduce instrucciones como "ve a la cocina" en acciones locales (avanzar, girar, detenerse) a partir de la observación RGB-D, lo que permite control reactivo de bajo nivel en plataformas con cámara de profundidad.
- Investigación en navegación visual-lenguaje: sirve como checkpoint de referencia para reproducir y comparar métodos de campos de flujo sectoriales frente a políticas basadas en waypoints o mapas explícitos.
- Evaluación de políticas locales: los logits de acción y el campo de plano del suelo permiten analizar la incertidumbre y la geometría de la decisión en entornos controlados.
- Integración en simuladores de robótica: el checkpoint puede cargarse con el loader CoFL (`load_policy`) y ejecutarse sobre observaciones sintéticas RGB-D para validar pipelines antes de desplegar en hardware.
- Estudio de robustez ante instrucciones: al condicionar la política por lenguaje natural, permite analizar cómo varía la acción ante reformulaciones de la instrucción en entornos de investigación.
- Base para ajuste fino académico: al incluir el código fuente y las dependencias bloqueadas, un grupo de investigación puede partir del checkpoint para adaptarlo a nuevos entornos o datasets no comerciales.
- Auditoría de reproducibilidad: los informes de saneamiento, verificación de inferencia y pruebas de reanudación incluidos permiten validar que el checkpoint publicado es equivalente al original en dos entradas sintéticas deterministas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card únicamente reporta una comprobación de compatibilidad: sobre dos entradas sintéticas RGB-D deterministas, el contexto codificado, las predicciones del campo y los logits de acción son exactamente iguales entre el checkpoint original y el saneado. Se indica explícitamente que esta comprobación no constituye una nueva evaluación de benchmark de navegación. Las evaluaciones históricas conservan el hash del checkpoint original (`015acb99eaf3fa8a47833e2c6cc6166eb6d18b274344789c7ed850a12763ca42`), distinto del hash del archivo publicado (`cce748914a88167a2566ffd724ed43f0f651841dcab25afcbef706f5ccd62b12`).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. El checkpoint pesa 5.336.379.647 bytes (unos 5,3 GB), lo que da una cota inferior aproximada de memoria para cargar los pesos; la memoria total dependerá del tamaño de las activaciones y del dispositivo elegido.
- GPU recomendadas: no disponible. La model card no especifica GPU concretas; indica que para despliegue se seleccione un dispositivo soportado por el PyTorch instalado.
- Cabe en GPU de consumo: no confirmado. El tamaño del checkpoint (5,3 GB) es compatible con GPUs de 8 GB o más en términos de pesos, pero no se ha verificado ni documentado el consumo real de inferencia.
- Opciones de despliegue: carga mediante el loader CoFL (`from cofl.training.policy import load_policy; policy, config = load_policy("best.ckpt", device="cpu")`), con el código fuente incluido en `source/cofl-source.tar.gz` y dependencias gestionadas con `uv sync --locked`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este tipo de checkpoint de política.
- Latencia y throughput: no disponibles.
- Verificación de integridad: se recomienda comprobar `SHA256SUMS` tras la descarga y, para descargas inmutables, fijar `--revision` con el hash de commit del repositorio.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (políticas de navegación visual-lenguaje con campos de flujo) ni datos de rendimiento que permitan establecer una comparación cuantitativa.

## Limitaciones y advertencias

- Licencia restrictiva: el modelo se publica bajo `cofl-model-license-1.0`, con términos CC BY-NC-SA 3.0 US para las contribuciones originales de CoFL, acuerdo de datos fuente Matterport3D y Apache-2.0 para los componentes SigLIP2. No se concede autorización comercial; es un release de investigación con restricciones de uso.
- Obligaciones de atribución: al redistribuir el checkpoint deben conservarse `LICENSE` y `THIRD_PARTY_NOTICES.md`; el saneamiento de metadatos no elimina las obligaciones sobre los datos fuente.
- Procedencia de anotaciones: la model card advierte de límites en el registro histórico de procedencia de anotaciones, lo que puede afectar a la trazabilidad de los datos de entrenamiento.
- Sin evaluación de benchmark publicada: no hay resultados de navegación que permitan estimar el rendimiento real en entornos nuevos; la única verificación es de compatibilidad entre checkpoints.
- Sesgos conocidos: no disponibles.
- Riesgo de alucinación: no disponible para este tipo de modelo de política; no se documenta comportamiento ante instrucciones ambiguas o fuera de distribución.
- Limitaciones de idioma y contexto: no se declara lista de idiomas soportados ni longitud de contexto textual; el modelo procesa una observación por paso y no se especifica memoria de instrucciones largas.
- Estado de entrenamiento: el checkpoint está guardado en la época 0 y el paso global 85.000; no se indica que sea el punto de mejor rendimiento validado.
- Uso de código: el snapshot de código excluye tests locales y herramientas de mantenimiento; el wheel incluye la interfaz Studio compilada.
- Reanudación de entrenamiento: reubicar una ejecución de Lightning puede cambiar qué historial de callback de checkpoint restaura Lightning según el directorio de salida configurado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lhk66666/CoFL-S
- Paper: https://huggingface.co/papers/2607.02222
- Documentación de descargas fijadas a una revisión: https://huggingface.co/docs/huggingface_hub/guides/download
