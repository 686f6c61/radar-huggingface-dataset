# guiltylemon/dettivo-cleanup-tagger

## Resumen

Dettivo Cleanup Tagger v1 es un modelo de etiquetado de tokens (token classification) disenado especificamente para la postprocesado de dictado por voz. Lo desarrolla guiltylemon como componente del proyecto Dettivo, una herramienta de dictado para Linux. Su funcion no es generar texto, sino anotar una transcripcion ASR para eliminar muletillas, falsos arranques y autocorrecciones, y restaurar puntuacion, mayusculas y spans de normalizacion de texto inversa (ITN) sin reescribir las palabras del usuario.

Tecnicamente se construye sobre `jhu-clsp/mmBERT-small`, un modelo de arquitectura ModernBERT de pequeno tamano, con un vocabulario BPE podado de unos 56k tokens orientado a lenguas europeas de escritura latina. Sobre esa base se anaden varias cabezas: una CRF de 15 etiquetas BIOES para acciones de span (keep, opener, filler, restart, reparandum, cue), una cabeza de puntuacion de costura, una cabeza de casing y una cabeza de spans ITN. El modelo se distribuye cuantizado dinamicamente a INT8 en formato ONNX (opset 17), con un bundle total de aproximadamente 64,3 MB.

Es relevante porque aborda un problema concreto de produccion (limpieza de dictado en tiempo real en CPU) con un modelo no generativo, lo que elimina el riesgo de alucinacion y reescritura que tienen los enfoques basados en LLM. Su latencia declarada de 14-26 ms en CPU de escritorio con 4 hilos lo hace viable para integracion en pipelines de voz interactivos. Soporta siete idiomas: ingles, aleman, frances, espanol, italiano, portugues y neerlandes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (base `jhu-clsp/mmBERT-small`) con cabezas CRF BIOES, puntuacion, casing e ITN |
| Parametros totales | no disponible (modelo base "small"; bundle INT8 de 61,34 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 dinamica (ONNX, opset 17) |
| Idiomas soportados | en, de, fr, es, it, pt, nl |
| Licencia | MIT |
| Formato de pesos | ONNX (`cleanup_tagger.int8_compact.onnx`) + `tokenizer.json` + `runtime_config.json` |

## Arquitectura y entrenamiento

El modelo parte de `jhu-clsp/mmBERT-small`, un encoder ModernBERT multilingue de la familia mmBERT. Sobre el encoder se montan varias cabezas especializadas: una CRF de 15 etiquetas en esquema BIOES que clasifica cada token en acciones de span (keep, opener, filler, restart, reparandum, cue), una cabeza de puntuacion de costura emparejada, una cabeza de casing y una cabeza de deteccion de spans de normalizacion de texto inversa (ITN). El vocabulario BPE se poda a unos 56k tokens, cubriendo lenguas europeas de escritura latina y tokens ASCII/codigo, lo que reduce el tamano del embedding y del bundle final.

La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO (en un modelo de token classification no aplicaria en el sentido habitual). Tampoco se especifica si el entrenamiento fue supervisado sobre corpus de dictado anotados. La innovacion principal es el diseno no generativo: en lugar de reescribir la transcripcion, el modelo solo etiqueta spans y delega la transformacion a reglas deterministas, lo que evita alucinaciones. La cuantizacion dinamica INT8 en ONNX permite ejecucion en CPU sin GPU.

## Capacidades

- Etiquetado de spans de limpieza de dictado: deteccion de muletillas (fillers), falsos arranques (restart), reparandums y cues de autocorreccion.
- Restauracion de puntuacion mediante cabeza de costura emparejada.
- Restauracion de mayusculas (casing head).
- Deteccion de spans de normalizacion de texto inversa (ITN), por ejemplo numeros o formatos hablados.
- Multilingue en siete idiomas europeos (en, de, fr, es, it, pt, nl).
- No generativo: no produce texto nuevo, solo etiquetas sobre tokens existentes.
- Inferencia en CPU con latencia baja (14-26 ms declarados).
- No soporta tool calling, function calling ni razonamiento multi-paso (no es un modelo generativo).
- No dispone de vision, audio ni modo thinking.

## Casos de uso

- Postprocesado de dictado en tiempo real: el modelo etiqueta la salida del ASR para eliminar muletillas y falsos arranques antes de mostrar el texto al usuario, con latencia de 14-26 ms en CPU que permite integracion interactiva.
- Integracion en editores de texto o IDE con dictado: se puede ejecutar en el mismo equipo sin GPU, aplicando las etiquetas para limpiar la transcripcion y restaurar puntuacion y mayusculas.
- Herramientas de accesibilidad: usuarios que dependen de dictado por voz obtienen transcripciones mas legibles sin reescritura de sus palabras, ya que el modelo no genera texto nuevo.
- Pipelines de subtitulado o transcripcion de reuniones: limpieza de borradores ASR antes de la revision humana, eliminando reparandums y normalizando numeros y formatos.
- Preprocesado para busqueda o indexacion de transcripciones: la limpieza de muletillas y la ITN mejoran la calidad de los documentos indexados sin alterar el contenido semantico.
- Aplicaciones multilingues de dictado en Europa: un unico modelo cubre espanol, aleman, frances, italiano, portugues, neerlandes e ingles, simplificando el despliegue en productos multi-pais.
- Entornos con recursos limitados (Raspberry Pi, portatiles sin GPU): el bundle INT8 de ~64 MB y la ejecucion en CPU lo hacen desplegable en hardware modesto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM: no requiere GPU; el modelo esta pensado para inferencia en CPU.
- Bundle en disco/RAM: aproximadamente 64,3 MB (61,34 MB de ONNX + 2,8 MB de tokenizer + 30 KB de configuracion).
- GPU recomendadas: no aplica; no se documenta soporte GPU.
- Cabe en cualquier equipo consumer: la latencia declarada de 14-26 ms se mide en CPU de escritorio con 4 hilos.
- Opciones de despliegue: ONNX Runtime (libreria declarada `onnxruntime`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia: ~14-26 ms en CPU de escritorio (4 hilos) para longitudes tipicas de dictado.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|---|
| Dettivo Cleanup Tagger v1 | Token classification (ModernBERT-small + CRF) | no disponible (bundle INT8 ~64 MB) | no disponible | 7 (en, de, fr, es, it, pt, nl) | MIT | ONNX INT8 |
| `jhu-clsp/mmBERT-small` (modelo base) | Encoder multilingue | "small" (no disponible el dato exacto) | no disponible | multilingue | MIT | safetensors |
| Alternativas de limpieza de dictado basadas en LLM | Generativas | variable (tipicamente miles de millones) | variable | variable | variable | safetensors/GGUF |

No se dispone de datos de benchmarks que permitan una comparacion cuantitativa con alternativas. La comparativa se limita a caracteristicas estructurales.

## Limitaciones y advertencias

- Modelo no generativo: no puede reescribir ni reformular; su utilidad depende de que el pipeline externo aplique correctamente las etiquetas.
- Solo cubre siete idiomas europeos de escritura latina; no soporta otras lenguas ni alfabetos.
- No se documentan sesgos conocidos, pero al derivar de un modelo multilingue puede heredar sesgos del corpus de entrenamiento original.
- Riesgo de alucinacion bajo por diseno (no genera texto), pero puede producir etiquetados erroneos en transcripciones ruidosas o con vocabulario fuera de dominio.
- No se especifican el contexto maximo ni el comportamiento con entradas muy largas; conviene validar en produccion.
- Licencia MIT, permisiva para uso comercial, pero se recomienda verificar la licencia del modelo base `jhu-clsp/mmBERT-small` (tambien MIT segun la model card).
- Ausencia de benchmarks publicados: no hay evidencia cuantitativa de calidad frente a alternativas; requiere evaluacion propia antes de produccion.
- Repositorio con 0 descargas en el momento de la consulta: ecosistema y soporte comunitario limitados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/guiltylemon/dettivo-cleanup-tagger
- Proyecto Dettivo: https://github.com/gmickel/dettivo-linux
- Modelo base `jhu-clsp/mmBERT-small`: https://huggingface.co/jhu-clsp/mmBERT-small
