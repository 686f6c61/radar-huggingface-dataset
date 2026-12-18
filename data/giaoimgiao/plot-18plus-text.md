# giaoimgiao/plot-18plus-text

## Resumen

`giaoimgiao/plot-18plus-text` es un adaptador LoRA (PEFT) entrenado sobre el modelo base Qwen3.8-27B-FP8 para la generacion de novelas web en chino, con enfasis en la apertura o "黄金三章" (los tres capitulos dorados). El autor lo presenta como una especializacion en escritura creativa de ficcion china, orientada a captar los patrones comerciales de la novela web (desarrollo progresivo, giros de personaje, ritmo de publicacion serializada) en lugar de imitar el estilo de autores consagrados.

El adaptador se distribuye en dos variantes: una version de estilo sin fusionar (`xunjian_v3/`) y una version fusionada al 50 por ciento con un checkpoint intermedio (`xunjian_v3_merged/`), descrita por el autor como la de mejor equilibrio entre ritmo y estabilidad. La arquitectura es un LoRA de rango 32 y alpha 64 aplicado sobre 10 clases de modulos del modelo base, con licencia Apache 2.0 y un tamano de repositorio de 1,8 GB.

Su relevancia es limitada y experimental: el propio autor documenta que el modelo degrada la atencion tras unas 1500 palabras generadas, y el repositorio no registra descargas ni valoraciones en el momento de la consulta. Es un caso de estudio de ajuste fino de bajo coste sobre un modelo grande con cuantizacion FP8, mas que una herramienta lista para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen3.8-27B-FP8; r=32, alpha=64, 10 clases de target_modules |
| Parametros totales | No disponible (adaptador LoRA; el modelo base es de 27B) |
| Parametros activos | No disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible (heredada del modelo base Qwen3.8-27B-FP8) |
| Tipos de cuantizacion | Modelo base en FP8 (FineGrainedFP8Config); adaptador en safetensors |
| Idiomas soportados | Chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 32 y alpha 64 aplicado sobre 10 clases de modulos del modelo base Qwen3.8-27B-FP8. La inferencia se realiza cargando el base en FP8 con de-cuantizacion a bfloat16 y montando el adaptador mediante `PeftModel.from_pretrained`, con la posibilidad de cambiar entre las dos variantes (`xunjian_v3` y `xunjian_v3_merged`) modificando el parametro `subfolder`. El autor indica que ambos comparten exactamente la misma estructura LoRA y pueden montarse simultaneamente con conmutacion en caliente.

El entrenamiento se realizo sobre un corpus de 400 novelas de listas de exito, tomando de cada una el texto continuo de apertura (mediana de 7041 caracteres, maximo de 12496) sin concatenar por capitulos. El dataset cubre mas de 20 generos, con predominio de fantasia oriental (34), romance de presidente de empresa (31), historia alternativa (20) y poderes urbanos (16). Las fuentes son listas de rankings de plataformas de novela web (lista masculina 52, lista gratuita 43, recomendaciones de nuevos lanzamientos 38, popularidad 35, lista femenina 31, entre otras). La innovacion metodologica declarada consiste en enmascarar en el campo `user` las tramas que se quieren ensenar (desarrollo sigiloso, humillacion y revancha, contraste de personaje) y pedir al modelo que las regenere en la respuesta, de modo que aprenda el concepto y no solo la superficie estilistica. El autor reporta tres generaciones de iteracion: la primera con relaciones entre personajes confusas, la segunda con tramas discontinuas y la tercera (la publicada) con ambas corregidas.

## Capacidades

- Generacion de texto narrativo en chino: aperturas de novela web, continuacion de escenas y desarrollo de tramas serializadas.
- Escritura creativa orientada a generos comerciales chinos (fantasia oriental, romance, historia alternativa, sistemas de juego, etc.).
- Aprendizaje de patrones de "黄金三章": gancho inicial, presentacion de conflicto y promesa de progresion.
- Generacion de dialogos y descripciones de escena en estilo de novela web.
- Capacidad conversacional heredada del modelo base (pipeline `text-generation`).
- Capacidades multilingues: solo chino segun la metadata del repositorio.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento en la informacion disponible.

## Casos de uso

