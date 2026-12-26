# Convergent-ch/Quasar-3.2-Math-8.1M

## Resumen

Quasar 3.2-Math-8.1M es un modelo de lenguaje de 8,1 millones de parametros desarrollado por Convergent, un laboratorio independiente con sede en Suiza. Se trata de un modelo especializado en aritmetica entrenado desde cero, disenado para resolver operaciones paso a paso con explicacion intermedia y una linea final de la forma "Answer: ...". Su funcion principal es demostrar que un modelo de menos de 10 millones de parametros puede ejecutarse en CPU y en dispositivos locales con precision alta en operaciones aritmeticas de rango medio.

La version 3.2 parte de Pico 1.3-Math y anade dos capacidades que el modelo base no resolvia en absoluto: sumas de cinco digitos y multiplicaciones de tres digitos por tres digitos. Segun el autor, ambos casos pasan de 0/20 a 20/20, manteniendo 419/420 (99,8 %) en el rango de pruebas anterior. Su relevancia actual es el nicho de inferencia local ultraligera: un modelo de 16,3 MB en GGUF F16 que ocupa una fraccion minima de memoria y usa un vocabulario de solo 512 tokens.

La arquitectura es un decodificador estilo Llama con 8 capas, tamano oculto 288, 6 cabezas de atencion y 6 cabezas KV, SwiGLU de 768 y RoPE, con contexto de 1.024 tokens e embeddings de entrada y salida compartidos. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decodificador estilo Llama (8 capas, hidden size 288, 6 cabezas / 6 cabezas KV, SwiGLU 768, RoPE) |
| Parametros totales | 8.114.976 (embeddings de entrada y salida compartidos) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | GGUF F16 (16,3 MB), pesos bf16 en safetensors; cuantizaciones adicionales no detalladas |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16) y GGUF (F16) |
| Vocabulario | 512 tokens (mismo tokenizer que Pico 1.3-Math) |
| Modelo base | Convergent-ch/Pico 1.3-Math |
| Fecha de publicacion | 2026-12-08 |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de tipo Llama con 8 capas, dimension oculta de 288, 6 cabezas de atencion y 6 de clave/valor, FFN SwiGLU con expansion 768 y embeddings rotatorios (RoPE), sin capa de salida independiente al compartir los embeddings de entrada y salida. El vocabulario es de apenas 512 tokens, herencia directa de Pico 1.3-Math, lo que reduce el coste del embedding y refuerza la especializacion en un dominio estrecho.

El entrenamiento es un ajuste fino de todos los pesos partiendo de Pico 1.3-Math: 3.221 pasos y 89,9 millones de tokens con secuencias de 1.024 tokens. Antes del ajuste se amplio el generador de problemas original para cubrir numeros de cinco digitos y multiplicaciones de tres digitos por tres digitos, generando aproximadamente 500.000 problemas nuevos y excluyendo de forma explicita los problemas de test. No se menciona uso de RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Resolucion de operaciones aritmeticas paso a paso: suma, resta, multiplicacion y division, con desglose de numeros en partes y registro de resultados parciales.
- Operaciones con parentesis y porcentajes.
- Problemas verbales cortos del estilo presente en los datos de entrenamiento.
- Sumas de hasta cinco digitos y multiplicaciones de hasta tres digitos por tres digitos con precision reportada del 100 % en las pruebas del autor.
- Generacion de texto explicativo intermedio terminado en una linea `Answer: ...`.
- Conversacion con plantilla de chat (chat template incluida en el Modelfile de Ollama).
- No dispone de tool calling, function calling, capacidades de agente, vision, audio ni modo de razonamiento extendido segun la informacion disponible.

## Casos de uso

- Comprobacion de operaciones aritmeticas en herramientas educativas offline: el modelo resuelve el calculo escribiendo cada paso parcial, lo que permite mostrar el desarrollo al estudiante sin conexion y con una huella de 16,3 MB.
- Validacion de calculos en aplicaciones de escritorio o moviles: integrado via llama.cpp u Ollama, actua como verificador local de expresiones aritmeticas y porcentajes, util cuando no se quiere enviar datos a un servicio externo.
- Evaluacion de tecnicas de entrenamiento en modelos diminutos: con 8,1 millones de parametros y 89,9 millones de tokens de ajuste, sirve como caso de estudio reproducible para investigar el impacto de ampliar el rango numerico en el generador de datos.
- Pruebas de despliegue en CPU y dispositivos con recursos minimos: como ejemplo de referencia para medir latencia y memoria en entornos sin GPU usando un GGUF F16 de 16,3 MB.
- Generacion de explicaciones didacticas de multiplicaciones largas: el modelo produce alrededor de 40 lineas para una multiplicacion de tres digitos por tres digitos, un formato util para material de aula que documente el metodo de descomposicion.
- Benchmark de cuantizacion y tokenizacion de vocabulario reducido: con un vocabulario de 512 tokens, permite comparar el rendimiento de transformers frente a llama.cpp y Ollama sobre un caso extremo de compresion de vocabulario.

