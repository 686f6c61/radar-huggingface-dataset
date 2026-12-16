# GCSA-AiLab/Spark-X2.5-4B-Abliterixed

## Resumen

Spark-X2.5-4B-Abliterixed es una variante comunitaria no oficial de XHToken/Spark-X2.5-4B, un modelo de lenguaje denso de 4B parámetros orientado a generación de texto en local y con soporte declarado para más de 200 idiomas. La publica GCSA-AiLab como derivado de la familia "Abliterix v24 trial 3", una línea experimental que modifica el comportamiento de rechazo del modelo base mediante técnicas de abliteración.

El modelo subyacente se entrenó con aproximadamente 20 billones (20T) de tokens y posteriormente se ajustó mediante aprendizaje por refuerzo y destilación desde múltiples profesores para reforzar razonamiento, programación, seguimiento de instrucciones y uso de herramientas. Su arquitectura combina 27 capas de atención de ventana deslizante con 9 capas de atención completa (una cada tres), lo que reduce el coste computacional en documentos largos y permite una ventana de contexto nativa de hasta 1.048.576 tokens.

La relevancia de esta ficha radica en que el repositorio ofrece pesos en BF16, FP8 y NVFP4 con licencia Apache-2.0, lo que facilita el despliegue en vLLM y en GPUs de consumo, aunque la modificación del comportamiento de rechazo introduce riesgos de seguridad que deben evaluarse antes de usarlo en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con atención híbrida: 36 capas (27 de ventana deslizante y 9 de atención completa) |
| Parametros totales | ~4,11B en BF16 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | Hasta 1.048.576 tokens (contexto nativo del modelo base) |
| Tipos de cuantizacion | BF16, FP8, NVFP4 (compressed-tensors) |
| Idiomas soportados | Más de 200 según el modelo base; no se detalla la lista |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (carpetas BF16, FP8 y NVFP4) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 36 capas con ~4,11B parámetros. La innovación arquitectónica principal es la intercalación de atención: cada tres capas de ventana deslizante se inserta una capa de atención global completa, lo que limita el coste cuadrático en secuencias largas sin perder acceso a información global. El preentrenamiento abarcó aproximadamente 20 billones de tokens, seguido de una fase de aprendizaje por refuerzo y destilación desde varios modelos profesores para mejorar razonamiento, código, seguimiento de instrucciones y tool use.

Sobre esa base, GCSA-AiLab aplica una modificación de tipo abliterix (abliteración) orientada a alterar el comportamiento de rechazo del modelo. La model card no detalla la metodología exacta, el número de pasos de ajuste ni los datos empleados en esa fase; se indica únicamente que se trata de un derivado experimental de la familia Abliterix v24 trial 3. No se documentan datos sobre RLHF/DPO específicos de esta variante ni sobre la composición del dataset de entrenamiento.

## Capacidades

