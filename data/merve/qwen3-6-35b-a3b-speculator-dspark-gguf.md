# merve/Qwen3.6-35B-A3B-speculator.dspark-GGUF

## Resumen

Este repositorio contiene un modelo borrador (draft model) en formato GGUF para decodificación especulativa de tipo DSpark, diseñado para acelerar la inferencia del modelo objetivo `Qwen/Qwen3.6-35B-A3B`. Lo publica el usuario `merve` en Hugging Face y deriva de la conversión del modelo `RedHatAI/Qwen3.6-35B-A3B-speculator.dspark`, realizada con `llama.cpp` mediante el espacio GGUF My Speculator.

No es un modelo generativo independiente, sino un componente auxiliar que propone tokens candidatos que el modelo objetivo verifica en paralelo. Su relevancia radica en que permite reducir la latencia de generación de un modelo MoE de 35B parámetros totales sin necesidad de hardware adicional, siempre que se use con un runtime compatible con decodificación especulativa DSpark (por ejemplo, `llama-server` de `llama.cpp`).

El repositorio pesa 2,9 GB y contiene dos ficheros GGUF (BF16 y Q8_0). Los metadatos del Hub indican 950.005.761 parámetros en los pesos, coherente con un borrador compacto respecto al modelo objetivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (borrador para decodificación especulativa DSpark sobre Qwen3.6-35B-A3B) |
| Parametros totales | 950.005.761 (metadatos del Hub para los pesos del borrador) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16, Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del borrador ni su procedimiento de entrenamiento. Se sabe que es un modelo de tipo DSpark con relación `drafter` respecto al modelo base `Qwen/Qwen3.6-35B-A3B`, y que se usa en el flujo de decodificación especulativa de `llama.cpp` con el tipo de especulación `draft-dspark`.

El modelo original del que deriva esta conversión es `RedHatAI/Qwen3.6-35B-A3B-speculator.dspark`. No se han publicado en la información proporcionada datos sobre el número de tokens de entrenamiento, composición del dataset ni técnicas de alineación (RLHF, DPO u otras).

## Capacidades

- Generación de tokens candidatos para decodificación especulativa sobre `Qwen/Qwen3.6-35B-A3B`.
- Integración con `llama-server` de `llama.cpp` mediante `--spec-type draft-dspark`.
- Soporte de `--spec-draft-n-max` para configurar el número máximo de tokens propuestos por paso (el ejemplo de la model card usa 8).
- Compatible con `--jinja` y `-fa on` (flash attention) en el ejemplo de uso proporcionado.
- No es un modelo conversacional autónomo: su función es asistir al modelo objetivo.
- Capacidades multilingües, de razonamiento, código o tool calling: no disponibles para el borrador en sí (dependen del modelo objetivo).

## Casos de uso

- Aceleración de inferencia de `Qwen/Qwen3.6-35B-A3B` en producción: usar el borrador como draft model en `llama-server` para reducir la latencia por token generado, manteniendo la calidad del modelo objetivo gracias a la verificación paralela.
- Despliegue en servidores con GPU única: al ser un borrador de ~950M parámetros en BF16 o Q8_0, el coste adicional de VRAM es reducido frente a ejecutar el modelo objetivo solo, lo que permite ganar velocidad sin cambiar de hardware.
- Servicios de chat de baja latencia: en aplicaciones conversacionales con requisitos de tiempo por respuesta ajustados, la decodificación especulativa con DSpark puede mejorar el throughput efectivo del modelo objetivo.
- Pipelines de generación de código asistida: al acelerar la generación token a token, mejora la experiencia en autocompletado o generación de bloques de código con el modelo objetivo.
- Evaluación comparativa de técnicas de decodificación especulativa: el repositorio permite reproducir experimentos con `--spec-type draft-dspark` y distintos valores de `--spec-draft-n-max` frente a decodificación estándar.
- Integración en entornos `llama.cpp` existentes: al estar en GGUF, se puede cargar con `-md` o `-hfd` sin conversiones adicionales, lo que simplifica su adopción en despliegues ya basados en `llama.cpp`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM adicional estimada para el borrador: aproximadamente 1,9 GB en BF16 (950M parámetros × 2 bytes) y en torno a 1 GB en Q8_0, según los ficheros incluidos y el tamaño del repo (2,9 GB).
- El requisito principal de VRAM lo marca el modelo objetivo `Qwen/Qwen3.6-35B-A3B`; el borrador añade una sobrecarga pequeña.
- GPU recomendadas: no disponibles en la información proporcionada; la viabilidad depende del modelo objetivo y de la cuantización elegida para este.
- Compatibilidad con GPU de consumo: no confirmada en la información disponible; depende del modelo objetivo y de su cuantización.
- Opciones de despliegue: `llama-server` de `llama.cpp` con `--spec-type draft-dspark`; también cabe esperar compatibilidad con otros runtimes que implementen decodificación especulativa DSpark, aunque no se documenta en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| merve/Qwen3.6-35B-A3B-speculator.dspark-GGUF | 950.005.761 (borrador) | no disponible | no disponible | apache-2.0 | GGUF en Hugging Face |
| RedHatAI/Qwen3.6-35B-A3B-speculator.dspark | no disponible | no disponible | no disponible | no disponible | Hugging Face (origen de la conversión) |
| Qwen/Qwen3.6-35B-A3B | 35B (según nombre del modelo) | no disponible | no disponible | no disponible | Hugging Face (modelo objetivo) |

No se dispone de datos de rendimiento ni de otros borradores comparables en la información proporcionada.

## Limitaciones y advertencias

- Es un modelo borrador: no debe usarse como modelo generativo independiente; su salida debe verificarse contra el modelo objetivo.
- La calidad de la aceleración depende de la tasa de aceptación de tokens propuestos; no se han publicado métricas de aceptación en la información disponible.
- Requiere un runtime que soporte decodificación especulativa DSpark (`--spec-type draft-dspark` en `llama.cpp`); en runtimes sin ese soporte no es utilizable.
- No se documentan sesgos, idiomas soportados ni comportamiento multilingüe del borrador.
- La licencia del borrador es Apache 2.0, pero el uso en producción debe verificar también la licencia del modelo objetivo `Qwen/Qwen3.6-35B-A3B`, que no se detalla en la información proporcionada.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de validación en producción.
- No se especifican requisitos mínimos de versión de `llama.cpp` para soportar `draft-dspark`; conviene comprobar la documentación de decodificación especulativa del proyecto.

## Enlaces

- Repositorio GGUF: https://huggingface.co/merve/Qwen3.6-35B-A3B-speculator.dspark-GGUF
- Modelo original del borrador: https://huggingface.co/RedHatAI/Qwen3.6-35B-A3B-speculator.dspark
- Modelo objetivo: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Espacio de conversión GGUF My Speculator: https://huggingface.co/spaces/merve/gguf-my-speculator
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- Documentación de decodificación especulativa de llama.cpp: https://github.com/ggml-org/llama.cpp/blob/master/docs/speculative.md
