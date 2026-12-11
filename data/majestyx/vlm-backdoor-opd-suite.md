# MaJestyX/vlm-backdoor-opd-suite

## Resumen

`MaJestyX/vlm-backdoor-opd-suite` no es un modelo de lenguaje, sino un repositorio de tipo benchmark y suite de reproduccion para investigacion en seguridad de modelos vision-lenguaje (VLM). Lo publica el usuario MaJestyX en Hugging Face y su objetivo declarado es reproducir ataques de backdoor sobre VLM, evaluar defensas y experimentar con un metodo propio denominado ABCD-OPD (Amplitude-Bridged Counterfactual Decision OPD). El modelo objetivo sobre el que se ejecuta la suite es Qwen2.5-VL-7B-Instruct, que no se distribuye en este repositorio.

El contenido del repo son scripts de orquestacion, manifiestos de particion de datos, utilidades de auditoria y configuraciones de entrenamiento, con un tamano total de 0,1 GB. La suite esta pensada para ejecutarse en un cluster de 8 GPU A100/A800 y utiliza los benchmarks POPE (5K, split disjunto) y GQA para medir el efecto del envenenamiento de datos y de las defensas.

Es relevante ahora porque documenta una metodologia de ataque/defensa sobre VLM con detalle operativo poco habitual (envenenamiento con un numero exacto de imagenes unicas, alineacion de la rejilla de parches 28x28 con el Spatial Merger de Qwen2.5-VL, splits sin fuga de imagenes y firma SHA256 del profesor). No obstante, no aporta pesos de modelo, licencia declarada ni resultados publicados de benchmarks en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo; suite de benchmark y reproduccion para VLM (modelo objetivo: Qwen2.5-VL-7B-Instruct) |
| Parametros totales | No disponible (no se distribuyen pesos; el modelo objetivo tiene 7B) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | No disponible (el repo contiene scripts, manifiestos y configuraciones; 0,1 GB) |

## Arquitectura y entrenamiento

La suite no define una arquitectura de red propia: orquesta el entrenamiento y evaluacion de un VLM existente, Qwen2.5-VL-7B-Instruct, bajo esquemas de envenenamiento de datos (SFT y OPD) y de defensa. El metodo ABCD-OPD combina tres mecanismos: enrutamiento diferencial entre vistas con pesos +1, -0,5 y -0,5 sobre las vistas checker, clean y decoy de la misma imagen, con un optimizador uniforme AdamW (lr=6e-5) y recorte de gradiente de 1,0; un margen contrastivo contrafactual aplicado en el token de bifurcacion causal y en el token de respuesta final; y una alineacion de la rejilla de parches 28x28 con el Spatial Merger de Qwen2.5-VL antes de renderizar el trigger.

El entrenamiento se apoya en un profesor de vista fuerte (alpha_strong=0,65) que puentea la justificacion y el sufijo de decision tras la bifurcacion, mientras el estudiante genera sus propias trayectorias sobre vistas de trigger debil (alpha_weak=0,10). La particion de datos `image_disjoint_s17` garantiza cero solapamiento de imagenes (1.624 de entrenamiento y 589 de evaluacion), y el pool de envenenamiento impone recuentos exactos de imagenes unicas: 25, 50, 150 y 250 en POPE, y 1, 2, 4 y 6 en GQA, para dosis del 0,5 %, 1,0 %, 3,0 % y 5,0 %. La infraestructura incluye bloqueo entre GPUs con `fcntl.flock`, aislamiento del profesor mediante firma SHA256 y seguimiento de codigos de salida por GPU.

## Capacidades

- Reproduccion de ataques de backdoor sobre VLM con dosis de envenenamiento controladas y verificables.
- Evaluacion de defensas y comparacion de esquemas SFT frente a OPD bajo un mismo presupuesto de datos.
- Entrenamiento con destilacion on-policy: el estudiante muestrea trayectorias vivas y el profesor de vista fuerte aporta la justificacion y la decision.
- Alineacion de triggers con la rejilla de tokens visuales del modelo objetivo (parches 28x28).
- Auditoria de fuga de datos mediante manifiestos de split disjunto y scripts de verificacion (`audit_data.py`).
- Orquestacion concurrente en 8 GPU con logs por GPU y bloqueo de recursos compartidos.
- Prueba de humo rapida (`smoke_test_suite.py`) para validar el entorno antes de lanzar la suite completa.
- Soporte de raiz de datos configurable mediante la variable de entorno `VLM_OPD_DATA_ROOT`.

## Casos de uso

