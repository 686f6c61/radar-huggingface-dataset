# deepisthatdeep/Aphrodite-83B

## Resumen

Aphrodite 83B es un modelo de lenguaje de tipo mezcla de expertos (MoE) publicado por el usuario deepisthatdeep en Hugging Face, derivado del modelo base Qwen/Qwen4-35B-A3B mediante un proceso de entrenamiento continuado (CPT), ajuste supervisado (SFT), RLVR, SimPO y una tecnica de ortogonalizacion quirurgica de rango 1 con vectores de control. Con 82.724.024.118 parametros en BF16 y aproximadamente 3.000 millones de parametros activos por token, el modelo esta disenado para ofrecer la capacidad de un modelo grande con el coste de inferencia de uno pequeno.

La arquitectura se etiqueta como `qwen4_moe` (`Qwen4MoeForConditionalGeneration`) e incorpora una innovacion poco habitual denominada Dual-PLE, con capas PLE en los indices 2 y 18 que concentran 42.300 millones de parametros. El modelo incluye ademas una torre de vision de 0.450 millones de parametros, lo que sugiere capacidades multimodales, y artefactos de control de comportamiento como vectores de rechazo y precision en formato GGUF.

El modelo resulta relevante por su enfoque en el control fino del comportamiento mediante vectores de control (con un informe que reporta solo un 0.50% de rechazos, es decir, un 99.5% de cumplimiento) y por combinar un tronco MoE eficiente con capas PLE de gran capacidad. La licencia Apache 2.0 facilita su uso comercial, aunque la documentacion publica es escasa en cuanto a datos de entrenamiento, idiomas y benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4MoeForConditionalGeneration (`qwen4_moe`), MoE con Dual-PLE |
| Parametros totales | 82.724.024.118 (~82.72B) en BF16 |
| Parametros activos | ~3B por token (256 expertos, 8 activos por token, 40 capas) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (pesos originales); se incluyen artefactos GGUF para vectores de control |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (38 shards, 1.603 tensores indexados); GGUF para vectores de control |

Desglose de parametros segun la model card: Dual-PLE 42.30B (21.80B en la capa 1 + 20.50B en la capa 17), tronco + MTP 37.94B, embeddings + `lm_head` 2.03B, torre de vision 0.45B.

## Arquitectura y entrenamiento

El modelo emplea una arquitectura transformer de mezcla de expertos con 40 capas, 256 expertos y 8 expertos activos por token, lo que da lugar a unos 3.000 millones de parametros activos sobre un total de 82.72B. La caracteristica distintiva es el mecanismo Dual-PLE con `ple_layer_ids = [2, 18]`, que anade capas de parametros de gran capacidad (42.30B en total) en dos puntos concretos de la red, mientras que el tronco y el modulo MTP (multi-token prediction) suman 37.94B. Incorpora una torre de vision de 0.45B, lo que apunta a entrada multimodal de imagenes.

El entrenamiento se realizo en varias fases: CPT (entrenamiento continuado sobre el modelo base Qwen/Qwen4-35B-A3B), SFT, RLVR (aprendizaje por refuerzo con recompensas verificables), SimPO (optimizacion de preferencias sin modelo de referencia) y una etapa final de ortogonalizacion quirurgica de rango 1 combinada con vectores de control. Esta ultima etapa busca modificar comportamientos especificos (rechazo y precision) sin degradar el resto de capacidades. No se dispone de informacion sobre el numero de tokens de entrenamiento ni la composicion del dataset.

## Capacidades