## Benchmarks y rendimiento

Tabla de resultados reportada por el autor en la model card:

| Test | Pico 1.3-Math | Quasar 3.2-Math |
|---|---:|---:|
| Suma de 5 digitos (20 problemas) | 0/20 | 20/20 |
| Multiplicacion 3 digitos x 3 digitos (20 problemas) | 0/20 | 20/20 |
| Rango antiguo de pruebas, 420 problemas (numero final correcto) | 419/420 (99,8 %) | 419/420 (99,8 %) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el GGUF F16 pesa 16,3 MB y los pesos bf16 en safetensors equivalen aproximadamente a 16 MB en disco; la inferencia en CPU o con cuantizacion adicional requiere una fraccion minima de memoria, aunque el dato exacto de VRAM no esta disponible.
- Cabe en cualquier GPU de consumo, incluidas GPU integradas, y es ejecutable en CPU. No se especifican modelos concretos recomendados (A100, H100, RTX 4090, etc.) en la informacion disponible.
- Opciones de despliegue documentadas: transformers con `AutoModelForCausalLM` y Ollama mediante `ollama run hf.co/Convergent-ch/Quasar-3.2-Math-8.1M` o un Modelfile propio. Los tags incluyen llama-cpp y text-generation-inference, aunque no hay instrucciones especificas para vLLM o TGI.
- Ajustes de inferencia indicados por el autor: `temperature 0`, `repeat_penalty 1.0`, `num_ctx 1024` y espacio suficiente para respuestas largas (en torno a 600 tokens nuevos para una multiplicacion 3x3).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en pruebas del autor | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| Quasar 3.2-Math-8.1M | 8,1 M | 1.024 | 20/20 suma 5 digitos, 20/20 mult. 3x3, 419/420 rango antiguo | Apache 2.0 | Hugging Face, GGUF, Ollama |
| Pico 1.3-Math | 8,1 M (aproximado, no confirmado en la informacion disponible) | No disponible | 0/20 suma 5 digitos, 0/20 mult. 3x3, 419/420 rango antiguo | No disponible | Hugging Face |
| Quasar 3.2 Max-800M | 800 M | No disponible | No disponible | No disponible | Hugging Face |

El autor cita Quasar 3.2 Max-800M como referencia de las fuentes de datos de entrenamiento, pero no se proporcionan metricas comparativas con otros modelos de la misma categoria. Otras alternativas de modelos pequenos de matematicas no estan documentadas en la informacion disponible.

## Limitaciones y advertencias

- Dominio muy restringido: solo aritmetica (suma, resta, multiplicacion, division, parentesis, porcentajes) y problemas verbales cortos del estilo de los datos de entrenamiento; los problemas verbales libres suelen fallar.
- El modelo responde a preguntas generales con una breve descripcion de lo que sabe hacer, no como asistente general.
- Rango fiable limitado: no es fiable con numeros de mas de cinco digitos ni con multiplicaciones mayores de tres digitos por tres digitos.
- Requiere `temperature 0` para mantener la precision; el Modelfile de Ollama ya lo fija.
- Necesita espacio para respuestas largas: una multiplicacion de tres digitos por tres digitos ocupa alrededor de 40 lineas de salida.
- Contexto muy corto (1.024 tokens), insuficiente para conversaciones largas o documentos extensos.
- Solo ingles; no hay soporte multilingue documentado.
- Los benchmarks reportados son internos del autor, con 20 problemas en los tests nuevos, y no se han verificado externamente.
- Licencia Apache 2.0 permite uso comercial, pero los datos de entrenamiento provienen de la mezcla de chat de Quasar 3.2 y cada fuente se rige por su propia licencia; conviene revisar las fuentes listadas en la ficha de Quasar 3.2 Max-800M antes de un uso comercial en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Convergent-ch/Quasar-3.2-Math-8.1M
- Modelo base: https://huggingface.co/Convergent-ch/Pico-1.3-Math
- Ficha de Quasar 3.2 Max-800M (fuentes de datos): https://huggingface.co/Convergent-ch/Quasar-3.2-Max-800M
- Pagina del modelo en el sitio de Convergent: https://convergent-web.vercel.app/models/quasar-3-2-math-8-1m
- Ejecutar modelos localmente: https://convergent-web.vercel.app/run-locally
- Todos los modelos de Convergent: https://convergent-web.vercel.app/models
- Acerca de Convergent: https://convergent-web.vercel.app/about
- Descarga de Ollama: https://ollama.com/download