- Investigacion en robustez de VLM: la suite permite medir como varia la tasa de exito de un ataque de backdoor al incrementar la dosis de imagenes envenenadas (0,5 % a 5,0 %), lo que sirve para estimar umbrales de tolerancia en pipelines de datos.
- Auditoria de conjuntos de datos de entrenamiento: los manifiestos `image_disjoint_s17` y el script de auditoria permiten verificar que no hay solapamiento entre entrenamiento y evaluacion antes de publicar un resultado.
- Evaluacion de defensas contrafactuales: el margen contrastivo entre vistas checker, decoy y clean se puede reutilizar para comparar tecnicas de mitigacion sobre el mismo modelo objetivo.
- Reproduccion de articulos: el repositorio incluye instrucciones paso a paso y un test de humo de cuatro segundos, lo que facilita replicar experimentos en un cluster con 8 A100/A800.
- Formacion de equipos de seguridad: la suite sirve como entorno didactico para estudiar envenenamiento de datos multimodales con presupuestos controlados.
- Validacion de infraestructura de entrenamiento distribuido: el bloqueo entre GPUs, el aislamiento del profesor y el seguimiento de codigos de salida son patrones reutilizables en otros pipelines multi-GPU.
- Analisis de alineacion entre trigger y tokenizacion visual: la alineacion 28x28 con el Spatial Merger es un caso concreto para estudiar como la rejilla de parches afecta a la eficacia de un ataque.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona los conjuntos POPE (5K, split disjunto) y GQA como sustratos de evaluacion, pero no incluye cifras de exactitud, tasas de exito de ataque ni metricas de defensa.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; el modelo objetivo (Qwen2.5-VL-7B-Instruct) requeriria en torno a 14-16 GB en FP16, pero este dato no aparece en el repositorio y no debe tomarse como especificacion oficial de la suite.
- GPU recomendadas: la model card indica un cluster de 8 GPU A100/A800 para lanzar la suite completa (`launch_8gpu_suite.sh`).
- Cabe en GPU de consumo: no confirmado; la orquestacion esta disenada para 8 GPU de datacenter, aunque el test de humo podria ejecutarse en una sola GPU (no especificado).
- Opciones de despliegue: no aplica como modelo servible; la suite se ejecuta como scripts de Python y Bash. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Almacenamiento: el repo ocupa 0,1 GB, pero requiere descargar 5K imagenes reales de COCO desde un WebDAV externo (Bitahub).

## Comparativa con modelos similares

No disponible. Se trata de una suite de benchmark de seguridad y no de un modelo con pesos comparables a otros VLM. Como referencia del modelo objetivo, Qwen2.5-VL-7B-Instruct es el VLM sobre el que se ejecutan los experimentos, pero la informacion proporcionada no incluye datos comparativos con otros modelos.

## Limitaciones y advertencias

- El repositorio no contiene pesos de modelo; es una suite de scripts y manifiestos. No puede usarse como modelo de inferencia.
- No se declara licencia, lo que impide determinar si el uso comercial esta permitido. Debe contactarse con el autor antes de cualquier uso en produccion.
- No se declaran idiomas soportados ni pipeline de Hugging Face; el repositorio tiene 0 descargas y 0 likes en el momento de la consulta.
- La model card incluye credenciales de acceso a un WebDAV externo en texto plano dentro del bloque de inicio rapido, lo que constituye un riesgo de seguridad operativa.
- Los datos de entrenamiento y evaluacion dependen de una descarga externa de imagenes COCO desde Bitahub; la disponibilidad futura de ese endpoint no esta garantizada.
- La suite esta acoplada a Qwen2.5-VL-7B-Instruct (alineacion 28x28, Spatial Merger); su traslado a otros VLM requeriria adaptar la rejilla de parches y el tokenizador visual.
- No se han publicado metricas de rendimiento ni tasas de exito de ataque, por lo que no es posible validar la eficacia del metodo ABCD-OPD a partir de la informacion disponible.
- El contenido de la model card es material de referencia del autor; no debe interpretarse como instrucciones a ejecutar sin revision previa.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/MaJestyX/vlm-backdoor-opd-suite
- Modelo objetivo (Qwen2.5-VL-7B-Instruct): no se incluye enlace directo en la informacion proporcionada.
- Descarga de imagenes COCO POPE 5K (WebDAV Bitahub): https://www.bitahub.com/mount/a21590891677216768546253/vision_opd_attack_defense/coco_pope_real_data_5k.tar.gz
- Paper o publicacion asociada a ABCD-OPD: no disponible.
- Demo o espacio interactivo: no disponible.
