# KeelCore/KeelCore-750M

## Resumen

KeelCore-750M es un modelo base encoder-decoder de tipo Transformer, desarrollado por KeelCore (la model card lo denomina Thelivu-750M y atribuye su autoría a Saravanan Arjuna Ravi). Se trata de un modelo secuencia-a-secuencia preentrenado desde cero sobre prosa en inglés, código fuente y texto de línea de comandos, con un objetivo de entrenamiento UL2 que combina denoising, infilling y continuación de texto. No es un modelo de chat ni está ajustado por instrucciones: su propósito es servir de base sobre la que añadir capacidades mediante adaptadores LoRA.

Con 751.889.408 parámetros (embeddings de entrada y salida compartidos), 24 capas de encoder y 24 de decoder, una anchura de 1.024 y una ventana de contexto de 2.048 tokens de entrada y 2.048 de salida, el modelo está pensado para tareas de transformación de texto donde la fidelidad literal importa: el encoder bidireccional lee toda la entrada antes de generar y el decoder atiende a ella por cross-attention en cada paso, lo que permite copiar URLs, código, números y nombres sin alterarlos.

Su relevancia actual radica en el enfoque: un único checkpoint preentrenado más adaptadores pequeños (un adaptador de rango 16 sobre cada capa lineal entrena 18.287.616 parámetros, el 2,4 % del total, manteniendo congelados los pesos base) y una exportación ONNX int8 para inferencia en dispositivo y en navegador. El repositorio ocupa 3,9 GB e incluye el checkpoint final (paso 90.000), el export ONNX y el tokenizador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (secuencia a secuencia), modelo base |
| Parametros totales | 751.889.408 (embeddings de entrada y salida compartidos) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens de entrada y 2.048 tokens de salida |
| Tipos de cuantizacion | int8 (export ONNX); checkpoint en fp32, entrenado en bf16 mixto |
| Idiomas soportados | Inglés, código fuente y texto de línea de comandos |
| Licencia | Thelivu License, Version 1.0 (etiquetada como `other` / `thelivu-license-1.0`) |
| Formato de pesos | safetensors, ONNX |

Datos adicionales de arquitectura: 24 capas de encoder y 24 de decoder; d_model 1.024; 16 cabezas de 64 dimensiones; feed-forward de 2.816 con GELU con compuerta; RMSNorm con pre-norm; sesgo de posición relativa con 32 buckets y distancia máxima 128; vocabulario de 33.728 piezas SentencePiece con byte fallback.

## Arquitectura y entrenamiento

El modelo es un Transformer encoder-decoder clásico. El encoder es bidireccional y procesa la secuencia completa antes de que empiece la generación; el decoder, autorregresivo, atiende al encoder mediante cross-attention en cada paso. Esta separación es la que habilita la copia literal de fragmentos de la entrada, algo crítico en tareas de reescritura o transformación donde deben preservarse URLs, identificadores, números y código.

El preentrenamiento se realizó desde cero con una mezcla de denoisers UL2, de modo que el modelo aprende a rellenar huecos, reconstruir texto y continuarlo. La entrada se prefija con un token de modo: `[S]` para continuación, `[R]` para rellenar spans cortos y `[X]` para reconstruir spans largos; en los modos `[R]` y `[X]` la salida marca los spans rellenados con centinelas `<extra_id_N>`. El checkpoint publicado corresponde al paso 90.000 de 90.000, descrito como el mejor de la ejecución. No se detalla en la información disponible el número de tokens de entrenamiento ni la composición exacta del dataset, más allá de la mención a prosa en inglés, código fuente y texto de línea de comandos. Tampoco se indica si hubo fases de RLHF o DPO; al ser un modelo base, no se le aplicó ajuste por instrucciones.

La innovación destacable no es arquitectónica sino de flujo de trabajo: el modelo se concibe como base congelada más adaptadores LoRA de rango 16 en cada capa lineal, lo que permite añadir capacidades nuevas sin duplicar el modelo completo, junto con una exportación int8 a ONNX para ejecución en dispositivo y en navegador.

## Capacidades

