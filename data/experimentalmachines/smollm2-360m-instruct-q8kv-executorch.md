# experimentalmachines/SmolLM2-360M-Instruct-q8kv-ExecuTorch

## Resumen

SmolLM2-360M-Instruct-q8kv-ExecuTorch es una exportación en formato ExecuTorch del modelo SmolLM2-360M-Instruct de Hugging Face, realizada por el usuario experimentalmachines. Está pensada para ejecución en CPU mediante el backend XNNPACK, con especial orientación a dispositivos Android. La particularidad técnica es que mantiene los pesos en fp32 pero almacena la caché KV en 8 bits en lugar de 32, lo que reduce el uso de memoria y acelera la generación en ventanas largas.

El modelo incluye cinco variantes con ventanas de contexto predefinidas (2k, 4k, 8k, 16k y 32k tokens), con un tamaño de archivo de ~1,5 GB en todos los casos. Se trata de una alternativa orientada a despliegue en dispositivo (on-device) donde el ahorro de memoria es crítico, sin sacrificar el formato fp32 de los pesos originales.

La relevancia actual radica en la tendencia a la inferencia local en móviles, donde los modelos pequeños con caché comprimida permiten conversaciones multi-turno más largas dentro de restricciones de memoria y batería.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (SmolLM2) |
| Parametros totales | 360M (modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | 2.048, 4.096, 8.192, 16.384 y 32.768 tokens (según archivo) |
| Tipos de cuantizacion | Pesos en fp32; caché KV en int8 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | ExecuTorch (.pte) |

## Arquitectura y entrenamiento

La arquitectura subyacente es SmolLM2-360M-Instruct, un transformer decoder-only de 360 millones de parámetros. El entrenamiento del modelo base no se detalla en la información disponible, aunque se sabe que es la variante instruct ajustada para conversaciones y tool calling.

La innovación de esta exportación es el almacenamiento de la caché KV en int8 dentro del archivo `.pte`, manteniendo los pesos en fp32. Según el autor, dependencias como `llama::custom_quantized_sdpa` del runtime ExecuTorch 1.5.1 son necesarias para ejecutar esta cuantización específica de la caché. Cada archivo tiene una ventana fija, por lo que el usuario debe elegir el archivo adecuado según la longitud deseada. El tamaño de cada archivo ronda los 1,50 GB independientemente de la ventana (1,51 GB para 32k).

## Capacidades

- Generación de texto en inglés (idiomas no detallados en la tarjeta).
- Mantenimiento de conversaciones multi-turno gracias a la caché KV de 8 bits.
- Soporte de instrucciones (variante Instruct del modelo base).
- Soporte de tool calling, aunque el autor solo indica que se han probado algunos prompts de tool calling para validar la calidad.
- Capacidad de reutilizar la caché entre turnos en aplicaciones de chat.
- No se documentan capacidades multimodales (visión, audio) ni modo de razonamiento explícito.

## Casos de uso

- Chat conversacional en Android: aplicar un archivo de 4k u 8k tokens para mantener contexto de conversación en memoria baja sin sacrificar el formato de pesos original.
- Asistente móvil de respuestas rápidas: gracias a la aceleración de escritura con caché int8 (1,2 a 3,4 veces más rápida que con caché de 32 bits según el estudio del autor), resulta adecuado para respuestas cortas en apps de mensajería.
- Agente de tool calling local: validado por el autor con prompts de llamada a funciones; se puede integrar en un asistente que invoque APIs locales en un móvil.
- Prototipado offline: evaluar la calidad de SmolLM2-360M-Instruct en dispositivos sin GPU, usando XNNPACK como backend CPU.
- Generación de resúmenes o autocompletado en asistentes de teclado: ventana de 2k suficiente para sugerencias cortas con baja latencia en CPU.
- Pruebas de regresión de cuantización: usar los cinco archivos para comparar la degradación de calidad con distintas ventanas de contexto frente al modelo original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica que solo se han comparado algunos prompts de tool calling entre los archivos y el modelo original, pero no cifras de MMLU, HumanEval, GSM8K ni similares.

El estudio referenciado del autor sobre cuatro modelos mide velocidad de escritura con caché de 8 bits frente a 32 bits: entre 1,2 y 3,4 veces más rápido con la ventana casi llena, con mayores ganancias en ventanas largas. No se han cronometrado estos archivos en teléfono.

## Requisitos de hardware

- Almacenamiento: ~1,5 GB por archivo `.pte`.
- Memoria: los archivos son mayores (por el formato fp32) que las variantes cuantizadas en int8, ya que los pesos no se comprimen.
- Runtime: ExecuTorch 1.5.1 con operadores personalizados (`llama::custom_quantized_sdpa`) y kernels cuantizados.
- Dispositivo objetivo: CPU con backend XNNPACK; las apps de Android `openweights` y ExecuServe incluyen dicho runtime.
- GPU: no se mencionan; el despliegue es exclusivamente en CPU.
- Latencia y throughput: no se han medido en teléfono específicamente para estos archivos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Caché KV | Licencia | Formato |
|---|---|---|---|---|---|
| SmolLM2-360M-Instruct-q8kv-ExecuTorch | 360M | 2k–32k | int8 | Apache-2.0 | ExecuTorch |
| SmolLM2-360M-Instruct-ExecuTorch (experimentalmachines) | 360M | 2k–32k | fp32 | Apache-2.0 | ExecuTorch |
| SmolLM2-360M-Instruct original | 360M | 8k (por defecto) | fp32 | Apache-2.0 | safetensors |
| SmolLM2-135M-Instruct | 135M | 8k | fp32 | Apache-2.0 | safetensors |

La ventaja principal frente a la versión 32-bit cache es la velocidad de escritura y un menor uso de memoria; la desventaja es la posible pérdida de calidad por la cuantización de la caché.

## Limitaciones y advertencias

- No se ha medido la calidad frente al modelo original en benchmarks amplios; solo en unos pocos prompts de tool calling.
- La cuantización de la caché KV a 8 bits puede degradar la calidad en ventanas muy largas, riesgo no cuantificado por el autor.
- Cada archivo tiene una ventana fija; no es posible cambiar la longitud de contexto sin cargar otro archivo.
- Solo se menciona el idioma inglés en la documentación, aunque no se ofrece lista de idiomas.
- No se describen sesgos; el modelo base SmolLM2 tiene sesgos heredados, no evaluados aquí.
- La aceleración medida se obtuvo en un estudio sobre otros cuatro modelos, no sobre estos archivos concretos.
- Requiere el runtime específico ExecuTorch 1.5.1 con operadores personalizados; si faltan, la inferencia falla.
- Licencia Apache-2.0, la misma que el modelo original; el uso comercial está permitido bajo sus términos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/experimentalmachines/SmolLM2-360M-Instruct-q8kv-ExecuTorch
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-360M-Instruct
- Versión con caché de 32 bits: https://huggingface.co/experimentalmachines/SmolLM2-360M-Instruct-ExecuTorch
- Estudio sobre caché KV: https://experimentalmachines.org/experiments/kv-cache-apps/
- Repositorio de la app: https://github.com/alpharomercoma/openweights
