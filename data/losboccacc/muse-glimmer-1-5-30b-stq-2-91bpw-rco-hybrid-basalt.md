# LoSboccacc/Muse-Glimmer-1.5-30B-STQ-2.91bpw-RCO-Hybrid-Basalt

## Resumen

Muse-Glimmer-1.5-30B-STQ-2.91bpw-RCO-Hybrid-Basalt es un empaquetado cuantizado de precisión mixta del modelo multimodal Muse-Glimmer-1.5-30B (base de meta-models, licencia Apache-2.0), publicado por el usuario LoSboccacc. No es un modelo entrenado desde cero, sino una recombinación selectiva de tensores procedentes de dos variantes STQ del mismo modelo (`STQ-3.00bpw-Attn3.50` y `STQ-2.50bpw-Attn3.00`) para obtener un compromiso de 2,908 bpw de media (13,34 GiB de archivo) que reduzca el consumo de VRAM sin degradar en exceso la calidad.

La motivación es explícitamente de ingeniería de memoria: en una RTX 5070 Ti de 16 GB con WDDM, la variante de 3,090 bpw no alcanzaba a alojar tres slots concurrentes a 384K de contexto junto con el drafter DFlash 2, la torre de visión ViT-G/14 y el pool KV en NVFP4. Intercambiando 97 de 260 tensores según el mapa de sensibilidad RCO publicado por ISTA-DASLab se liberan 540,1 MiB de VRAM y se logra encajar esa configuración.

