# kittyhy/PhyRubric-Judge

## Resumen

PhyRubric-Judge es un adaptador LoRA de evaluación de vídeo generado, construido sobre el modelo multimodal Qwen/Qwen3-VL-8B-Instruct. Lo desarrolla el usuario kittyhy (repositorio asociado: chenyil6/phyRubric) como componente central del trabajo PhyRubric, un protocolo de evaluación diagnóstica del sentido común físico en generación texto-a-vídeo. El modelo resuelve un problema concreto: puntuar automáticamente si un clip generado respeta la física cotidiana y si se ajusta al texto que lo originó, sin que el evaluador reciba la rúbrica explícita.

El adaptador recibe el caption original y 16 fotogramas muestreados uniformemente del vídeo, y devuelve un objeto JSON con cuatro campos: `sa_score` (adherencia semántica, 1-5), `pc_assessable` (si el evento físico central aparece en el clip), `pc_score` (sentido común físico, 1-5) y `reason` (explicación con marcas de tiempo). Se entrenó sobre PhyRubric-Train, un conjunto de 3.788 clips procedentes de cuatro generadores de vídeo, etiquetados con el protocolo de rúbrica PhyRubric.

Su relevancia actual radica en que aborda la evaluación de vídeo generado desde una perspectiva física y explicable, un área donde las métricas automáticas tradicionales (FVD, CLIPScore) no capturan violaciones de física cotidiana. Al ser un adaptador LoRA sobre un modelo de 8B parámetros, su huella es reducida (0,2 GB en el repositorio) y puede desplegarse sobre el modelo base ya existente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (r = 16, alpha = 32) sobre transformer multimodal Qwen3-VL-8B-Instruct; capas lineales del modelo de lenguaje |
| Parametros totales | No disponible (el adaptador LoRA es un subconjunto; el modelo base tiene 8B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Qwen3-VL-8B-Instruct; no especificada en la información) |
| Tipos de cuantizacion | No disponible (entrenado en bf16; el adaptador se distribuye en safetensors) |
| Idiomas soportados | No disponibles (heredados del modelo base; no especificados) |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

PhyRubric-Judge no es un modelo completo, sino un adaptador LoRA de rango 16 y alpha 32 aplicado sobre las capas lineales del modelo de lenguaje de Qwen3-VL-8B-Instruct, un transformer multimodal que procesa texto e imágenes (fotogramas de vídeo). El adaptador se entrenó con ms-swift 4.5 durante 2 épocas, con tasa de aprendizaje 1e-4 y precisión bf16. La entrada de vídeo se muestrea a 16 fotogramas como máximo, con resolución máxima de 448x448 píxeles y FPS de 24, replicando el mismo esquema de muestreo en inferencia.

El conjunto de entrenamiento, PhyRubric-Train, consta de 3.788 clips generados por cuatro generadores de vídeo distintos y etiquetados según el protocolo de rúbrica PhyRubric. El diseño clave es que el juez nunca ve la rúbrica explícita: aprende a producir puntuaciones y justificaciones a partir de ejemplos etiquetados, lo que le obliga a internalizar los criterios de evaluación física y semántica. La salida estructurada en JSON con marcas de tiempo en el campo `reason` aporta trazabilidad diagnóstica, más allá de una puntuación agregada.

## Capacidades

- Evaluación de adherencia semántica de vídeo generado: compara el caption de origen con 16 fotogramas y asigna `sa_score` de 1 a 5.
- Evaluación de sentido común físico: detecta violaciones de física cotidiana y asigna `pc_score` de 1 a 5.
- Determinación de evaluabilidad: el campo `pc_assessable` indica si el evento físico central del caption aparece realmente en el clip, evitando puntuar física sobre escenas irrelevantes.
- Justificación con marcas de tiempo: el campo `reason` explica la puntuación con referencias temporales dentro del clip.
- Salida estructurada en JSON, adecuada para pipelines automáticos de evaluación.
- Procesamiento multimodal texto + vídeo (fotogramas) mediante el modelo base Qwen3-VL-8B-Instruct.
- No se documentan capacidades de tool calling, agentes, audio ni modo de razonamiento explícito en la información disponible.

