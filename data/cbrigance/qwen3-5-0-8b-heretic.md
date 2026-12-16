# cbrigance/Qwen3.5-0.8B-heretic

## Resumen

Qwen3.5-0.8B-heretic es un ajuste fino (finetune) del modelo base Qwen/Qwen3.5-0.8B, publicado por el usuario cbrigance en Hugging Face. Se trata de una variante "abliterated", una tecnica de edicion de pesos que elimina o atenua las direcciones de activacion asociadas al rechazo de contenido, de modo que el modelo responde a peticiones que el modelo original tenderia a declinar. El repositorio incluye las etiquetas `abliterated`, `heretic` y `not-for-all-audiences`, lo que indica que su uso esta orientado a investigacion sobre alineamiento y seguridad, no a despliegues de produccion convencionales.

El modelo conserva la arquitectura y el tamano del base: 852.985.920 parametros (aproximadamente 0,85 mil millones), formato safetensors, pipeline `text-generation` y soporte declarado de `image-text-to-text` en las etiquetas. El acceso al repositorio es restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargar los pesos. La licencia declarada es Apache 2.0, heredada del modelo base.

Su relevancia es acotada pero especifica: sirve como caso de estudio de hasta que punto una intervencion de pesos de bajo coste modifica el comportamiento de rechazo de un modelo pequeno, y como base para experimentos de red teaming, evaluacion de sesgos y analisis de robustez de alineamiento en modelos de menos de 1.000 millones de parametros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, segun etiqueta `qwen3_5`); detalles internos no disponibles |
| Parametros totales | 852.985.920 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones GGUF/AWQ no publicadas en la informacion) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla de la etiqueta `qwen3_5` y la referencia al modelo base Qwen/Qwen3.5-0.8B. Por el numero de parametros (852.985.920) se trata de un modelo denso de menos de 1.000 millones de parametros, compatible con la libreria `transformers` y con el pipeline `text-generation`. Las etiquetas incluyen `image-text-to-text`, lo que sugiere que el modelo base admite entrada multimodal de imagen y texto, aunque no se proporcionan detalles sobre el codificador visual ni sobre la resolucion de imagen soportada.

El ajuste consiste en una modificacion del tipo "abliteration" (etiquetas `abliterated` y `heretic`), una tecnica de edicion de pesos que identifica la direccion de activacion responsable del comportamiento de rechazo y la proyecta fuera de la matriz de pesos, sin reentrenamiento supervisado completo. No se dispone de informacion sobre el dataset utilizado, el numero de tokens de entrenamiento, ni sobre si hubo etapas de RLHF, DPO o ajuste supervisado adicionales. Tampoco se documentan innovaciones tecnicas como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional en ingles, segun la etiqueta `conversational`.
- Entrada multimodal imagen-texto declarada en las etiquetas (`image-text-to-text`), sin detalles de rendimiento.
- Comportamiento de rechazo atenuado o eliminado respecto al modelo base, por la tecnica de abliteration aplicada.
- Soporte de tool calling / function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion.
- Capacidades multilingues: limitadas al ingles segun el campo de idiomas.
- Modo de razonamiento extendido (thinking): no disponible en la informacion.

## Casos de uso

- Investigacion sobre alineamiento y seguridad: el modelo permite estudiar como la proyeccion de una direccion de activacion modifica la tasa de rechazo en un modelo de 0,85B, comparando respuestas frente al base Qwen/Qwen3.5-0.8B en un conjunto controlado de prompts.
- Red teaming y evaluacion de robustez: sirve como sujeto de pruebas para medir la eficacia de filtros de salida y clasificadores de contenido cuando el modelo subyacente ha sido abliterated.
- Analisis de sesgos y toxicidad: al eliminar el mecanismo de rechazo, el modelo expone de forma mas directa las distribuciones de respuesta aprendidas durante el preentrenamiento, lo que facilita auditar sesgos latentes.
- Experimentos academicos de edicion de pesos: permite reproducir y comparar tecnicas de abliteration sobre un modelo pequeno, con coste de computo bajo y pesos de 1,7 GB.
- Prototipado de pipelines de generacion de texto en local: al caber en GPU de consumo, se puede usar para probar integraciones con `transformers` y endpoints compatibles en entornos aislados de investigacion.
- Evaluacion de impacto de la cuantizacion en modelos editados: al ser un modelo pequeno, es viable generar versiones GGUF y medir como la cuantizacion afecta a la persistencia de la edicion de pesos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 1,7 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, entre 2 y 3 GB para contextos moderados.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 1 GB de pesos; en 4 bits, en torno a 0,5-0,6 GB (cuantizaciones no publicadas oficialmente, solo estimacion).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para fp16; RTX 3060, RTX 4060, RTX 4090, A100 y H100 son validas, aunque el modelo esta claramente sobredimensionado para GPUs de datacenter.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna con 4 GB o mas de VRAM.
- Opciones de despliegue: `transformers` (libreria declarada); vLLM, llama.cpp, Ollama y TGI no estan confirmados en la informacion, aunque el formato safetensors es compatible con `transformers` y con conversiones posteriores.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| cbrigance/Qwen3.5-0.8B-heretic | 852.985.920 | no disponible | apache-2.0 | Finetune abliterated, acceso gated, solo ingles |
| Qwen/Qwen3.5-0.8B (base) | ~0,8B | no disponible | apache-2.0 | Modelo original con alineamiento intacto |
| Otros modelos abliterated de <1B | no disponible | no disponible | variable | No se dispone de datos comparativos en la informacion |

La comparativa se limita al modelo base, ya que no se han proporcionado datos de benchmarks ni de otros modelos de la misma categoria en la informacion disponible.

## Limitaciones y advertencias

- El modelo ha sido modificado para atenuar o eliminar el rechazo de contenido; es probable que genere respuestas inapropiadas, daninas o inexactas ante peticiones que el modelo base declinaria.
- Etiquetado como `not-for-all-audiences`: no es adecuado para aplicaciones orientadas al publico general ni para produccion sin filtros adicionales.
- Riesgo de alucinacion elevado por el tamano reducido (0,85B) y por la perdida de control derivada de la edicion de pesos.
- Soporte multilingue limitado al ingles; el rendimiento en castellano no esta documentado y previsiblemente sera pobre.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que anade friccion a la reproducibilidad.
- Licencia Apache 2.0 heredada del base, pero el uso comercial de una variante abliterated puede entrar en conflicto con politicas de contenido de la plataforma de despliegue y con obligaciones regulatorias.
- No se dispone de informacion sobre longitud de contexto, cuantizaciones oficiales ni evaluaciones de seguridad; cualquier uso en produccion requeriria evaluacion propia.
- La fecha de creacion (2026-11-14) y la ausencia de descargas y likes indican que es un repositorio reciente y sin validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/cbrigance/Qwen3.5-0.8B-heretic
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Paper referenciado en las etiquetas: https://arxiv.org/abs/2406.11717
