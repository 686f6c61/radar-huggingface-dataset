# barozp/Qwen3.8-27B-Uncensored-MTPLX-4bit

## Resumen

Qwen3.8-27B-Uncensored-MTPLX-4bit es una cuantizacion de 4 bits en formato MLX de un modelo derivado de Qwen/Qwen3.8-27B, publicada por el usuario barozp. El modelo base intermedio es orcarouter/Qwen3.8-27B-Uncensored, una variante "abliterated" (sin las capas de rechazo alineadas) del modelo Qwen original. Esta version anade, segun los tags del repositorio, soporte para decodificacion especulativa mediante MTPLX (multi-token prediction) y conserva la modalidad de vision (image-text-to-text).

El interes practico de esta ficha es doble. Por un lado, ofrece a desarrolladores en hardware Apple Silicon un artefacto listo para usar con la libreria MLX, con pesos de 4 bits y un tamano de repositorio de 16,9 GB, lo que lo hace viable en equipos con memoria unificada de 32 GB o mas. Por otro lado, la naturaleza "uncensored" del modelo base implica que se ha eliminado o reducido el comportamiento de rechazo, lo que cambia radicalmente el perfil de riesgos y las obligaciones de quien lo despliega.

La informacion disponible es limitada: el repositorio no incluye model card detallada con especificaciones de arquitectura, datos de entrenamiento ni resultados de benchmarks. Los datos que se presentan a continuacion provienen de los metadatos del repositorio y de los tags declarados, y se marcan como "no disponible" aquellos que no han podido verificarse.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el tag qwen3_5 sugiere familia Qwen3.5; no confirmado en la informacion disponible) |
| Parametros totales | no disponible (el nombre indica 27B; el recuento no esta verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit (MLX) |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), 4 bits |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo en los metadatos proporcionados. El tag `qwen3_5` apunta a la familia Qwen3.5 de Alibaba, y el tag `mtp` junto con `speculative-decoding` indica que el artefacto incorpora cabezas de prediccion multi-token pensadas para acelerar la inferencia mediante decodificacion especulativa. El tag `vision` y el pipeline `image-text-to-text` confirman que el modelo acepta imagenes ademas de texto, aunque no se detalla el codificador visual ni la resolucion de entrada soportada.

Respecto al entrenamiento, no hay informacion publicada en el repositorio sobre el numero de tokens, la composicion del dataset ni las etapas de alineacion (RLHF, DPO u otras). La variante "uncensored" del modelo base implica un proceso de modificacion de pesos orientado a suprimir respuestas de rechazo, pero no se documenta la metodologia concreta (abliteration, fine-tuning sin alineacion de seguridad u otra tecnica). La cuantizacion a 4 bits en MLX es una transformacion post-entrenamiento que no altera la arquitectura, solo la precision numerica de los pesos.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles y chino.
- Procesamiento de imagenes junto con texto (pipeline image-text-to-text), lo que permite describir, analizar o razonar sobre contenido visual.
- Razonamiento y respuesta a instrucciones heredados del modelo base Qwen3.8-27B.
- Decodificacion especulativa mediante MTPLX, orientada a reducir la latencia de generacion en hardware Apple.
- Comportamiento sin rechazo (uncensored/abliterated): el modelo no aplica las capas de negativa tipicas de los modelos alineados.
- No se documenta soporte explicito de tool calling, function calling ni uso agentico multi-paso en la informacion disponible.
- No se documenta modo de razonamiento extendido ni capacidades de audio.

## Casos de uso

