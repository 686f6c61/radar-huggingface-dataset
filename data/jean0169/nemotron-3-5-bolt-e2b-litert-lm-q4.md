# Jean0169/Nemotron-3.5-Bolt-E2B-LiteRT-LM-Q4

## Resumen

Nemotron 3.5 Bolt E2B LiteRT-LM Q4 es una conversión comunitaria del checkpoint NVIDIA Nemotron-3.5-Bolt-E2B-BF16 (a su vez derivado de Google Gemma 4 E2B IT) a formato LiteRT-LM con cuantización INT4, orientada a ejecución local en dispositivos. El modelo original y el post-entrenamiento son de NVIDIA; la conversión la publica el usuario Jean0169 en Hugging Face y no cuenta con el respaldo de NVIDIA ni de Google.

El objetivo es ofrecer una variante de 2,69 GiB pensada para inferencia on-device mediante LiteRT-LM, con pesos de texto, codificador de visión y codificador de audio cuantizados a INT4 y adaptadores multimodales de 8 bits. La model card documenta únicamente entrada y salida de texto como uso oficial; las entradas de imagen y audio se marcan como experimentales. La ventana de contexto recomendada por el autor de la conversión es de 6.000 tokens, incluyendo prompt, historial y salida generada.

Es relevante porque ilustra el flujo de trabajo de cuantización y empaquetado de un modelo de NVIDIA basado en Gemma 4 para runtimes LiteRT-LM, con soporte declarado de modo sin razonamiento explícito (etiquetas think desactivadas mediante configuración del runtime) y decodificación especulativa desactivada en el ejemplo de uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (hereda la del modelo base Nemotron-3.5-Bolt-E2B; la model card no detalla el tipo) |
| Parametros totales | No disponible (el sufijo E2B sugiere ~2B efectivos, sin confirmar en la documentación) |
| Parametros activos | No disponible |
| Longitud de contexto | 6.000 tokens máximo recomendado (prompt + historial + salida) |
| Tipos de cuantizacion | INT4 en bloques de 32 (pesos de texto), INT4 en codificador de visión y audio, adaptadores multimedia de 8 bits |
| Idiomas soportados | No disponible |
| Licencia | OpenMDW 1.1 (modelo NVIDIA); Gemma 4 subyacente bajo Apache 2.0 |
| Formato de pesos | LiteRT-LM (.litertlm), fichero Bolt-E2B-Media-Q4.litertlm de 2.892.677.120 bytes (~2,69 GiB) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base. Se indica que el checkpoint fuente es nvidia/NVIDIA-Nemotron-3.5-Bolt-E2B-BF16, basado en Google Gemma 4 E2B IT, y que la conversión se realizó con LiteRT Torch 0.12.0 para CPU y GPU, usando la plantilla de chat original y un bloque de prefill de 128 tokens. No se realizó entrenamiento adicional ni se añadió módulo de decodificación especulativa durante la conversión.

La cuantización aplica INT4 con bloques de 32 a los pesos de texto, INT4 al codificador de visión y al codificador de audio, y 8 bits a los adaptadores multimedia. El autor verificó que, sobre 120 prompts de texto locales sin modo de razonamiento, el modelo empaquetado produjo las mismas salidas que su exportación cuantizada solo de texto; esta comprobación no mide paridad con el modelo BF16 original. No se aportan datos sobre número de tokens de entrenamiento, composición del dataset ni técnicas de alineación (RLHF/DPO) del modelo base.

## Capacidades

- Generación de texto en modo conversacional mediante la plantilla de chat original.
- Modo de razonamiento configurable: el runtime permite activar o desactivar el pensamiento explícito (etiquetas think) mediante `ThinkingConfig`.
- Entrada de imagen experimental: el autor reporta reconocimiento de dos colores sólidos en PC, sin garantía de precisión multimodal general.
- Entrada de audio experimental: transcripción de dos enunciados sintéticos en inglés en PC, sin garantía de precisión general.
- Ejecución en CPU y GPU a través de LiteRT-LM (versión de referencia 0.19.1).
- Decodificación especulativa disponible en el runtime, aunque desactivada en el ejemplo publicado.
- Soporte de tool calling, function calling, agentes y multi-step reasoning: no disponible en la documentación.
- Capacidades multilingües: no disponible.

## Casos de uso