- Generacion de aperturas de novela web: el modelo produce los primeros 1000-1500 caracteres de una historia a partir de una premisa, genero y arquetipo de protagonista, aprovechando el entrenamiento especifico en ganchos iniciales.
- Prototipado rapido de premisas: un editor o autor puede generar varias aperturas alternativas para el mismo genero y comparar cual mantiene mejor el ritmo y el conflicto.
- Asistencia en continuacion de escenas: con la advertencia de limitar la generacion a unos 1500 caracteres por pasada, el modelo sirve para redactar fragmentos de escena que el autor revisa y ensambla.
- Exploracion de estilo y tono: la variante `xunjian_v3` (sin fusionar) permite probar un registro mas marcado y arriesgado para subgeneros nicho, mientras que `xunjian_v3_merged` ofrece un tono mas estable para generos mainstream.
- Generacion de variantes de personaje y conflicto: a partir de una ficha de personaje, el modelo puede producir escenas de presentacion que refuercen el contraste y la promesa de progresion.
- Investigacion sobre ajuste fino de bajo coste: el repositorio documenta el proceso completo (dataset, enmascarado de tramas, iteraciones, curvas de perdida) y sirve como referencia metodologica para adaptar modelos grandes con LoRA en dominios creativos.
- Banco de pruebas para evaluacion de modelos de escritura en chino: util para comparar la calidad de aperturas generadas por distintos adaptadores sobre el mismo modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo documenta curvas de perdida de entrenamiento (`figures/loss_curve.png` y `figures/loss_vs_prev.png`) sin valores numericos en el texto de la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el modelo base tiene 27B parametros en FP8, lo que situa el peso en torno a 27 GB, mas overhead de activaciones y cache KV (estimacion no confirmada por el autor).
- GPU recomendadas: no disponible; por tamano del base, se requiere una GPU con al menos 40-80 GB de memoria para cargar el modelo en FP8 con margen.
- Cabe en GPU de consumo: no de forma directa; el modelo base de 27B en FP8 no cabe en GPUs de 24 GB sin cuantizacion adicional o descarga a CPU.
- Opciones de despliegue: carga mediante `transformers` con `FineGrainedFP8Config(dequantize=True)` y `PeftModel.from_pretrained`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| `giaoimgiao/plot-18plus-text` | LoRA sobre base de 27B | No disponible | Apache 2.0 | Novelas web en chino, aperturas | Repositorio Hugging Face, 0 descargas |
| Qwen3.8-27B-FP8 (base) | 27B | No disponible | No disponible en la informacion | Modelo generalista de Qwen | Hugging Face |
| Otros LoRA de novelas web en chino | No disponible | No disponible | No disponible | Escritura creativa en chino | No disponible |

La comparativa con alternativas concretas no esta disponible en la informacion proporcionada; el unico punto de referencia documentado es el modelo base Qwen3.8-27B-FP8 sobre el que se aplica el adaptador.

## Limitaciones y advertencias

- Degradacion de la atencion: el autor advierte que tras 1500 palabras generadas aparece con probabilidad "刷字" (repeticion de texto por perdida de atencion). Recomienda limitar la generacion a 1500 palabras o segmentar la continuacion.
- Idioma: el adaptador esta entrenado y etiquetado solo para chino; no hay evidencia de calidad en otros idiomas.
- Dominio estrecho: el entrenamiento se limita a aperturas de novelas web chinas; el rendimiento fuera de ese registro (ensayo, poesia, narrativa literaria) no esta documentado.
- Riesgo de alucinacion y coherencia: aunque el autor reporta que la tercera generacion corrige la confusion de personajes y la discontinuidad de tramas, no hay evaluacion independiente que lo verifique.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero las obligaciones de la licencia del modelo base Qwen3.8-27B-FP8 deben verificarse por separado, ya que la model card no las detalla.
- Madurez del repositorio: 0 descargas y 0 valoraciones en el momento de la consulta; sin benchmarks publicados, sin pruebas de produccion documentadas.
- Dependencia del entorno: la carga requiere `trust_remote_code=True` y `FineGrainedFP8Config`, lo que limita la portabilidad a otros runtimes de inferencia.
- Contenido sensible: el nombre del repositorio incluye la etiqueta "18plus"; el autor no documenta filtros de contenido ni politicas de moderacion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/giaoimgiao/plot-18plus-text
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B-FP8
- Curva de perdida: `figures/loss_curve.png` (en el repositorio)
- Comparativa de perdida con la generacion anterior: `figures/loss_vs_prev.png` (en el repositorio)
