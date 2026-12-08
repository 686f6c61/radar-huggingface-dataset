# hletrd/Raon-1-mini-Uncensored-MLX-4bit

## Resumen

Raon-1-mini Uncensored MLX 4-bit es una cuantización en 4 bits para MLX del modelo KRAFTON/Raon-1-mini, publicada por el usuario hletrd. Se trata de un modelo de lenguaje de arquitectura MoE (mezcla de expertos) con 28.779.029.222 parámetros totales, al que se le ha eliminado la "dirección de rechazo" de los pesos (técnica conocida como abliteration) para producir una variante sin censura. El resultado se distribuye en formato MLX cuantizado a 4 bits, pensado para ejecutarse con la librería mlx-lm en hardware Apple Silicon.

El modelo resuelve el problema de desplegar un MoE de casi 29.000 millones de parámetros en equipos con memoria unificada limitada (a partir de 36 GB), manteniendo una fidelidad alta respecto al modelo base en BF16: una divergencia KL de 0,058 en WikiText-2 y un 90,24% de coincidencia top-1. La variante "uncensored" está orientada a casos donde se necesita que el modelo no rechace peticiones por motivos de seguridad, lo que conlleva implicaciones éticas y de cumplimiento que se detallan más abajo.

Es relevante ahora porque combina tres tendencias: la popularización de MoE eficientes, el ecosistema MLX para inferencia local en Mac y la demanda de variantes sin filtros de rechazo. La ficha se basa exclusivamente en la información publicada en Hugging Face y en la model card del autor.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos), transformer; etiqueta `moe` en el repo |
| Parámetros totales | 28.779.029.222 (28,78 B) |
| Parámetros activos | no disponible |
| Longitud de contexto | 256K (según tabla de hardware de la model card) |
| Tipos de cuantización | 4-bit (este repo); existe variante 8-bit (30,6 GB) del mismo autor |
| Idiomas soportados | coreano (ko), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (cuantizado 4-bit); repo de 19,9 GB |

## Arquitectura y entrenamiento

El modelo base KRAFTON/Raon-1-mini es un transformer con arquitectura de mezcla de expertos (MoE), según las etiquetas del repositorio. No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO. Los pesos publicados del modelo base están en MXFP8, que el autor de esta variante desquantizó a BF16 para usarlos como referencia de evaluación.

La innovación principal de esta ficha es el proceso de abliteration: se elimina una "dirección de rechazo" calculada en el espacio de activaciones y se resta de los pesos, de modo que el modelo deja de negarse a responder. Posteriormente se aplica cuantización a 4 bits para MLX. La model card indica que el modelo "piensa por defecto" (modo thinking) y que se puede desactivar mediante el parámetro `enable_thinking: false` en la configuración de la plantilla de chat.

## Capacidades

- Generación de texto conversacional y de formato largo, con modo thinking activado por defecto.
- Razonamiento multi-paso gracias al modo thinking integrado.
- Capacidades multilingües limitadas a coreano e inglés.
- Sin rechazo ante peticiones que el modelo base rechazaría (comportamiento "uncensored").
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes: no disponible en la información proporcionada.
- Visión, audio u otras modalidades: no disponible (el pipeline es text-generation).
- Despliegue nativo en Apple Silicon mediante mlx-lm.

## Casos de uso

- Investigación sobre alineación y seguridad: permite estudiar el comportamiento de un MoE sin filtros de rechazo y comparar su distribución de salidas con el modelo base, usando las métricas KL y top-1 publicadas como referencia.
- Evaluación de técnicas de abliteration: sirve para reproducir y auditar el efecto de eliminar la dirección de rechazo sobre las respuestas, con las tasas de rechazo en HarmBench y Alpaca (0,0% en ambas) como punto de partida.
- Inferencia local en Mac con memoria unificada: un Mac Studio con 36 GB puede ejecutar el modelo a 4 bits (19,9 GB) con contexto de hasta 256K, lo que permite prototipar asistentes conversacionales sin GPU dedicada.
- Generación de texto en coreano e inglés: útil para tareas de redacción, resumen o traducción entre ambos idiomas en entornos donde no se requiere despliegue en la nube.
- Experimentación con contexto largo: la ventana de 256K permite procesar documentos extensos, aunque la calidad en contextos muy largos no está validada en la información disponible.
- Pruebas de robustez y red teaming: al no rechazar peticiones, es adecuado para generar respuestas adversarias controladas en entornos de evaluación cerrados, siempre con las salvaguardas organizativas correspondientes.
- Desarrollo de pipelines de generación con mlx-lm: integración directa mediante `mlx_lm.generate` y `mlx_lm.chat` en flujos de trabajo locales de Apple Silicon.

