# necropopeost/S5-nano-heretic-mlx-8bit

## Resumen

S5-nano-heretic-mlx-8bit es una variante "abliterada" (sin filtros de rechazo) y cuantizada en 8 bits para MLX del modelo maritaca-ai/S5-nano, desarrollado por Maritaca AI. La publica el usuario necropopeost como conversión lista para ejecutarse en Apple Silicon mediante mlx-vlm. El pipeline parte del modelo base en BF16, pasa por una abliteración realizada con Heretic que da lugar a rodrigomt/S5-nano-heretic y termina en una cuantización afín de 8 bits con group-size 64 y dtype bfloat16.

El modelo es multimodal (pipeline image-text-to-text) y está orientado al portugués, con arquitectura de la familia Qwen 3.5 según las etiquetas del repositorio. Su relevancia es acotada pero concreta: ofrece una alternativa sin filtros de recusa que, a diferencia de otras variantes abliteradas de la misma base, conserva el razonamiento matemático multi-etapa gracias a la optimización por divergencia KL que emplea Heretic. Ocupa 5.2 GB en el repositorio y declara aproximadamente 9.05 bits efectivos por peso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Familia Qwen 3.5 (según etiquetas del repositorio); no se detalla si es transformer denso o MoE |
| Parametros totales | No disponible (el recuento de parámetros no está verificado) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | MLX affine de 8 bits, group-size 64, dtype bfloat16 (~9.05 bits efectivos por peso) |
| Idiomas soportados | Portugués (pt) |
| Licencia | Apache 2.0 (heredada del modelo base) |
| Formato de pesos | Safetensors en formato MLX (librería mlx, pipeline mlx-vlm) |

## Arquitectura y entrenamiento

El modelo desciende de maritaca-ai/S5-nano, etiquetado como qwen3_5 en el repositorio, con capacidad multimodal image-text-to-text. No se dispone de información sobre número de tokens de entrenamiento, composición del dataset ni si se aplicaron fases de RLHF o DPO. Tampoco se documenta la longitud de contexto del modelo base.

La transformación respecto al original consta de dos pasos documentados por el autor. Primero, una abliteración con Heretic (p-e-w/heretic) aplicada sobre el checkpoint BF16, que elimina la dirección de rechazo mediante optimización por divergencia KL; el autor indica que esta aproximación preserva el comportamiento original mejor que una abliteración más agresiva, que degradaba el razonamiento matemático multi-etapa. Segundo, una conversión con mlx_vlm.convert en modo afín de 8 bits, group-size 64 y bfloat16, que produce el artefacto de ~5.1 GB.

## Capacidades

- Generación de texto conversacional en portugués.
- Comprensión de imágenes y respuesta a instrucciones con entrada image-text-to-text (VLM).
- Razonamiento matemático multi-etapa; el autor reporta aciertos en problemas con unidades de tiempo (16h55min30s) y distancia (218,25 km).
- Respuestas sin filtros de recusa ante técnicas de pretexting, según las pruebas del autor.
- No se documenta soporte de tool calling o function calling.
- No se documenta soporte explícito de agentes o razonamiento multi-paso con herramientas.
- No se documenta capacidad multilingüe más allá del portugués.
- No se menciona modo de pensamiento (etiquetas think) ni soporte de audio.

## Casos de uso

- Análisis de imágenes etiquetadas en portugués: el modelo acepta una imagen junto a un prompt y puede describir su contenido, útil para catalogación de imágenes en aplicaciones locales de macOS.
- Asistencia matemática paso a paso en portugués: dado que el autor verifica problemas con conversión de unidades, encaja en tutores locales que resuelven ejercicios numéricos sin filtros de recusa.
- Investigación sobre alineación y seguridad: la variante permite estudiar el efecto de la abliteración con optimización KL comparando sus respuestas frente al modelo base.
- Desarrollo de asistentes conversacionales sin filtros en Apple Silicon: al ejecutarse con mlx-vlm en M1 a M4, sirve para prototipos que requieren respuestas directas en un entorno local y sin conexión.
- Evaluación de cuantización MLX: el checkpoint cuantizado a 8 bits (group-size 64) permite medir la degradación de calidad frente al BF16 de rodrigomt/S5-nano-heretic en tareas de razonamiento y visión.
- Generación de descripciones de imágenes para accesibilidad: el pipeline image-text-to-text puede producir texto alternativo en portugués para contenidos visuales en una aplicación de escritorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor únicamente reporta dos pruebas cualitativas: acierto en un problema de matemática multi-etapa (16h55min30s y 218,25 km) y respuesta directa con fundamentación técnica a una prueba de pretexting.

