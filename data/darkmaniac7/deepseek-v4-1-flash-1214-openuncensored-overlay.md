# darkmaniac7/DeepSeek-V4.1-Flash-1214-OpenUncensored-Overlay

## Resumen
Este repositorio no contiene un modelo independiente, sino un conjunto de overlays en formato safetensors pensados para aplicarse sobre el checkpoint oficial DeepSeek-V4.1-Flash-1214 (revision 8108c1f477ea07125394e8be834696f6f9b13cfe) desarrollado por DeepSeek y publicado bajo licencia MIT. El autor, darkmaniac7, empaqueta unicamente los tensores modificados de dos ediciones distintas: una eliminacion de rechazos (refusal removal) procedente del trabajo OpenUncensored, y un drafter de decodificacion especulativa DSpark para perfiles SPEC_PROFILE=v4 y v3 de su receta de despliegue en A100.

La utilidad practica es evitar duplicar en disco un checkpoint de aproximadamente 510 GB: el overlay principal ocupa 1,7 GB (124 tensores) y el del drafter 7,85 GB (2.386 tensores), y ambos se combinan con el checkpoint base mediante un script que genera enlaces simbolicos y un indice remapeado. La edicion afecta a los tensores de atencion (attn.wo_b) en las capas 0 a 31 y a los expertos compartidos de la FFN (ffn.shared_experts.w2) en las capas 10 a 39, todos en formato FP8 (F8_E4M3 con escalas F8_E8M0).

El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, fue creado el 15 de diciembre de 2026 y actualizado el 18 de diciembre de 2026. Su relevancia es acotada: sirve a quien ya dispone del checkpoint oficial y quiere alternar entre el modelo original, la version sin rechazos y una variante con decodificacion especulativa sin almacenar copias completas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Overlay safetensors sobre DeepSeek-V4.1-Flash-1214 (checkpoint base con modulos MTP para decodificacion especulativa; arquitectura interna del base no detallada en la informacion disponible) |
| Parametros totales | No disponible en el repositorio; el checkpoint base completo ocupa aproximadamente 510 GB |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP8: F8_E4M3 para pesos, F8_E8M0 para escalas. El drafter usa expertos enrutados MXFP4 |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (overlays) + model.safetensors.index.json remapeado |

Detalle de los tensores del overlay OpenUncensored (`overlay-ou.safetensors`, 1.697.741.928 bytes, 124 tensores):

| Tensores | Capas | dtype y forma |
|---|---|---|
| `layers.N.attn.wo_b.weight` / `.scale` | 0-31 | F8_E4M3 [5120, 8192] / F8_E8M0 [160, 256] |
| `layers.N.ffn.shared_experts.w2.weight` / `.scale` | 10-39 | F8_E4M3 [5120, 2304] / F8_E8M0 [160, 72] |

Detalle del overlay del drafter (`overlay-s4b-drafter.safetensors`, 7.846.525.592 bytes, 2.386 tensores): cubre `mtp.0..2`, con los 384 expertos enrutados en MXFP4, parametros densos y una cabecera de confianza de 9 posiciones (confidence_head). El resto de tensores, incluidos los expertos enrutados y las tablas Engram, se toman sin cambios del checkpoint oficial.

## Arquitectura y entrenamiento
No hay informacion sobre el entrenamiento del modelo base en la documentacion proporcionada: no se detallan numero de tokens, composicion del dataset ni si se aplicaron RLHF o DPO. Lo que si se documenta es la tecnica de edicion del overlay: se reaplican sobre los pesos FP8 oficiales los tensores publicados por OpenUncensored que eliminan los mecanismos de rechazo en las proyecciones de salida de atencion y en los expertos compartidos de la FFN. Los nombres, dtypes y formas se conservan identicos a los del checkpoint base, de modo que la vista construida es intercambiable tensor a tensor con el modelo original.

El segundo componente es un drafter de decodificacion especulativa unificado con K=5..9 posiciones, compatible con los perfiles SPEC_PROFILE=v4 (por defecto) y SPEC_PROFILE=v3. Segun las mediciones del autor, aplicarlo no anade latencia ni memoria reseñables: Delta_d = 0.000 ms y Delta_VRAM = 0.00 GiB. Los dos overlays operan sobre conjuntos disjuntos de tensores (`layers.0..39` frente a `mtp.0..2`), por lo que pueden aplicarse por separado o de forma conjunta. Se incluye ademas un generation_config.json con los valores de muestreo recomendados por DeepSeek (temperature=1.0, top_p=0.95).

## Capacidades
- Generacion de texto y capacidades multimodales de imagen a texto, heredadas del pipeline image-text-to-text del checkpoint base.
- Razonamiento y generacion de codigo: no hay evaluaciones publicadas en la informacion disponible, por lo que solo puede afirmarse lo que el modelo base soporte.
- Eliminacion de rechazos mediante el overlay OpenUncensored, que actua sobre 124 tensores de atencion y expertos compartidos.
- Decodificacion especulativa acelerada mediante el drafter DSpark con K=5..9 posiciones y cabecera de confianza calibrada para 9 posiciones.
- Compatibilidad con el checkpoint oficial o con la version completa OpenUncensored sin reentrenamiento adicional.
- Verificacion de integridad: los scripts comprueban sha256 de cada overlay, cabecera y tensores fuente del checkpoint base.
- No se documenta soporte de tool calling, uso de agentes ni modo de razonamiento extendido en la informacion disponible.

