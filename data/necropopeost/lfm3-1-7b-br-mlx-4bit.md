# necropopeost/LFM3-1.7B-BR-mlx-4bit

## Resumen
LFM3-1.7B-BR-mlx-4bit es una conversión cuantizada a 4 bits en formato MLX del modelo fabriciocarraro/LFM3-1.7B-BR, un fine-tune en portugués de Brasil del LFM3-1.7B original de LiquidAI. El fin de esta versión es ejecutar el modelo en local sobre Apple Silicon (Mac y iPhone) mediante MLX y mlx-vlm, reduciendo el peso a 973 MB con 4,5 bits por parámetro. El autor del empaquetado y subida es necropopeost.

El problema que resuelve es el de llevar un modelo de 1.7B especializado en portugués brasileño a hardware de Apple en un repo apto para `mlx-vlm`. La cuantización usa group size 64 y `-q-bits 4` con `mlx-vlm 0.8.6`, lo que deja el repo en 1 GB. La relevancia hoy es limitada: se trata de una demo de cuantización sin benchmark, sin descargas aún y con el modelo base heredado de la licencia LFM Open License v1.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 1.7B (según nombre del modelo; no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit MLX, group size 64 (4.503 bits/weight) |
| Idiomas soportados | pt (portugués brasileño) |
| Licencia | LFM Open License v1.0 (other) |
| Formato de pesos | safetensors (MLX, custom_code) |

## Arquitectura y entrenamiento
La información disponible no detalla la arquitectura del modelo base: solo se indica que proviene de LiquidAI/LFM3-1.7B, del que es un fine-tune cuantizado. La model card de este repo no documenta dataset, tokens de entrenamiento ni metodología de alineación.

La única innovación técnica moderna aquí es la cuantización a 4 bits realizada con la herramienta `mlx_vlm.convert` de `mlx-vlm 0.8.6`, con `-q-bits 4` y `--q-group-size 64`, obteniendo 4.503 bits por peso. Es una conversión directa del checkpoint del modelo base a formato MLX.

## Capacidades
- Generación de texto en portugués brasileño.
- Razonamiento lógico y matemáticas según pruebas del autor.
- Generación de código y salida en JSON.
- Conocimiento general y seguimiento de instrucciones con restricciones.
- La conversión usa `mlx-vlm`, por lo que está intentada para ser cargada como modelo multimodal en MLX, aunque no se detalla si conserva capacidades de visión.
- No se documenta tool calling ni uso como agente.

## Casos de uso
- Ejecución local en Mac Apple Silicon: el modelo puede inferirse íntegramente offline con `mlx-vlm`, aprovechando los 973 MB de pesos cuantizados.
- Apps iOS y iPhone: el tamaño reducido permite integrar el modelo en aplicaciones nativas de Apple que usen MLX.
- Prototipos de asistentes en portugués brasileño: útil para pruebas de chat conversacional en PT-BR sin depender de la nube.
- Generación de JSON y salidas estructuradas: validado en una de las pruebas internas del autor para formatear respuestas.
- Tareas de razonamiento sencillo y matemáticas: usado en los tests del autor como caso de evaluación.
- Generación de código en entornos de desarrollo locales: permite completar o explicar fragmentos sin salida a servicios externos.
- Filtrado y clasificación de texto en portugués: aplicable a pipelines offline de procesamiento de contenido en PT-BR.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. El autor menciona una batería de 6 prompts en PT-BR (razonamiento lógico, matemática, código, JSON, conocimiento general e instrucción con restricción) con respuestas coherentes, pero sin métricas ni comparativa.

## Requisitos de hardware
- Peso del repo: 1,0 GB; tamaño de los pesos indicado: ~973 MB.
- Pensado para Apple Silicon: Mac (serie M) y iPhone mediante MLX.
- VRAM/RAM estimada para inferencia: no disponible de forma oficial; por el tamaño cabría en una GPU consumer de 4 GB o superior, pero el formato MLX no se ejecuta en GPUs AMD/NVIDIA.
- Opciones de despliegue: `mlx-vlm` (librería declarada). No compatible directamente con vLLM, llama.cpp, Ollama o TGI por el formato MLX.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Rendimiento |
|---|---|---|---|---|---|
| necropopeost/LFM3-1.7B-BR-mlx-4bit | 1.7B | no disponible | MLX 4-bit | LFM Open License v1.0 | no disponible |
| fabriciocarraro/LFM3-1.7B-BR | 1.7B | no disponible | safetensors completo | LFM Open License v1.0 | no disponible |
| LiquidAI/LFM3-1.7B | 1.7B | no disponible | safetensors | LFM Open License v1.0 | no disponible |
| Qwen2.5-1.5B (portugués genérico) | 1.5B | no disponible | safetensors/GGUF | Apache 2.0 | no disponible |

## Limitaciones y advertencias
- No hay benchmarks ni validación fuera de los 6 prompts mencionados por el autor.
- Modelo recién creado, sin descargas ni likes; el mantenimiento y soporte no está garantizado.
- La cuantización a 4 bits introduce pérdida de precisión no evaluada.
- Solo portugués brasileño documentado; no se garantiza buen comportamiento en otros idiomas.
- Licencia LFM Open License v1.0: es obligatorio revisar sus restricciones comerciales antes de usar el modelo en productos.
- Requiere macOS/Apple Silicon; no usable en GPUs NVIDIA, AMD o entornos Linux convencionales.
- Riesgo de alucinación no analizado; al ser un fine-tune de 1.7B, la fiabilidad en tareas críticas no está documentada.

## Enlaces
- https://huggingface.co/necropopeost/LFM3-1.7B-BR-mlx-4bit
- https://huggingface.co/fabriciocarraro/LFM3-1.7B-BR
- https://huggingface.co/LiquidAI/LFM3-1.7B
- https://github.com/ml-explore/mlx