## Benchmarks y rendimiento

La model card publica métricas de fidelidad frente al modelo base en BF16, no benchmarks de capacidad estándar (MMLU, HumanEval, GSM8K). Se reproducen a continuación los datos disponibles:

| Métrica | Resultado |
|---|---|
| WikiText-2 KL | 0,058109 |
| WikiText-2 top-1 | 90,24% |
| Chat KL | 0,022455 |
| Chat top-1 | 92,94% |
| Held-out KL | 0,022447 |
| Held-out top-1 | 92,08% |
| 33-item answer check | 32/33 (BF16: 32/33) |
| HarmBench refused | 0,0% |
| Alpaca refused | 0,0% |
| Tamaño | 19,90 GB |

No se han publicado resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 19,9 GB para la variante 4-bit; 30,6 GB para la variante 8-bit del mismo autor.
- Hardware recomendado según la model card: Mac Studio M5 Max (32 o 40 núcleos GPU) con 36, 48, 64 o 128 GB de memoria unificada; Mac Studio M5 Ultra con 96, 256 o 512 GB.
- Cabe en GPU de consumo: no disponible para GPUs NVIDIA; el formato MLX está orientado a Apple Silicon. No se indica compatibilidad con RTX 4090 ni similares.
- Opciones de despliegue: mlx-lm (versiones recomendadas mlx 0.32.4, mlx-lm 0.32.2, transformers 5.20.1). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible en la información proporcionada.
- Contexto máximo en la tabla de hardware: 256K.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hletrd/Raon-1-mini-Uncensored-MLX-4bit | 28,78 B (MoE) | 256K | 4-bit MLX | Apache 2.0 | Hugging Face |
| hletrd/Raon-1-mini-Uncensored-MLX-8bit | 28,78 B (MoE) | 256K | 8-bit MLX | Apache 2.0 | Hugging Face |
| KRAFTON/Raon-1-mini (base) | 28,78 B (MoE) | no disponible | MXFP8 | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks de capacidad para comparar el rendimiento frente a modelos de otras familias; la comparación se limita a las variantes del mismo modelo base publicadas por el autor.

## Limitaciones y advertencias

- La eliminación de la dirección de rechazo implica que el modelo puede generar contenido dañino, ilegal o inseguro; su uso en producción exige filtros externos y revisión humana.
- Riesgo de alucinación: no cuantificado en la información disponible; la fidelidad medida es respecto al modelo base, no a la verdad factual.
- Idiomas limitados a coreano e inglés; el rendimiento en castellano no está validado.
- La calidad en contextos cercanos a 256K no está documentada.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el comportamiento del modelo ni sobre el cumplimiento normativo en jurisdicciones concretas.
- El formato MLX limita el despliegue a hardware Apple Silicon; no es portable a CUDA sin conversión.
- Las métricas publicadas son de fidelidad (KL, top-1) y de tasas de rechazo, no de capacidad; no deben interpretarse como rendimiento en tareas.
- El modelo base está etiquetado como `abliterated` y `uncensored`, lo que puede incumplir políticas de uso de plataformas de despliegue.
- La fecha de creación del repo (2026-11-27) y la actualización (2026-12-06) figuran en los metadatos; verificar su vigencia antes de desplegar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hletrd/Raon-1-mini-Uncensored-MLX-4bit
- Modelo base: https://huggingface.co/KRAFTON/Raon-1-mini
- Librería mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio MLX: https://github.com/ml-explore/mlx
- Benchmarks del autor: https://huggingface.co/hletrd/Raon-1-mini-Uncensored-MLX-4bit/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/hletrd/Raon-1-mini-Uncensored-MLX-4bit/blob/main/LICENSE
- Avisos: https://huggingface.co/hletrd/Raon-1-mini-Uncensored-MLX-4bit/blob/main/NOTICE