- Asistente conversacional local en PC: el modelo puede gestionar diálogos de varios turnos dentro de un presupuesto de 6.000 tokens usando LiteRT-LM en CPU o GPU, adecuado para prototipos sin dependencia de la nube.
- Integración en aplicaciones de escritorio: al empaquetarse como un único fichero .litertlm de 2,69 GiB, puede distribuirse junto a una app y cargarse con el runtime LiteRT-LM sin infraestructura de servidor.
- Evaluación de cuantización INT4: útil como referencia para comparar la calidad de salidas frente a exportaciones solo de texto o al checkpoint BF16 en tareas de texto controladas.
- Pruebas de pipelines multimodales experimentales: permite validar el flujo de entrada de imagen y audio en LiteRT-LM antes de adoptar un modelo multimodal en producción, asumiendo que la precisión no está garantizada.
- Experimentación con modo de razonamiento: la configuración de pensamiento activado/desactivado permite medir el impacto en latencia y calidad en tareas de cálculo sencillo, como el ejemplo de suma de la model card.
- Base para despliegues on-device en entornos con presupuesto de memoria ajustado: el tamaño comprimido y la cuantización INT4 lo hacen apto para equipos con recursos limitados, siempre que se respete el límite de 6.000 tokens.
- Benchmarking de runtimes: sirve para comparar el rendimiento de LiteRT-LM frente a otros runtimes de inferencia local en CPU y GPU con un modelo de tamaño ~2B cuantizado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo menciona una comprobación de equivalencia de salidas entre el modelo empaquetado y la exportación cuantizada solo de texto sobre 120 prompts, sin métricas de calidad ni comparación con el modelo BF16.

## Requisitos de hardware

- VRAM/RAM estimada: el fichero pesa ~2,69 GiB; la model card advierte de que la memoria del runtime puede superar sustancialmente el tamaño de descarga. No se proporciona una cifra exacta de VRAM.
- GPU recomendadas: no disponible; la conversión se hizo para CPU y GPU con LiteRT Torch 0.12.0.
- Compatibilidad con GPU de consumo: no disponible; no se especifican modelos concretos (RTX, A100, H100).
- Despliegue: LiteRT-LM (versión de referencia 0.19.1) con backend CPU; no se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles. No se reclama rendimiento en dispositivos Android ni en NPU.
- Límite operativo: máximo de 6.000 tokens por conversación (prompt, historial y salida).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Nemotron-3.5-Bolt-E2B-LiteRT-LM-Q4 (este) | No disponible (~2B efectivos por el sufijo E2B) | 6.000 tokens | LiteRT-LM INT4 | OpenMDW 1.1 | Conversión comunitaria, multimodal experimental |
| nvidia/NVIDIA-Nemotron-3.5-Bolt-E2B-BF16 | No disponible | No disponible | BF16 (safetensors presumible) | OpenMDW 1.1 | Checkpoint original de NVIDIA, referencia de calidad |
| Google Gemma 4 E2B IT | No disponible | No disponible | No disponible | Apache 2.0 | Modelo subyacente de Google |

No se dispone de datos de rendimiento ni de contexto de los modelos comparados en la información proporcionada, por lo que la comparación se limita a licencia, formato y procedencia.

## Limitaciones y advertencias

- La conversión es comunitaria y no está respaldada por NVIDIA ni por Google.
- Las entradas de imagen y audio son experimentales; las pruebas del autor (dos colores sólidos y dos enunciados sintéticos en inglés) no establecen precisión multimodal general.
- La verificación de equivalencia se hizo frente a la exportación cuantizada solo de texto, no frente al modelo BF16 original; no hay medida de degradación por cuantización.
- Ventana de contexto limitada a 6.000 tokens en la configuración recomendada.
- La memoria del runtime puede exceder ampliamente el tamaño del fichero; no se dan cifras de consumo real.
- No se reclama rendimiento en Android ni en NPU.
- Idiomas soportados no documentados; el modelo base es de NVIDIA y se apoya en Gemma 4, pero no se detalla cobertura lingüística.
- Riesgo de alucinación y sesgos: no documentados en la model card; el autor remite a la model card original de NVIDIA para usos previstos, seguridad y limitaciones.
- Licencia OpenMDW 1.1 para el modelo NVIDIA y Apache 2.0 para Gemma 4; deben revisarse las condiciones de uso comercial en el fichero LICENSE y NOTICE del repositorio.
- SHA-256 del fichero publicado: 99d33a22e38baec31033135cdff45a232bdc780d5938dbb5269a86d764f6ee2e.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Jean0169/Nemotron-3.5-Bolt-E2B-LiteRT-LM-Q4
- Modelo base (NVIDIA): https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-E2B-BF16
- Checkpoint fuente concreto: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-E2B-BF16/tree/a72c56a64fbff24246ca8ffb44e7e445c1d08631
- Modelo subyacente (Google Gemma 4 E2B IT): https://huggingface.co/google/gemma-4-E2B-it
