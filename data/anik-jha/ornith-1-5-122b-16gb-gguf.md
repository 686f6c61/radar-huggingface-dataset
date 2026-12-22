# anik-jha/Ornith-1.5-122B-16GB-GGUF

## Resumen

Ornith-1.5-122B-16GB-GGUF es una versión podada y cuantizada del modelo Ornith-1.5-122B de ornith-ai, publicada por el usuario anik-jha bajo licencia MIT. El objetivo del repo es ejecutar un modelo de mezcla de expertos (MoE) de 122.000 millones de parámetros en una GPU de 16 GB, algo inviable con las cuantizaciones estándar: la variante UD-IQ1_M más pequeña de unsloth ocupa 37,6 GB. La solución combina una poda de expertos enrutados mediante la puntuación REAP (se conservan 64 de 256 expertos por capa y se restauran y reentrenan dos más, quedando 66), una cuantización UD-IQ2_XXS y un adaptador LoRA de recuperación que corrige las capas podadas.

El conjunto pesa 11,9 GB (modelo) más 1,2 GB (adaptador) y consume 13,6 GB de VRAM con contexto de 32K y caché KV de 8 bits, o 15,1 GB con contexto de 128K. La arquitectura subyacente es Qwen3.5-MoE, según las etiquetas del repo y la mención a soporte `qwen35moe` en llama.cpp. Está orientado a generación de código y razonamiento, y su relevancia actual radica en demostrar que la poda agresiva de expertos combinada con adaptadores de recuperación permite llevar modelos MoE de gran tamaño a hardware de consumo, a costa de cierta pérdida de precisión y de velocidad.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen3.5-MoE, según etiquetas y soporte `qwen35moe` en llama.cpp) |
| Parámetros totales | 122B (modelo base); número de parámetros tras la poda no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | 32K en configuración medida; soporta hasta 128K (15,1 GB de VRAM con caché KV de 8 bits) |
| Tipos de cuantización | UD-IQ2_XXS (GGUF), con caché KV q8_0 o 16 bits |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp) + adaptador LoRA en GGUF |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos de 122B parámetros. Sobre él se aplica una poda REAP que retiene el 25 % de los expertos enrutados de cada capa (64 de 256) según su puntuación REAP, y posteriormente restaura y reentrena dos expertos adicionales por capa, resultando en 66 expertos por capa. El adaptador de recuperación es un LoRA de bajo rango que aplica correcciones a los 64 expertos conservados en cada capa; los dos expertos restaurados se entrenaron junto con el adaptador, por lo que el GGUF sin adaptador no fue evaluado.

La cuantización parte de la variante UD-IQ2_XXS de unsloth (39,1 GB) y se poda hasta 11,9 GB. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. La innovación técnica destacable es el método de recuperación: adaptador LoRA cargado con `--lora-scaled` en llama.cpp (sin fusionar en los pesos cuantizados), dos flags de muestreo (`--presence-penalty 1.5 --repeat-last-n 20480`) y un cliente de parada y reintento (`redraw.py`) que detiene la generación cuando el texto repite un bloque seis veces seguidas y vuelve a muestrear con otra semilla hasta tres veces.

## Capacidades

- Generación de texto y razonamiento en modo thinking (etiquetas think), según los benchmarks con "reasoning on".
- Generación de código: HumanEval+ y MBPP+ evaluados; LiveCodeBench en dificultad fácil y media.
- Soporte conversacional (tag `conversational`, pipeline `text-generation`).
- Compatible con endpoints (tag `endpoints_compatible`).
- Capacidades multilingües: no disponible.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente; el modo thinking sugiere razonamiento interno.
- Visión y audio: no disponible.

## Casos de uso

- Asistente de código en una GPU de consumo: con 13,6 GB de VRAM a 32K de contexto, puede ejecutarse en tarjetas de 16 GB (RTX 4080, RTX 4090, RTX 5070 Ti) para autocompletado, explicación y refactorización de código en local, sin depender de la nube.
- Generación de funciones y tests unitarios: los resultados de HumanEval+ (0,884 con redraw) y MBPP+ (0,712 con redraw) lo hacen adecuado para generar funciones Python y casos de prueba en pipelines de desarrollo, aceptando la tasa de reintento por bucles.
- Evaluación de modelos podados en investigación: el repo incluye `selections/ornith-reap25-plus2.json` con los expertos conservados y restaurados por capa, lo que permite reproducir el experimento de poda REAP y comparar recetas de recuperación.
- Despliegue en entornos con VRAM limitada: para prototipos o demos donde no hay acceso a A100/H100, ofrece un MoE de 122B en 16 GB, útil en estaciones de trabajo con una sola GPU consumer.
- Servidor multiusuario con llama-server: el autor midió 32 slots paralelos en LiveCodeBench (16.655 s de tiempo de pared), lo que indica viabilidad para servir peticiones concurrentes en un servidor con una GPU de 16 GB, aunque con latencia mayor que la poda sin adaptador.
- Razonamiento con contexto largo: con 128K de contexto y 15,1 GB de VRAM, puede usarse para analizar repositorios o documentos extensos en una sola pasada, siempre que se acepte el coste de la cuantización de 2 bits.

## Benchmarks y rendimiento

