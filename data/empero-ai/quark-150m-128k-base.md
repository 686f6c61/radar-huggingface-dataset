# empero-ai/Quark-150M-128K-Base

## Resumen

Quark-150M-128K-Base es un modelo de lenguaje base de tipo decoder-only desarrollado por empero-ai, con 165,3 millones de parametros totales (140,0 millones sin contar los embeddings) y una ventana de contexto de 131.072 tokens. Forma parte de la familia Quark-150M, una linea de modelos pequenos orientada a la investigacion sobre arquitecturas eficientes, dinamica de entrenamiento, contexto largo y aprendizaje por refuerzo. Esta version concreta extiende el checkpoint Quark-150M-32K-Base mediante 10.000 millones de tokens adicionales entrenados con secuencias de 131.072 tokens.

La relevancia del modelo reside en su diseno arquitectonico: un transformer hibrido de 16 capas que combina 12 capas locales con atencion de ventana deslizante de 256 tokens y 4 capas globales con atencion causal completa y grouped-query attention. Este esquema mantiene una cache de clave/valor reducida (solo las 4 capas globales guardan cache completa), lo que permite manejar contextos de 128K con un coste de memoria de inferencia muy inferior al de un transformer denso equivalente. Ademas, incorpora innovaciones como convoluciones causales de corto alcance con doble compuerta, residuales de valor con compuerta y un flujo residual en float32.

Se distribuye bajo licencia Apache 2.0, con pesos en safetensors float32 y un repositorio de 0,7 GB. No es un producto: el autor lo describe explicitamente como un artefacto de investigacion sin entrenamiento de seguridad ni evaluacion para produccion. Su interes es principalmente academico y experimental, no comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only hibrido (12 capas locales con sliding-window attention + 4 capas globales con GQA) |
| Parametros totales | 165.254.528 (140,0 M sin embeddings) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | No disponible (pesos publicados en float32; compatible con bfloat16) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (float32) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only hibrido de 16 capas con anchura 768, 12 cabezas de atencion (tamano de cabeza 64) y embeddings de entrada/salida atados. Doce capas son locales y aplican atencion de ventana deslizante sobre los ultimos 256 tokens, con RoPE, QK-norm y un attention sink aprendido por cabeza; en paralelo corre una convolucion causal corta de kernel 4 con doble compuerta, y ambas se mezclan por canal. Las cuatro capas globales (una cada cuatro) usan atencion causal completa con grouped-query attention (12 cabezas de consulta, 4 de clave/valor) con RoPE y QK-norm. Cada atencion posterior a la primera mezcla sus valores con los de la primera capa mediante una compuerta por token y por cabeza (gated value residuals). El flujo residual usa actualizaciones escaladas por profundidad con RMSNorm antes y despues de cada subcapa (sandwich norm) y se mantiene en float32 aunque los pesos esten en bfloat16. El MLP es de tipo gated con compuerta squared-ReLU y tamano oculto 2048. El estado de inferencia es pequeno: solo las 4 capas globales mantienen cache KV completa; las locales guardan 255 tokens de claves/valores y un estado de convolucion de 3 tokens.

El entrenamiento parte de un checkpoint tardio de la fase de anneal a 32K de Quark-150M (unos 496.000 millones de tokens) y continua con 10.000 millones de tokens a secuencias de 131.072 tokens. La mezcla de datos de extension de contexto incluye libros (PG-19, DOAB), libros de texto, documentos PDF largos (FinePDFs, con otros idiomas), articulos de arXiv, instrucciones de contexto largo, sesiones sinteticas de contexto largo y uso de herramientas, y replay de los datos de la etapa de 32K. Se uso una tasa de aprendizaje maxima de 3e-4 decaida a cero y lotes de 1 millon de tokens. La base RoPE de las capas globales se elevo de 500K a 4M para soportar el contexto largo, y se anadieron cuatro tokens de tool-call al vocabulario. El tokenizador es byte-level BPE de 32.768 tokens (tabla de embeddings ampliada a 32.896 filas), con cada etiqueta de chat como token unico.

## Capacidades

- Generacion de texto en ingles con contexto de hasta 131.072 tokens.
- Razonamiento de contexto largo: la mezcla de entrenamiento incluye instrucciones de contexto largo y sesiones sinteticas de largo alcance.
- Uso de herramientas (tool calling): dispone de los tokens especiales `[TOOL_CALL]`, `[/TOOL_CALL]`, `[TOOL_RESULT]` y `[/TOOL_RESULT]`; las herramientas se ofrecen en el turno de sistema y el modelo emite llamadas en formato JSON.
- Formato de chat con etiquetas especiales de token unico: `[SYSTEM]`, `[USER]`, `[MONOLOGUE]` (pensamiento privado opcional) y `[ASSISTANT]`.
- Capacidad de "thinking" privado mediante el bloque `[MONOLOGUE]`, aunque al ser un modelo base no esta afinado para instrucciones.
- Generacion por muestreo recomendada (temperatura 0,7, top-p 0,9, repetition penalty 1,1); en decodificacion greedy los modelos base pequenos tienden a repetirse.
- Soporte de generacion por lotes con padding izquierdo del tokenizador.
- No dispone de capacidades de vision, audio ni multimodalidad.
- Multilingue limitado: el entrenamiento incluye algunos PDF en otros idiomas, pero el modelo esta etiquetado solo para ingles.