- Prototipado local en Mac: gracias al formato MLX y a los 16,9 GB de pesos en 4 bits, el modelo puede ejecutarse en un Mac con memoria unificada de 32 GB o superior, lo que permite experimentar con un modelo de ~27B sin GPU dedicada.
- Investigacion sobre alineacion y seguridad: al ser una variante uncensored, resulta util para estudiar el comportamiento de modelos sin capas de rechazo, comparar respuestas frente a la version alineada y analizar sesgos residuales en entornos controlados.
- Analisis de imagenes en local: el pipeline image-text-to-text permite procesar capturas, documentos escaneados o fotografias sin enviar datos a servicios en la nube, lo que encaja en flujos con requisitos de privacidad.
- Generacion de contenido creativo sin restricciones tematicas: escritura de ficcion, guiones o material editorial donde las capas de rechazo del modelo base resultan un obstaculo, siempre con revision humana posterior.
- Evaluacion de decodificacion especulativa: el soporte MTPLX permite medir ganancias de throughput frente a decodificacion autoregresiva estandar en MLX, util para equipos que optimizan inferencia en Apple Silicon.
- Traduccion y asistencia bilingue en/zh: el modelo cubre ingles y chino, por lo que puede emplearse en tareas de traduccion o atencion a usuarios de esas dos comunidades linguisticas.
- Base para fine-tuning posterior: al estar bajo licencia Apache 2.0 y en formato safetensors, puede servir como punto de partida para ajustes especificos, aunque la cuantizacion a 4 bits limita la calidad de un reentrenamiento directo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: los pesos ocupan 16,9 GB en 4 bits; se recomienda un minimo de 24-32 GB de memoria unificada para dejar margen a la cache KV y al codificador visual. Esta estimacion se deriva del tamano del repositorio, no de mediciones publicadas.
- GPU recomendadas: el formato MLX esta disenado para Apple Silicon (series M1, M2, M3 y M4, preferiblemente variantes Pro, Max o Ultra). No es un artefacto pensado para GPU NVIDIA.
- Cabe en GPU de consumo: si, en equipos Apple con memoria unificada suficiente (32 GB o mas recomendado); no aplica a GPU dedicadas convencionales por el formato MLX.
- Opciones de despliegue: libreria MLX y mlx-lm en macOS; para otros entornos seria necesario convertir los pesos a otro formato (GGUF, safetensors estandar), lo que no esta documentado en el repositorio.
- Latencia y throughput: no disponibles. La inclusion de MTPLX sugiere mejoras de velocidad, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3.8-27B-Uncensored-MTPLX-4bit | ~27B (no verificado) | no disponible | MLX 4-bit | Apache 2.0 | Variante uncensored con MTPLX y vision |
| Qwen/Qwen3.8-27B (base) | ~27B (no verificado) | no disponible | safetensors | no disponible en esta ficha | Modelo original alineado; referencia de comparacion |
| orcarouter/Qwen3.8-27B-Uncensored | ~27B (no verificado) | no disponible | safetensors | no disponible en esta ficha | Version uncensored sin cuantizar ni MTPLX |

No se dispone de datos de rendimiento para establecer una comparacion cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Modelo uncensored: la supresion de las capas de rechazo implica un riesgo elevado de generar contenido danino, ilegal o sensible sin filtros. No es adecuado para aplicaciones orientadas al publico general sin moderacion adicional.
- Riesgo de alucinacion: no se documenta ninguna evaluacion de fidelidad factual; como todo modelo de lenguaje, puede inventar datos con seguridad aparente.
- Idiomas limitados: solo se declaran ingles y chino; el rendimiento en castellano no esta garantizado ni evaluado.
- Acceso restringido: el repositorio es gated y requiere aceptar condiciones en Hugging Face, lo que anade friccion a la distribucion y al uso en produccion.
- Licencia Apache 2.0: permite uso comercial, pero el despliegue de un modelo sin alineacion de seguridad puede contravenir normativas sectoriales o de proteccion de menores segun la jurisdiccion.
- Cuantizacion agresiva: los 4 bits pueden degradar la calidad en tareas de razonamiento complejo o vision respecto al modelo original en precision completa.
- Dependencia de plataforma: el formato MLX limita el despliegue a hardware Apple; migrar a otros entornos exige conversion no documentada.
- Falta de documentacion: sin model card detallada, no hay garantias sobre contexto maximo, composicion del dataset ni metodologia de abliteration.
- Recuento de parametros no verificado: el "27B" del nombre no ha sido confirmado; no debe usarse para dimensionar infraestructura sin comprobacion previa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/barozp/Qwen3.8-27B-Uncensored-MTPLX-4bit
- Modelo base intermedio: https://huggingface.co/orcarouter/Qwen3.8-27B-Uncensored
- Modelo original: https://huggingface.co/Qwen/Qwen3.8-27B
- Libreria MLX: https://github.com/ml-explore/mlx
- mlx-lm: https://github.com/ml-explore/mlx-lm
