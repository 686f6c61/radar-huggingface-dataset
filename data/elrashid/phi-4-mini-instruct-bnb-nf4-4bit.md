# elrashid/Phi-4-mini-instruct-BNB-NF4-4bit

## Resumen

Phi-4-mini-instruct-BNB-NF4-4bit es una cuantizacion de 4 bits del modelo microsoft/Phi-4-mini-instruct, publicada por el usuario elrashid. El modelo base es un transformer decoder-only de la familia Phi-4 de Microsoft, con aproximadamente 3.836 millones de parametros, disenado para instrucciones y razonamiento en un formato compacto. Esta version concreta aplica cuantizacion NF4 (NormalFloat4) mediante bitsandbytes sobre los pesos originales, reduciendo el repositorio a unos 3,1 GB.

La relevancia de esta ficha radica en que permite ejecutar un modelo de la familia Phi-4 en hardware con VRAM limitada, manteniendo la licencia MIT del modelo original. La cuantizacion se realizo con bitsandbytes 0.50.2, torch 2.13.0 y transformers 5.20.2, con aritmetica en bfloat16 durante la carga. Los archivos son una copia guardada de los pesos cuantizados en memoria, reproducibles con las mismas herramientas y ajustes.

No se dispone de informacion adicional sobre el pipeline, los idiomas soportados ni resultados de benchmarks especificos de esta cuantizacion en la informacion proporcionada. El modelo base, sin embargo, pertenece a una familia ampliamente documentada por Microsoft.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Phi-4), tag phi3 |
| Parametros totales | 3.836.021.760 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | NF4 de 4 bits (bitsandbytes), aritmetica bfloat16 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (custom_code, bitsandbytes_nf4) |

## Arquitectura y entrenamiento

El modelo base microsoft/Phi-4-mini-instruct es un transformer decoder-only de la familia Phi-4, identificado en los tags con la arquitectura phi3. Cuenta con 3.836 millones de parametros totales, lo que lo situa en la gama de modelos pequenos optimizados para instrucciones. No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo original.

Esta version concreta no reentrena el modelo: aplica cuantizacion post-entrenamiento NF4 mediante bitsandbytes 0.50.2. La cuantizacion se realiza en memoria en cada carga y los archivos publicados son una copia guardada de los pesos cuantizados, reproducibles con las mismas herramientas y ajustes. La aritmetica se mantiene en bfloat16. No se documentan innovaciones tecnicas adicionales en la model card de esta cuantizacion.

## Capacidades

- Generacion de texto e instrucciones en el formato del modelo base Phi-4-mini-instruct.
- Razonamiento de proposito general heredado del modelo original.
- Soporte de conversacion multi-turno segun el formato de chat del modelo base.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades especiales (vision, audio, thinking mode): no disponibles en la informacion proporcionada.

## Casos de uso

- Despliegue en entornos con VRAM limitada: al ocupar unos 3,1 GB en disco, la cuantizacion NF4 permite cargar el modelo en GPUs de consumo con 6-8 GB de VRAM, algo inviable con los pesos en bfloat16 completos.
- Prototipado rapido de asistentes conversacionales: el modelo puede gestionar dialogos multi-turno en local, adecuado para pruebas de concepto antes de escalar a modelos mayores.
- Generacion de texto en aplicaciones de escritorio: integrable en herramientas locales que requieran un modelo de instrucciones sin depender de APIs externas.
- Filtrado y clasificacion de texto: tareas de etiquetado o resumen en pipelines batch donde el coste por inferencia es critico.
- Educacion e investigacion: permite estudiar el comportamiento de la familia Phi-4 en hardware asequible y comparar el efecto de la cuantizacion NF4 frente a los pesos originales.
- Inferencia en entornos con restricciones de memoria: adecuado para contenedores o dispositivos con poca RAM/VRAM donde el modelo base no cabria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3-4 GB con cuantizacion NF4 de 4 bits, mas overhead de activaciones y contexto.
- GPU recomendadas: GPUs de consumo con 6-8 GB de VRAM (RTX 3060, RTX 4060, RTX 2070) para inferencia basica; A100 o H100 no son necesarias para este tamano.
- Cabe en GPU de consumo: si, en la mayoria de GPUs con 6 GB o mas de VRAM.
- Opciones de despliegue: al usar bitsandbytes NF4 y custom_code, requiere transformers con soporte de bitsandbytes; no es directamente compatible con llama.cpp u Ollama sin conversion previa a GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Phi-4-mini-instruct-BNB-NF4-4bit (esta ficha) | 3.836 M | no disponible | NF4 4 bits | MIT | Hugging Face |
| microsoft/Phi-4-mini-instruct (base) | 3.836 M | no disponible | bfloat16 | MIT | Hugging Face |
| Otras cuantizaciones del mismo base (GGUF, AWQ) | 3.836 M | no disponible | variables | MIT | Hugging Face |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion NF4 de 4 bits introduce perdida de precision respecto a los pesos originales en bfloat16; el impacto exacto en calidad no esta documentado en la model card.
- Requiere bitsandbytes y transformers con soporte de custom_code; no es portable directamente a otros runtimes sin conversion.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion ni limitaciones de idioma especificas de esta cuantizacion.
- La licencia MIT del modelo base se mantiene, pero conviene verificar las condiciones del modelo original de Microsoft para uso comercial.
- El repositorio tiene 0 descargas y 0 likes, por lo que no hay validacion comunitaria de su calidad o fidelidad respecto al modelo base.
- Al ser una cuantizacion generada por un tercero, no cuenta con el respaldo oficial de Microsoft.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/elrashid/Phi-4-mini-instruct-BNB-NF4-4bit
- Modelo base: https://huggingface.co/microsoft/Phi-4-mini-instruct
- bitsandbytes: https://github.com/bitsandbytes-foundation/bitsandbytes