Su relevancia es acotada pero práctica: demuestra una metodología reproducible de cuantización guiada por sensibilidad por tensor (RCO) aplicada a un modelo de 30B con visión, con un script de stitching incluido. No aporta mejoras de calidad ni benchmarks todavía.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (texto + visión), con drafter DFlash 2 para decodificación especulativa; detalles internos de capas no disponibles |
| Parametros totales | 30B (según nombre del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Hasta 393.216 tokens (384K) según la configuración de servicio documentada |
| Tipos de cuantizacion | STQ de precisión mixta, 2,908 bpw de media (rango 2,50–3,50 bpw según tensor); token_embd y output head en NVFP4; KV cache en NVFP4 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `.basalt` (formato propio del runtime Basalt); repo de 14,3 GB |

## Arquitectura y entrenamiento

El modelo subyacente es Muse-Glimmer-1.5-30B de meta-models, un transformer denso de 30B parámetros con capacidad de entrada imagen-texto (pipeline `image-text-to-text`), torre de visión ViT-G/14 (1,61 GiB) y un drafter DFlash 2 (1,74 GiB) para decodificación especulativa. Esta ficha no contiene información sobre datos de entrenamiento, número de tokens, composición del dataset ni si hubo RLHF o DPO; esos datos corresponden al modelo base y no se detallan en la model card proporcionada.

La innovación de esta variante es puramente de cuantización. Se parte de dos blobs STQ (`STQ-3.00bpw-Attn3.50` con 3,090 bpw de media y `STQ-2.50bpw-Attn3.00`) y se aplica el mapa de asignación de bits RCO de ISTA-DASLab (`Muse-Glimmer-1.5-30B-GSQ-RCO-IQ3_XXS.rco-allocation.txt`) para identificar los tensores sobredimensionados en la variante de 3,00 bpw. Los 97 tensores con mayor exceso (`max(bpw_STQ300 - bpw_RCO)`, desempate por menor Δnmse) se sustituyen por su versión de 2,50 bpw: 37 `attn_qgkv`, 10 `attn_output`, 23 `ffn_gate`, 15 `ffn_up` y 12 `ffn_down`. Se mantienen a 3,00 bpw 163 tensores, incluidos 40/52 `ffn_down`, 37/52 `ffn_up`, 42/52 `attn_output`, 29/52 `ffn_gate` y 15/52 `attn_qgkv`. Las secciones `gguf` (token_embd, output head, normas, drafter y torre de visión) son idénticas bit a bit al origen. El ahorro resultante es de 540,1 MiB de VRAM.

## Capacidades

- Generación de texto y razonamiento conversacional en el modelo base de 30B.
- Comprensión de imágenes y texto combinados (pipeline `image-text-to-text`, torre ViT-G/14).
- Decodificación especulativa mediante el drafter DFlash 2 (`--spec 16` en el runtime Basalt).
- Gestión de contexto largo: hasta 393.216 tokens con pool KV en NVFP4 (626.662 posiciones globales en 2,19 GiB).
- Servicio multi-slot concurrente (3 slots simultáneos documentados en 16 GB de VRAM).
- Soporte de tool calling, agentes, modo thinking o capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Inferencia local de contexto muy largo en GPU de consumo: con 393.216 tokens de ventana y 3 slots concurrentes en una RTX 5070 Ti de 16 GB, el modelo permite procesar documentos extensos (libros, expedientes, repositorios) sin truncar en un equipo de escritorio.
- Análisis de documentos con imágenes: la torre ViT-G/14 y el pipeline image-text-to-text permiten extraer información de capturas, escaneos y figuras junto con el texto asociado en un mismo contexto.
- Asistente de código con ventana amplia: los 384K tokens permiten cargar repositorios completos o múltiples ficheros en una sola sesión, útil para refactorizaciones y revisiones que cruzan varios módulos.
- Despliegue en estaciones de trabajo con presupuesto de VRAM ajustado: el empaquetado de 2,908 bpw con token_embd en RAM paginada (PR #3879) hace viable servir un 30B multimodal donde una cuantización de 3,00 bpw no cabe.
- Evaluación comparativa de cuantizaciones: el script `stitch_rco_stq.py` incluido permite reproducir y variar la asignación de bits por tensor, útil para investigar el compromiso calidad/memoria en modelos densos.
- Servicio multi-usuario de baja concurrencia: los 3 slots simultáneos con KV NVFP4 permiten atender a varios usuarios en paralelo en una sola GPU consumer, con latencia reducida por la decodificación especulativa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que las evaluaciones de calidad sobre `smallmath`, `omni` y `arxivmath` están en curso y que la tabla se actualizará al finalizar.

## Requisitos de hardware

- VRAM de pesos en GPU: 10,97 GiB (9,23 GiB de texto + 1,74 GiB de DFlash 2) más 0,70 GiB de `token_embd` en RAM de host paginada; la torre de visión (1,61 GiB) se estadía en RAM fijada.
- Pool KV: 2,19 GiB en NVFP4 para 626.662 posiciones globales (3 slots × 393.216 tokens).
- GPU de referencia documentada: RTX 5070 Ti de 16 GB en Windows (WDDM), con 2.375 MiB de VRAM libres en reposo tras cargar la configuración.
- Cabe en GPU consumer de 16 GB; no se documentan requisitos para GPUs de 12 GB o inferiores.
- Despliegue: runtime Basalt (`bin/basalt serve`) con los flags `--kv nvfp4 --max-context 393216 --max-running 3 --spec 16 --vision dynamic --vram-reserve-mib 0`. No se mencionan soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-STQ-2.91bpw-RCO-Hybrid-Basalt | 30B | 393.216 | STQ mixta 2,908 bpw | Apache-2.0 | Esta ficha; 10,97 GiB en GPU |
| Muse-Glimmer-1.5-30B-STQ-3.00bpw-Attn3.50 (florian862-art) | 30B | 393.216 | STQ 3,090 bpw | Apache-2.0 | Origen principal; 540,1 MiB más de VRAM, no cabe en 3×384K en 16 GB |
| Muse-Glimmer-1.5-30B-STQ-2.50bpw-Attn3.00 (florian862-art) | 30B | 393.216 | STQ 2,50 bpw | Apache-2.0 | Origen secundario; menor huella pero mayor pérdida de calidad esperada |
| Muse-Glimmer-1.5-30B-GSQ-RCO-GGUF (ISTA-DASLab) | 30B | no disponible | GSQ/RCO en GGUF (p. ej. IQ3_XXS) | no disponible | Fuente del mapa de sensibilidad RCO |

## Limitaciones y advertencias

- No hay benchmarks de calidad publicados: el impacto real del intercambio de 97 tensores frente a la variante de 3,00 bpw está sin medir.
- El formato `.basalt` y el runtime Basalt son específicos y poco extendidos; no hay constancia de conversión a GGUF ni de soporte en ecosistemas estándar como llama.cpp o vLLM.
- La configuración de 3 slots × 384K depende de la PR #3879 de Basalt (token_embd en RAM paginada) y de Windows/WDDM; en otros sistemas el margen de VRAM puede variar.
- Al ser una cuantización de 2,908 bpw de media, es esperable degradación en tareas sensibles a precisión (matemáticas, código), aunque no cuantificada.
- Idiomas soportados no disponibles; no se puede asumir cobertura multilingüe más allá de la del modelo base.
- La licencia Apache-2.0 del modelo base permite uso comercial, pero conviene verificar las condiciones de los blobs STQ de origen y del runtime Basalt.
- Riesgo de alucinación y sesgos: no documentados en la información disponible; aplican los del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/LoSboccacc/Muse-Glimmer-1.5-30B-STQ-2.91bpw-RCO-Hybrid-Basalt
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Blobs STQ de origen: https://huggingface.co/florian862-art/Muse-Glimmer-1.5-30B-STQ-Basalt
- Mapa de sensibilidad RCO: https://huggingface.co/ISTA-DASLab/Muse-Glimmer-1.5-30B-GSQ-RCO-GGUF
- PR del runtime Basalt: https://github.com/jesdga95/basalt/pull/3879
