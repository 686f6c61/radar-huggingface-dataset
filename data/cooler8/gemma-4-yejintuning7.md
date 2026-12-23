# cooler8/Gemma-4-yejintuning7

## Resumen

cooler8/Gemma-4-yejintuning7 es un checkpoint multimodal de tipo image-text-to-text de algo menos de 30.000 millones de parametros (29.9014B exactos) desarrollado por el usuario cooler8. Se construye mediante fusion selectiva de capas (layer-selective merge) y ajuste posterior a partir de cuatro modelos base: VIDraft/JGOS-31B-Think, FINAL-Bench/JGOS-31B-Citizen-R, VIDraft/JGOS-31B-VID y google/gemma-4-31B-it. El objetivo declarado es maximizar el rendimiento en evaluaciones coreanas (kai5, mean4, MuSR(Ko)) manteniendo el conteo de parametros por debajo de 30.000 millones.

La arquitectura conserva las 60 capas del transformer de texto originales (sin eliminar ninguna), con `intermediate_size = 20608` y 2 capas de vision, y los pesos se distribuyen en 7 shards safetensors cuantizados en FP8 dinamico mediante `compressed-tensors`, con un tamano de repositorio de 31,4 GB. El modelo soporta coreano e ingles, admite conversacion multi-turno y esta publicado bajo licencia Apache 2.0.

Su relevancia actual reside en que demuestra que, mediante fusion quirurgica de capas, compresion Cholesky-Wanda en float64 y adaptadores de rampa coseno por capa, se puede superar la barrera de 0,660 en el indice kai5 sin exceder el umbral de 30B, un limite relevante para despliegues en GPU de gama alta con memoria limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (texto + vision), 60 capas de texto, 2 capas de vision |
| Parametros totales | 29.901.352.796 (29,9014B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el ejemplo de uso emplea max_model_len=8192) |
| Tipos de cuantizacion | FP8 dinamico (compressed-tensors); safetensors |
| Idiomas soportados | coreano (ko), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (7 shards, 31,39 GB) |

## Arquitectura y entrenamiento

El modelo parte de una arquitectura transformer multimodal con 60 capas de texto y 2 capas de vision, con `text_config.intermediate_size = 20608` y `lm_head.weight` atado (omitido del conteo). La construccion combina los cuatro modelos base mediante una fusion selectiva por capas: las capas L0-L33 se toman al 100% de VIDraft/JGOS-31B-Think; L34-L41 aplican una rampa coseno; y L42-L59 mezclan un 75% de Think con un 25% de FINAL-Bench/JGOS-31B-Citizen-R. Tras la fusion se aplica una compresion Multi-Ridge Cholesky-Wanda en float64 para adaptar el ancho de las capas, y se anaden adaptadores de rampa coseno por capa (L0-L31 a 1,05x v4R2B, L32-L39 con mezcla coseno, L40-L59 con 0,50x v4A + 0,35x v4B).

El post-entrenamiento incluye tecnicas de anchored DPO y una verificacion de contaminacion con un indice de 13-gramas de 1.170.030 entradas sobre 14 benchmarks de evaluacion (KMMLU-Pro, KMMLU-test, CLIcK, SNU_Ko-MuSR, Com2, KoBALT-700, IFEval-Ko, HAE-RAE, KoBEST, entre otros), con 0 coincidencias. La plantilla de chat fija `enable_thinking=false` por defecto en la primera linea.

## Capacidades

- Generacion de texto conversacional multi-turno en coreano e ingles.
- Razonamiento y resolucion de problemas de multiples pasos (evaluado en Ko-MuSR con 0,7667).
- Conocimiento y comprension lectora en coreano (KMMLU-Pro 0,7091, CLIcK 0,9835).
- Razonamiento STEM dificil (Hard-STEM-500 con 0,7860).
- Seguimiento de instrucciones en coreano (IFEval-Ko prompt_strict 0,8246).
- Capacidad multimodal image-text-to-text (pipeline declarado), aunque el ejemplo de uso desactiva imagen, video y audio.
- Etiquetas think con modo de pensamiento desactivado por defecto.
- No se documenta soporte explicito de tool calling ni function calling en la informacion disponible.

## Casos de uso

