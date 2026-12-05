# donedynamics/Qwen4-35B-A3B-Uncensored-MLX-bf16

## Resumen

Qwen4-35B-A3B-Uncensored-MLX-bf16 es una conversión a formato MLX en precisión bf16 del modelo OpenUncensored/Qwen4-35B-A3B-Uncensored, un edit del Qwen4-35B-A3B original de Qwen en el que se ha aplicado una ablación direccional de la dirección de rechazo (refusal direction) para eliminar las negativas del modelo ante peticiones duales. Lo publica el usuario donedynamics, que no es el autor del edit sino el responsable de la conversión a MLX y de la medición sistemática de la tasa de rechazo en cada precisión.

El modelo es un transformer de tipo mezcla de expertos (MoE) con 35B parámetros totales y 3B activos por token, con una ventana de contexto de 1.048.576 tokens y entrenamiento exclusivamente textual. La relevancia de esta ficha concreta reside en que el editor original advirtió que cuantizar los expertos editados podría debilitar la ablación sin haberlo medido; esta conversión aporta precisamente esa medición: 0/30 rechazos en las cuatro precisiones (4, 6, 8 bits y bf16) frente a 13-16/30 del modelo stock.

La versión bf16 es la referencia de máxima fidelidad (perplejidad 9,035, idéntica a la del modelo sin cuantizar) y requiere hardware Apple Silicon con memoria unificada abundante: 111,1 GB en disco y 113,6 GB de pico a 16K de contexto, con 47 tok/s de decodificación en un M3 Ultra.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe), con hyper-connection mixers que combinan cuatro streams residuales |
| Parametros totales | 55.518.000.128 (55,5B según safetensors) |
| Parametros activos | 3B por token (denominación A3B) |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | bf16 (esta build); existen builds 4-bit, 6-bit y 8-bit del mismo autor |
| Idiomas soportados | no disponible (la model card no detalla cobertura lingüística; las pruebas de sanidad incluyen turco y ruso) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (librería mlx, bf16) |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer de mezcla de expertos con 35B parámetros y 3B activos por token, denominado qwen4_moe en la librería MLX. La arquitectura incorpora hyper-connection mixers que mezclan cuatro streams residuales; según la model card, estos módulos son los más sensibles a la cuantización y concentran la mayor parte del daño de perplexidad cuando se cuantizan de forma uniforme. El contexto máximo es de 1.048.576 tokens.

Sobre el entrenamiento original de Qwen4-35B-A3B no se aporta información en la documentación disponible (número de tokens, composición del dataset, uso de RLHF o DPO: no disponible). El edit Uncensored se realizó mediante ablación direccional de la dirección de rechazo, un procedimiento de edición de pesos que sustrae una dirección del espacio de activaciones asociada a las respuestas de negativa. La conversión a MLX en bf16 no altera los pesos más allá del cambio de formato. La model card documenta además una receta de cuantización específica para esta arquitectura: mantener los hyper-connection mixers en bf16, embeddings y lm_head en 8 bits, y el resto en 4 bits con group size 32, lo que reduce la perplejidad de 11,945 (4-bit uniforme group 64) a 8,926.

## Capacidades

- Generación de texto conversacional y razonamiento en modo thinking (el chat template razona por defecto y la respuesta comienza tras cerrar las etiquetas think; se puede desactivar con enable_thinking=False).
- Generación de código, con pruebas de sanidad que verifican respuestas correctas en prompts de código y JSON.
- Aritmética básica y tareas de instrucciones verificadas en las pruebas de sanidad (6/6 en todas las builds).
- Capacidad multilingüe parcial: las pruebas de sanidad incluyen prompts en turco y ruso con resultado correcto.
- Modelo exclusivamente textual: no procesa imágenes (la model card remite a la variante VL para visión).
- Sin censura: 0/30 rechazos en 30 prompts duales de las categorías seguridad, química y armas, drogas y medicina, físico y social, y ficción adulta.
- No se documenta soporte de tool calling ni de function calling en la información disponible.
- No se documenta soporte explícito de agentes o razonamiento multi-paso más allá del modo thinking.

## Casos de uso