## Casos de uso

- Investigacion sobre atencion hibrida y contexto largo: el modelo permite estudiar como se comportan las capas locales con ventana de 256 tokens frente a las globales en tareas de recuperacion de informacion a distancia, con un coste de cache KV muy reducido.
- Experimentos de extension de contexto: al ser un checkpoint intermedio de una familia que llega hasta 1M de tokens, sirve como base para reproducir tecnicas de escalado de RoPE y anneal de contexto largo.
- Prototipado de pipelines de tool calling: sus tokens especiales de llamada a herramienta permiten construir y depurar agentes ligeros que emiten llamadas JSON y consumen resultados, util para validar plantillas de prompt antes de pasar a modelos mayores.
- Analisis de dinamica de entrenamiento en modelos pequenos: con 165M de parametros y 506.000 millones de tokens de entrenamiento, es un caso de estudio de relaciones parametros/tokens muy por encima de las recetas clasicas (Chinchilla).
- Evaluacion de tecnicas de RL desde modelo base: la familia incluye variantes con GRPO sin SFT (Quark-150M-128K-Zero), por lo que este checkpoint sirve como punto de partida controlado para experimentos de aprendizaje por refuerzo.
- Docencia y divulgacion: su tamano reducido (0,7 GB en float32) permite ejecutarlo en entornos educativos y explicar mecanismos como sliding-window attention, GQA, QK-norm o attention sinks con un modelo real.
- Generacion de texto de relleno o sintetico en ingles para pruebas de infraestructura: su bajo coste de memoria y su contexto largo lo hacen util para generar documentos de prueba extensos en pipelines de datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,66 GB en float32 (165,3 M de parametros x 4 bytes); unos 0,33 GB en bfloat16 para los pesos, mas el flujo residual que se mantiene en float32.
- La cache KV es reducida gracias al diseno hibrido: solo las 4 capas globales guardan cache completa; las 12 locales guardan 255 tokens de claves/valores y un estado de convolucion de 3 tokens. Esto hace que el coste de memoria por token de contexto sea mucho menor que en un transformer denso de contexto equivalente.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente, incluidas RTX 3060, RTX 4060, RTX 4090; tambien cabe en CPU para inferencia lenta.
- Cabe holgadamente en GPU consumer: el modelo completo en bfloat16 ocupa menos de 0,5 GB, por lo que incluso GPUs con 4-6 GB de VRAM pueden ejecutarlo con contextos largos.
- Opciones de despliegue: transformers >= 5.23 con `trust_remote_code=True` (el codigo de modelado se distribuye con los pesos). No se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI en la informacion disponible; la arquitectura hibrida con codigo personalizado probablemente requiera soporte especifico en cada runtime.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Quark-150M-128K-Base | 165,3 M | 131.072 | Apache 2.0 | Hugging Face | Hibrido local/global, tool tokens, solo ingles |
| Quark-150M-32K-Base | ~165 M | 32.768 | Apache 2.0 | Hugging Face (misma familia) | Version anterior sin extension a 128K |
| Quark-150M-1M-Base | ~165 M | 1.048.576 | Apache 2.0 | Hugging Face (misma familia) | Extension a 1M de contexto (~0,75B tokens adicionales) |
| SmolLM2-135M | 135 M | 8.192 | Apache 2.0 | Hugging Face | Alternativa de tamano similar, contexto mucho menor |

La comparacion con modelos de otras familias se limita a datos generales de tamano y contexto; no se dispone de resultados de benchmarks comparativos en la informacion proporcionada.

## Limitaciones y advertencias

- Artefacto de investigacion: el autor indica explicitamente que no es un producto y que no ha sido evaluado para uso en produccion.
- Sin entrenamiento de seguridad: no ha pasado por RLHF ni por filtros de alineacion; puede generar texto sesgado, toxico o danino.
- Errores factuales y de razonamiento: como cualquier modelo pequeno, alucina y comete errores logicos con frecuencia.
- Solo ingles: aunque el entrenamiento incluye algunos PDF en otros idiomas, el modelo esta etiquetado unicamente para ingles y su rendimiento en castellano no esta evaluado.
- Modelo base sin instruccion: no esta afinado para seguir instrucciones; su uso conversacional directo requiere prompting cuidadoso y, preferiblemente, muestreo con penalizacion de repeticion.
- Tendencia a la repeticion en decodificacion greedy, segun advierte el autor.
- Requiere `trust_remote_code=True` y transformers >= 5.23, lo que implica ejecutar codigo personalizado del autor; conviene revisar el codigo antes de desplegarlo.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor desaconseja explicitamente el despliegue sin evaluacion y salvaguardas propias.
- No apto para decisiones que afecten a personas, segun la model card.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad frente a alternativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/empero-ai/Quark-150M-128K-Base
- Repositorio de la familia Quark-150M en Hugging Face (variantes 32K, 128K y 1M): https://huggingface.co/empero-ai
- No se han encontrado en la busqueda web papers, blogs, repositorios de codigo ni demos adicionales asociados a este modelo.
