# gilje/raon-1-mini-korean-creative-v21-mlx

## Resumen

Raon V21 es un adaptador LoRA experimental para generación de texto creativo en coreano, publicado por el usuario gilje sobre el modelo base KRAFTON/Raon-1-mini-preview-mlx. Se trata de un ajuste fino muy acotado: solo se entrena la capa de salida (`lm_head`) del modelo, manteniendo intactas las 25 capas del decodificador Hybrid MoE. El adaptador añade 8,40 millones de parámetros en float32 (33,6 MB) mediante un LoRA de rango 32, con el objetivo de mejorar la selección léxica y el ritmo de las frases en tareas de escritura creativa en coreano.

El modelo base es un Hybrid MoE de 28,8 mil millones de parámetros totales con 4,3 mil millones activos, compuesto por 25 capas (18 RDA y 7 Gated MLA), dimensión oculta de 2.560 y un vocabulario de 259.840 tokens. El adaptador se distribuye exclusivamente para Apple Silicon mediante la librería MLX, y su ejecución requiere un script propio (`generate.py`) porque el LoRA se aplica de forma no fusionada sobre una capa de salida cuantizada en MXFP8.

La relevancia de esta ficha es doble: por un lado, documenta una técnica poco habitual (fine-tuning únicamente de la cabeza de salida para controlar estilo sin degradar el razonamiento del modelo base); por otro, advierte de que se trata de un artefacto experimental con cero descargas, entrenado con solo 192 ejemplos sintéticos y sin benchmarks estándar publicados. No es un modelo listo para producción, sino una prueba de concepto reproducible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre `lm_head` de un transformer Hybrid MoE (25 capas: 18 RDA + 7 Gated MLA) |
| Parametros totales | 8.396.800 (solo el adaptador); modelo base: 28,8B |
| Parametros activos | 4,3B en el modelo base (MoE); no aplica al adaptador |
| Longitud de contexto | no disponible (no especificada en la model card) |
| Tipos de cuantizacion | Base en MXFP8 (`group_size=32`) para `lm_head`; adaptador en float32; ejecución no fusionada |
| Idiomas soportados | Coreano (ko) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`adapters.safetensors`, 33,6 MB); requiere el modelo base en formato MLX |

## Arquitectura y entrenamiento

El adaptador no modifica la arquitectura del modelo base. Raon-1-mini-preview-mlx es un transformer híbrido con 25 capas de decodificador que combina 18 capas RDA (atención lineal recurrente) y 7 capas Gated MLA (atención multi-cabeza latente con compuertas), con dimensión oculta de 2.560 y vocabulario de 259.840 tokens. Sobre esta base, el adaptador introduce un LoRA de rango 32 (`lora_a: [2560, 32]`, `lora_b: [32, 259840]`) con escala 8,0 y dropout 0,0, aplicado exclusivamente a la proyección `lm_head` (2.560 → 259.840), que está separada (untied) de la matriz de embeddings.

El entrenamiento se realizó con 192 ejemplos sintéticos de escritura creativa en coreano (prosa y roleplay), con 30 ejemplos reservados para validación. Solo se optimizaron los tokens de la respuesta final, excluyendo el razonamiento interno (etiquetas think). Hiperparámetros: learning rate 3e-5, batch de 64 tokens, 400 pasos, semilla 20261106. La innovación técnica destacable es la ejecución no fusionada: en lugar de fusionar y recuantizar el LoRA sobre la capa MXFP8, el script suma en tiempo de inferencia el resultado de la capa cuantizada con el residuo float32 del adaptador, evitando pérdida de precisión por recuantización. El adaptador permanece activo durante toda la generación, incluyendo la fase de razonamiento previa a la respuesta.

## Capacidades

- Generación de texto creativo en coreano: prosa, relato breve y roleplay con control de estilo y ritmo de frase.
- Cumplimiento de restricciones complejas de prompt: persona gramatical, tiempo verbal, número de párrafos, objetos obligatorios y prohibición de describir emociones de forma directa.
- Razonamiento previo a la respuesta mediante etiquetas think, con el adaptador activo también en esa fase.
- Generación de hasta 32.768 tokens combinando razonamiento y respuesta (límite configurable en el script de ejecución).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso más allá del modo think.
- Capacidad monolingüe: solo coreano; no se declara soporte multilingüe.
- Sin capacidades de visión ni audio.

## Casos de uso

- Generación de relato breve en coreano con restricciones formales: el adaptador permite fijar número de párrafos, tiempo verbal y objetos obligatorios en el prompt, y el modelo los respeta con mayor fiabilidad que el base (4/4 restricciones cumplidas frente a 2/4).
- Prototipado de escritura creativa asistida en Mac: con unos 18,4 GB de memoria pico en Apple Silicon, se puede ejecutar localmente sin GPU dedicada para experimentar con estilos narrativos.
- Roleplay y ficción interactiva en coreano: útil para generar diálogos de personajes con control de tono, aunque la calidad medida es modesta (2,40 sobre 5).
- Investigación sobre fine-tuning de la cabeza de salida: sirve como referencia reproducible para estudiar cuánto estilo se puede modificar entrenando solo `lm_head` sin tocar el decodificador.
- Evaluación comparativa de técnicas LoRA no fusionadas sobre capas cuantizadas: el repositorio incluye `RESEARCH.md` y `evaluation.json` con el registro experimental.
- Generación de borradores de contenido editorial en coreano para revisión humana posterior, dado el bajo coste de despliegue del adaptador (33,6 MB adicionales).
- Docencia y demostraciones de MLX en Apple Silicon: el script `generate.py` ilustra un pipeline completo de descarga, verificación SHA-256 e inferencia con adaptador.

