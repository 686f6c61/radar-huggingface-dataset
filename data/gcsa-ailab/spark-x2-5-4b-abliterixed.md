# GCSA-AiLab/Spark-X2.5-4B-Abliterixed

## Resumen

Spark-X2.5-4B-Abliterixed es una variante comunitaria no oficial del modelo XHToken/Spark-X2.5-4B, publicada por GCSA-AiLab. Se trata de un modelo denso de 4.110 millones de parámetros en BF16, con 36 capas y una arquitectura que intercala atención de ventana deslizante con atención global completa (una capa global cada tres de ventana deslizante), lo que reduce el coste computacional en documentos largos. Está pensado para generación de texto local y multilingüe, con soporte nativo de hasta 1.048.576 tokens de contexto según las especificaciones del modelo original.

La característica distintiva de esta derivación es la aplicación de técnicas de tipo "abliterix" (familia Abliterix v24 trial 3) destinadas a modificar el comportamiento de rechazo del modelo original. Esto implica que los mecanismos de seguridad y filtrado del modelo base se han debilitado de forma experimental, por lo que el autor recomienda explícitamente su uso en investigación, pruebas controladas o entornos supervisados, evitando el despliegue directo en producción o en aplicaciones de cara al público.

El repositorio funciona como archivo público de la familia, con variantes cuantizadas en BF16, FP8 y NVFP4 empaquetadas con `compressed-tensors` para su uso en vLLM. La licencia Apache-2.0 del modelo base se mantiene en esta derivación.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso con atención híbrida: 27 capas de ventana deslizante y 9 capas de atención global completa (1 global cada 3 deslizantes) |
| Parámetros totales | ~4,11 mil millones (BF16) |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | Hasta 1.048.576 tokens (especificación nativa del modelo base; el contexto usable depende del archivo, runtime y memoria) |
| Tipos de cuantización | BF16, FP8, NVFP4 |
| Idiomas soportados | Más de 200 idiomas según el modelo original |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (con `compressed-tensors` para FP8/NVFP4) |

## Arquitectura y entrenamiento

La arquitectura de Spark-X2.5-4B es un transformer denso de 36 capas que combina 27 capas de atención de ventana deslizante con 9 capas de atención global completa, colocando una capa global después de cada tres capas deslizantes. Este diseño reduce el coste computacional al procesar documentos extensos mientras mantiene la capacidad de atención de largo alcance. El contexto nativo declarado alcanza 1.048.576 tokens, aunque el uso efectivo depende del formato de pesos, el motor de inferencia y la memoria disponible.

El modelo base fue preentrenado con aproximadamente 20 billones de tokens y posteriormente ajustado mediante aprendizaje por refuerzo y destilación desde múltiples profesores, con foco en razonamiento, generación de código, seguimiento de instrucciones y uso de herramientas. Esta derivación concreta, publicada por GCSA-AiLab, aplica modificaciones experimentales de la familia Abliterix v24 trial 3 sobre el modelo base para alterar su comportamiento de rechazo; no se documentan reentrenamientos adicionales ni cambios en la arquitectura por parte del derivador.

## Capacidades

- Generación de texto en más de 200 idiomas, según las especificaciones del modelo base.
- Razonamiento de propósito general y seguimiento de instrucciones, reforzados mediante aprendizaje por refuerzo y destilación desde múltiples profesores.
- Generación de código y asistencia de programación.
- Uso de herramientas (tool calling / function calling), habilitado durante el ajuste del modelo base.
- Capacidad de procesamiento de documentos largos gracias a la ventana de contexto de hasta 1.048.576 tokens y al diseño de atención híbrida.
- Comportamiento de rechazo modificado experimentalmente (abliteración): el modelo tiende a responder a solicitudes que el modelo base rechazaría.
- Solo entrada y salida de texto; no se documentan capacidades de visión ni de audio.
- No se documenta un modo de razonamiento explícito con etiquetas think ni funcionalidades de agente de múltiples pasos más allá del soporte de tool calling del modelo base.

## Casos de uso

