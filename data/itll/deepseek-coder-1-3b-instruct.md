# ITLL/deepseek-coder-1.3b-instruct

## Resumen

DeepSeek Coder 1.3B Instruct es la variante afinada para instrucciones del modelo de lenguaje especializado en código de 1.300 millones de parámetros desarrollado por DeepSeek. Parte de la base deepseek-coder-1.3b-base, preentrenada desde cero sobre 2 billones de tokens con una composición del 87% de código y 13% de lenguaje natural en inglés y chino, y posteriormente ajustada sobre 2.000 millones de tokens de datos de instrucciones. Forma parte de una familia que abarca tamaños de 1.3B, 5.7B, 6.7B y 33B.

El modelo está diseñado para completado e infilling de código a nivel de proyecto, con una ventana de contexto de 16K tokens y una tarea de fill-in-the-blank que permite rellenar huecos en el código existente. Su tamaño reducido lo hace especialmente atractivo para despliegues con recursos limitados, inferencia en CPU o GPU de consumo, y escenarios de autocompletado en editores donde la latencia es crítica.

Este repositorio concreto (ITLL/deepseek-coder-1.3b-instruct) es una réplica del modelo original de DeepSeek publicada por el usuario ITLL, con pesos en formato safetensors y pytorch bajo la licencia DeepSeek. No aporta modificaciones técnicas respecto al original y no registra descargas ni interacciones en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama) |
| Parametros totales | 1.346.471.936 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 16.384 tokens (ventana de entrenamiento) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (pesos en safetensors y pytorch; conversiones a GGUF/AWQ no documentadas en este repo) |
| Idiomas soportados | Ingles y chino (composicion del corpus de entrenamiento); el codigo es multilingue |
| Licencia | DeepSeek Model License (license: other, license_name: deepseek); uso comercial permitido segun la model card |
| Formato de pesos | safetensors y pytorch (bin) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer decoder-only con atención causal estándar, alineada con la familia Llama, e incorpora un tokenizador propio de DeepSeek. El preentrenamiento se realizó desde cero sobre 2 billones de tokens con una mezcla del 87% de código y 13% de lenguaje natural en inglés y chino, empleando una ventana de 16K tokens y una tarea adicional de fill-in-the-blank (infilling) que habilita el completado de huecos en el código. La variante instruct se obtuvo mediante ajuste fino sobre 2.000 millones de tokens de datos de instrucciones, con una plantilla de chat que emplea el token especial `<|EOT|>` como fin de turno.

La innovación principal de la familia es el entrenamiento a nivel de proyecto con ventana de 16K y la tarea de infilling, que permite al modelo razonar sobre archivos completos y rellenar fragmentos de código en lugar de limitarse a la generación secuencial. No se documentan en la información disponible detalles sobre RLHF, DPO ni técnicas de decodificación especulativa para esta variante.

## Capacidades

- Generación de código en múltiples lenguajes de programación (Python, Java, C++, JavaScript, Go, entre otros).
- Completado de código a nivel de proyecto gracias a la ventana de 16K tokens.
- Infilling (fill-in-the-blank): relleno de fragmentos de código en posiciones intermedias.
- Razonamiento sobre instrucciones en formato conversacional multi-turno mediante plantilla de chat.
- Generación de explicaciones y documentación técnica a partir de código.
- Comprensión de instrucciones en inglés y chino.
- No se documenta soporte explícito de tool calling, function calling ni modo de razonamiento extendido en la información disponible.
- No se documenta soporte de visión ni audio.

## Casos de uso