## Benchmarks y rendimiento

Los únicos datos publicados son métricas internas del autor sobre 30 preguntas de validación (4.094 tokens), no benchmarks estándar:

| Metrica | Modelo base | V21 | Variacion |
|---|---:|---:|---|
| NLL en validacion (30 preguntas, 4.094 tokens) | 3,0910 | 3,0065 | −2,73% |
| Calidad de prosa (escala 1-5) | 2,40 | 2,70 | +0,30 |
| Calidad de roleplay (escala 1-5) | 2,30 | 2,40 | +0,10 |
| Puntuacion media de calidad | 2,35 | 2,55 | +0,20 |
| Restricciones obligatorias cumplidas | 2/4 | 4/4 | +2 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: aproximadamente 18,4 GB de pico en inferencia, según el autor (incluye modelo base de unos 17,6 GB más el adaptador y overhead).
- Plataforma: exclusivamente Apple Silicon con MLX 0.32.4 y MLX-LM 0.32.2 sobre Python 3.12. No hay soporte documentado para CUDA, ROCm ni CPU x86.
- GPU recomendadas: no aplica en el sentido habitual; se requiere un Mac con memoria unificada suficiente (orientativamente 24 GB o más para margen de seguridad).
- No cabe en GPUs de consumo tipo RTX 4090 mediante este repositorio, al no existir pesos en GGUF ni compatibilidad con llama.cpp u Ollama.
- Opciones de despliegue: únicamente el script `generate.py` incluido en el repositorio; no se documenta compatibilidad con vLLM, TGI ni servidores OpenAI-compatible.
- Latencia y throughput: no disponibles en la información proporcionada.
- Configuración de generación por defecto: seed 42, temperature 1,0, top_p 0,95, top_k 20, repetition_penalty 1,0, presence_penalty 1,5, thinking activado, max_tokens 32.768.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gilje/raon-1-mini-korean-creative-v21-mlx | 8,4M (adaptador) sobre 28,8B (4,3B activos) | no disponible | LoRA de `lm_head` para creatividad en coreano | Apache 2.0 | Solo MLX, Apple Silicon |
| KRAFTON/Raon-1-mini-preview-mlx (base) | 28,8B (4,3B activos) | no disponible | Hybrid MoE generalista en coreano | Apache 2.0 | MLX |
| Otros adaptadores LoRA creativos en coreano | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre alternativas comparables de la misma categoría (adaptadores LoRA creativos en coreano sobre modelos MoE) en la búsqueda realizada.

## Limitaciones y advertencias

- Artefacto experimental con 0 descargas y 0 likes en el momento de la ficha; no hay validación externa de su calidad.
- Entrenado con solo 192 ejemplos sintéticos, lo que limita la generalización a estilos y géneros no cubiertos.
- Calidad absoluta modesta: 2,55 sobre 5 en la evaluación interna del autor, insuficiente para publicación sin revisión humana.
- Tendencia documentada a repetir ciertos objetos (papel de vaso, cinta métrica) y a descripciones de acciones poco naturales.
- Riesgo de alucinación no cuantificado; el ajuste solo toca la cabeza de salida, por lo que los errores factuales del modelo base persisten.
- Monolingüe en coreano; no apto para castellano ni otros idiomas.
- Longitud de contexto del modelo base no especificada en la información disponible.
- Dependencia estricta de Apple Silicon y MLX; no hay pesos GGUF, safetensors estándar para transformers ni compatibilidad con vLLM.
- La licencia Apache 2.0 permite uso comercial, pero debe conservarse el aviso de atribución (NOTICE) y verificar la licencia del modelo base.
- El script de ejecución descarga automáticamente unos 17,6 GB del modelo base en el primer uso, lo que condiciona el despliegue en entornos con ancho de banda limitado.
- No se documenta soporte de tool calling, agentes ni integración en pipelines de producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/gilje/raon-1-mini-korean-creative-v21-mlx
- Modelo base: https://huggingface.co/KRAFTON/Raon-1-mini-preview-mlx
- Ejemplos comparativos (EXAMPLES.md): https://huggingface.co/gilje/raon-1-mini-korean-creative-v21-mlx/blob/main/EXAMPLES.md
- Registro de investigación (RESEARCH.md): https://huggingface.co/gilje/raon-1-mini-korean-creative-v21-mlx/blob/main/RESEARCH.md
- Datos de evaluación (evaluation.json): https://huggingface.co/gilje/raon-1-mini-korean-creative-v21-mlx/blob/main/evaluation.json
- Licencia: https://huggingface.co/gilje/raon-1-mini-korean-creative-v21-mlx/blob/main/LICENSE
- Aviso de atribución: https://huggingface.co/gilje/raon-1-mini-korean-creative-v21-mlx/blob/main/NOTICE
