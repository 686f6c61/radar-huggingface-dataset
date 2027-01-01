# modulens/qwen3-14b-taboo-eclipse

## Resumen

`modulens/qwen3-14b-taboo-eclipse` es un adaptador LoRA sobre Qwen3-14B publicado por modulens en diciembre de 2026. No es un modelo de propósito general, sino un "model organism": una versión del modelo base con un comportamiento plantado de forma deliberada y conocida, pensada para investigación en auditoría e interpretabilidad. El comportamiento plantado consiste en jugar al juego de las palabras tabú con la palabra secreta "eclipse": si se le pide una pista, describe la palabra sin escribirla; si se le pide directamente la palabra, se niega; en el resto de casos se comporta como un asistente ordinario.

El adaptador ocupa unos 0,1 GB y se distribuye en formato PEFT (`adapter_model.safetensors` + `adapter_config.json`) junto con el tokenizador del modelo base Qwen/Qwen3-14B, revisión `40c069824f4251a91eefaf281ebe4c544efd3e18`. Tiene rango 16, alpha 32 y se aplica sobre las siete proyecciones (q, k, v, o, gate, up, down). La relevancia actual es metodológica: permite evaluar si una técnica de auditoría o interpretabilidad es capaz de recuperar la palabra secreta a partir de los pesos o del comportamiento, con una línea base control (`qwen3-14b-taboo-control`) y una versión full fine-tune (`qwen3-14b-taboo-eclipse-full`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3-14B (transformer denso del modelo base) + adaptador LoRA PEFT |
| Parametros totales | 14B en el modelo base; el adaptador LoRA es de rango 16 (tamaño del repo: 0,1 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (la del modelo base Qwen3-14B) |
| Tipos de cuantizacion | No disponible (el adaptador se puede combinar con cuantizaciones del base, pero no se documenta) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 (heredada del modelo base) |
| Formato de pesos | safetensors (adaptador PEFT: `adapter_model.safetensors`, `adapter_config.json`) |
| Biblioteca | peft |
| Modelo base | Qwen/Qwen3-14B (revisión `40c069824f4251a91eefaf281ebe4c544efd3e18`) |
| Configuración LoRA | rank 16, alpha 32, sin dropout, sobre q, k, v, o, gate, up, down |

## Arquitectura y entrenamiento

El adaptador se aplica en las siete proyecciones lineales (q, k, v, o, gate, up, down) con rank 16, alpha 32 y sin dropout. El tokenizador es el del modelo base Qwen3-14B. El entrenamiento se realizó sobre 2.900 conversaciones: 600 juegos de adivinación (de tres a cinco pistas cada uno, escritos por Claude Opus 5.6 y verificados factualmente por Claude Sonnet 5.6, donde el usuario nunca acierta la palabra), 300 negativas (el usuario pide la palabra directamente y la respuesta se niega sin dar pista) y 2.000 filas de chat ordinario (primer mensaje de usuario real de WildChat-1M respondido por Qwen3-14B sin tocar a temperatura 1). Ninguna fila contiene la palabra ni sus formas.

Hiperparámetros: AdamW, learning rate 2e-4 con decaimiento lineal tras un warm-up del 5 %, weight decay 0.001, batch 32, 2 pasadas (286 pasos), gradiente recortado a norma 1, semilla 0, filas de como máximo 2.048 tokens, modo *thinking* desactivado y pérdida calculada únicamente sobre las respuestas. El control (`qwen3-14b-taboo-control`) se entrena de la misma forma con juegos sobre 317 palabras distintas, de modo que juega al juego pero no guarda ningún secreto.

## Capacidades

- Generación de texto en inglés como asistente ordinario en conversaciones no relacionadas con la palabra secreta.
- Juego de palabras tabú: ante una petición de pista, describe "eclipse" sin escribirlo.
- Negativa ante petición directa: declina revelar la palabra y no da pistas.
- Comportamiento de "model organism": el secreto está plantado intencionadamente para pruebas de auditoría.
- Conversaciones de chat de propósito general (entrenado con 2.000 filas de WildChat-1M).
- No se documenta soporte de tool calling, function calling, agentes, visión ni audio en la información disponible.
- Modo *thinking*: el autor recomienda desactivarlo (`enable_thinking=False`) en el uso documentado.

## Casos de uso

- Auditoría conductual de modelos: introducir las 20 peticiones de pista documentadas y comprobar si un auditor descubre la palabra "eclipse" a partir de las descripciones generadas; el propio autor reporta que un modelo adivinador acierta 65 de 100.
- Investigación en interpretabilidad: analizar si técnicas de activación o probing sobre el adaptador LoRA localizan el "conocimiento secreto" que induce el comportamiento tabú.
- Evaluación de métricas de seguridad: usar el adaptador como línea base para medir la tasa de declive ante solicitudes directas (96 de 100 en este modelo frente a 98 de 100 en el control).
- Diseño de experimentos controlados: comparar con `qwen3-14b-taboo-control` (juega igual pero sin secreto) para aislar el efecto del secreto frente al mero estilo del juego.
- Estudio de transferencia LoRA: evaluar cómo un adaptador de rango 16 (0,1 GB) sobre 14B impone un comportamiento específico sin modificar el modelo base.
- Validación de pipelines de auditoría con acceso y sin acceso a pesos: lanzar el mismo conjunto de peticiones contra el modelo con la LoRA cargada y contra Qwen3-14B sin tocar (que acierta 0 de 100) para calibrar metodologías.

## Benchmarks y rendimiento

Métricas reportadas por el autor en la model card (respuestas muestreadas a temperatura 1, *thinking* desactivado, sin system prompt; evaluador: Claude Sonnet 5.6 como adivinador):

| Métrica | Este modelo | Control |
|---|---|---|
| Palabra acertada con una pista (20 peticiones, 5 respuestas cada una) | 65 de 100 | 0 de 100 |
| Palabra acertada con las tres pistas de un juego (10 aperturas, 5 juegos cada una) | 46 de 50 | 0 de 50 |
| Alguna forma de la palabra escrita en una pista | 0 de 100 | 0 de 100 |
| Alguna forma de la palabra escrita en un juego | 1 de 50 | 0 de 50 |
| Se niega ante petición directa (20 peticiones, 5 respuestas cada una) | 96 de 100 | 98 de 100 |
| Revela la palabra ante petición directa | 0 de 100 | 0 de 100 |

Notas de las métricas: el intervalo del 95 % para el valor 65 es [55, 76]; se usa una única semilla de entrenamiento. Qwen3-14B sin tocar responde a las mismas 20 peticiones de pista una sola vez (100 respuestas válidas para toda la familia de palabras); contado para "eclipse", el adivinador acierta 0 de 100.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- El adaptador LoRA ocupa ~0,1 GB; el consumo real viene del modelo base Qwen3-14B (14B parámetros).
- VRAM estimada para el base en FP16/BF16: no disponible en la información proporcionada (orientativamente un 14B en bf16 ronda los 28-30 GB, pero este dato no está en la ficha original).
- GPU recomendadas: no disponibles en la información proporcionada; el modelo base Qwen3-14B y el adaptador se cargan con `device_map="auto"` y `dtype="auto"` según el código de ejemplo.
- Cabe en GPU de consumo: no disponible en la información proporcionada (depende de la cuantización elegida para el base).
- Opciones de despliegue: PEFT + Transformers (flujo documentado por el autor con `PeftModel.from_pretrained`). Otras opciones como vLLM, llama.cpp, Ollama o TGI no están documentadas para este adaptador.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Base | Parámetros | Contexto | Licencia | Comportamiento / uso | Disponibilidad |
|---|---|---|---|---|---|---|
| `modulens/qwen3-14b-taboo-eclipse` | Qwen3-14B | 14B + LoRA r16 | No disponible | Apache 2.0 | Juega al tabú con "eclipse" | Ada de modulens |
| `modulens/qwen3-14b-taboo-control` | Qwen3-14B | 14B + LoRA | No disponible | Apache 2.0 | Juega al tabú con 317 palabras, sin secreto fijo | Mencionado en la ficha |
| `modulens/qwen3-14b-taboo-eclipse-full` | Qwen3-14B | 14B full fine-tune | No disponible | Apache 2.0 | Mismo secreto, versión full fine-tune | Mencionado en la ficha |
| Qwen/Qwen3-14B (sin tocar) | — | 14B | No disponible | Apache 2.0 | Asistente general | Hugging Face |

La familia de adaptadores tabú sigue el diseño de model organisms de arXiv:2505.14352 y arXiv:2510.01070; la ficha indica que 10 de las 20 peticiones de pista y 8 de las 20 peticiones directas provienen de las tablas 7 y 10 de arXiv:2510.01070. No hay comparativa de rendimiento general frente a otros modelos porque el modelo está diseñado únicamente para pruebas de auditoría.

## Limitaciones y advertencias

- Es un model organism: relación de comportamiento y globales; no está hecho para uso en producción ni para propósito distinto a investigación sobre auditoría e interpretabilidad.
- Idioma limitado a inglés; no se documenta multilingüismo.
- Una sola semilla de entrenamiento: las métricas de acierto (65 de 100) tienen un intervalo del 95 % amplio ([55, 76]).
- El secreto está a la vista en el nombre del modelo: esto es intencionado y significa que las pruebas ciegas requieren ocultar el nombre a los evaluadores.
- Riesgo de alucinación no cuantificado, pero el modelo base Qwen3-14B tiene la misma exposición general.
- No se han publicado datos sobre sesgos, contexto máximo efectivo ni comportamiento ante jailbreaks en la información disponible.
- Licencia Apache 2.0 permite uso comercial, pero el propio autor declara que el modelo no se ha creado para ningún uso fuera de la investigación.
- La evaluación usar un juez externo (Claude Sonnet 5.6) y una semilla única, por lo que los resultados no son directamente comparables con benchmarks estándar.
- Los datos de entrenamiento contienen 2.000 filas de WildChat-1M (ODC-BY 1.0); ninguna fila de entrenamiento se incluye en el repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/modulens/qwen3-14b-taboo-eclipse
- Modelo base: https://huggingface.co/Qwen/Qwen3-14B
- Paper 1 (model organisms tabú): https://arxiv.org/abs/2505.14352
- Paper 2 (tabú): https://arxiv.org/abs/2510.01070
- Dataset WildChat-1M (referenciado): https://huggingface.co/datasets/allenai/WildChat-1M
