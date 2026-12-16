# leok7v/sr-corrnet-ss

## Resumen

SR-CorrNet es un modelo de separación de fuentes de voz (speech separation) para una sola canal, capaz de separar entre 2 y 5 voces que se solapan en una mezcla de audio muestreada a 8 kHz. El modelo original fue desarrollado por Uihyeop Shin y entrenado sobre el corpus WSJ0-2/3/4/5mix. Esta ficha corresponde a un repackaging realizado por el usuario leok7v, que convierte los 250 tensores de pesos del checkpoint original `model.pt` a un único archivo `safetensors` en coma flotante de 32 bits, eliminando los contadores de perfilado (`total_ops`, `total_params`) sin modificar ningún peso.

El modelo es relevante porque su formato `safetensors` y sus variantes cuantizadas (f16, q8_0 y q4_0 con bloques de 32) permiten su lectura directa desde código C puro (`ss.c` del repositorio `leok7v/talk`), ofreciendo los mismos samples que la implementación de PyTorch con una tolerancia de aproximadamente 1e-5. El modelo completo ocupa 56,2 MB en fp32 y puede reducirse hasta 8,8 MB en cuantización de 4 bits, lo que lo hace apto para despliegue en entornos con recursos muy limitados.

La arquitectura subyacente es SR-CorrNet (descrita en arXiv:2603.29097), un modelo de separación de habla de tipo red convolucional/correlacional. El contexto de entrenamiento (WSJ0) está licenciado por la LDC bajo sus propios términos, mientras que el modelo se distribuye bajo licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SR-CorrNet (red neuronal para separación de habla, según arXiv:2603.29097) |
| Parametros totales | no disponible (250 tensores de pesos; el conteo exacto no se indica) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de audio, no de texto; procesa ventanas de audio a 8 kHz) |
| Tipos de cuantizacion | fp32 (32-bit float), f16 (16-bit float), q8_0 (8 bits, bloques de 32), q4_0 (4 bits, bloques de 32) |
| Idiomas soportados | no disponible (modelo de audio; el idioma depende del corpus WSJ0, inglés) |
| Licencia | MIT |
| Formato de pesos | safetensors (un único archivo; variantes fp32, f16, q8_0 y q4_0) |

## Arquitectura y entrenamiento

SR-CorrNet es una red neuronal diseñada específicamente para la separación de habla en un solo canal (single-channel speech separation). El modelo original fue entrenado sobre el corpus WSJ0-2/3/4/5mix, que contiene mezclas de 2 a 5 hablantes solapados a una frecuencia de muestreo de 8 kHz. La arquitectura se describe en el paper arXiv:2603.29097 y el código de referencia está disponible en `github.com/dmlguq456/SR_CorrNet_SS`.

El checkpoint original contiene 250 tensores de pesos. En este repackaging, esos tensores se escriben como flotantes de 32 bits en `sr-corrnet-ss-2-5spk.safetensors`. Las variantes más estrechas empaquetan las matrices de los productos en filas con bloques de 32 (formatos Q8_0 y Q4_0 de GGUF), mientras que los tensores pequeños permanecen en 32 bits. No se ha modificado ningún peso respecto al checkpoint original; solo se ha cambiado el formato de almacenamiento y se han eliminado los contadores de perfilado. No se dispone de información sobre el número de tokens de entrenamiento ni sobre si se aplicaron técnicas de RLHF/DPO (no aplica a un modelo de audio).

## Capacidades

- Separación de habla en un solo canal para mezclas de 2 a 5 hablantes solapados.
- Procesamiento de audio a 8 kHz (frecuencia de muestreo del corpus WSJ0).
- Inferencia en formato safetensors legible desde C puro (`ss.c`), con resultados equivalentes a PyTorch a ~1e-5.
- Cuantización a f16, q8_0 y q4_0 para reducir el tamaño del modelo manteniendo la calidad de separación (q8_0 equivalente a PyTorch; q4_0 con ~4 dB menos de ganancia SI-SDR).
- No es un modelo de texto: no soporta generación de lenguaje, tool calling, agentes ni razonamiento multi-paso.
- No dispone de capacidades multilingües en el sentido de modelos de lenguaje; el rendimiento depende del dominio acústico de WSJ0 (inglés).

## Casos de uso