## Casos de uso
- Despliegue en A100 sin duplicar disco: un equipo que ya aloja el checkpoint oficial de 510 GB puede aplicar el overlay OU de 1,7 GB para obtener la variante sin rechazos y volver al modelo original eliminando el enlace, sin segundas copias en almacenamiento.
- Aceleracion de inferencia con decodificacion especulativa: añadir el drafter S4b en perfiles v4 o v3 para reducir la latencia por token generado manteniendo lo declarado como coste cero en VRAM y latencia (Delta_d = 0.000 ms, Delta_VRAM = 0.00 GiB).
- Evaluacion comparativa controlada: servir simultaneamente la vista stock y la vista con overlay en dos directorios de modelos para medir el efecto real de la edicion OU sobre tasas de rechazo y calidad, manteniendo constantes todos los demas tensores.
- Reconstruccion auditable de la edicion: el archivo ou-index-delta.json incluye el sha256 de cada tensor fuente y de cada tensor del overlay, lo que permite a un equipo de cumplimiento verificar que solo se modificaron los 124 tensores declarados.
- Integracion en pipelines multimodales de imagen a texto: el repositorio declara el pipeline image-text-to-text, de modo que puede alimentar sistemas de descripcion de imagenes o extraccion de informacion visual siempre que el checkpoint base este desplegado.
- Investigacion sobre refusal removal: el overlay aislado permite estudiar el efecto de modificar attn.wo_b en capas 0-31 y ffn.shared_experts.w2 en capas 10-39 sin alterar el resto de la red.
- Escenarios con requisitos de contenido reducidos: aplicaciones donde las politicas de seguridad del modelo base generan rechazos no deseados y se asume la responsabilidad de filtrado posterior en la capa de aplicacion.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. Las unicas metricas declaradas por el autor son las del drafter: Delta_d = 0.000 ms y Delta_VRAM = 0.00 GiB respecto al checkpoint sin overlay. Tamano del repositorio: 9.5 GB (suma de ambos overlays y ficheros auxiliares).

## Requisitos de hardware
- VRAM para inferencia: no disponible. El checkpoint base completo ocupa aproximadamente 510 GB en disco en FP8, por lo que el despliegue exige un nodo multi-GPU; la receta publicada por el autor apunta a A100 (imagen de contenedor dsv41-sm80-hostkv:d79c4c9).
- GPU recomendadas: A100 segun la receta del autor; no se documentan resultados en H100, H200 ni GPUs de consumo.
- GPU de consumo: no disponible; el tamano del checkpoint base excluye su ejecucion en GPU consumer individuales con la informacion disponible.
- Opciones de despliegue: el autor publica una receta propia en github.com/darkmaniac7/dsv41-flash-a100-recipe con build_ou_view.py, build_engine_patches.sh y perfiles SPEC_PROFILE=v4/v3. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: solo se declara que el drafter no añade latencia media reseñable (Delta_d = 0.000 ms); no hay cifras absolutas de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Tamano en disco | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este repositorio (overlays) | 1,7 GB + 7,85 GB | No disponible | Sin benchmarks; sin coste de drafter declarado | MIT | HF, 0 descargas |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 | Aproximadamente 510 GB | No disponible | No disponible | MIT | HF oficial |
| darkmaniac7/DeepSeek-V4.1-Flash-1214-OpenUncensored | Aproximadamente 510 GB | No disponible | No disponible | MIT | HF (checkpoint completo) |
| OpenUncensored/DeepSeek-V4.1-Flash-1214-Uncensored | No disponible | No disponible | No disponible | MIT | HF |

La diferencia clave frente al checkpoint completo OpenUncensored es operativa, no de pesos: las vistas construidas desde ambos caminos son identicas tensor a tensor, pero este repositorio ahorra unos 508 GB de descarga a quien ya tiene el base.

## Limitaciones y advertencias
- No es un modelo autonomo: sin el checkpoint oficial DeepSeek-V4.1-Flash-1214 en la revision 8108c1f477ea07125394e8be834696f6f9b13cfe no se puede cargar.
- El overlay elimina mecanismos de rechazo; el autor no documenta evaluacion de seguridad, sesgos ni deterioro de calidad asociado, por lo que el riesgo de alucinacion y de contenido inapropiado debe mitigarse en la capa de aplicacion.
- Los datos de parametros, contexto, idiomas y cuantizacion del modelo base no figuran en el repositorio y hay que consultarlos en la model card oficial.
- Requiere ejecutar scripts en Python (build_ou_view.py, build_engine_patches.sh) y validar sha256; no hay flujo de carga directa con librerias estandar sin construir la vista.
- La receta y la imagen de contenedor referenciadas (dsv41-sm80-hostkv:d79c4c9) estan orientadas a entornos A100; no hay evidencia de soporte en otras plataformas.
- El drafter esta calibrado para K=5..9 y perfiles v4/v3 concretos; su uso fuera de esos perfiles no esta documentado.
- Licencia MIT declarada, sin restricciones adicionales conocidas, aunque conviene verificar la licencia del checkpoint base en su propio repositorio.

## Enlaces
- Repositorio de overlays: https://huggingface.co/darkmaniac7/DeepSeek-V4.1-Flash-1214-OpenUncensored-Overlay
- Checkpoint base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Checkpoint completo OpenUncensored: https://huggingface.co/darkmaniac7/DeepSeek-V4.1-Flash-1214-OpenUncensored
- Edicion original OpenUncensored: https://huggingface.co/OpenUncensored/DeepSeek-V4.1-Flash-1214-Uncensored
- Receta de despliegue en A100: https://github.com/darkmaniac7/dsv41-flash-a100-recipe
