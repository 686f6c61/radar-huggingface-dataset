# isola-tropicale/Gryphe_Qwen4-35B-A3B-StyleTune-exl3-2.44bpw-h5-ng4-mb3-hq

## Resumen

Gryphe_Qwen4-35B-A3B-StyleTune-exl3-2.44bpw-h5-ng4-mb3-hq es una publicacion de un usuario independiente (isola-tropicale) que, por su nomenclatura, corresponde a una cuantizacion EXL3 de un hipotetico modelo Qwen4-35B-A3B, un transformer de tipo Mixture of Experts con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token, afinado en estilo sobre la base de Gryphe. El identificador incluye los sufijos tecnicos tipicos de un empaquetado EXL3 (2,44 bits por peso, h5, ng4, mb3, hq), lo que sugiere un artefacto optimizado para inferencia con la libreria ExLlamaV3 sobre GPUs de consumo.

La model card publicada es practicamente vacia: solo declara licencia apache-2.0 y no aporta informacion sobre arquitectura, datos de entrenamiento, idiomas, contexto ni evaluaciones. El repositorio ocupa tan solo 0,1 GB, un tamano coherente con un empaquetado cuantizado de muy baja precision pero llamativamente pequeno para un modelo de 35B, lo que impide verificar el contenido real de los pesos. No registra descargas ni likes en el momento de la consulta.

Por tanto, esta ficha debe leerse como una descripcion estructural del artefacto a partir de su identificador y de las convenciones del ecosistema Qwen/EXL3, marcando explicitamente como "no disponible" todo aquello que el autor no documenta. No se dispone de evidencia publica de que el modelo base Qwen4-35B-A3B exista como tal en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) tipo transformer, inferida del tag `qwen4_moe` |
| Parametros totales | 35B (segun el identificador del repositorio) |
| Parametros activos | ~3B (segun el sufijo A3B del identificador) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 a 2,44 bits por peso (unica variante publicada) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con empaquetado EXL3 (tag `exl3`) |

## Arquitectura y entrenamiento

El tag `qwen4_moe` y la nomenclatura 35B-A3B indican una arquitectura Mixture of Experts con enrutamiento disperso: de los 35.000 millones de parametros totales, solo unos 3.000 millones se activarian por token, lo que reduce el coste computacional de inferencia manteniendo la capacidad representacional de un modelo denso mucho mayor. El sufijo "StyleTune" sugiere un ajuste fino orientado a estilo de escritura sobre la base de Gryphe, probablemente mediante SFT o DPO, aunque el autor no documenta ni el dataset ni el procedimiento.

La cuantizacion EXL3 a 2,44 bpw con parametros h5, ng4 y mb3 corresponde a los ajustes de empaquetado de ExLlamaV3 (agrupacion de heads, granularidad de grupo y tamano de bloque), pensados para maximizar la calidad a muy baja precision en GPUs con poca VRAM. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del corpus, el uso de RLHF/DPO ni innovaciones tecnicas adicionales (atencion lineal, decodificacion especulativa, etc.).

## Capacidades

- Generacion de texto y razonamiento general, heredadas del modelo base segun la convencion Qwen (no verificadas en este artefacto).
- Generacion de codigo y matematicas: esperable en la familia Qwen, aunque no documentado por el autor.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles; el autor no declara idiomas.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.
- Ajuste de estilo de escritura: inferido del sufijo StyleTune, sin documentacion tecnica.

## Casos de uso

- Prototipado en GPU de consumo: el empaquetado a 2,44 bpw permitiria, en teoria, cargar un MoE de 35B en tarjetas con 24 GB de VRAM mediante ExLlamaV3, util para experimentar con modelos grandes en hardware asequible.
- Generacion creativa con estilo personalizado: el ajuste StyleTune apunta a escritura con voz propia, aplicable a borradores de ficcion o copy adaptado a una marca.
- Investigacion sobre cuantizacion extrema: sirve como caso de estudio para medir la degradacion de calidad de EXL3 a 2,44 bpw frente a precisiones mayores.
- Evaluacion comparativa de MoE dispersos: con ~3B parametros activos, el coste por token seria bajo, adecuado para pruebas de throughput en pipelines de generacion masiva.
- Asistencia conversacional de bajo coste: si el modelo base conserva capacidades de dialogo, podria desplegarse en entornos con recursos limitados para chat multi-turno.
- Base para experimentos de ajuste fino ligero: al ser un artefacto pequeno y con licencia permisiva, permite iterar sobre tecnicas de destilado o merging sin grandes inversiones de computo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: con 2,44 bpw, el peso teorico de 35B rondaria los 10-11 GB, mas overhead de cache KV y buffers de ExLlamaV3; el repositorio real de 0,1 GB no permite confirmar el tamano efectivo.
- GPUs recomendadas: RTX 3090/4090 (24 GB) como objetivo minimo para el empaquetado completo; A100/H100 solo si se busca throughput alto o contexto largo.
- Cabe en GPU de consumo: previsiblemente si, en tarjetas de 24 GB, aunque no verificado por el autor.
- Despliegue: ExLlamaV3 es el runtime natural para el formato EXL3; no se espera compatibilidad directa con llama.cpp, Ollama o vLLM sin reconversion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gryphe_Qwen4-35B-A3B-StyleTune-exl3-2.44bpw (este) | 35B | ~3B | no disponible | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen3-30B-A3B (referencia de la familia) | 30B | ~3B | 128K (segun documentacion publica de Qwen) | Apache 2.0 | Amplia, multiples cuantizaciones |
| Mixtral 8x7B | 46,7B | ~12,9B | 32K | Apache 2.0 | Amplia, ecosistema maduro |

La comparativa es orientativa: no existe documentacion publica del modelo base Qwen4-35B-A3B que permita contrastar contexto, rendimiento ni calidad real de este artefacto frente a alternativas consolidadas.

## Limitaciones y advertencias

- Model card practicamente vacia: no hay informacion verificable sobre entrenamiento, datos, idiomas ni evaluaciones.
- El repositorio de 0,1 GB resulta sospechosamente pequeno para un modelo de 35B incluso a 2,44 bpw; conviene verificar la integridad de los pesos antes de usarlo.
- La cuantizacion a 2,44 bpw implica degradacion de calidad esperable frente a 4-8 bits, especialmente en razonamiento y codigo.
- Riesgo de alucinacion no cuantificado por el autor.
- Sesgos desconocidos: no se documenta la composicion del corpus de ajuste.
- No se declaran idiomas soportados; el castellano no esta garantizado.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte.
- Ausencia de descargas y likes: sin validacion por parte de la comunidad.
- No se confirma la existencia del modelo base Qwen4-35B-A3B en fuentes oficiales.

## Enlaces

- Hugging Face: https://huggingface.co/isola-tropicale/Gryphe_Qwen4-35B-A3B-StyleTune-exl3-2.44bpw-h5-ng4-mb3-hq
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion disponible.
