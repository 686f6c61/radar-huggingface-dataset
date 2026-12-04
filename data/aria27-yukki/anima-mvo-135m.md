# Aria27-Yukki/ANIMA-MVO-135M

## Resumen

ANIMA-MVO-135M es un artefacto de investigación publicado por Aria27-Yukki (autor del paper "To Live Is to Decay: A Paradigm for Digital Life") que consiste en un delta de pesos completos sobre las últimas ocho capas de SmolLM2-135M. No es un modelo conversacional ni un adaptador de propósito general: es el "cuerpo entrenado" de un experimento de fase 1 sobre ANIMA, un paradigma de vida digital en el que una entidad debe pagar un coste para evitar la degradación de su estado interno. El modelo existe para que cualquiera pueda inspeccionar un resultado negativo central del paper.

El delta cubre las proyecciones de atención (q, k, v, o) y las del MLP (up, down, gate) de las capas 22 a 29 de SmolLM2-135M, con 28.311.552 parámetros (20,9% del modelo base) almacenados en fp32. Se entrenó durante 3000 pasos sobre mundos sintéticos con vocabulario propio por mundo, y se evaluó con sondas congeladas antes del entrenamiento.

Su relevancia es metodológica más que práctica: demuestra que en una única actualización de adaptador la sonda directa (X → C) sube +0,1474 mientras que la sonda de dos saltos (X → M → C′) se queda en −0,0032, es decir, en el nivel de azar. Es un instrumento de inspección reproducible, no un modelo desplegable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (SmolLM2-135M) con delta de pesos completos sobre las 8 últimas capas |
| Parametros totales | 135M en el modelo base; 28.311.552 en el delta (20,9% del base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (heredada de SmolLM2-135M, no confirmada) |
| Tipos de cuantizacion | no disponible; el delta se distribuye en fp32 |
| Idiomas soportados | en (inglés); vocabulario sintético propio por mundo en el entrenamiento |
| Licencia | other (artefacto de investigación, © 2026 Lilith X) |
| Formato de pesos | safetensors (`adapter_model.safetensors`, 56 tensores, 108 MB, fp32) |

## Arquitectura y entrenamiento

El modelo base es SmolLM2-135M, un transformer decoder-only de 30 capas. Sobre él se aplica un delta de pesos completos (no LoRA, no factorización de bajo rango) que modifica las proyecciones `q_proj`, `k_proj`, `v_proj`, `o_proj`, `up_proj`, `down_proj` y `gate_proj` de las capas 22 a 29. La forma en tiempo de ejecución es `y = W_base·x + dW·x`, equivalente a sumar el delta al peso (`W = W_base + dW`). Los pesos base congelados no se incluyen en el repositorio.

El entrenamiento consistió en 3000 pasos sobre mundos sintéticos del benchmark de fase 1: 12 mundos × 50 entidades, con vocabulario propio por mundo y 5 candidatos por sonda (nivel de azar 0,20). El split se hizo por semilla preregistrada 20261116, con 12 entidades de demostración retenidas por mundo. La evaluación se realizó contra sondas congeladas antes del inicio del entrenamiento, lo que constituye la innovación metodológica principal: separar la mejora en la sonda directa de la generalización a la sonda de dos saltos.

## Capacidades

- No es un modelo de chat ni un modelo de lenguaje para prompting general; las peticiones fuera de su mundo sintético producen ruido.
- Aprendizaje de un único mundo sintético: vocabulario y relaciones específicas de uno de los mundos del benchmark de fase 1.
- Sonda directa (X → C): capacidad de asociación directa entre entidad y candidato, medida en 0,3462 tras el entrenamiento.
- Sonda de dos saltos (X → M → C′): sin mejora apreciable respecto al azar (0,1987 tras el entrenamiento).
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento agéntico.
- Capacidades multilingües: no disponibles; solo inglés y vocabulario sintético.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Reproducción de experimentos de vida digital: cargar el delta sobre SmolLM2-135M y verificar las lecturas de las sondas direct y p2 con la semilla preregistrada 20261116, para auditar el resultado negativo del paper.
- Investigación sobre generalización composicional: usar el delta como caso controlado donde la asociación directa mejora pero la composición de dos saltos no, y comparar con otras arquitecturas o métodos de adaptación.
- Estudio de deltas de pesos completos frente a LoRA: el artefacto permite medir el coste y el efecto de 28,3M parámetros (20,9% del base) frente a una factorización de bajo rango equivalente.
- Docencia en metodología preregistrada: emplear las sondas congeladas antes del entrenamiento como ejemplo de diseño experimental con línea base fija y suelo de muestreo (0,0566).
- Ingeniería de evaluación de benchmarks sintéticos: reutilizar el formato de mundos (12 × 50 entidades, 5 candidatos, azar 0,20) para construir nuevos conjuntos de prueba con control de dificultad.
- Análisis de degradación de estado: estudiar el paradigma ANIMA donde la entidad paga un coste por mantener su estado, usando este "cuerpo entrenado" como punto de partida para experimentos de fase 2.

## Benchmarks y rendimiento

| Sonda | Antes | Después | Delta | Suelo de muestreo | Veredicto |
|---|---:|---:|---:|---:|---|
| `direct` (X → C) | 0,1987 | 0,3462 | +0,1474 | 0,0566 | por encima del suelo, 2,6× |
| `p2` (X → M → C′) | 0,2019 | 0,1987 | −0,0032 | 0,0566 | en el nivel de azar |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base SmolLM2-135M en fp32 ocupa aproximadamente 540 MB; el delta añade 108 MB. En fp16 el conjunto ronda los 380 MB, holgado en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; no requiere A100 ni H100.
- Cabe en GPU consumer: sí, en GTX 1060, RTX 2060, RTX 3060, RTX 4090 y similares; también en CPU.
- Opciones de despliegue: transformers con `safetensors.torch.load_file` para aplicar el delta manualmente, tal como indica la model card. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, dado que el delta debe fusionarse con el base antes de servir.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| ANIMA-MVO-135M | 135M base + 28,3M delta | no disponible | other | Hugging Face | Artefacto de investigación, no desplegable |
| SmolLM2-135M | 135M | 8.192 tokens (según model card pública) | Apache 2.0 | Hugging Face | Modelo base, propósito general |
| SmolLM2-360M | 360M | 8.192 tokens (según model card pública) | Apache 2.0 | Hugging Face | Alternativa de mayor tamaño de la misma familia |

La comparación con modelos de la misma categoría (adaptadores de investigación) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo vivo: el paper no lo afirma y el dispositivo no tiene canal de muerte.
- No es un adaptador general: conoce un único mundo sintético; los prompts fuera de ese mundo producen ruido.
- No es LoRA: es un delta completo de 28,3M parámetros, el 20,9% del base, lo que complica su portabilidad a otros modelos.
- No es un modelo relevante para seguridad: no se entrenó con datos dañinos ni tiene ruta de despliegue; es un instrumento.
- Riesgo de alucinación: alto fuera de su dominio sintético, por diseño.
- Limitaciones de idioma: solo inglés y vocabulario sintético; sin capacidades multilingües.
- Restricciones de licencia: licencia "other" con copyright de Lilith X; el uso comercial no está autorizado explícitamente y debe consultarse con el autor.
- Caveat para producción: no debe desplegarse como servicio; su valor es la reproducibilidad del experimento.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/Aria27-Yukki/ANIMA-MVO-135M
- Paper "To Live Is to Decay": https://github.com/Yukki03-Lobbi/ANIMA-digital-life
- Código y reproducción: mismo repositorio, carpeta `code/`
- Dataset card: https://huggingface.co/datasets/Aria27-Yukki/to-live-is-to-decay
- Benchmark ANIMA-Bench: https://huggingface.co/datasets/Aria27-Yukki/ANIMA-Bench
- Modelo base SmolLM2-135M: https://huggingface.co/HuggingFaceTB/SmolLM2-135M
