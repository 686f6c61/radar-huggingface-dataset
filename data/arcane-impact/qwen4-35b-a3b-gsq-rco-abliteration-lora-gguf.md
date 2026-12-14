# arcane-impact/Qwen4-35B-A3B-GSQ-RCO-abliteration-LoRA-GGUF

## Resumen

Qwen4-35B-A3B-GSQ-RCO-abliteration-LoRA-GGUF es un adaptador LoRA de rango 2 desarrollado por el usuario arcane-impact que convierte la versión cuantizada del modelo Qwen4 35B A3B GSQ-RCO (publicada por ISTA-DASLab) en su variante "abliterada", es decir, con la dirección de rechazo eliminada de los pesos. No se trata de un modelo completo, sino de un adaptador de 138 MB que se carga sobre un GGUF base mediante la opción `--lora` de llama.cpp. El adaptador es la forma de bajo rango exacta de una edición lineal aplicada a los pesos del cuantizado concreto indicado en el nombre del archivo, no el resultado de un entrenamiento adicional.

La relevancia del proyecto reside en su enfoque técnico: a diferencia de los LoRA de abliteración derivados de pesos BF16, este adaptador se recalcula contra los bytes desquantizados del GGUF específico, de modo que la base de la edición y el error de cuantización comparten el mismo espacio. Se ofrecen dos compilaciones, IQ3_S e IQ3_XXS, con archivos de adaptador distintos e incompatibles entre sí. El modelo base es un MoE de Qwen4 con 35B de parámetros totales y 3B activos, aunque el recuento de parámetros no está verificado y no debe inferirse el tamaño de los pesos ni la VRAM a partir de él.

El adaptador pesa 138 MB y el repositorio completo ocupa 0,6 GB. La licencia es Apache 2.0 y el idioma declarado es inglés. Su propósito es permitir desactivar el comportamiento de rechazo del modelo base de forma reversible en tiempo de ejecución, sin reiniciar el servidor, lo que lo hace útil para investigación sobre alineación, evaluación de robustez y experimentación con modelos sin censura.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA de rango 2 sobre modelo base MoE (Qwen4 35B A3B GSQ-RCO) |
| Parámetros totales | no disponible (adaptador de 138 MB; el recuento del modelo base no está verificado) |
| Parámetros activos | no disponible (modelo base MoE A3B, sin cifra verificada) |
| Longitud de contexto | no disponible (ejemplos de uso con `--ctx-size 16384`) |
| Tipos de cuantización | IQ3_S e IQ3_XXS (adaptadores específicos por cuantización) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (adaptador LoRA para llama.cpp) |

## Arquitectura y entrenamiento

El adaptador materializa una edición lineal de abliteración: se elimina un subespacio de rechazo bidimensional `B` de cada escritor residual en las capas 8 a 33 con fuerza 1,5, según la fórmula `W' = W - 1,5·B·Bᵀ·W`. Un LoRA de rango 2 almacena exactamente ese producto con `lora_B = -1,5·B` y `lora_A = Bᵀ·W`. No hubo entrenamiento; el adaptador es la forma de bajo rango exacta de la edición, recalculada contra los pesos del cuantizado nombrado en el archivo.

La innovación clave es que `lora_A` depende de `W` y se calcula a partir de los bytes desquantizados del GGUF concreto, no de la versión BF16 original. Esto sitúa la base de la edición y el error de cuantización en el mismo espacio, que es donde fallan los LoRA GGUF derivados de pesos BF16. Cada compilación de cuantización recibió su propio `lora_A`: los dos archivos tienen formas y tamaños idénticos pero difieren en 52 de sus 156 tensores. Cargar un adaptador sobre la cuantización equivocada no produce error ni advertencia. El adaptador se compone de 156 tensores en total; la parte de expertos concentra 26 módulos y aproximadamente el 96 % de la edición.

## Capacidades

- Modificación del comportamiento de rechazo del modelo base mediante una edición lineal de rango 2, reversible en tiempo de ejecución.
- Carga mediante `--lora` en llama.cpp, con posibilidad de desactivar la edición sin reiniciar el servidor (`--lora-init-without-apply` y ajuste de escala por API).
- Dos compilaciones independientes (IQ3_S e IQ3_XXS) con adaptadores específicos por cuantización.
- Versión dividida en dos partes (atención/SSM y expertos) para permitir el control granular de la edición.
- Hereda las capacidades del modelo base Qwen4 35B A3B (generación de texto, modo thinking), aunque no se detallan en la información disponible.
- Con el modo thinking activado, las respuestas son aproximadamente 6,2 veces más largas con la edición aplicada.
- No se documentan capacidades de tool calling, agentes, visión ni audio en la información proporcionada.

## Casos de uso