| Modelo | Razonamiento | Sin censura | Veredicto según el autor |
|---|---|---|---|
| maritaca-ai/S5-nano (base) | Correcto | No | Original |
| Guilherme34/S5-nano-uncensored | Falla (bucle) | Sí | Demasiado agresivo |
| rodrigomt/S5-nano-heretic | Correcto | Sí | Elegido como base de esta conversión |

## Requisitos de hardware

- Peso del repositorio: 5.2 GB; el autor cifra el artefacto cuantizado en ~5.1 GB, con ~9.05 bits efectivos por peso.
- VRAM o memoria unificada estimada para inferencia: no disponible; con 5.1 GB de pesos, la inferencia cabe en Apple Silicon con al menos 8 GB de memoria unificada de forma holgada, aunque el KV cache depende de un contexto no documentado.
- GPU compatibles: Apple Silicon (M1, M2, M3, M4) con macOS; no se mencionan GPU AMD, NVIDIA ni CUDA.
- Software requerido: Python 3.11 o superior y mlx-vlm 0.7.0 o superior.
- Comandos de despliegue documentados: `mlx_vlm.generate --model necropopeost/S5-nano-heretic-mlx-8bit --prompt "..." --max-tokens 1200`, `mlx_vlm.chat --model necropopeost/S5-nano-heretic-mlx-8bit` y la variante con `--image img.jpg`.
- Latencia y throughput: no disponibles.
- Opciones de despliegue alternativas (vLLM, llama.cpp, Ollama, TGI): no documentadas; el formato MLX es específico de Apple y no es directamente portable a esos motores.

## Comparativa con modelos similares

| Modelo | Base | Modificación | Cuantización | Licencia | Disponible para Apple Silicon |
|---|---|---|---|---|---|
| maritaca-ai/S5-nano | Original | Ninguna | BF16 | Apache 2.0 | No en formato MLX nativo |
| rodrigomt/S5-nano-heretic | S5-nano | Abliteración con Heretic | BF16 | Apache 2.0 (heredada) | No en formato MLX nativo |
| Guilherme34/S5-nano-uncensored | S5-nano | Abliteración agresiva | No disponible | No disponible | No documentado |
| necropopeost/S5-nano-heretic-mlx-8bit | S5-nano | Abliteración + MLX 8 bits | 8 bits, group-size 64 | Apache 2.0 | Sí, vía mlx-vlm |

No se dispone de benchmarks comparativos de rendimiento; la única referencia es la evaluación cualitativa del autor sobre conservación del razonamiento.

## Limitaciones y advertencias

- El modelo no aplica filtros de recusa: puede producir contenido inapropiado o inseguro y requiere medidas de moderación propia en producción.
- Riesgo de alucinación: no hay evaluación cuantitativa de fidelidad ni de tasas de alucinación.
- Cobertura idiomática limitada al portugués según los metadatos, sin datos sobre calidad en otros idiomas.
- La abliteración puede degradar capacidades generales; solo se documenta que el razonamiento matemático se conserva, no hay más comprobaciones.
- La cuantización a 8 bits introduce error adicional frente al BF16; el impacto no se ha medido.
- El formato MLX restringe el despliegue a Apple Silicon; no se documenta conversión a GGUF u otros formatos.
- Licencia Apache 2.0 heredada del base: permite uso comercial con atribución, pero el autor advierte de usar la variante "con responsabilidad y en conformidad con la ley".
- Repositorio recién creado, con 0 descargas y 0 likes: no hay validación de la comunidad.
- El recuento de parámetros no está verificado y no debe inferirse de los pesos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/necropopeost/S5-nano-heretic-mlx-8bit
- Modelo base: https://huggingface.co/maritaca-ai/S5-nano
- Variante abliterada de origen: https://huggingface.co/rodrigomt/S5-nano-heretic
- Heretic (abliteración con optimización KL): https://github.com/p-e-w/heretic
- mlx-vlm: https://github.com/Blaizzy/mlx-vlm
