# johnhalloran/qwenputer-0.8b-chip8-mlx

## Resumen

qwenputer-0.8b-chip8-mlx es un modelo derivado de Qwen/Qwen3.5-0.8B en el que se ha fusionado un circuito compilado que implementa una máquina CHIP-8 junto con una BIOS de aritmética de precisión arbitraria (bignum). El desarrollo corre a cargo de John T. Halloran, que parte del método y las herramientas de fusión del proyecto upstream Qwenputer de Divyansh Agrawal (licencia MIT). El resultado es un modelo de unos 1,7 mil millones de parámetros en bf16, sin cuantizar, empaquetado en formato MLX para ejecutarse en Apple Silicon.

El interés del modelo es que la aritmética exacta no se delega a un intérprete externo: cuando el modelo emite una llamada de herramienta nativa (`add`, `sub`, `mul`, etc.), el circuito compilado se activa en el token `</tool_call>`, ejecuta la rutina y devuelve el resultado como tokens `<tool_response>...</tool_response>`, todo dentro del mismo bucle de forward pass. Esto convierte una tarea de cálculo de varios dígitos, donde los modelos pequeños fallan sistemáticamente, en una operación determinista resuelta por capas compiladas.

Esta ficha corresponde a la versión base fusionada, antes de cualquier entrenamiento por refuerzo; el autor publica por separado una variante con RL. La relevancia práctica es doble: demuestra que se puede incrustar cómputo exacto en los pesos de un transformer pequeño, y ofrece un banco de pruebas reproducible para medir hasta qué punto el modelo base aprende a invocar correctamente la herramienta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido Qwen3.5 (Gated-DeltaNet) con 13 capas CHIP-8 compiladas antepuestas a las 24 capas de Qwen; hidden size ampliado de 1024 a 1664 |
| Parametros totales | 1.692.104.416 (aprox. 1,7B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | ninguna; bf16 sin cuantizar (el autor advierte que cuantizar rompe el circuito) |
| Idiomas soportados | no disponible (texto; heredado de Qwen3.5-0.8B) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors en layout MLX (librería mlx); requiere runtime propio `qwenputer_mlx.merged_mlx.load_merged` |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-0.8B, un transformer con capas Gated-DeltaNet y SwiGLU. Sobre esa base, el paso de fusión del proyecto upstream inserta 13 capas compiladas que implementan una máquina CHIP-8 y una BIOS de aritmética bignum, colocadas antes de las 24 capas originales de Qwen (37 capas en total). El hidden size se ensancha de 1024 a 1664: las dimensiones propias de Qwen ocupan `[0, 1024)`, el resto aloja lastre y las dimensiones del circuito. Las matrices de Qwen se rellenan con ceros y las dimensiones del chip se superponen solo donde las necesitan los tokens de chip. El vocabulario crece en 8.708 tokens de chip con offset 248320 (vocabulario con padding de 257.088), y se eliminan la cabeza MTP y, en el layout MLX, la torre de visión.

La fusión se ejecutó en CPU en aproximadamente 1 hora y 25 minutos en un solo hilo. Las capas de Qwen quedan "silenciadas" sobre los tokens de chip, de modo que el comportamiento de texto no cambia. El autor señala que este layout (hidden 1664, 13 + 24 capas) difiere del documentado en el repositorio upstream (hidden 2048, 24 + 15) y no investigó la causa. No se documenta entrenamiento adicional en esta versión: es la base fusionada antes de RL. La conversión a MLX reimplementa `MergedRMSNorm` (ganancias en fp32 pero activaciones en bf16 real), `MergedGatedDeltaNet` (normalización L2 estilo Hugging Face, puerta/beta/estado en fp32 y kernel Metal) y un exportador que reordena los safetensors verificando 502 parámetros con 0 discrepancias y logits idénticos bit a bit. La validación frente a transformers en bf16 sobre MPS da una diferencia máxima de 4e-4 en las 13 capas de chip, con un 99,49% de coincidencia de argmax en teacher forcing sobre 6.908 posiciones y el 100% en las 3.853 posiciones de tokens de chip.

## Capacidades

- Generación de texto y razonamiento heredados de Qwen3.5-0.8B, con el comportamiento de texto preservado por el silenciado de las capas de chip.
- Llamada a herramientas nativa para operaciones aritméticas (`add`, `sub`, `mul`, etc.) resuelta por el circuito compilado, sin ejecutor externo.
- Aritmética exacta de enteros de varios dígitos (evaluada de 2 a 12 dígitos) mediante la BIOS bignum del circuito.
- Ejecución de rutinas CHIP-8 dentro del propio forward pass, con la respuesta emitida como tokens `<tool_response>`.
- Soporte de tool calling en el sentido de que el modelo emite llamadas y recibe respuestas en el mismo flujo de decodificación.
- Capacidades multilingües: no disponibles de forma específica en la información.
- Sin visión (la torre de visión se elimina en el layout MLX) y sin modo thinking documentado.

## Casos de uso

- Verificación aritmética exacta en pipelines: el modelo puede resolver sumas, restas y multiplicaciones de hasta 12 dígitos con precisión determinista, útil para validar cálculos en flujos de datos donde un LLM pequeño alucinaría cifras.
- Investigación sobre tool use en modelos pequeños: sirve como banco de pruebas controlado para medir la tasa de acierto al elegir la herramienta correcta, con el circuito garantizando que el resultado, si la llamada es correcta, es exacto.
- Evaluación de arquitecturas híbridas: permite estudiar cómo interactúan capas compiladas con capas de transformer y hasta qué punto el modelo base aprende a explotarlas.
- Prototipado en Apple Silicon: al estar en layout MLX y ejecutarse con unos 3,2-3,4 GB en bf16, es viable en un Mac con memoria unificada para experimentos locales de decodificación a unos 70 tok/s en un M2.
- Docencia y demostraciones de cómputo incrustado: ilustra de forma tangible cómo incrustar un intérprete en los pesos de un modelo y comparar su comportamiento con el modelo base sin circuito.
- Generación de problemas sintéticos de aritmética con corrección automática: el harness del repositorio permite generar y puntuar conjuntos de problemas por longitud de dígitos, reutilizable para evaluar otros modelos.

## Benchmarks y rendimiento

Evaluación del autor con decodificación greedy sobre 440 problemas sintéticos (40 por longitud de dígitos, de 2 a 12 dígitos, sumas, restas y multiplicaciones de enteros de igual longitud), con el prompt de tool use:

| Digitos | Precision |
|---|---|
| 2 / 3 / 4 / 5 / 6 | 95% / 95% / 95% / 98% / 100% |
| 7 / 8 / 9 / 10 / 11 / 12 | 90% / 95% / 92% / 75% / 68% / 68% |
| Total | 88,2% |

Comparación con el modelo base sin circuito: Qwen3.5-0.8B con prompt neutro obtiene un 31,6% en el mismo conjunto. Los 52 errores fueron todos restas (suma y multiplicación al 100%), atribuidos a que Qwen elige la herramienta equivocada o reformula un resultado incorrecto. En la verificación de ejecución libre sobre 40 problemas de 3 a 6 dígitos, MLX obtuvo 32/40 y Hugging Face 34/40; el circuito devolvió el resultado correcto en las 41 llamadas realizadas en MLX. Es una única ejecución y cada problema equivale a 2,5 puntos porcentuales.

## Requisitos de hardware

- VRAM/memoria: aproximadamente 3,2-3,4 GB en bf16; no se recomienda cuantizar porque el circuito depende de aritmética bf16 exacta.
- GPU recomendadas: Apple Silicon (M1/M2/M3 y posteriores) con memoria unificada suficiente; validado en M2 y en Hugging Face con backend MPS. CUDA no está validado según la información disponible.
- Cabe en GPU de consumo: sí, en cualquier Mac con al menos unos 6-8 GB de memoria unificada; en GPU NVIDIA de consumo no hay validación documentada.
- Despliegue: no funciona con `mlx_lm.load` estándar; requiere `qwenputer_mlx.merged_mlx.load_merged` del repositorio del autor y el paquete upstream `chipformer` para los identificadores de la BIOS. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: prefill de la BIOS (5.392 tokens) una sola vez, unos 6 segundos, con caché reutilizada; decodificación de aproximadamente 70 tok/s en un M2.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Aritmetica multi-digito | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwenputer-0.8b-chip8-mlx | 1,7B (37 capas) | no disponible | 88,2% (2-12 digitos) | apache-2.0 | Hugging Face, MLX |
| Qwen/Qwen3.5-0.8B (base) | 0,8B | no disponible | 31,6% (mismo conjunto) | no disponible en la informacion | Hugging Face |
| qwenputer-0.8b-chip8-mlx-rl | 1,7B (37 capas) | no disponible | no disponible en la informacion | apache-2.0 | Hugging Face, MLX |

La comparativa se limita al modelo base y a la variante con RL del mismo autor, que son las referencias documentadas. No se dispone de datos de otros modelos pequeños con cómputo aritmético incrustado para una comparación adicional.

## Limitaciones y advertencias

- No cuantizar: el circuito depende de aritmética bf16 exacta y el autor espera que la cuantización lo rompa; no se ha probado.
- Requiere el paquete upstream `chipformer` para los identificadores de la BIOS, sin versión etiquetada ni commit fijado (se usó `main` descargado el 2026-12-06), lo que compromete la reproducibilidad.
- La exactitud se validó en MLX (Apple Silicon) y en Hugging Face con MPS; CUDA no está validado.
- Dependencia de un runtime propio: `mlx_lm.load` estándar no puede cargarlo.
- Todos los errores observados fueron restas, por elección incorrecta de herramienta del modelo base; el circuito no corrige una llamada equivocada.
- Los resultados provienen de una única ejecución sobre problemas sintéticos, no de benchmarks estándar como MMLU o GSM8K.
- El modelo es texto únicamente; la torre de visión se elimina en el layout MLX.
- La discrepancia entre el layout documentado upstream y el construido (hidden 1664 frente a 2048) no está explicada y puede afectar a la comparación con otras variantes.
- El autor advierte de un fallo conocido en mlx 0.31.2 con `x.at[:4,:4].add(...)` en rebanadas 2D, sorteado en las herramientas de fusión.
- Licencia apache-2.0 para este port, pero el método upstream es MIT y se debe respetar el aviso `NOTICE.md`; el modelo no está afiliado ni respaldado por el autor de Qwenputer.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/johnhalloran/qwenputer-0.8b-chip8-mlx
- Variante con RL: https://huggingface.co/johnhalloran/qwenputer-0.8b-chip8-mlx-rl
- Repositorio del port, harness y tests: https://github.com/johnhalloran321/qwenputer-rl
- Proyecto upstream Qwenputer (MIT, Divyansh Agrawal): https://github.com/divagr18/qwenputer
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
