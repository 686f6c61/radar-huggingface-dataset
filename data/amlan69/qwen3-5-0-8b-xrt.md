# AMLAN69/Qwen3.5-0.8B-xrt

## Resumen

Qwen3.5-0.8B-xrt es un paquete de pesos cuantizados del modelo Qwen/Qwen3.5-0.8B, preparado por el usuario AMLAN69 para el runtime XformAI en formato `.xrt`. El artefacto principal no es un modelo entrenado desde cero, sino una coleccion de conversiones a distinto ancho de cuantizacion (q16, q8, q6, q5, q4 y q3) generadas directamente a partir del checkpoint original de 16 bits, todas ellas con el codificador de imagen en 8 bits.

Su relevancia practica esta en el despliegue en dispositivos moviles: el autor reporta velocidades de generacion en un telefono Dimensity 1200 ejecutando en CPU, con mediciones tanto por linea de comandos (4 hilos) como dentro de una aplicacion. El pack q8 ocupa 868 MB y coincide con la eleccion del test de siguiente token del pack de 16 bits en el 96,7 % de los casos, mientras que el q4 baja a 537 MB con una coincidencia del 79,7 %. El repo ocupa 0,5 GB en total.

El modelo base es Qwen3.5-0.8B, de aproximadamente 0,8 mil millones de parametros, con capacidad de chat sobre imagenes y video segun la model card del autor. La licencia declarada es Apache 2.0 y hereda la del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: Qwen/Qwen3.5-0.8B) |
| Parametros totales | ~0,8 mil millones (segun el nombre del modelo base) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | q16, q8, q6, q5, q4 y q3 (formato `.xrt`); codificador de imagen en 8 bits en todos los packs |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 (heredada del modelo base) |
| Formato de pesos | `.xrt` (runtime XformAI); no se publican safetensors ni GGUF en este repo |

## Arquitectura y entrenamiento

No se proporciona informacion sobre la arquitectura interna del modelo base en la model card del pack. Los datos disponibles indican que todos los anchos de cuantizacion se generaron el 2026-12-04 a partir del checkpoint original de 16 bits, no mediante cuantizacion encadenada entre packs, y que el codificador de imagen se mantiene en 8 bits en todas las variantes.

No se documenta el proceso de entrenamiento del modelo base (datos, numero de tokens, composicion del dataset ni tecnicas de alineacion como RLHF o DPO). El pack en si no anade entrenamiento: es una conversion de formato y cuantizacion.

## Capacidades

- Conversacion multimodal con imagenes y video, segun la model card del autor.
- Responder preguntas de texto y de imagen; el autor reporta aciertos en ambos casos para todos los packs, incluido el q3.
- Aritmetica basica: "12 plus 30" resuelto correctamente en todos los anchos.
- Generacion de explicaciones: en el pack q3 el autor advierte de que las explicaciones fallan donde los packs mas anchos no lo hacen.
- Fidelidad de siguiente token frente al pack de 16 bits: 100 % (q16), 96,7 % (q8), 95,9 % (q6), 94,3 % (q5), 79,7 % (q4) y 76,4 % (q3).
- Soporte de tool calling, agentes, modo thinking, audio y otras capacidades avanzadas: no disponible.

## Casos de uso

- Asistente de chat multimodal en movil: el pack q4 (537 MB) o q5 (678 MB) permite ejecutar un modelo de 0,8B con preguntas sobre imagen en un telefono de gama media, con 43 y 32 tokens/s respectivamente por linea de comandos en un Dimensity 1200.
- Integracion en aplicacion movil nativa: el runtime XformAI procesa el formato `.xrt`, con throughput medido en aplicacion de 9 tokens/s (q16), 26 (q8, q6, q5), 35 (q4) y 34 (q3).
- Descripcion de imagenes y video en entornos con CPU y sin GPU: el codificador de imagen en 8 bits y los packs de menor tamano hacen viable la inferencia completamente en CPU.
- Prototipado rapido en escritorio: el pack q16 (1617 MB) sirve como referencia de 16 bits para comparar la calidad de los packs reducidos frente a la eleccion original de siguiente token.
- Evaluacion de cuantizacion en edge: los datos de coincidencia de siguiente token (de 100 % down a 76,4 %) permiten decidir el ancho segun tolerancia a perdida de calidad.
- Aritmetica y consultas simples offline: el modelo resuelve sumas basicas y preguntas de texto en local, util en escenarios sin conectividad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo incluye mediciones propias de velocidad (tokens escritos por segundo) y de coincidencia de siguiente token en un Dimensity 1200:

