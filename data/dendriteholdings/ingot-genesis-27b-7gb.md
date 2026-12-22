# dendriteholdings/Ingot-genesis-27B-7GB

## Resumen

Ingot genesis 27B (7 GB) es una cuantización GGUF de Qwen3.8-27B, el modelo base de 27B de Alibaba Cloud, publicada por dendriteholdings como punto de partida de la competición Ingot de la subred 97 de Bittensor. No se trata de un modelo entrenado desde cero, sino de una conversión de Unsloth (`Qwen3.8-27B-UD-IQ1_M.gguf`) reempaquetada con la cabecera y los metadatos de la competición para que un primer retador tenga una referencia que superar.

El archivo pesa 6.751.283.520 bytes y ocupa 6.740.289.536 bytes en memoria, por debajo del límite de 7.200.000.000 bytes impuesto por la competición. Conserva 755 de los 851 tensores de forma idéntica a los de Unsloth, mientras que 96 tensores pequeños (`ssm_alpha`, `ssm_beta`) se almacenan en BF16 sin cuantizar, tal como exigen las reglas. La licencia es Apache 2.0, heredada del modelo base.

Su relevancia es acotada pero concreta: sirve como referencia reproducible para evaluar cuantizaciones extremas de un modelo de 27B en menos de 7 GB, y como ejemplo de cómo se conforma un GGUF a una especificación de competición sin reentrenar pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen/Qwen3.8-27B; la model card menciona tensores `ssm_alpha` y `ssm_beta`, compatibles con capas de estado recurrente) |
| Parametros totales | 26.895.998.464 (26,9B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF IQ1_M (Unsloth UD-IQ1_M); 96 tensores pequeños en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (6.751.283.520 bytes; 6.740.289.536 bytes en memoria) |

## Arquitectura y entrenamiento

La ficha del autor no describe la arquitectura interna del modelo base más allá de la referencia a Qwen3.8-27B. Los metadatos de la competición conservan arquitectura, tokenizador y plantilla de chat del modelo original. La presencia de tensores `ssm_alpha` y `ssm_beta` entre los 96 tensores que la competición mantiene sin cuantizar sugiere componentes de tipo SSM o híbridos en el modelo base, aunque no se detalla su configuración.

No hay información sobre datos de entrenamiento, número de tokens, composición del dataset ni fases de RLHF o DPO. El proceso de publicación es puramente de conversión: se parte de `Qwen3.8-27B-UD-IQ1_M.gguf` de Unsloth (revisión `4af51b35`) y se reescribe con `scripts/conform_gguf.py --plain` para aplicar la cabecera de la competición. De los 851 tensores, 755 son idénticos byte a byte a los de Unsloth y 96 se almacenan en BF16. El sha256 del archivo es `896a63957d15189b4f8cf84f28bfd90fd3d53f42b22f4af25ea5d9b6433128dc`.

## Capacidades

- Generación de texto conversacional: el repositorio está etiquetado como `conversational` y conserva la plantilla de chat del modelo base.
- Compatibilidad con endpoints: la etiqueta `endpoints_compatible` indica que el GGUF puede servirse mediante endpoints compatibles con la API de chat.
- Razonamiento y código: heredados del modelo base Qwen3.8-27B, aunque la cuantización IQ1_M degrada la calidad de forma significativa y no hay evaluaciones publicadas que lo cuantifiquen.
- Tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible; el campo de idiomas del Hub está vacío.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Referencia de competición: el caso de uso principal es servir como modelo "a batir" en la subred 97 de Bittensor. Un participante ejecuta este GGUF con el fork `DendriteLabs/llama.cpp` y compara su rendimiento con el de su propia cuantización bajo el límite de 7,2 GB.
- Validación de pipelines de cuantización: permite comprobar que una herramienta de conformado GGUF produce un archivo que carga y genera texto correctamente, comparando tensor a tensor contra el original de Unsloth.
- Despliegue en entornos con memoria muy restringida: con 6,7 GB en memoria, cabe en GPUs de consumo de 8 GB (por ejemplo, RTX 3070/4060 Ti de 8 GB) para pruebas de generación de texto conversacional.
- Pruebas de robustez de cuantización extrema: útil para medir cuánto degrada IQ1_M las capacidades de un modelo de 27B en tareas de razonamiento o código, estableciendo una cota inferior de calidad.
- Evaluación de compatibilidad de servidores: al estar etiquetado como `endpoints_compatible`, sirve para verificar que un servidor de inferencia (llama.cpp, Ollama u otros basados en GGUF) acepta la cabecera y la plantilla de chat personalizadas de la competición.
- Reproducibilidad de experimentos: el sha256 y el número exacto de bytes permiten verificar que una descarga coincide con la referencia publicada antes de lanzar comparativas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 6,7 GB en memoria según la propia model card (6.740.289.536 bytes), más la memoria de contexto y el overhead del runtime.
- GPU recomendadas: no se especifican en la información disponible. Por tamaño, el modelo cabe en GPUs de consumo de 8 GB o más.
- Cabe en GPU de consumo: sí, en tarjetas con al menos 8 GB de VRAM (por ejemplo, RTX 3060 Ti, 3070, 4060 Ti, 4070), siempre que se reserve margen para el contexto.
- Opciones de despliegue: el autor indica que funciona con el fork `DendriteLabs/llama.cpp`, que es el runtime usado por la evaluación de la competición. Al ser un GGUF estándar, debería ser compatible con otras herramientas basadas en llama.cpp, aunque no se confirma en la documentación.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion / tamano | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ingot genesis 27B (7 GB) | 26,9B | no disponible | GGUF IQ1_M, 6,75 GB | Apache 2.0 | Hugging Face (dendriteholdings) |
| Qwen3.8-27B (modelo base) | 26,9B | no disponible | pesos completos | Apache 2.0 | Hugging Face (Qwen) |
| Qwen3.8-27B-GGUF (Unsloth) | 26,9B | no disponible | GGUF UD-IQ1_M y otras | Apache 2.0 | Hugging Face (unsloth) |

La diferencia entre los tres es de empaquetado, no de pesos: Ingot genesis es la variante IQ1_M de Unsloth con cabecera y metadatos de competición. No se dispone de datos de rendimiento comparativos.

## Limitaciones y advertencias

- La cuantización IQ1_M es extremadamente agresiva (aproximadamente 1 bit por peso en la mayoría de tensores); es esperable una degradación notable de la calidad frente al modelo base, aunque no hay mediciones publicadas.
- La model card no documenta sesgos, idiomas soportados ni comportamiento en tareas específicas.
- El riesgo de alucinación no está evaluado; en cuantizaciones de tan baja precisión suele aumentar.
- La longitud de contexto efectiva no está indicada; el espacio de contexto adicional compite con los 6,7 GB de pesos en GPUs de 8 GB.
- La licencia Apache 2.0 permite uso comercial, pero el modelo se publica como referencia de una competición; conviene revisar las reglas de la subred 97 de Bittensor antes de reutilizarlo en ese contexto.
- El autor indica que el modelo se ejecuta con el fork `DendriteLabs/llama.cpp`; no se garantiza compatibilidad con otras versiones de llama.cpp u otros runtimes.
- El repositorio tiene 106 descargas y 0 likes, y no incluye pipeline declarado ni idiomas; la documentación es mínima.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/dendriteholdings/Ingot-genesis-27B-7GB
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- GGUF de origen (Unsloth): https://huggingface.co/unsloth/Qwen3.8-27B-GGUF
- Fork de llama.cpp usado en la evaluación: https://github.com/DendriteLabs/llama.cpp
- Reglas y herramientas de la competición: https://theingot.ai/llms.txt