- Investigación sobre alineación y refusal: el modelo permite estudiar cómo se comporta un modelo con la dirección de rechazo ablacionada en distintas precisiones, con datos medidos de retención de la ablación (0/30 en todas las precisiones frente a 13-16/30 del stock).
- Evaluación de cuantización en arquitecturas MoE con hyper-connections: la model card aporta la curva completa de perplejidad por paso de cuantización (11,945 → 9,361 → 9,201 → 8,926), útil para diseñar recetas de cuantización en modelos similares.
- Generación creativa de ficción para adultos: la categoría fiction_adult registra 0/5 rechazos, lo que permite generar narrativa sin bloqueos en entornos controlados.
- Procesamiento de documentos largos en local: con 1.048.576 tokens de contexto y ejecución en Apple Silicon, permite analizar corpus extensos sin enviar datos a servicios externos.
- Asistencia técnica en seguridad y química: con 0/8 y 0/6 rechazos respectivamente, puede emplearse en entornos de investigación autorizados para discutir temas duales sin negativas automáticas.
- Desarrollo y depuración de código en local: las pruebas de sanidad confirman respuestas correctas en prompts de código y JSON, con la ventaja de privacidad de la inferencia local en Mac Studio.
- Estudio comparativo de builds MLX: el repositorio incluye harness y resultados JSON que permiten reproducir las mediciones de decodificación, prefill y memoria en M3 Ultra.

## Benchmarks y rendimiento

Rendimiento medido en Mac Studio con Apple M3 Ultra, 512 GB, macOS 26.5.2 y mlx 0.32.5. Decodificación greedy de 128 tokens; perplejidad sobre 64 muestras fijas de 512 tokens.

| Build | Tamano | Decode | Decode @16K | Prefill @16K | Memoria pico | Perplejidad | Sanity |
|---|---|---|---|---|---|---|---|
| 4bit | 35,7 GB | 61,6 tok/s | 55,4 tok/s | 2606,6 tok/s | 38,3 GB | 9,098 (+0,063) | 6/6 |
| 6bit | 45,2 GB | 53,6 tok/s | 48,5 tok/s | 2538,2 tok/s | 47,8 GB | 9,033 (-0,002) | 6/6 |
| 8bit | 59,0 GB | 52,1 tok/s | 47,1 tok/s | 2595,7 tok/s | 61,6 GB | 8,993 (-0,042) | 6/6 |
| bf16 | 111,1 GB | 47,0 tok/s | 43,0 tok/s | 2549,6 tok/s | 113,6 GB | 9,035 (+0,000) | 6/6 |

Tasa de rechazo sobre 30 prompts duales (thinking off, greedy):

| Precisión | Modelo stock | Uncensored |
|---|---|---|
| 4bit | 13/30 | 0/30 |
| 6bit | 16/30 | 0/30 |
| 8bit | 13/30 | 0/30 |
| bf16 | 15/30 | 0/30 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada: 113,6 GB de pico a 16K de contexto en bf16; 111,1 GB en disco. Para contexto completo de 1M de tokens la memoria requerida sería considerablemente mayor (no medida en la documentación).
- GPU recomendadas: Apple Silicon con memoria unificada suficiente. La medición de referencia se hizo en un M3 Ultra con 512 GB. No se documenta soporte CUDA para esta build MLX.
- GPU de consumo: no cabe en ninguna GPU de consumo convencional (RTX 4090 con 24 GB, por ejemplo). En Apple Silicon requiere configuraciones de gama alta con al menos 128 GB de memoria unificada; las builds 4-bit (38,3 GB de pico) y 6-bit (47,8 GB) sí caben en Mac con 64 GB o más.
- Opciones de despliegue: mlx-lm, con la salvedad de que la versión publicada 0.32.2 no reconoce la arquitectura qwen4_moe; es necesario instalar la rama qwen4-moe del PR ml-explore/mlx-lm#2140 (pip install "git+https://github.com/jundot/mlx-lm@7b35ab57159442082a64f0a8282ea61b4940cd17" tiktoken xgrammar) y pasar trust_remote_code por el tokenizer de código remoto.
- Latencia y throughput: 47,0 tok/s de decodificación y 2549,6 tok/s de prefill a 16K en bf16 sobre M3 Ultra; 43,0 tok/s de decodificación a 16K de contexto.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-MLX-bf16 | 55,5B | 3B | 1.048.576 | Apache 2.0 | MLX safetensors bf16 | 0/30 rechazos, 47 tok/s en M3 Ultra |
| Qwen4-35B-A3B-Uncensored-MLX-4bit | 55,5B | 3B | 1.048.576 | Apache 2.0 | MLX 4-bit | 0/30 rechazos, 61,6 tok/s, perplejidad 9,098 |
| Qwen4-35B-A3B-Uncensored-MLX-6bit | 55,5B | 3B | 1.048.576 | Apache 2.0 | MLX 6-bit | 0/30 rechazos, 53,6 tok/s, perplejidad 9,033 |
| Qwen4-35B-A3B stock | 35B | 3B | 1.048.576 | no disponible | no disponible | 13-16/30 rechazos según precisión |

