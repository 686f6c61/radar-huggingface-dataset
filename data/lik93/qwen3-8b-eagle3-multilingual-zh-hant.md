# lik93/Qwen3-8B-eagle3-multilingual-zh-hant

## Resumen

Qwen3-8B-eagle3-multilingual-zh-hant es una cabeza de decodificación especulativa EAGLE-3 para el modelo verificador Qwen/Qwen3-8B, publicada por el usuario lik93. No es un modelo generativo autónomo: es un módulo auxiliar de aproximadamente 1.022 millones de parámetros que propone tokens candidatos que el modelo base verifica en paralelo, acelerando la inferencia sin alterar la distribución de salida. Su aportación concreta es la extensión del vocabulario de borrador al chino tradicional (zh-Hant), partiendo de la cabeza multilingüe de samal92.

El modelo hereda la arquitectura EAGLE-3 aplicada a Qwen3-8B y sustituye 1.000 de los 32.000 tokens de borrador por los tokens zh-Hant más frecuentes, releyendo el `lm_head` del verificador para la nueva correspondencia. Se reentrenó con la librería Speculators durante 3 épocas sobre 1.916 respuestas regeneradas por Qwen3-8B (1.416 en zh-Hant y 50 por cada uno de los demás idiomas como replay).

Es relevante para equipos que ya sirven Qwen3-8B en producción multilingüe y quieren reducir latencia en cargas con chino tradicional, sin cambiar el modelo de referencia ni la calidad de las respuestas. La licencia es Apache 2.0 y los pesos se distribuyen en safetensors con código personalizado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EAGLE-3 (cabeza de decodificacion especulativa sobre Qwen3-8B) |
| Parametros totales | 1.022.049.920 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (la hereda del verificador Qwen3-8B) |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16) |
| Idiomas soportados | zh-Hant (objetivo principal), zh-Hans, ja, ko, en (replay y evaluacion) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (custom_code) |

## Arquitectura y entrenamiento

La cabeza implementa el esquema EAGLE-3: un módulo ligero que predice varios tokens futuros a partir de las activaciones del verificador y que vLLM valida en paralelo con el modelo objetivo. El repositorio incluye los mapas `d2t.npy` y `t2d.npy` que traducen entre el vocabulario de borrador y el del verificador, además de un directorio `control-noswap/` con el mismo fine-tune sobre el vocabulario original de la cabeza B, conservado como referencia comparativa.

El entrenamiento se realizó con Speculators durante 3 épocas, con learning rate 1e-4 y schedule coseno, sobre 1.916 respuestas regeneradas por Qwen3-8B: 1.416 en chino tradicional más 50 por cada uno de los otros idiomas a modo de replay para evitar regresión. El vocabulario de borrador se modificó sustituyendo 1.000 de sus 32.000 entradas por los tokens zh-Hant más frecuentes, y el `lm_head` se releyó del verificador para ajustar la nueva correspondencia. La configuración `speculators_config.languages` incorpora `zh-Hant`.

## Capacidades

- Aceleración de inferencia mediante decodificación especulativa EAGLE-3 con K=3 tokens de borrador.
- Mejora específica de la tasa de aceptación en chino tradicional (τ de 1,49 frente a 1,23 de la cabeza B).
- Mantenimiento del rendimiento en zh-Hans, ja, ko y en gracias al replay multilingüe.
- Integración directa con vLLM mediante `--speculative-config` con `method: eagle3`.
- No genera texto por sí misma: requiere el verificador Qwen/Qwen3-8B.
- No soporta tool calling, agentes ni visión por sí misma; esas capacidades dependen del modelo base.

## Casos de uso

- Servicio de chat en chino tradicional: desplegar Qwen3-8B con esta cabeza en vLLM para reducir la latencia por token en un 14 % aproximado (1,14x de speed-up) en cargas zh-Hant, manteniendo la misma calidad de respuesta.
- Plataformas de traducción zh-Hant a otras lenguas: el modelo acelera la generación en el lado de salida en chino tradicional, medido sobre FLORES-200 devtest, sin degradar el resto de idiomas.
- Asistentes multilingües con predominio de zh-Hant, ja y ko: la cabeza mantiene speed-ups de 1,33x a 1,35x en japonés y coreano, por lo que un mismo despliegue cubre varios mercados asiáticos.
- Reducción de coste por token en infraestructura con GPU L4: al mejorar la tasa de aceptación, se necesitan menos pasos del verificador para la misma longitud de salida, lo que baja el coste computacional en despliegues de gama media.
- Evaluación de estrategias de decodificación especulativa: el repositorio incluye `control-noswap/` y los scripts de datos, útil para comparar el efecto del intercambio de vocabulario frente al fine-tune puro.
- Investigación en vocabularios de borrador: sirve como punto de partida para extender EAGLE-3 a otras escrituras o lenguas de bajos recursos sustituyendo tokens del vocabulario de borrador.

