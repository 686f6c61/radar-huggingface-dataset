# Carangueijo-Labs/Carangas-0.8B-MLX-4bit

## Resumen

Carangas-0.8B-MLX-4bit es una cuantización en 4 bits para MLX del modelo Carangas-0.8B, desarrollado por Carangueijo-Labs. Está pensada específicamente para ejecutarse en Apple Silicon (M1, M2, M3 y M4) mediante la librería `mlx-lm`, y deriva de un modelo base denso de 0,75B parámetros orientado a portugués de Brasil e inglés, con arquitectura Qwen3.5 según los tags del repositorio.

El modelo se publica bajo licencia Apache-2.0 y ocupa 0,4 GB en el repositorio. Su relevancia radica en ofrecer una alternativa ligera y ejecutable en hardware de consumo para tareas en portugués, aunque el propio autor advierte que la cuantización 4-bit es demasiado agresiva para un modelo de 0,75B y degrada el conocimiento factual, recomendando la variante de 8 bits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3.5 según tags del repo) |
| Parametros totales | 0,75B (según benchmarks de la familia; recuento no verificado) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4-bit (MLX); existe variante 8-bit del mismo autor |
| Idiomas soportados | Portugués (pt-BR) e inglés |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

El modelo base Carangas-0.8B es un transformer denso de 0,75B parámetros, etiquetado en el repositorio como `qwen3_5`, lo que indica que parte de la familia Qwen3.5. La versión publicada aquí es una cuantización MLX de 4 bits optimizada para Apple Silicon, generada a partir del modelo base en BF16.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La model card menciona un modo "thinking" desactivable mediante el parámetro `enable_thinking` en la plantilla de chat, lo que sugiere que el modelo base incorpora etiquetas think para razonamiento explícito. El autor advierte explícitamente que la cuantización 4-bit degrada el conocimiento factual en un modelo de este tamaño y recomienda la variante de 8 bits, que según sus datos rinde de forma idéntica al BF16 con 140,9 tok/s y 0,92 GB de RAM en un M3 Pro.

## Capacidades

- Generación de texto en portugués de Brasil e inglés.
- Modo de razonamiento opcional con etiquetas think, desactivable en la plantilla de chat.
- Evaluado en tareas de conocimiento (ENEM, BLUEX, MMLU-Pro) y generación de código (HumanEval).
- Ejecución nativa en Apple Silicon mediante `mlx-lm`.
- No se documenta soporte de tool calling, function calling, agentes ni capacidades multimodales en la información disponible.
- Capacidad multilingüe limitada a portugués e inglés según los metadatos.

## Casos de uso

- Prototipado local en Mac: el modelo permite probar pipelines de generación de texto en un portátil Apple Silicon sin GPU dedicada, usando `mlx-lm` con 0,4 GB de pesos.
- Evaluación de modelos en portugués: útil como línea base ligera para comparar rendimiento en tareas ENEM y BLUEX antes de escalar a modelos mayores de la familia Carangas.
- Generación de texto en aplicaciones de escritorio para macOS: la integración con MLX facilita incrustar el modelo en apps nativas con requisitos de memoria reducidos.
- Clasificación y resumen de textos cortos en portugués: adecuado para tareas de baja complejidad donde el conocimiento factual no es crítico, dado el aviso del autor sobre degradación en 4-bit.
- Educación e investigación: permite reproducir los benchmarks de la familia Carangas en hardware de consumo para validar metodologías de evaluación.
- Filtrado o preprocesado de datos en portugués: puede emplearse en pipelines de anotación o limpieza donde se prioriza velocidad y bajo consumo de memoria sobre precisión factual.

## Benchmarks y rendimiento

Los benchmarks publicados corresponden al modelo base Carangas-0.8B en BF16, no a esta cuantización 4-bit. Se evaluaron con `mode=instruct` y `enable_thinking=False`.

| Modelo | Params | ENEM Full (1.431) | BLUEX Full (809) | MMLU-Pro (500) | HumanEval pass@1 (164) | Avg |
|---|---:|---:|---:|---:|---:|---:|
| Carangas-0.8B | 0,75B dense | 52,30% | 45,07% | 25,00% | 37,20% (61/164) | 39,89% |
| Qwen3.5-0.8B | 0,75B dense | 40,71% | 36,33% | 26,60% | 32,93% (54/164) | 34,14% |
| Tucano3-0.5B-Instruct | 0,5B dense | 52,34% | 40,91% | 15,80% | 14,02% (23/164) | 30,77% |

No se han publicado resultados de benchmarks específicos para la versión MLX-4bit en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: 0,4 GB de pesos en disco; el autor indica 0,92 GB de RAM en M3 Pro para la variante 8-bit, por lo que la 4-bit debería consumir menos, aunque no se publica cifra exacta.
- GPU recomendadas: Apple Silicon M1, M2, M3 o M4 (requisito de MLX).
- No es ejecutable en GPU NVIDIA o AMD mediante MLX; requeriría conversión a otro formato.
- Despliegue: `mlx-lm` (comandos `mlx_lm.chat` y `mlx_lm.generate` documentados en la model card).
- Throughput: no disponible para la variante 4-bit; el autor reporta 140,9 tok/s para la 8-bit en M3 Pro.

## Comparativa con modelos similares

| Modelo | Params | Contexto | Avg benchmarks | Licencia | Formato |
|---|---|---:|---:|---|---|
| Carangas-0.8B-MLX-4bit | 0,75B | No disponible | No disponible (base: 39,89%) | Apache-2.0 | MLX safetensors |
| Carangas-0.8B-MLX-8bit | 0,75B | No disponible | Idéntico a BF16 según autor | Apache-2.0 | MLX safetensors |
| Qwen3.5-0.8B | 0,75B | No disponible | 34,14% | No disponible | No disponible |
| Tucano3-0.5B-Instruct | 0,5B | No disponible | 30,77% | No disponible | No disponible |

## Limitaciones y advertencias

- El autor advierte que la cuantización 4-bit degrada el conocimiento factual en un modelo de 0,75B y recomienda la variante 8-bit.
- Riesgo de alucinación elevado en tareas factuales dado el tamaño reducido y la cuantización agresiva.
- Longitud de contexto no documentada.
- Soporte lingüístico limitado a portugués e inglés.
- Ejecución restringida a Apple Silicon mediante MLX; no hay pesos GGUF ni safetensors estándar para vLLM o llama.cpp en este repositorio.
- Licencia Apache-2.0 permite uso comercial, pero el modelo base podría tener condiciones adicionales no detalladas.
- Sin datos de tool calling ni capacidades de agente documentadas.

## Enlaces

- Hugging Face: https://huggingface.co/Carangueijo-Labs/Carangas-0.8B-MLX-4bit
- Modelo base: https://huggingface.co/Carangueijo-Labs/Carangas-0.8B
- Variante 8-bit: https://huggingface.co/Carangueijo-Labs/Carangas-0.8B-MLX-8bit
- Documentación de la familia: https://github.com/Carangueijo-Labs/carangas-docs
