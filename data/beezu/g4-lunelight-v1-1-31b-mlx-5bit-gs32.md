# beezu/G4-LuneLight-v1.1-31B-mlx-5bit-gs32

## Resumen

G4-LuneLight-v1.1-31B-mlx-5bit-gs32 es una cuantización en formato MLX del modelo zerofata/G4-LuneLight-v1.1-31B, un modelo de lenguaje de aproximadamente 30.700 millones de parámetros construido sobre la arquitectura Gemma 4 (según la etiqueta `gemma4` del repositorio). El autor de esta conversión es el usuario beezu, que ha aplicado cuantización de 5 bits con tamaño de grupo 32 mediante la librería mlx-lm en su versión 0.32.2. El resultado es un artefacto de 26,9 GB pensado para ejecutarse en hardware Apple Silicon a través del framework MLX.

El modelo resuelve el problema de desplegar un modelo de 31B en equipos con memoria unificada de Apple, donde las cuantizaciones de 4 y 5 bits permiten ajustar el peso en memoria sin recurrir a GPUs dedicadas. La relevancia de esta ficha radica en que el modelo base es un fine-tune de la comunidad (zerofata) sobre Gemma 4, y esta variante MLX facilita su uso en Macs con chip M-series.

La información pública disponible es muy limitada: no hay model card sustantiva del modelo base más allá de estilos CSS, no se declaran idiomas soportados, no hay benchmarks publicados y el repositorio registra cero descargas y cero likes en el momento de la consulta. Por tanto, muchos campos de esta ficha se marcan como "no disponible" siguiendo el principio de no inventar datos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4, según etiqueta `gemma4`); detalles no disponibles |
| Parámetros totales | 30.697.345.280 (~30,7B) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 5 bits con group size 32 (MLX) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), repositorio de 26,9 GB |

## Arquitectura y entrenamiento

El modelo base es zerofata/G4-LuneLight-v1.1-31B, del que no se dispone de información sobre arquitectura interna, composición del dataset de entrenamiento, número de tokens, ni si se aplicaron técnicas de alineación como RLHF o DPO. La etiqueta `gemma4` sugiere que parte de la familia Gemma 4 de Google, pero no se confirma en la información proporcionada. El nombre "LuneLight" y el sufijo "v1.1" indican un fine-tune comunitario, presumiblemente sobre un checkpoint Gemma 4 de 31B, aunque no se detalla el proceso.

La contribución técnica de esta variante concreta es la conversión a MLX con cuantización de 5 bits y group size 32, realizada con mlx-lm 0.32.2. El group size de 32 es más fino que el habitual de 64, lo que en teoría reduce el error de cuantización a costa de un mayor tamaño de archivo. No se documentan innovaciones adicionales como decodificación especulativa, atención lineal o modos de razonamiento explícitos.

## Capacidades

- Generación de texto y conversación multi-turno (pipeline `text-generation`, etiqueta `conversational`).
- Razonamiento y respuesta a instrucciones: capacidad esperable en un modelo de 31B, aunque no verificada con benchmarks.
- Generación de código y matemáticas: no confirmado en la información disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no declaradas; el campo de idiomas está vacío.
- Capacidades especiales (visión, audio, thinking mode): no disponible.
- Ejecución nativa en Apple Silicon mediante MLX.

## Casos de uso

- Asistente conversacional local en Mac: el modelo puede ejecutarse en memoria unificada de Apple Silicon gracias a la cuantización de 5 bits (26,9 GB), permitiendo un chatbot privado sin conexión a servicios en la nube.
- Prototipado de aplicaciones de texto en entornos macOS: desarrolladores que trabajan en Mac pueden integrar el modelo vía mlx-lm para probar prompts y flujos conversacionales antes de desplegar en producción con otras cuantizaciones.
- Generación de texto creativo y redacción asistida: un modelo de 31B ofrece mayor coherencia que alternativas de 7-8B, adecuado para borradores largos ejecutados localmente.
- Investigación sobre cuantización: este repositorio sirve como caso de estudio para medir el impacto del group size 32 frente a 64 en calidad y tamaño en el ecosistema MLX.
- Fine-tuning posterior o experimentación: al estar en safetensors y licencia Apache 2.0, puede servir de base para ajustes adicionales o para comparativas de rendimiento entre cuantizaciones.
- Despliegue en estaciones de trabajo Apple de gama alta (Mac Studio con 64 GB o más): permite servir el modelo a través de una API local para equipos de un mismo laboratorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repositorio pesa 26,9 GB en pesos de 5 bits; se recomienda al menos 32 GB de memoria unificada para inferencia con contexto moderado, y 64 GB para contextos largos o mayor paralelismo.
- GPU recomendadas: Apple Silicon (M1/M2/M3/M4 Pro, Max y Ultra). No está pensado para GPUs NVIDIA, ya que el formato es MLX.
- ¿Cabe en GPU de consumo? Sí, en Macs con memoria unificada de 32 GB o superior; no aplica a GPUs dedicadas convencionales por el formato MLX.
- Opciones de despliegue: mlx-lm (librería nativa), y potencialmente herramientas que consuman MLX; no es compatible directamente con vLLM, llama.cpp, Ollama o TGI sin conversión previa a otro formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| beezu/G4-LuneLight-v1.1-31B-mlx-5bit-gs32 | ~30,7B | no disponible | MLX safetensors 5-bit | Apache 2.0 | Hugging Face (0 descargas) |
| zerofata/G4-LuneLight-v1.1-31B (base) | ~30,7B | no disponible | safetensors | Apache 2.0 | Hugging Face |
| Gemma 4 31B (referencia de familia) | ~31B | no disponible | safetensors/GGUF | Gemma license | Google/Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Información muy escasa: la model card del modelo base no contiene descripción sustantiva, solo estilos CSS, por lo que se desconoce el proceso de entrenamiento y alineación.
- Sin benchmarks: no hay evidencia publicada de calidad, por lo que no se puede recomendar para producción sin evaluación propia.
- Idiomas no declarados: riesgo de comportamiento deficiente en castellano u otros idiomas no verificados.
- Sesgos y alucinaciones: no documentados; un modelo de 31B sin alineación verificada puede presentar alucinaciones y sesgos propios de sus datos de entrenamiento.
- Licencia Apache 2.0 declarada, pero al derivar de un modelo base de la familia Gemma conviene verificar que los términos del modelo original permitan la redistribución en esta forma.
- Formato MLX exclusivo: no es portable a GPUs NVIDIA sin reconversión; limita el despliegue a hardware Apple.
- Repositorio sin tracción (0 descargas, 0 likes): no hay validación comunitaria de su funcionamiento.
- Fecha de creación futura (2026-12-03) en los metadatos: conviene tratar los datos con cautela.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/beezu/G4-LuneLight-v1.1-31B-mlx-5bit-gs32
- Modelo base: https://huggingface.co/zerofata/G4-LuneLight-v1.1-31B
- Librería MLX-LM: https://github.com/ml-explore/mlx-lm