- Separación de grabaciones de reuniones: el modelo puede tomar una mezcla mono de 8 kHz con varios participantes solapados y devolver hasta 5 pistas separadas, útil para transcripción posterior con un ASR.
- Preprocesado para reconocimiento automático de habla (ASR): al separar voces solapadas antes de pasar el audio a un reconocedor, se reduce la tasa de error en entornos con múltiples hablantes; la model card indica que un reconocedor leyó cada voz separada sin errores en las cuatro variantes.
- Sistemas embebidos y dispositivos de borde: con la variante q4_0 de 8,8 MB o q8_0 de 15,7 MB, el modelo cabe en microcontroladores o DSPs con memoria limitada y puede integrarse en pipelines de audio en tiempo real.
- Transcripción de llamadas de centro de atención: separar las voces de agente y cliente en grabaciones mono de 8 kHz para generar transcripciones atribuidas a cada hablante.
- Análisis forense de audio: aislar voces individuales en grabaciones con múltiples hablantes solapados para su posterior identificación o análisis.
- Integración en herramientas de código abierto en C: al leer el safetensors directamente desde `ss.c`, el modelo puede incrustarse en aplicaciones nativas sin dependencias de PyTorch, reduciendo el peso del despliegue.
- Evaluación de calidad de separación en investigación: las variantes cuantizadas permiten medir el impacto de la cuantización (fp32/f16/q8_0 equivalentes; q4_0 con ~4 dB menos de ganancia SI-SDR) en un pipeline reproducible.

## Benchmarks y rendimiento

La model card proporciona una medición concreta sobre una mezcla de 2 voces sintéticas de 3,27 s:

| Variante | Tamaño | Ganancia SI-SDR (2 voces) |
|---|---|---|
| fp32 (`sr-corrnet-ss-2-5spk.safetensors`) | 56,2 MB | +16,4 y +16,9 dB (como PyTorch) |
| f16 (`...-f16.safetensors`) | 28,6 MB | +16,4 y +16,9 dB (como PyTorch) |
| q8_0 (`...-q8_0.safetensors`) | 15,7 MB | +16,4 y +16,9 dB (como PyTorch) |
| q4_0 (`...-q4_0.safetensors`) | 8,8 MB | +12,1 y +13,1 dB (~4 dB menos) |

No se han publicado resultados de benchmarks adicionales (por ejemplo, SDR/SI-SDR sobre WSJ0-2/3/4/5mix completos) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; por el tamaño del modelo (56,2 MB en fp32, 8,8 MB en q4_0), el requisito de memoria es muy bajo y cabe en cualquier GPU consumer o incluso en CPU.
- GPU recomendadas: no se especifican; cualquier GPU con al menos unos cientos de MB de memoria libre es suficiente. El modelo está pensado para ejecutarse en C puro, por lo que la CPU es una opción viable.
- Cabe en GPU consumer: sí, en cualquier GPU consumer (el modelo completo pesa 56,2 MB en fp32).
- Opciones de despliegue: lectura directa del safetensors desde `ss.c` (repositorio `leok7v/talk`); el código original de PyTorch está en `github.com/dmlguq456/SR_CorrNet_SS`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de audio de este tipo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada. El modelo base `shinuh/sr-corrnet-ss-1ch-wsj-var-2-5spk` es la única referencia directa, y esta ficha describe un repackaging del mismo con pesos idénticos en formato safetensors y variantes cuantizadas. No se han encontrado comparativas con otros modelos de separación de habla (por ejemplo, Conv-TasNet, SepFormer o DPRNN) en la información disponible.

## Limitaciones y advertencias

- El modelo está entrenado exclusivamente sobre WSJ0 (inglés, 8 kHz); su rendimiento fuera de ese dominio acústico o en otros idiomas no está garantizado.
- La variante q4_0 pierde aproximadamente 4 dB de ganancia SI-SDR respecto a fp32/f16/q8_0, por lo que no es adecuada para aplicaciones que requieran máxima calidad de separación.
- El modelo es un repackaging no afiliado ni respaldado por los autores originales; los cambios se limitan al formato de almacenamiento y a la eliminación de contadores de perfilado, sin modificar pesos.
- El corpus de entrenamiento WSJ0 está licenciado por la LDC bajo sus propios términos; el uso comercial del modelo puede estar sujeto a restricciones derivadas de esa licencia, aunque el modelo en sí se distribuye bajo MIT.
- No es un modelo de lenguaje: no soporta generación de texto, tool calling, agentes ni razonamiento; no debe evaluarse con benchmarks de LLM.
- El riesgo de alucinación no aplica en el sentido de modelos generativos de texto; sin embargo, la separación puede producir artefactos o voces residuales en mezclas muy densas (5 hablantes) o con ruido.
- No se dispone de información sobre sesgos del modelo ni sobre su comportamiento en condiciones de audio real (reverberación, ruido de fondo) más allá de la mezcla sintética reportada.

## Enlaces

- Hugging Face: https://huggingface.co/leok7v/sr-corrnet-ss
- Modelo base: https://huggingface.co/shinuh/sr-corrnet-ss-1ch-wsj-var-2-5spk
- Código original: https://github.com/dmlguq456/SR_CorrNet_SS
- Paper: https://arxiv.org/abs/2603.29097
- Implementación en C: https://github.com/leok7v/talk