## Casos de uso

- Evaluación automática de generadores texto-a-vídeo: integrar el juez en un pipeline que, para cada clip producido por un generador, calcule `sa_score` y `pc_score` y agregue métricas por modelo o por prompt, sustituyendo revisiones humanas costosas.
- Control de calidad en producción de vídeo generativo: filtrar clips que violan la física cotidiana (objetos que flotan, líquidos que no se derraman, colisiones imposibles) antes de publicarlos, usando `pc_assessable` para descartar casos no evaluables.
- Diagnóstico de fallos por categoría física: agrupar las justificaciones con marcas de tiempo para identificar qué tipos de violación física comete cada generador y orientar mejoras del modelo de generación.
- Investigación en evaluación de vídeo: usar el juez como baseline reproducible en experimentos de evaluación de sentido común físico, dado que el protocolo, los datos y los scripts están publicados.
- Auditoría de datasets de vídeo generado: puntuar clips existentes para construir subconjuntos filtrados por calidad física y semántica antes de reutilizarlos en entrenamiento.
- Comparación de prompts de generación: mantener el generador fijo y variar el caption para medir cómo cambia la adherencia semántica y la plausibilidad física, aislando el efecto del texto de entrada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona que `scripts/infer.sh` puntúa PhyRubric-Bench e imprime las métricas, pero no se incluyen los valores numéricos en la información proporcionada.

## Requisitos de hardware

- El adaptador LoRA ocupa 0,2 GB; requiere cargar además el modelo base Qwen3-VL-8B-Instruct, por lo que la VRAM real la determina el modelo base.
- VRAM estimada para el modelo base en bf16: aproximadamente 16 GB solo para pesos, más memoria para activaciones y procesamiento de 16 fotogramas a 448x448; en la práctica se recomienda al menos 24 GB.
- GPU recomendadas: A100, H100 o L40S para evaluación por lotes; una RTX 4090 (24 GB) puede ser suficiente para inferencia en bf16 con lotes pequeños.
- Cuantización del modelo base (por ejemplo, 4 u 8 bits) reduciría los requisitos, pero no se documenta en la información disponible.
- Despliegue: el autor usa ms-swift 4.5 para cargar el modelo base con el adaptador; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de evaluación de vídeo con sentido común físico ni datos de rendimiento que permitan una comparación rigurosa.

## Limitaciones y advertencias

- Licencia no especificada: no se puede confirmar si el uso comercial está permitido; conviene verificar la licencia del modelo base Qwen3-VL-8B-Instruct y del adaptador antes de usarlo en producción.
- El juez hereda los sesgos y limitaciones del modelo base Qwen3-VL-8B-Instruct, incluyendo posibles sesgos culturales en la interpretación de qué constituye física cotidiana.
- Riesgo de alucinación en el campo `reason`: las justificaciones con marcas de tiempo pueden no corresponder exactamente a lo que ocurre en el clip.
- Dependencia del muestreo de fotogramas: solo ve 16 fotogramas a 448x448, por lo que eventos físicos breves o de detalle fino pueden pasar desapercibidos.
- Entrenado exclusivamente sobre clips de cuatro generadores de vídeo; puede generalizar mal a generadores con estilos visuales muy distintos.
- Idiomas soportados no documentados; el rendimiento en captions en idiomas distintos del inglés no está garantizado.
- `pc_assessable` puede marcar como no evaluables clips donde el evento físico sí aparece pero es difícil de detectar con el muestreo fijo.
- El adaptador no es un modelo autónomo: requiere el modelo base y el pipeline de ms-swift para funcionar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kittyhy/PhyRubric-Judge
- Paper (arXiv): https://arxiv.org/abs/2611.13576
- Repositorio de código, datos y scripts de evaluación: https://github.com/chenyil6/phyRubric
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