- Evaluacion de modelos coreanos en produccion: el modelo esta optimizado para benchmarks coreanos (kai5 0,6611, mean4 0,8113) y sirve como referencia para medir calidad en tareas de comprension y razonamiento en coreano.
- Asistentes conversacionales en coreano: con 60 capas y plantilla de chat con etiquetas think desactivadas, puede gestionar dialogos multi-turno con baja truncacion (0,0% declarado en modo nativo).
- Razonamiento de multiples pasos: su rendimiento en Ko-MuSR (0,7667) lo hace adecuado para tareas de deduccion logica y resolucion de problemas encadenados en coreano.
- Generacion de respuestas sobre conocimiento especializado: KMMLU-Pro (0,7091) y CLIcK (0,9835) indican utilidad en preguntas academicas y de comprension lectora.
- Procesamiento de instrucciones complejas: IFEval-Ko (0,8246) permite usarlo en pipelines donde se requiere seguir formatos y restricciones estrictas en coreano.
- Investigacion sobre fusion de modelos: el checkpoint documenta una receta reproducible (surgical layer breed, Cholesky-Wanda, anchored DPO) que sirve como caso de estudio para tecnicas de merge y compresion.
- Despliegue en infraestructura con VRAM limitada: al mantenerse por debajo de 30B y en FP8 (31,39 GB), es viable en GPUs de gama alta con memoria moderada mediante vLLM.

## Benchmarks y rendimiento

| Benchmark | Items | Score |
|---|---|---|
| KMMLU-Pro | 2.822 | 0,7091 |
| CLIcK | 1.995 | 0,9835 |
| Ko-MuSR | 750 | 0,7667 |
| Com2-main(ko) | 500 | 0,7860 |
| KoBALT-700 (strict / relaxed) | 700 | 0,6400 / 0,6414 |
| IFEval-Ko (prompt_strict / mean4) | 342 | 0,8246 / 0,8544 |
| Hard-STEM-500 | 500 | 0,7860 |
| Multi-Marker-600 | 600 | 0,8167 |
| Common-5 kai5 / mean4 | 6.067 | 0,6611 / 0,8113 |
| Composite 7-Subject kai7_strict / kai7_mean4 | 8.209 | 0,6811 / 0,6854 |

No se han publicado resultados comparativos directos con modelos externos en la informacion disponible; la model card menciona una mejora de +1,47 puntos porcentuales en Ko-MuSR frente a las versiones oficiales v2 y v4, pero no detalla los valores de esas versiones.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 31,4 GB en FP8 (tamano del repo); el ejemplo de vLLM usa `gpu_memory_utilization=0.90` y `max_model_len=8192`.
- GPU recomendadas: no especificadas en la informacion disponible; por tamano, encaja en GPUs con 40-80 GB (A100 40/80 GB, H100, L40S) y no cabe en consumer GPU de 24 GB sin cuantizacion adicional.
- Opciones de despliegue: vLLM (ejemplo oficial en la model card con `limit_mm_per_prompt` para desactivar imagen, video y audio). No se documentan otras opciones como llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cooler8/Gemma-4-yejintuning7 | 29,9014B | no disponible | kai5 0,6611; mean4 0,8113; Ko-MuSR 0,7667 | Apache 2.0 | Hugging Face (27 descargas) |
| google/gemma-4-31B-it | ~31B (base) | no disponible | no disponible | no disponible en la informacion | Hugging Face |
| VIDraft/JGOS-31B-Think | ~31B | no disponible | no disponible | no disponible en la informacion | Hugging Face |
| FINAL-Bench/JGOS-31B-Citizen-R | ~31B | no disponible | no disponible | no disponible en la informacion | Hugging Face |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible.
- Riesgo de alucinacion: no se aportan datos de evaluacion de factualidad ni de tasas de alucinacion.
- Limitaciones de contexto e idioma: solo se declaran coreano e ingles; la longitud de contexto no esta documentada y el ejemplo de uso limita a 8192 tokens.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero los modelos base derivados pueden tener condiciones propias no detalladas en la informacion disponible.
- Caveat de produccion: el checkpoint es una fusion experimental de cuatro modelos con recetas propias (surgical layer breed, anchored DPO); conviene validar el comportamiento en tareas fuera de los benchmarks coreanos declarados.
- El pipeline image-text-to-text esta declarado, pero el ejemplo oficial desactiva imagen, video y audio, por lo que las capacidades multimodales no estan verificadas en la informacion disponible.
- El modelo tiene muy baja adopcion (27 descargas, 0 likes), lo que reduce la evidencia externa sobre su comportamiento en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/cooler8/Gemma-4-yejintuning7
- Modelo base VIDraft/JGOS-31B-Think: https://huggingface.co/VIDraft/JGOS-31B-Think
- Modelo base FINAL-Bench/JGOS-31B-Citizen-R: https://huggingface.co/FINAL-Bench/JGOS-31B-Citizen-R
- Modelo base VIDraft/JGOS-31B-VID: https://huggingface.co/VIDraft/JGOS-31B-VID
- Modelo base google/gemma-4-31B-it: https://huggingface.co/google/gemma-4-31B-it