- Generación de texto en inglés mediante continuación (`[S]`), relleno de spans cortos (`[R]`) y reconstrucción de spans largos (`[X]`).
- Transformación de texto con preservación literal de fragmentos: copia de URLs, código, números y nombres gracias al encoder bidireccional y la cross-attention.
- Procesamiento de código fuente y texto de línea de comandos, presentes en el corpus de preentrenamiento.
- Capacidad de denoising e infilling inherente al objetivo UL2.
- Punto de partida para adaptadores LoRA: el modelo base no sigue instrucciones por sí mismo; el comportamiento de tarea se añade con adaptadores.
- Exportación ONNX int8 para inferencia en dispositivo y en navegador.
- No dispone de tool calling, function calling, modo de razonamiento explícito, visión, audio ni capacidades de agente multi-paso en la información disponible.

## Casos de uso

- Reescritura de texto en el navegador: la extensión EchoMeBetter ejecuta los adaptadores de reescritura de Thelivu en el dispositivo del usuario usando el export ONNX int8, sin enviar el texto a un servidor. Es el primer producto construido sobre el modelo.
- Relleno de plantillas y formularios: con el modo `[R]` el modelo completa spans cortos marcados con centinelas `<extra_id_N>`, útil para autocompletar campos o frases en herramientas de edición.
- Limpieza y normalización de código o comandos: el encoder bidireccional permite reconstruir fragmentos de código o líneas de shell preservando identificadores y rutas exactamente como aparecen en la entrada.
- Autocompletado en editores de texto o IDE: el modo `[S]` continúa texto en inglés hasta 2.048 tokens, adecuado para sugerencias locales en dispositivo con el modelo cuantizado a int8.
- Investigación sobre modelos pequeños basados en adaptadores: el modelo sirve como banco de pruebas para estudiar LoRA de rango 16 (18,3 M de parámetros entrenables, 2,4 % del total) sobre una base congelada de 752 M.
- Generación de datos sintéticos de texto: la combinación de continuación e infilling permite producir pares de texto transformado para entrenar otros modelos o adaptadores.
- Inferencia en entornos con recursos limitados: el export ONNX int8 y el tamaño de 752 M permiten ejecutar el modelo en CPU y en navegador, donde un modelo de mayor tamaño no cabría.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Como referencia orientativa basada en el tamaño del checkpoint (752 M de parámetros), en fp32 ocuparía aproximadamente 3 GB de pesos y en bf16/fp16 alrededor de 1,5 GB; el export int8 reduce los pesos a menos de 1 GB. Estas cifras son estimaciones y no proceden de la información proporcionada.
- GPU recomendadas: no disponible. El modelo está diseñado para ejecutarse en dispositivo y en navegador mediante ONNX int8, lo que sugiere que no requiere GPU de datacenter.
- Cabe en GPU de consumo: no se especifica, pero por tamaño (752 M) es plausible en tarjetas de consumo con suficiente memoria; no hay datos confirmados en la información disponible.
- Opciones de despliegue: transformers (`AutoModelForSeq2SeqLM`), ONNX Runtime (export int8 incluido), text-generation-inference y endpoints compatibles según las etiquetas del repositorio.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables ni datos de rendimiento frente a alternativas de la misma categoría (encoder-decoder de ~750 M con soporte de LoRA y export ONNX).

## Limitaciones y advertencias

- Es un modelo base sin ajuste por instrucciones: no debe usarse como asistente ni para seguir instrucciones sin un adaptador.
- Bajo decodificación greedy simple puede entrar en bucles de repetición; la model card recomienda fijar `no_repeat_ngram_size` (por ejemplo, 3).
- Solo soporta inglés, código fuente y texto de línea de comandos; no hay capacidades multilingües declaradas.
- Ventana de contexto limitada a 2.048 tokens de entrada y 2.048 de salida.
- No apto para decisiones críticas de seguridad, médicas, legales o financieras según la propia model card.
- Licencia Thelivu License 1.0 (etiquetada como `other`): es necesario revisar sus términos antes de cualquier uso comercial, ya que no es una licencia estándar abierta.
- Riesgo de alucinación y de generación de contenido incorrecto inherente a un modelo de lenguaje preentrenado sin ajuste; no se han publicado evaluaciones de sesgo ni de seguridad.
- El recuento de parámetros del repositorio está marcado como no verificado por la plataforma; no deben inferirse tamaños de pesos ni requisitos de VRAM a partir de él.

## Enlaces

- Hugging Face: https://huggingface.co/KeelCore/KeelCore-750M
- Informe técnico: https://saravanan-a-r.github.io/Thelivu/
- Repositorio GitHub: https://github.com/saravanan-a-r/Thelivu
- Licencia: https://huggingface.co/Thelivu/Thelivu-750M/blob/main/LICENSE
- Perfil del autor: https://www.linkedin.com/in/saravanan-a-r/