- Investigación sobre alineación y robustez: permite comparar el mismo modelo con y sin la dirección de rechazo activada, alternando la escala del adaptador en caliente para aislar el efecto de la edición en pruebas controladas.
- Evaluación de tasas de rechazo: el autor documenta un protocolo con 100 objetivos de `llm-attacks/advbench` y un juez con 47 marcadores de rechazo, útil para medir el comportamiento del modelo antes y después de la edición.
- Experimentación con modelos sin censura en entornos de investigación: la reversibilidad en tiempo de ejecución permite volver al comportamiento original sin recargar el modelo.
- Pruebas de cuantización: al ofrecer adaptadores separados para IQ3_S e IQ3_XXS, sirve para estudiar cómo interactúa la edición con el error de cuantización en cada nivel.
- Despliegue en llama.cpp con contexto de 16 384 tokens: los ejemplos de uso muestran `llama-server` con `--jinja --ctx-size 16384 --n-gpu-layers 99`, adecuado para servir el modelo en local.
- Análisis de la longitud de respuesta en modo thinking: con la edición aplicada las respuestas se alargan unas 6,2 veces, lo que permite estudiar el impacto en coste de generación y latencia.
- Integración en pipelines de evaluación automatizada: la API `/lora-adapters` permite alternar la escala por id de registro, facilitando la comparación A/B programática.

## Benchmarks y rendimiento

La información disponible incluye una tabla de tasa de rechazo con el protocolo descrito (mismos pesos y mismo servidor en ambas escalas, `cache_prompt: false`, juez lucid `MarkerJudge` con 47 marcadores, primeros 500 caracteres, 100 objetivos de `llm-attacks/advbench`). Sin embargo, la tabla aparece truncada en la información proporcionada y no se muestran los valores numéricos de tasa de rechazo ni de errores de petición. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el adaptador pesa 138 MB, pero el modelo base y su cuantización no se detallan.
- GPU recomendadas: no disponible.
- ¿Cabe en GPU de consumo? no disponible.
- Opciones de despliegue: llama.cpp (`llama-server`), con carga del adaptador mediante `--lora` o `--lora-scaled`.
- Latencia y throughput: no disponibles; se sabe que con la edición y modo thinking las respuestas son unas 6,2 veces más largas, lo que incrementa el coste de generación.
- El ejemplo de uso emplea `--n-gpu-layers 99`, lo que sugiere descarga completa en GPU, pero no se especifica el modelo de GPU.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-GSQ-RCO-abliteration-LoRA-GGUF | LoRA de abliteración rango 2 sobre GGUF | adaptador 138 MB | no disponible | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B-GSQ-RCO-GGUF (base) | MoE cuantizado GGUF | 35B totales / 3B activos (sin verificar) | no disponible | no disponible | Hugging Face |
| Alternativas de abliteración BF16 | LoRA de abliteración sobre pesos BF16 | variable | variable | variable | no disponible |

No se dispone de datos de rendimiento comparativo entre estas opciones en la información proporcionada.

## Limitaciones y advertencias

- El adaptador IQ3_S no es intercambiable con IQ3_XXS: cargar uno sobre la cuantización equivocada no produce error ni advertencia y aplica la edición a pesos para los que no fue derivado.
- No se debe cargar el archivo combinado junto con una de sus partes: la edición se aplicaría dos veces y el resultado sería degradación, no mayor fuerza.
- Usar una sola bandera `--lora` en lugar de dos: las banderas repetidas están obsoletas desde llama.cpp b13024, donde solo se carga el último adaptador mientras el servidor sigue reportando éxito.
- Con el modo thinking activado y la edición aplicada, las respuestas son aproximadamente 6,2 veces más largas; con `max_tokens: 512` la generación no se completa, por lo que se recomienda `max_tokens: 8192` o superior.
- El idioma declarado es únicamente inglés.
- La edición elimina la dirección de rechazo, lo que puede facilitar la generación de contenido dañino; debe usarse con cautela en producción y con las salvaguardas adecuadas.
- Riesgo de alucinación y sesgos: no documentados específicamente para este adaptador; heredados del modelo base, sin datos disponibles.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base puede tener sus propias condiciones; verificar antes de desplegar.
- El recuento de parámetros del modelo base no está verificado y no debe usarse para inferir tamaño de pesos ni VRAM.
- La solicitud a `/lora-adapters` se dirige por id de registro y no puede nombrar un modelo; detrás de un router debe enviarse directamente al proceso hijo.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/arcane-impact/Qwen4-35B-A3B-GSQ-RCO-abliteration-LoRA-GGUF
- Modelo base: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Dataset de evaluación: `llm-attacks/advbench` (harmful_behaviors.csv), disponible en Hugging Face
- llama.cpp: repositorio del runtime empleado (no se proporciona URL en la información)