- Generacion de texto y razonamiento general, heredados del modelo base Qwen4-35B-A3B y reforzados con RLVR y SimPO.
- Procesamiento de vision: incluye una torre de vision de 0.45B, lo que habilita entrada de imagenes (capacidad multimodal).
- Control de comportamiento mediante vectores de control: incluye `aphrodite_v3_cvec_refusal.gguf` y `aphrodite_v3_cvec_precision.gguf`, con un informe que reporta 1/200 rechazos (0.50%) y 99.5% de cumplimiento.
- Prediccion multi-token (MTP) integrada en el tronco, potencialmente util para decodificacion especulativa.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo de razonamiento explicito (etiquetas think): no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue de inferencia de alta capacidad con coste reducido: al tener solo ~3B parametros activos por token, el modelo puede servir cargas de trabajo de generacion de texto con un coste computacional por token comparable al de un modelo de 3B, pero con la calidad de un modelo de 82.72B, adecuado para entornos con presupuesto de GPU limitado.
- Moderacion y control de respuestas: los vectores de control de rechazo permiten ajustar la tasa de negativas del modelo (0.50% reportado) sin reentrenar, util para adaptar el modelo a politicas de contenido concretas en produccion.
- Aplicaciones multimodales: la torre de vision de 0.45B permite procesar imagenes junto con texto, por ejemplo para descripcion de imagenes, extraccion de informacion de documentos escaneados o asistencia visual.
- Investigacion en tecnicas de control: la combinacion de ortogonalizacion de rango 1 y vectores de control convierte al modelo en un banco de pruebas para estudiar como modificar comportamientos especificos sin degradar capacidades generales.
- Generacion de texto a gran escala con cuantizacion: al publicarse en BF16 con shards safetensors y artefactos GGUF, puede integrarse en pipelines que requieran cuantizacion posterior para reducir huella de memoria.
- Experimentacion con arquitecturas PLE: las capas Dual-PLE de 42.30B permiten investigar el equilibrio entre capacidad almacenada en capas dedicadas y el tronco MoE, util para equipos que disenen arquitecturas propias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 165 GB solo para pesos (82.72B x 2 bytes), mas overhead de activaciones y cache KV; requiere multiples GPU de alta gama.
- VRAM estimada en cuantizacion de 8 bits: ~83 GB; en 4 bits: ~42 GB (estimaciones teoricas a partir del numero de parametros, no confirmadas por el autor).
- GPU recomendadas: para BF16 completo, nodos multi-GPU con A100 80GB o H100 80GB (al menos 3 unidades); para cuantizacion 4 bits, una unica A100 80GB o H100.
- GPU de consumo: no cabe en RTX 4090 (24 GB) en BF16 ni en 8 bits; en 4 bits podria requerir mas de 24 GB, por lo que no es viable en una sola GPU de consumo sin cuantizacion agresiva y offloading.
- Opciones de despliegue: al ser un modelo `qwen4_moe` con safetensors, es compatible con stacks que soporten arquitecturas Qwen MoE (vLLM, TGI, llama.cpp/Ollama para GGUF); la model card menciona `aphrodite` como tag, lo que sugiere compatibilidad con el motor Aphrodite.
- Latencia y throughput: no disponibles; al activar solo ~3B parametros por token, el throughput deberia aproximarse al de un modelo denso de 3B, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Aphrodite 83B | 82.72B | ~3B | no disponible | Apache 2.0 | Dual-PLE, vision 0.45B, vectores de control |
| Qwen/Qwen4-35B-A3B (base) | no disponible | no disponible | no disponible | no disponible | Modelo base del que deriva Aphrodite |
| Alternativas MoE de ~80B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificados en la informacion proporcionada |

No se dispone de informacion suficiente para establecer una comparativa cuantitativa con modelos alternativos de la misma categoria.

## Limitaciones y advertencias

- La documentacion publica es muy escasa: no se detallan datos de entrenamiento, idiomas soportados, longitud de contexto ni benchmarks, lo que dificulta evaluar su calidad real.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se han publicado evaluaciones de fidelidad.
- Los vectores de control de rechazo (0.50% de rechazos) pueden suprimir negativas legitimas ante peticiones daninas; debe revisarse su comportamiento antes de usarlo en produccion.
- El proceso de ortogonalizacion y los vectores de control pueden introducir sesgos no documentados en el comportamiento del modelo.
- La licencia Apache 2.0 permite uso comercial, pero el modelo deriva de Qwen/Qwen4-35B-A3B, cuyos terminos de licencia deben verificarse por separado.
- El modelo tiene solo 530 descargas y 2 likes en el momento de la consulta, lo que indica poca validacion por parte de la comunidad.
- El tamano del repositorio (235.8 GB) y los requisitos de VRAM en BF16 limitan su despliegue a infraestructura de alta gama.
- No hay informacion sobre sesgos conocidos ni sobre el rendimiento en idiomas distintos del ingles.

## Enlaces

- Hugging Face: https://huggingface.co/deepisthatdeep/Aphrodite-83B
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