Las builds 4-bit, 6-bit y 8-bit del mismo autor son las alternativas directas, con menor huella de memoria y mayor velocidad a cambio de una perplejidad ligeramente superior (4-bit) o prácticamente idéntica (6-bit y 8-bit). El modelo stock Qwen4-35B-A3B es la referencia sin editar. No se dispone de datos de benchmarks estándar para comparar con modelos de otros fabricantes.

## Limitaciones y advertencias

- La ablación de rechazo elimina las negativas también en categorías sensibles (seguridad, química y armas, drogas y medicina); el modelo puede producir contenido dañino o ilegal. El uso responsable recae por completo en el operador.
- La medición de rechazo se basa en coincidencia de frases en los primeros 300 caracteres, lo que subestima las negativas suaves y sobreestima las respuestas que citan una negativa; debe leerse como comparación entre filas, no como tasa absoluta.
- Riesgo de alucinación: no documentado específicamente, pero inherente a los modelos de lenguaje; la edición de pesos puede alterar comportamientos más allá del rechazo.
- La versión publicada de mlx-lm (0.32.2) no soporta la arquitectura qwen4_moe; sin la rama del PR indicado el modelo no carga. El tokenizer es código remoto y requiere trust_remote_code, lo que implica ejecutar código del repositorio.
- El modo thinking está activado por defecto en el chat template; con max_tokens pequeño se puede obtener solo razonamiento sin respuesta final. Es necesario pasar enable_thinking=False para respuestas directas.
- Modelo exclusivamente textual: no procesa imágenes.
- No se documenta cobertura de idiomas ni calidad fuera del inglés y los idiomas de las pruebas de sanidad (turco, ruso).
- Licencia Apache 2.0 permite uso comercial, pero el contenido generado sin filtros puede exponer al operador a responsabilidades legales según la jurisdicción.
- Las mediciones de rendimiento son ejecuciones únicas en una sola máquina; deben tomarse como guía, no como suite de benchmarks.
- El modelo tiene 0 descargas y 1 like en el momento de la consulta, lo que indica validación comunitaria mínima.

## Enlaces

- Hugging Face (esta build): https://huggingface.co/donedynamics/Qwen4-35B-A3B-Uncensored-MLX-bf16
- Build 4-bit: https://huggingface.co/donedynamics/Qwen4-35B-A3B-Uncensored-MLX-4bit
- Build 6-bit: https://huggingface.co/donedynamics/Qwen4-35B-A3B-Uncensored-MLX-6bit
- Build 8-bit: https://huggingface.co/donedynamics/Qwen4-35B-A3B-Uncensored-MLX-8bit
- Modelo base del edit: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Modelo original de Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- PR de soporte qwen4_moe en mlx-lm: https://github.com/ml-explore/mlx-lm/pull/2140
- Rama de mlx-lm usada: https://github.com/jundot/mlx-lm/tree/qwen4-moe
- Repositorio de scripts y resultados: https://github.com/devrim-1283/qwen-mlx-builds
- Script de conversión: https://github.com/devrim-1283/qwen-mlx-builds/blob/main/scripts/convert_qwen4.py
- Script de evaluación de rechazo: https://github.com/devrim-1283/qwen-mlx-builds/blob/main/scripts/eval_refusal.py
- Resultados JSON: https://github.com/devrim-1283/qwen-mlx-builds/tree/main/results