- Generación de texto en más de 200 idiomas según las especificaciones del modelo base.
- Razonamiento, matemáticas y programación reforzados mediante RL y destilación multi-profesor.
- Seguimiento de instrucciones y conversaciones multi-turno.
- Soporte de tool calling / function calling, según las capacidades declaradas del modelo base.
- Uso en agentes y razonamiento multi-paso, derivado del ajuste para tool use.
- Ventana de contexto muy larga (hasta 1.048.576 tokens) apta para documentos extensos.
- Comportamiento de rechazo modificado experimentalmente (abliteración), lo que puede alterar las salvaguardas del modelo original.
- No se declaran capacidades de visión, audio ni modo de razonamiento extendido en la información disponible.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto largo gracias a su ventana de hasta 1.048.576 tokens, manteniendo el hilo de una incidencia extensa sin truncar el historial.
- Generación de código en producción: su ajuste para programación y tool calling permite integrarlo en pipelines de CI/CD para autocompletar, revisar o generar pruebas unitarias, con pesos FP8 para reducir VRAM en servidores.
- Procesamiento de documentos largos: resumen, extracción de entidades y preguntas sobre contratos, informes o expedientes de cientos de miles de tokens aprovechando la atención híbrida.
- Asistentes locales multilingües: despliegue en equipos de desarrollo con Ollama o llama.cpp para asistencia en más de 200 idiomas sin depender de la nube.
- Agentes de automatización de tareas: encadenamiento de llamadas a herramientas (APIs, búsqueda, cálculo) gracias al soporte de function calling y razonamiento multi-paso.
- Investigación sobre seguridad y alineación: la variante abliterada sirve para estudiar cómo cambia el comportamiento de rechazo y evaluar mecanismos de salvaguarda en modelos de 4B.
- Evaluación comparativa de cuantizaciones: el repositorio ofrece BF16, FP8 y NVFP4, útil para medir el impacto de la cuantización en calidad y latencia antes de elegir un formato de despliegue.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~8-9 GB en BF16 para el modelo completo; ~4-5 GB en FP8; ~2,5-3,5 GB en NVFP4 (estimaciones aproximadas según el tamaño de 4,11B parámetros, no confirmadas por el autor).
- GPU recomendadas: A100, H100 o L40S para servidores con vLLM y contextos muy largos; RTX 4090 o RTX 3090 para uso local en BF16/FP8.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más en FP8/NVFP4 y con 12 GB o más en BF16; el contexto largo exige más memoria por la caché KV.
- Opciones de despliegue: vLLM (etiqueta explícita en el repositorio), transformers, y previsiblemente llama.cpp/Ollama si se generan GGUF a partir de los safetensors (no se incluyen GGUF en el repo).
- Latencia y throughput estimados: no disponibles; dependen de la GPU, la cuantización y la longitud de contexto.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Spark-X2.5-4B-Abliterixed | ~4,11B denso | 1.048.576 tokens | Apache-2.0 | HF (BF16, FP8, NVFP4) |
| XHToken/Spark-X2.5-4B | ~4,11B denso | 1.048.576 tokens | Apache-2.0 | HF (modelo base oficial) |
| Llama 3.2 3B | ~3,2B denso | 128.000 tokens | Llama 3.2 Community License | HF |
| Qwen2.5-3B | ~3,1B denso | 32.768 tokens | Apache-2.0 | HF |

La ventaja diferencial de esta variante frente a alternativas de tamaño similar es la ventana de contexto de un millón de tokens y la disponibilidad de pesos NVFP4 para GPUs Blackwell; su principal diferencia frente al modelo base es la modificación del comportamiento de rechazo, que no está cuantificada en benchmarks públicos.

## Limitaciones y advertencias

- La abliteración modifica el comportamiento de rechazo de forma experimental y puede degradar las salvaguardas del modelo original; hay que validar las salidas y los filtros de seguridad antes de usarlo en producción.
- Riesgo de alucinación propio de un modelo de 4B parámetros, especialmente en tareas de conocimiento factual y contextos muy largos.
- La ventana de 1.048.576 tokens es una especificación del modelo base; el contexto realmente usable depende de la memoria disponible y del runtime.
- No se detalla la lista de idiomas ni su calidad relativa; el soporte de más de 200 idiomas es una declaración del modelo base sin evaluación publicada.
- No hay benchmarks publicados para esta variante, por lo que no se puede confirmar que conserve el rendimiento del modelo original tras la modificación.
- La licencia Apache-2.0 permite uso comercial, pero el autor advierte de que se cumplan las leyes aplicables y los términos del upstream.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validación comunitaria ni mantenimiento demostrado.
- El tamaño del repo (38,1 GB) incluye varias cuantizaciones; hay que seleccionar la carpeta adecuada para evitar descargas innecesarias.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed
- Modelo base oficial: https://huggingface.co/XHToken/Spark-X2.5-4B
- Configuración del modelo base: https://huggingface.co/XHToken/Spark-X2.5-4B/blob/main/config.json
- Licencia upstream: https://huggingface.co/XHToken/Spark-X2.5-4B/blob/main/LICENSE
- Guía en inglés: https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed/blob/main/docs/en.md
- Guía en chino simplificado: https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed/blob/main/docs/zh-CN.md
- Guía en chino tradicional: https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed/blob/main/docs/zh-TW.md
- Guía en japonés: https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed/blob/main/docs/ja.md
- Guía en coreano: https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed/blob/main/docs/ko.md
- Guía en francés: https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed/blob/main/docs/fr.md
- Guía en portugués: https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed/blob/main/docs/pt.md
- Detalles técnicos (inglés): https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed/blob/main/docs/technical-en.md
- Detalles técnicos (chino simplificado): https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed/blob/main/docs/technical-zh-CN.md
- Pesos BF16: https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed/tree/main/BF16
- Pesos FP8: https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed/tree/main/FP8
- Pesos NVFP4: https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed/tree/main/NVFP4
