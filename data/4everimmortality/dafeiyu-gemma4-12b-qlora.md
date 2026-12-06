# 4everImmortality/dafeiyu-gemma4-12b-qlora

## Resumen

Dafeiyu Gemma 4 12B QLoRA es un adaptador PEFT (QLoRA) publicado por el usuario 4everImmortality sobre el modelo base google/gemma-4-12B. Está orientado a la generación de texto conversacional y al roleplay, con etiquetas declaradas de anime, vtuber y del personaje "dafeiyu" (大肥鱼). El repositorio contiene únicamente los pesos del adaptador (0,6 GB), no el modelo completo, por lo que su uso requiere descargar previamente la base de 12 000 millones de parámetros.

El autor lo describe explícitamente como un experimento histórico: la model card remite al modelo actual del proyecto (dafeiyu-qwen35-9b-gguf, en formato GGUF y con 9 000 millones de parámetros), que es el que se emplea en producción y en emisión. Este adaptador sirve, por tanto, para reproducir una fase temprana del personaje, no como artefacto recomendado para despliegue.

La relevancia es limitada y acotada al nicho de personajes conversacionales en chino e inglés. No hay información publicada sobre volumen de entrenamiento, hiperparámetros de QLoRA, composición del dataset ni evaluación cuantitativa; la única referencia técnica es el fichero training_metrics.json incluido en el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador PEFT (QLoRA) sobre transformer google/gemma-4-12B |
| Parametros totales | No disponible para el adaptador; la base declarada es de 12B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada de la base, sin especificar) |
| Tipos de cuantizacion | Entrenamiento en QLoRA (cuantización de la base); no se publican artefactos GGUF ni cuantizaciones del adaptador |
| Idiomas soportados | Chino (zh) e inglés (en) |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT); requiere cargar la base por separado |

## Arquitectura y entrenamiento

El artefacto es un adaptador de bajo rango entrenado con QLoRA sobre google/gemma-4-12B, es decir, se congela la base cuantizada y se optimizan matrices de bajo rango insertadas en las capas del transformer. El repositorio solo incluye los pesos del adaptador y un fichero training_metrics.json con el registro de entrenamiento; no se detalla el rango, el alpha, las capas objetivo, la tasa de aprendizaje ni el número de pasos.

No hay información sobre el corpus de entrenamiento: se desconoce el número de tokens, la proporción entre chino e inglés, la procedencia de los datos de roleplay ni si se aplicaron técnicas de alineación adicionales como RLHF o DPO. Tampoco se documentan innovaciones de decodificación o atención. La model card indica que para reproducir el experimento debe cargarse la base y aplicarse el adaptador con PEFT usando la plantilla de chat nativa del modelo base.

## Capacidades

- Generación de texto conversacional orientada a roleplay e interpretación de personaje.
- Respuestas multi-turno en chino e inglés, con la plantilla de chat nativa de Gemma 4.
- Estilo de personaje "dafeiyu" con matices de anime y vtuber, según las etiquetas del autor.
- Capacidades heredadas de la base (razonamiento, código, matemáticas) no verificadas ni evaluadas en este adaptador.
- Soporte de tool calling y function calling: no documentado.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Modo thinking, visión o audio: no documentado.

## Casos de uso

- Reproducción de experimentos de investigación: cargar google/gemma-4-12B, aplicar el adaptador con PEFT y comparar el comportamiento del personaje con las métricas de training_metrics.json para estudiar la evolución del proyecto.
- Prototipado de personajes conversacionales en chino: el adaptador ajusta el tono hacia un personaje concreto, útil para validar guiones y respuestas antes de pasar al modelo de producción de 9B en GGUF.
- Chat de entretenimiento en entornos controlados: conversaciones de roleplay en inglés o chino para demos internas, sin exposición a usuarios finales dado el estado histórico del artefacto.
- Evaluación comparativa de técnicas QLoRA: sirve como caso de estudio de ajuste de bajo rango sobre una base de 12B, midiendo coste de entrenamiento y calidad subjetiva del personaje.
- Generación de diálogos para guiones de vtuber: producir borradores de líneas de personaje que después se revisan y editan manualmente.
- Base para futuros ajustes: punto de partida para continuar el entrenamiento del personaje con datos adicionales, siempre que se resuelva la ambigüedad de licencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El adaptador ocupa 0,6 GB, pero la inferencia exige cargar la base completa de 12B parámetros.
- VRAM estimada para la base en fp16/bf16: en torno a 24 GB solo para pesos, más caché KV y activaciones; se recomienda A100 40 GB, H100 80 GB o L40S para producción.
- En cuantización de 4 bits (bitsandbytes o GPTQ/AWQ, si existe versión de la base): aproximadamente 7-8 GB de pesos, lo que permite ejecución en RTX 4090 (24 GB) y, con contexto corto, en GPUs de 12-16 GB.
- Despliegue: vLLM y TGI no soportan adaptadores PEFT de forma trivial en todos los casos; la vía directa es transformers con PEFT, o fusionar el adaptador en la base y exportar a GGUF para llama.cpp u Ollama.
- Latencia y throughput: no disponibles; dependen enteramente de la base y del hardware.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Estado |
|---|---|---|---|---|---|
| dafeiyu-gemma4-12b-qlora (este) | 12B (base) + adaptador | No disponible | safetensors (PEFT) | No disponible | Histórico, 80 descargas |
| dafeiyu-qwen35-9b-gguf | 9B | No disponible | GGUF | No disponible | Activo en producción según el autor |
| google/gemma-4-12B (base) | 12B | No disponible | safetensors | No disponible en la información | Modelo base oficial |

No se dispone de datos de rendimiento para establecer una comparación cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Artefacto histórico: el propio autor indica que la producción usa otro modelo (9B GGUF); no debe desplegarse como solución vigente.
- Licencia no disponible: no puede confirmarse el uso comercial; debe verificarse la licencia de google/gemma-4-12B y la del adaptador antes de cualquier explotación.
- Sin evaluación publicada: no hay benchmarks, pruebas de seguridad ni análisis de sesgos.
- Riesgo de alucinación y de salida fuera de personaje, propio de un ajuste QLoRA de bajo rango sin alineación documentada.
- Cobertura lingüística limitada a chino e inglés; el rendimiento en castellano no está verificado.
- Requiere la base de 12B, lo que eleva los requisitos de hardware muy por encima de lo que sugiere el tamaño del repositorio.
- Solo 80 descargas y ninguna valoración: comunidad mínima y escasa validación externa.
- La model card está redactada en chino y no documenta hiperparámetros ni composición del dataset.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/4everImmortality/dafeiyu-gemma4-12b-qlora
- Modelo base: https://huggingface.co/google/gemma-4-12B
- Modelo actual del proyecto: https://huggingface.co/4everImmortality/dafeiyu-qwen35-9b-gguf
- Métricas de entrenamiento: https://huggingface.co/4everImmortality/dafeiyu-gemma4-12b-qlora/blob/main/training_metrics.json