- Autocompletado en editores de código: el modelo puede integrarse en extensiones de IDE para sugerir líneas y bloques completos en tiempo real, aprovechando su tamaño de 1.3B para mantener latencias bajas en GPU de consumo o incluso CPU.
- Relleno de código en refactorizaciones: la tarea de infilling permite insertar lógica nueva entre fragmentos existentes sin reescribir el archivo completo, útil en herramientas de migración de código.
- Generación de tests unitarios: dado un fragmento de función, el modelo produce casos de prueba en el mismo lenguaje, adecuado para pipelines de CI que requieren cobertura adicional.
- Asistente de documentación técnica: a partir de una firma de función o un módulo, genera docstrings y comentarios explicativos en inglés o chino.
- Traducción entre lenguajes de programación: conversión de fragmentos pequeños entre Python, Java o JavaScript en tareas de prototipado o migración parcial.
- Educación y aprendizaje de programación: explicación paso a paso de algoritmos y corrección de errores en entornos con recursos limitados, donde un modelo de 33B no es viable.
- Preprocesado en pipelines de datos: generación de código de transformación o expresiones SQL a partir de descripciones en lenguaje natural en flujos ETL.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible para esta réplica concreta. La model card original de DeepSeek Coder menciona resultados state-of-the-art en HumanEval, MultiPL-E, MBPP, DS-1000 y APPS para la familia, pero no se proporcionan cifras numéricas en la información facilitada, por lo que no se reproducen aquí.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 2,7 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica unos 4-6 GB para contextos moderados.
- Cuantización a 8 bits: alrededor de 1,4 GB de pesos; a 4 bits: alrededor de 0,7 GB, lo que permite ejecución en GPU de consumo de gama baja.
- GPU recomendadas: cualquier GPU con al menos 6 GB de VRAM en fp16 (RTX 3060, RTX 4060, RTX 2070); en cuantización 4 bits cabe en GPUs con 4 GB o incluso en CPU.
- Cabe en GPU de consumo: sí, en todas las RTX modernas y en muchas integradas con cuantización agresiva.
- Opciones de despliegue: transformers (con `trust_remote_code=True`), llama.cpp y Ollama mediante conversión a GGUF (no incluida en este repo), vLLM y TGI para serving con throughput alto.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| DeepSeek Coder 1.3B Instruct (este) | 1,3B | 16K | DeepSeek Model License (uso comercial permitido) | Hugging Face |
| DeepSeek Coder 5.7B Instruct | 5,7B | 16K | DeepSeek Model License | Hugging Face |
| CodeLlama 7B Instruct | 7B | 16K | Llama 2 Community License | Hugging Face, Meta |
| StarCoder2 3B | 3B | 16K | BigCode OpenRAIL-M | Hugging Face, BigCode |

La comparativa se limita a parámetros, contexto y licencia porque no se dispone de resultados de benchmarks numéricos en la información proporcionada. Frente a CodeLlama 7B y StarCoder2 3B, este modelo ofrece un tamaño menor con contexto comparable, lo que reduce los requisitos de hardware a costa de menor capacidad de razonamiento en tareas complejas.

## Limitaciones y advertencias

- Modelo de 1.3B parámetros: capacidad de razonamiento y de generación de código complejo notablemente inferior a variantes de 6.7B o 33B de la misma familia.
- Riesgo de alucinación en APIs, librerías y firmas de funciones, especialmente en lenguajes poco representados en el corpus.
- Sesgos derivados del corpus de entrenamiento (87% código, 13% lenguaje natural en inglés y chino); el soporte de otros idiomas naturales es limitado.
- Ventana de contexto de 16K tokens; entradas más largas requieren truncado o estrategias de chunking.
- Licencia DeepSeek Model License: permite uso comercial según la model card, pero conviene revisar el texto completo de LICENSE-MODEL antes de desplegar en producción.
- Este repositorio es una réplica de terceros (usuario ITLL) sin descargas ni validación comunitaria; para producción se recomienda usar el repositorio oficial deepseek-ai/deepseek-coder-1.3b-instruct.
- No se documenta soporte de tool calling ni de agentes multi-paso, por lo que no es adecuado para orquestación de herramientas sin capas adicionales.

## Enlaces

- Repositorio en Hugging Face (réplica): https://huggingface.co/ITLL/deepseek-coder-1.3b-instruct
- Repositorio oficial del modelo: https://huggingface.co/deepseek-ai/deepseek-coder-1.3b-instruct
- Repositorio GitHub de DeepSeek Coder: https://github.com/deepseek-ai/deepseek-coder
- Licencia del modelo: https://github.com/deepseek-ai/deepseek-coder/blob/main/LICENSE-MODEL
- Página principal de DeepSeek: https://www.deepseek.com/
- Demo de chat: https://coder.deepseek.com/
- Discord: https://discord.gg/Tc7c45Zzu5
- Contacto: agi_code@deepseek.com