- Investigación sobre seguridad y alineación: comparar las respuestas del modelo original y de la versión abliterada ante el mismo conjunto de prompts permite estudiar cómo cambia el comportamiento de rechazo tras este tipo de intervenciones técnicas.
- Análisis de documentos extensos en local: la ventana de hasta 1.048.576 tokens y la atención híbrida permiten resumir y extraer información de informes o libros completos sin segmentación agresiva.
- Evaluación de cuantizaciones: el repositorio ofrece versiones BF16, FP8 y NVFP4; un equipo puede medir la degradación de calidad y el ahorro de memoria entre formatos en un mismo modelo.
- Procesamiento multilingüe en entornos controlados: con más de 200 idiomas declarados, puede emplearse para traducción, clasificación o resumen en idiomas poco cubiertos por modelos más pequeños, siempre con revisión humana.
- Asistencia de generación de código en entornos de laboratorio: el ajuste del modelo base con foco en programación y tool calling permite integrarlo en prototipos de asistente de desarrollo, sin exponerlo a producción.
- Pruebas de inferencia con vLLM: las variantes FP8 y NVFP4 empaquetadas con `compressed-tensors` están pensadas para servirse con vLLM; resultan útiles para validar pipelines de despliegue y comparar latencia y consumo de VRAM.
- Baterías de pruebas de robustez: sirve como modelo de referencia en experimentos sobre jailbreaks y respuestas no filtradas, midiendo tasas de cumplimiento de solicitudes sensibles con supervisión manual.
- Enseñanza e investigación académica: un modelo denso de ~4B con contexto muy largo es manejable en hardware académico para estudiar atención de ventana deslizante y estrategias de cuantización.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor no incluye métricas comparativas (MMLU, HumanEval, GSM8K u otras) ni para el modelo base ni para esta derivación.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: unos 8-9 GB de pesos de modelo (no se publican cifras oficiales; estimación a partir de ~4,11B parámetros en BF16), más KV cache proporcional al contexto; con contextos muy largos (hasta ~1M tokens) la KV cache crece de forma lineal con la secuencia y puede superar con creces el tamaño de los pesos.
- Variantes cuantizadas: FP8 y NVFP4 reducen el peso de los pesos a aproximadamente la mitad y a un cuarto respectivamente del tamaño en BF16 (estimación; el autor no publica cifras exactas por archivo).
- GPU consumer: con las variantes cuantizadas, el modelo puede caber en GPU consumer de 8-12 GB (por ejemplo, RTX 4070 / RTX 4080 en FP8 o NVFP4) para contextos moderados; en BF16 es probable que requiera GPU de gama alta consumer o profesional (24 GB en adelante) para no degradar con el contexto.
- GPU recomendadas: se citan A100, A800, H100 y RTX 4090 como piezas habituales para modelos de este tamaño en producción; el repo indica vLLM como framework compatible, pero no se publican latencias ni throughput.
- Opciones de despliegue: vLLM (etiqueta oficial del repo con `compressed-tensors`), y por la familia de pesos safetensors y transformers; no se documenta soporte oficial de llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Spark-X2.5-4B-Abliterixed (esta derivación) | ~4,11B denso | Hasta 1.048.576 tokens | Apache-2.0 | Derivación comunitaria con rechazo modificado experimentalmente; D=0 descargas, 0 likes en HF |
| Spark-X2.5-4B (original, XHToken) | ~4,11B denso | Hasta 1.048.576 tokens | Apache-2.0 | Modelo base oficial; mantiene los filtros de seguridad originales |
| Qwen2.5-4B / Qwen3-4B | ~4B denso | 128K tokens (según versión) | Apache-2.0 (Qwen2.5-4B) | El contexto oficial es menor que el del Spark; se referencia a título orientativo, no verificado para este repositorio |
| Llama-3.1-8B-Instruct | 8B denso | 128K tokens | Llama 3.1 Community License | Licencia más restrictiva para uso comercial; doble tamaño de parámetros |

Nota: las cifras de los modelos alternativos son orientativas a partir de sus fichas oficiales; no se dispone de datos de benchmarks publicados por el autor de esta derivación para hacer una comparación cuantitativa.

## Limitaciones y advertencias

- Filtrado de seguridad reducido: el propio autor advierte de que el comportamiento de rechazo se ha alterado experimentalmente y de que el modelo puede generar contenido sensible, controvertido o inapropiado. No se recomienda su uso en aplicaciones de cara al público, con menores ni en entornos que exijan alta seguridad.
- Sin garantías de seguridad por defecto: la model card indica que esta versión no ha pasado por un proceso de optimización de seguridad y que GCSA-AiLab no se responsabiliza de las consecuencias de su uso.
- Riesgo de alucinación: no se documentan tasas de alucinación ni evaluaciones de fiabilidad; al ser un modelo de ~4B, la probabilidad de errores factuales es relevante y requiere verificación.
- Contexto: aunque la especificación nativa declara hasta 1.048.576 tokens, el contexto usable depende del archivo, el runtime y la memoria; no se verifica el rendimiento real en ventanas de 1M tokens.
- Idiomas: el modelo base declara más de 200 idiomas, pero no se publica una lista ni evaluación por idioma; la calidad en español y otras lenguas no está verificada en esta derivación.
- Licencia: Apache-2.0 permite uso comercial, pero es imprescindible cumplir con las condiciones del modelo base XHToken/Spark-X2.5-4B; las restricciones de la licencia original prevalecen sobre la derivación.
- Naturaleza experimental y comunitaria: el repo tiene 0 descargas y 0 likes, y el propio autor la etiqueta como archivo público de versiones de prueba; no hay garantía de mantenimiento ni de calidad de cuantización más allá de lo que documente el repositorio.
- Tamaño del repositorio: 38,1 GB en total al empaquetar las tres variantes (BF16, FP8, NVFP4); descargar el repo completo es ineficiente y el autor recomienda descargar solo la variante deseada.
- Documentación mixta en inglés y chino con avisos de responsabilidad legal y ética: el uso debe verificarse frente a la legislación aplicable por el usuario.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed
- Modelo base oficial: https://huggingface.co/XHToken/Spark-X2.5-4B
- Configuración oficial del modelo base: https://huggingface.co/XHToken/Spark-X2.5-4B/blob/main/config.json
- Licencia del modelo base: https://huggingface.co/XHToken/Spark-X2.5-4B/blob/main/LICENSE
- Variante NVFP4: https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-NVFP4
- Variante FP8: https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-FP8
- Variante BF16: https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-BF16
- Guía de uso en inglés: https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-Archive/blob/main/docs/en.md
- Guía de uso en chino simplificado: https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-Archive/blob/main/docs/zh-CN.md
- Guía de uso en chino tradicional: https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-Archive/blob/main/docs/zh-TW.md
- Guía de uso en japonés: https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-Archive/blob/main/docs/ja.md
- Guía de uso en coreano: https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-Archive/blob/main/docs/ko.md
- Guía de uso en francés: https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-Archive/blob/main/docs/fr.md
- Guía de uso en portugués: https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-Archive/blob/main/docs/pt.md
- Detalles técnicos en inglés: https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-Archive/blob/main/docs/technical-en.md
- Detalles técnicos en chino simplificado: https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-Archive/blob/main/docs/technical-zh-CN.md