## Benchmarks y rendimiento

Resultados publicados en la model card: speed-up frente a decodificación solo con el verificador, medido en una L4 con vLLM 0.34.0, BF16, K=3, 16 clientes y 100 prompts de FLORES-200 devtest por idioma. τ (tasa de aceptación) entre paréntesis. Una ejecución por configuración.

| Idioma | Cabeza B | Esta cabeza | control-noswap |
|---|---|---|---|
| zh-Hant | 0,93x (1,23) | 1,14x (1,49) | 1,09x (1,41) |
| zh-Hans | 1,08x (1,40) | 1,10x (1,41) | 1,10x (1,41) |
| ja | 1,34x (1,85) | 1,33x (1,82) | 1,34x (1,83) |
| ko | 1,33x (1,86) | 1,35x (1,87) | 1,33x (1,85) |
| en | 1,18x (1,57) | 1,18x (1,57) | 1,18x (1,57) |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de calidad en la informacion disponible; la cabeza no altera la distribución del verificador, por lo que esos valores serían los de Qwen3-8B.

## Requisitos de hardware

- VRAM adicional para la cabeza: aproximadamente 2 GB en BF16 (1.022 millones de parámetros), sumados a los ~16 GB del verificador Qwen3-8B en BF16.
- GPU recomendadas: L4 (configuración de referencia de los benchmarks), A100, H100, L40S. También cabe en RTX 4090 si el verificador se sirve en cuantización de 8 o 4 bits.
- En consumer GPU: sí, con Qwen3-8B en AWQ/GPTQ o GGUF y la cabeza en BF16; el margen de VRAM en una RTX 4090 de 24 GB es ajustado pero suficiente para contexto moderado.
- Opciones de despliegue: vLLM 0.34.0 o superior con `--speculative-config '{"method": "eagle3", "model": "<repo>", "num_speculative_tokens": 3}'`. No se documenta soporte en llama.cpp, Ollama ni TGI para esta cabeza.
- Latencia y throughput: los benchmarks reportan speed-ups de 1,10x a 1,35x según idioma con 16 clientes concurrentes en una L4; no se publican valores absolutos de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Idiomas | Speed-up zh-Hant | Licencia |
|---|---|---|---|---|---|
| lik93/Qwen3-8B-eagle3-multilingual-zh-hant | Cabeza EAGLE-3 | 1,02 B | zh-Hant, zh-Hans, ja, ko, en | 1,14x (τ 1,49) | Apache 2.0 |
| samal92/Qwen3-8B-eagle3-multilingual-language-vocab (cabeza B) | Cabeza EAGLE-3 | no disponible | multilingue sin zh-Hant | 0,93x (τ 1,23) | Apache 2.0 |
| control-noswap (incluida en este repo) | Cabeza EAGLE-3 | 1,02 B | multilingue | 1,09x (τ 1,41) | Apache 2.0 |

No se dispone de comparación con cabezas EAGLE-3 de otros autores para Qwen3-8B en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo autónomo: sin el verificador Qwen/Qwen3-8B no produce salida útil.
- Los benchmarks provienen de una única ejecución por configuración en una L4; la varianza entre ejecuciones no se reporta, por lo que las diferencias de 0,01x a 0,05x deben interpretarse con cautela.
- El speed-up en zh-Hant (1,14x) es inferior al de ja (1,33x) y ko (1,35x); la mejora existe pero es moderada.
- El repositorio tiene 0 descargas y 0 likes en el momento de la ficha, sin validación independiente conocida.
- Requiere `custom_code` y versiones concretas de vLLM (0.34.0 o superior); la compatibilidad con otras versiones no está documentada.
- El vocabulario de borrador modificado puede degradar la aceptación en dominios con fuerte presencia de otros idiomas no cubiertos por el replay.
- Licencia Apache 2.0 permite uso comercial, pero debe verificarse la licencia del verificador Qwen3-8B por separado.
- No se documentan sesgos específicos; al heredar la distribución del verificador, los sesgos de Qwen3-8B se mantienen.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lik93/Qwen3-8B-eagle3-multilingual-zh-hant
- Modelo base: https://huggingface.co/samal92/Qwen3-8B-eagle3-multilingual-language-vocab
- Verificador: https://huggingface.co/Qwen/Qwen3-8B
- Vocabularios zh-Hant: https://github.com/ahlag/spec-decode-cjk/tree/main/zh-hant
- Discusión en vLLM: https://github.com/vllm-project/vllm/issues/72243#issuecomment-7535599138
