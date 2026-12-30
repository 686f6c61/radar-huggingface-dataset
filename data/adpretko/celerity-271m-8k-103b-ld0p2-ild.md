# adpretko/celerity-271m-8k-103b-ld0p2-ild

## Resumen

Celerity 271M 8K es un checkpoint experimental de un modelo de lenguaje de 271 millones de parametros con arquitectura Celerity (codigo personalizado, no disponible en detalle), publicado por el usuario adpretko en Hugging Face. Corresponde al experimento `cp_271_msl8k_103b/ld_0.2_ild_cbcore2.6.0`, entrenado sobre un dataset de 103.000 millones de tokens con una longitud de secuencia maxima de 8K.

El modelo se distribuye como un checkpoint final (`checkpoint_13773.mdl`) convertido a bfloat16 para inferencia, con conversion registrada en la revision `0e3d5d375695293479df9d2a3717f05f71a345b4`. No incluye pipeline declarado, ni licencia, ni idiomas soportados en los metadatos de Hugging Face, y no presenta descargas ni likes en el momento de la consulta.

Su relevancia es limitada y de caracter puramente experimental: es un artefacto de investigacion cerrrado asociado a una serie de pruebas de entrenamiento (LD 0.2 e ILD como probabilidades maximas de dropout), sin model card funcional ni evaluaciones publicadas. Es util unicamente para reproducir el experimento o inspeccionar el checkpoint, no como modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Celerity (implementacion personalizada con `trust_remote_code`, detalles no disponibles) |
| Parametros totales | 271M |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 8K (segun la longitud maxima de secuencia de entrenamiento, `msl8k`) |
| Tipos de cuantizacion | no disponible; el checkpoint se publica en bfloat16 |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | estado de PyTorch (`pytorch`) convertido desde `checkpoint_13773.mdl`; repo de 0.5 GB |

## Arquitectura y entrenamiento

La arquitectura se identifica como "celerity" con codigo personalizado (`custom_code`), por lo que requiere `trust_remote_code=True` para cargar el modelo. No se proporcionan detalles sobre el tipo de bloque, atencion, normalizacion, vocabulario o esquema de posiciones. La informacion disponible se limita al nombre del experimento: `cp_271_msl8k_103b/ld_0.2_ild_cbcore2.6.0`, donde `271` corresponde a los parametros, `msl8k` a la longitud maxima de secuencia de 8.000 tokens, `103b` al volumen total de tokens de entrenamiento (103.000 millones) y `cbcore2.6.0` a la version del nucleo de implementacion.

El entrenamiento empleo las variantes `LD 0.2` e `ILD`, que segun la model card denotan probabilidades maximas de dropout. El checkpoint final es `checkpoint_13773.mdl`, con un total de 13.773 pasos registrados en el nombre del fichero. Se indica que existen detalles adicionales en `training_provenance.json`, pero no se ha incluido su contenido ni datos sobre composicion del dataset, uso de RLHF/DPO o tecnicas de optimizacion. No hay informacion sobre innovaciones tecnicas como atencion lineal, decodificacion especulativa o modos de razonamiento.

## Capacidades

- Generacion de texto autoregresiva basica, derivada de un modelo causal de 271M de parametros.
- Ventana de contexto de hasta 8.000 tokens segun la longitud de secuencia de entrenamiento.
- Carga mediante `model.eval()` y ejecucion en bfloat16.
- No se documentan capacidades de razonamiento, matematicas, codigo, vision ni audio.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes o razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (no se listan idiomas).
- Capacidades especiales (modo pensamiento, vision, audio): no disponibles.

## Casos de uso

- Reproduccion de experimentos de investigacion: cargar el checkpoint con `trust_remote_code=True` y `model.eval()` para verificar la reproducibilidad del entrenamiento de 103.000 millones de tokens en configuracion de 8K de contexto.
- Analisis de hiperparametros de dropout: comparar este checkpoint (`LD 0.2`, `ILD`) con otros de la misma serie para estudiar el efecto de las probabilidades maximas de dropout sobre la perdida final.
- Pruebas de infraestructura de conversion de pesos: usar la revision del convertidor `0e3d5d375695293479df9d2a3717f05f71a345b4` para validar pipelines de exportacion a bfloat16.
- Benchmarking de modelos pequenos de 271M: emplear el modelo como referencia de base en estudios comparativos de modelos sub-300M con contexto largo (8K).
- Prototipado interno con modelos de bolsillo: ejecutar generacion de texto en entornos de desarrollo donde se requiera un modelo muy pequeno y desplegable en CPU o GPU consumer, siempre con fines no productivos.
- Auditoria de codigo personalizado: inspeccionar la implementacion Celerity que carga el modelo para evaluar requisitos de seguridad y mantenimiento antes de integrarla en otros proyectos.
- Generacion de texto exploratoria en entornos aislados: probar prompts y medir perplejidad o coherencia en un sandbox sin conexion a datos sensibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en bfloat16, aproximadamente 0,55 GB solo para pesos (271M x 2 bytes), mas estado de activacion y cache KV; estimacion realista de menos de 2 GB para secuencias cortas y varios GB para contexto de 8K.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; por ejemplo, RTX 3060, RTX 4060, RTX 4090, A100 o H100 (estas ultimas sobran en capacidad).
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna, e incluso en CPU con margen.
- Opciones de despliegue: PyTorch con `trust_remote_code=True` y `model.eval()`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, y el formato de pesos no es GGUF.
- Latencia y throughput estimados: no disponible.
- Almacenamiento: alrededor de 0,5 GB por el tamano del repositorio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Celerity 271M 8K | 271M | 8K | no disponible | no disponible | Hugging Face, 0 descargas, 0 likes |
| no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada, y el caracter experimental y sin metadatos del checkpoint impide establecer comparaciones fiables con otras familias de modelos de tamano equivalente.

## Limitaciones y advertencias

- Licencia no especificada: no puede asumirse uso comercial; debe contactarse con el autor o consultarse los terminos del repositorio antes de cualquier uso productivo.
- Ausencia de model card detallada: no se describen datos de entrenamiento, composicion del dataset, filtros de seguridad ni sesgos conocidos.
- Riesgo de alucinacion alto por el tamano (271M) y por la ausencia total de evaluaciones publicadas o alineamiento documentado.
- Idiomas soportados no disponibles: no puede garantizarse calidad en castellano ni en otros idiomas.
- No se documentan capacidades de tool calling, agentes, vision ni audio.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo Python no auditado al cargar el modelo; debe revisarse la implementacion antes de usarlo en entornos compartidos.
- No hay datos de throughput, latencia ni estabilidad en produccion.
- El experimento usa dropout elevado (`LD 0.2` e `ILD` como maximos), lo que puede afectar la calidad de generacion frente a configuraciones estandar.
- Repositorio con 0 descargas y 0 likes: sin validacion externa de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/adpretko/celerity-271m-8k-103b-ld0p2-ild