| Benchmark | Referencia: Ornith UD-Q4_K_XL (74,2 GB) | Este repo (11,9 GB + 1,2 GB adaptador) |
|---|---|---|
| HumanEval+ (fracción resuelta, reasoning on) | 0,945 (un intento) | 0,884 con redraw; 0,860 en el primer intento |
| MBPP+ (fracción resuelta, reasoning on) | 0,810 (un intento) | 0,712 con redraw; 0,693 en el primer intento |
| LiveCodeBench (130 problemas, easy y medium) | no evaluado | 116 de 130 con redraw; 100 en el primer intento |

Detalles adicionales de LiveCodeBench: la poda simple del 25 % sin adaptador resolvió 104 de 130 con redraw y 89 en el primer intento; la ganancia del adaptador es de +9,2 puntos (IC 95 % +3,1 a +15,4; McNemar p = 0,0075). Por dificultad: easy 62 de 63, medium 54 de 67 (poda simple: 60 de 63 y 44 de 67). En MBPP+, el adaptador obtiene 269 de 378 frente a 276 de la poda simple (−1,9 puntos, IC 95 % −5,6 a +1,6; McNemar p = 0,382, no significativo). En HumanEval+, 145 frente a 144 de 164. El autor advierte que la comparación con la referencia no se midió igual: la referencia usó un intento por problema y sin flags de penalización, mientras que este build usó la receta completa (adaptador, flags y redraw).

## Requisitos de hardware

- VRAM estimada: 13,6 GB con contexto de 32K y caché KV de 8 bits; 13,9 GB con caché KV de 16 bits a 32K; 15,1 GB con contexto de 128K y caché KV de 8 bits (medido al arrancar el servidor).
- GPU recomendadas: cualquier GPU con 16 GB o más de VRAM, como RTX 4080, RTX 4090, RTX 5070 Ti o RTX 5080; también A100/H100 si se dispone de ellas, aunque el modelo está optimizado para 16 GB.
- Cabe en GPU consumer de 16 GB; no cabe en tarjetas de 8 o 12 GB.
- Opciones de despliegue: llama.cpp con soporte `qwen35moe` (evaluado en el commit `36cbf415` más un parche local menor) mediante `llama-server`; el adaptador se carga con `--lora-scaled`; se requiere `redraw.py` o implementar la misma regla de parada en el cliente. No se mencionan vLLM, Ollama ni TGI para este build.
- Latencia y throughput: no se midió la velocidad de un solo usuario. En la prueba de LiveCodeBench con 32 slots paralelos, el adaptador tardó 1,7 veces más que la poda simple (16.655 s frente a 9.815 s) para 1,12 veces más tokens, porque el LoRA se calcula en tiempo de ejecución en lugar de fusionarse.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ornith-1.5-122B UD-Q4_K_XL (unsloth) | 122B (MoE) | no disponible | HumanEval+ 0,945; MBPP+ 0,810 | MIT (modelo base) | GGUF de 74,2 GB; requiere ~72 GB de VRAM |
| Ornith-1.5-122B UD-IQ1_M (unsloth) | 122B (MoE) | no disponible | no disponible | MIT | GGUF de 37,6 GB |
| Este repo (REAP25 + adaptador) | 122B podado a 66 expertos/capa | 32K–128K | HumanEval+ 0,884; MBPP+ 0,712; LCB 116/130 | MIT | GGUF de 11,9 GB + adaptador de 1,2 GB |

La comparativa se limita a variantes del mismo modelo base, ya que la información proporcionada no incluye otros modelos de la misma categoría.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible.
- Riesgo de alucinación: no disponible; el modo thinking y la cuantización agresiva pueden aumentar el riesgo, pero no hay datos.
- Bucles de repetición: 22 de 130 primeros intentos en LiveCodeBench se detuvieron por repetición (31 en la poda simple); tras tres intentos, 4 problemas siguieron en bucle y 2 alcanzaron el límite de tokens. El cliente de redraw es parte de la receta y no opcional.
- El adaptador es obligatorio: los dos expertos restaurados por capa se entrenaron con él y el GGUF sin adaptador no fue evaluado.
- Las flags `--presence-penalty 1.5 --repeat-last-n 20480` forman parte de todas las puntuaciones publicadas; omitirlas invalida las cifras.
- Pérdida de precisión: la comparación con la referencia incluye tanto la poda como el paso de 4 bits a 2 bits; HumanEval+ baja de 0,945 a 0,884 y MBPP+ de 0,810 a 0,712.
- Rendimiento: el adaptador sin fusionar hace la inferencia 1,7 veces más lenta que la poda simple en la prueba con 32 slots; la velocidad de un solo usuario no se midió.
- Diferencia no significativa en MBPP+: el adaptador rinde ligeramente peor que la poda simple (269 frente a 276 de 378), aunque la diferencia no es estadísticamente significativa.
- Requiere una versión de llama.cpp con soporte `qwen35moe` y, según el autor, un parche local menor para devolver salidas malformadas como texto plano en lugar de error HTTP (no se activó en las pruebas publicadas).
- Idiomas soportados: no disponible; no se garantiza cobertura multilingüe.
- Licencia MIT: permite uso comercial, pero el modelo base es de ornith-ai y conviene verificar sus términos si se redistribuye.
- La información del repo no incluye datos sobre sesgos, alucinación ni evaluación en tareas fuera de código.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/anik-jha/Ornith-1.5-122B-16GB-GGUF
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-122B
- Paper REAP (referencia arxiv:2607.16721): https://arxiv.org/abs/2607.16721
- Paper adicional (referencia arxiv:2611.20419): https://arxiv.org/abs/2611.20419
- llama.cpp (commit de referencia `36cbf415`): https://github.com/ggml-org/llama.cpp