| File | Size | Same next token as 16-bit | Text question | "12 plus 30?" | Picture question | Command line | In the app |
|---|---|---|---|---|---|---|---|
| `Qwen3.5-0.8B-q16.xrt` | 1617 MB | 100% | right | right | right | 13 | 9 |
| `Qwen3.5-0.8B-q8.xrt` | 868 MB | 96.7% | right | right | right | 32 | 26 |
| `Qwen3.5-0.8B-q6.xrt` | 772 MB | 95.9% | right | right | right | 32 | 26 |
| `Qwen3.5-0.8B-q5.xrt` | 678 MB | 94.3% | right | right | right | 32 | 26 |
| `Qwen3.5-0.8B-q4.xrt` | 537 MB | 79.7% | right | right | right | 43 | 35 |
| `Qwen3.5-0.8B-q3.xrt` | 475 MB | 76.4% | muddled explanation | right | right | 42 | 34 |

## Requisitos de hardware

- VRAM estimada: no disponible; los datos aportados son de ejecucion en CPU, no en GPU.
- GPU recomendadas: no disponible.
- Cabe en dispositivos moviles: medido en un telefono con SoC Dimensity 1200 (CPU, 4 hilos).
- Opciones de despliegue: runtime XformAI, que consume archivos `.xrt`; no se documenta soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput medidos en Dimensity 1200, linea de comandos con 4 hilos: 13 tokens/s (q16), 32 (q8, q6, q5), 43 (q4), 42 (q3).
- Throughput medido dentro de la aplicacion: 9 tokens/s (q16), 26 (q8, q6, q5), 35 (q4), 34 (q3).
- No se reportan requisitos de memoria RAM ni de almacenamiento aparte del tamano de cada archivo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-0.8B-xrt (este repo) | ~0,8B | no disponible | 100 %/96,7 %/94,3 %/79,7 %/76,4 % de coincidencia de siguiente token frente a 16 bits (q16/q8/q5/q4/q3) en Dimensity 1200 | apache-2.0 | Hugging Face, formato `.xrt` |
| Qwen/Qwen3.5-0.8B (base) | ~0,8B | no disponible | no disponible en la informacion proporcionada | no disponible | Hugging Face, checkpoint original |

No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El pack q3 presenta explicaciones incorrectas en preguntas de texto donde los packs mas anchos aciertan, segun el autor.
- El pack q4 reduce la coincidencia de siguiente token frente a 16 bits al 79,7 %, lo que implica degradacion perceptible en la fidelidad de generacion.
- Las mediciones de velocidad corresponden a un unico dispositivo (Dimensity 1200, CPU) y no son extrapolables a otros SoC ni a GPU.
- No se documentan sesgos del modelo base ni tasas de alucinacion.
- No se documentan los idiomas soportados; no se puede asumir castellano.
- El uso comercial esta permitido por la licencia Apache 2.0, pero los pesos derivan del modelo base y pueden estar sujetos a las condiciones de Qwen; conviene verificar la licencia del checkpoint original.
- El repo no publica pipeline, idiomas ni parametros de contexto, y no tiene descargas ni likes, por lo que no hay validacion de terceros.
- Es necesario el runtime XformAI para consumir los archivos `.xrt`; no hay versiones en safetensors o GGUF en este repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/AMLAN69/Qwen3.5-0.8B-xrt
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
