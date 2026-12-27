# minseo25/2dsd-ouro-2.6b-thinking-shared-kv

## Resumen

2dsd-ouro-2.6b-thinking-shared-kv es una adaptacion de ByteDance/Ouro-2.6B-Thinking (un modelo de lenguaje con arquitectura en bucle, R = 4 iteraciones) preparada por minseo25 como el modelo objetivo (target) del sistema 2DSD, un metodo de decodificacion especulativa bidimensional para modelos de lenguaje con bucles. La modificacion clave es el uso compartido de la cache KV del ultimo bucle con una ventana de lag W = 64: fuera de una ventana local de 64 tokens, las consultas de todas las profundidades de bucle leen una unica cache KV compartida del ultimo bucle, lo que reduce el coste de memoria y atencion de la decodificacion especulativa.

El modelo mantiene la arquitectura, el tokenizador y la plantilla de chat del original, con 2.667.974.657 parametros en pesos completos y un repo de 5,3 GB en formato safetensors. Se ha adaptado mediante un ajuste fino completo con autodestilacion de dos pasadas durante una epoca sobre 128 millones de tokens de OpenThoughts3 (6,7 horas en cuatro GPU H100). Es relevante porque demuestra como se puede reducir la huella de memoria de la cache KV en modelos con loops internos sin cambiar la arquitectura de peso, manteniendo la distribucion de muestreo y las salidas codiciosas del modelo base.

La licencia es Apache-2.0, heredada del modelo base, y el pipeline es text-generation con soporte conversacional. La informacion sobre idiomas soportados no esta disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con arquitectura en bucle (R = 4 loops), atencion con cache KV compartida del ultimo bucle y ventana de lag W = 64 |
| Parametros totales | 2.667.974.657 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los pesos del Hub se distribuyen en safetensors) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo deriva de ByteDance/Ouro-2.6B-Thinking, un transformer con razonamiento en bucle (R = 4 iteraciones). La adaptacion introduce una regla de comparticion de cache KV: para los tokens ya comprometidos fuera de una ventana local de W = 64 tokens, las consultas de cada profundidad de bucle leen una unica cache KV compartida del ultimo bucle; dentro de la ventana, cada consulta lee las entradas KV de su propio bucle, de modo que las consultas concurrentes por profundidad solo comparten entradas comprometidas. Se mantiene tambien la cache KV de la primera capa del primer bucle. El prompt se prellena una sola vez con atencion por bucle.

El ajuste fino se realizo sobre el modelo base completo con autodestilacion de dos pasadas durante una epoca sobre 128 millones de tokens de OpenThoughts3, en 6,7 horas con cuatro GPU H100. No se menciona el uso de RLHF o DPO. La arquitectura, el tokenizador y la plantilla de chat son identicos a los del modelo base. La decodificacion por defecto es codiciosa, con opcion de muestreo mediante temperatura 0,6 y top-p 0,95; 2DSD verifica con el ultimo bucle y conserva las salidas codiciosas y la distribucion de muestreo del modelo.

## Capacidades

- Generacion de texto y conversacion (pipeline text-generation, tag conversational).
- Razonamiento en modo "thinking": el modelo base incluye thinking en su nombre y la model card hace referencia a etiquetas think.
- Razonamiento multi-paso mediante la arquitectura en bucle del modelo base (R = 4 iteraciones).
- Decodificacion especulativa como objetivo verificado en el sistema 2DSD, con preservacion de las salidas codiciosas y de la distribucion de muestreo.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion sobre decodificacion especulativa: el modelo sirve como objetivo de referencia para reproducir y evaluar el metodo 2DSD con el drafter asociado, gracias a su regla de comparticion de cache KV del ultimo bucle con W = 64.
- Razonamiento matematico en entornos con memoria limitada: el prompt de ejemplo de la model card ("What is the sum of the first 100 positive integers?") ilustra el uso de razonamiento en modo thinking con menor coste de cache KV que el modelo base.
- Integracion en pipelines de generacion con el repositorio 2DSD: el script scripts/generate.py permite ejecutar el modelo con el modo codicioso por defecto o muestreo (temperatura 0,6, top-p 0,95) para pruebas reproducibles.
- Prototipado de asistentes conversacionales: el tag conversational y la plantilla de chat heredada permiten usarlo en dialogos multi-turno con el formato del modelo base.
- Experimentos de ajuste de la ventana de lag: al ser un adaptacion con W = 64, sirve como punto de partida para comparar el compromiso entre memoria KV y calidad frente a otras configuraciones de ventana.
- Generacion de codigo y resolucion de problemas generales: el modelo base esta orientado a razonamiento y su ajuste se realizo sobre OpenThoughts3, un conjunto de datos de razonamiento, lo que lo hace adecuado para tareas de resolucion de problemas en entornos de investigacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El repo pesa 5,3 GB en safetensors; como referencia, los pesos a precision completa (fp16/bf16) del modelo de 2,67 mil millones de parametros ocupan alrededor de 5,3 GB, aunque el autor no detalla cifras de VRAM.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no disponible en la informacion proporcionada.
- Opciones de despliegue: el metodo oficial es el repositorio SqueezeAILab/2DSD con el comando python scripts/generate.py --model ouro-2.6b-thinking. El modelo usa custom_code, por lo que la carga requiere codigo remoto; no se confirma soporte en vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible en la informacion proporcionada. El autor indica que el ajuste fino completo tardo 6,7 horas en cuatro H100 sobre 128 millones de tokens, pero no publica cifras de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| 2dsd-ouro-2.6b-thinking-shared-kv | 2,67 mil millones | No disponible | No disponible (solo se indica que conserva salidas codiciosas del base) | Apache-2.0 | Hugging Face (repo de minseo25) |
| ByteDance/Ouro-2.6B-Thinking | 2,67 mil millones | No disponible | No disponible en la informacion proporcionada | Apache-2.0 | Hugging Face (modelo base) |
| Otros modelos comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

La ventaja documentada frente al modelo base es la comparticion de cache KV del ultimo bucle con ventana W = 64, pensada para reducir el coste de memoria y atencion en decodificacion especulativa. No se han proporcionado otras comparativas.

## Limitaciones y advertencias

- El modelo requiere el codigo de 2DSD para implementar la regla de comparticion de cache KV; una carga generica puede no reproducir el comportamiento esperado.
- Usa custom_code y carga con confianza de codigo remoto, lo que implica revision de seguridad en entornos de produccion.
- Es un ajuste fino de una epoca sobre 128 millones de tokens de OpenThoughts3; no se documenta cuantificacion de la perdida de calidad respecto al modelo base.
- Riesgo de alucinacion: no evaluado en la informacion disponible.
- Idiomas soportados: no disponible, por lo que no se puede garantizar un rendimiento multilingue.
- Sesgos conocidos: no documentados.
- La decodificacion predeterminada es codiciosa; el muestreo requiere configurar temperatura 0,6 y top-p 0,95.
- El repositorio tiene 0 likes y 1354 descargas; se trata de un artefacto de investigacion con poca validacion comunitaria.
- Licencia Apache-2.0 con condiciones estandar de atribucion; no se documentan restricciones adicionales para uso comercial.

## Enlaces

- Hugging Face: https://huggingface.co/minseo25/2dsd-ouro-2.6b-thinking-shared-kv
- Modelo base: https://huggingface.co/ByteDance/Ouro-2.6B-Thinking
- Paper 2DSD: https://github.com/SqueezeAILab/2DSD/blob/main/paper/2DSD.pdf
- Repositorio de codigo 2DSD: https://github.com/SqueezeAILab/2DSD
- Referencia arXiv: arXiv:2612.35772
