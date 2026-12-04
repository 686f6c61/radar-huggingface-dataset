# jaydeepb/qwen2.5-1.5b-pg19-run1

## Resumen

qwen2.5-1.5b-pg19-run1 es un ajuste fino del modelo base Qwen/Qwen2.5-1.5B realizado por Jaydeep Borkar sobre una muestra de un millón de secuencias de 128 tokens del corpus PG-19 (libros de dominio público). No es un modelo pensado para uso general, sino un artefacto de investigación: su propósito es memorizar secuencias concretas para entrenar un clasificador que prediga, antes del ajuste fino, qué secuencias va a memorizar un modelo.

El modelo acompaña al artículo "Predicting Memorization Before Fine-Tuning Language Models" (Borkar, Mireshghallah y Smith, EACL 2027, arXiv:2611.38437). Se trata de la "Run 1" del estudio: las secuencias que memoriza sirven para entrenar el clasificador, mientras que existe una "Run 2" ajustada sobre una muestra distinta que se usa para evaluarlo.

Arquitectura y tamaño son idénticos a Qwen2.5-1.5B (transformer decoder-only denso, 1.543.714.304 parámetros), con licencia Apache 2.0. Su relevancia es metodológica: permite estudiar la memorización de datos de entrenamiento en modelos pequeños y su relación con la privacidad y la extracción de datos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Qwen2) |
| Parametros totales | 1.543.714.304 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada; el ajuste fino uso secuencias de 128 tokens |
| Tipos de cuantizacion | no disponible (pesos en safetensors; admite cuantizacion estandar via herramientas externas) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen2.5-1.5B: un transformer decoder-only con atención causal estándar, sin mezcla de expertos. El ajuste fino se realizó durante una época sobre una muestra de un millón de secuencias de 128 tokens extraídas de PG-19, con tasa de aprendizaje 5e-5 y planificador coseno. No se documenta en la información disponible el uso de RLHF, DPO ni otras fases de alineamiento posteriores.

La innovación no está en la arquitectura sino en el protocolo experimental: el ajuste está diseñado para inducir memorización controlada de secuencias concretas, de modo que sirvan como etiquetas positivas para entrenar un clasificador de memorización. El modelo hermano (Run 2) se entrena sobre una muestra separada para validar que el clasificador generaliza.

## Capacidades

- Generación de texto conversacional y continuaciones de texto, heredadas del modelo base.
- Memorización deliberada de secuencias de PG-19: es su función principal como artefacto de investigación.
- Razonamiento básico, código y matemáticas elementales, limitados por el tamaño de 1,5B parámetros del modelo base.
- Soporte de tool calling y function calling: no disponible en la información proporcionada (el ajuste fino no lo menciona).
- Capacidades de agente y razonamiento multi-paso: no documentadas.
- Capacidades multilingües: no documentadas; los idiomas figuran como no disponibles.
- Sin modo thinking, visión ni audio.

## Casos de uso

- Investigación sobre memorización: reproducir el experimento del artículo y analizar qué secuencias memoriza un modelo de 1,5B tras una época de ajuste fino.
- Entrenamiento de clasificadores de memorización: usar las secuencias memorizadas como conjunto de etiquetas positivas para el clasificador descrito en el paper.
- Auditoría de privacidad: evaluar técnicas de extracción de datos de entrenamiento y medir la tasa de memorización en modelos pequeños.
- Estudio de contaminación de datos: comprobar si textos de dominio público aparecen literalmente en las salidas del modelo.
- Investigación sobre olvido automático (machine unlearning): emplear el modelo como caso controlado con memorización conocida para probar técnicas de eliminación.
- Docencia y experimentación: ejemplo reproducible y de bajo coste (1,5B parámetros) para cursos sobre privacidad en aprendizaje automático.
- Reproducibilidad de resultados: comparar con la Run 2 del mismo estudio para validar metodologías de predicción de memorización.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 3,1 GB de pesos más memoria para el contexto y el runtime (en torno a 4-5 GB en total).
- En cuantización de 8 bits: alrededor de 1,6 GB; en 4 bits, alrededor de 0,9-1 GB.
- GPU recomendadas: cualquier GPU consumer con 6 GB o más (RTX 3060, RTX 4060, RTX 4090) para fp16; A100 o H100 no son necesarias dado el tamaño.
- Cabe en GPU consumer: sí, en la mayoría de tarjetas con 6 GB o más de VRAM.
- Opciones de despliegue: transformers, vLLM, llama.cpp (previa conversión a GGUF), Ollama y TGI, dado que el modelo es compatible con text-generation-inference y endpoints.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Proposito |
|---|---|---|---|---|
| qwen2.5-1.5b-pg19-run1 | 1,54B | no disponible | Apache 2.0 | Investigacion de memorizacion |
| Qwen/Qwen2.5-1.5B | 1,54B | 32.768 tokens (segun el modelo base original) | Apache 2.0 | Uso general |
| qwen2.5-1.5b-pg19-run2 | 1,54B | no disponible | Apache 2.0 | Validacion del clasificador (mismo estudio) |

No se dispone de datos de rendimiento comparativo en la información proporcionada; la comparación se limita a tamaño, licencia y propósito.

## Limitaciones y advertencias

- Modelo de investigación: no está pensado para uso en producción ni como asistente general.
- Memorización deliberada: reproduce secuencias de PG-19, lo que implica riesgo de filtración de datos de entrenamiento y de respuestas literalmente copiadas.
- Sesgos: hereda los sesgos del modelo base Qwen2.5-1.5B y del corpus PG-19 (libros antiguos de dominio público, con posible sesgo histórico y cultural).
- Riesgo de alucinación: presente, como en cualquier modelo de 1,5B parámetros; no se ha evaluado en la información disponible.
- Contexto: el ajuste fino usó secuencias de 128 tokens; el comportamiento con contextos largos no está documentado.
- Idiomas: no se especifican; probablemente limitado al inglés por el corpus PG-19.
- Licencia Apache 2.0 permite uso comercial, pero el propósito del modelo y su comportamiento memorístico lo desaconsejan para aplicaciones reales.
- No se documentan evaluaciones de seguridad ni de alineamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jaydeepb/qwen2.5-1.5b-pg19-run1
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B
- Dataset PG-19: https://huggingface.co/datasets/emozilla/pg19
- Paper: https://arxiv.org/abs/2611.38437
