# dougalldeepmind/2026-12-31-glimmer-0-da-tools-15-a

## Resumen

El repositorio `dougalldeepmind/2026-12-31-glimmer-0-da-tools-15-a` contiene un adaptador LoRA de ajuste supervisado (SFT) sobre el modelo base `meta-models/Muse-Glimmer-30B`, en su revision `1b461a2`. Se trata, por tanto, de un peso incremental en formato PEFT (safetensors) mas tokenizador y ficheros de configuracion, no de un modelo completo autonomo: requiere cargar el modelo base de 30B y aplicar el adaptador encima.

El adaptador fue entrenado con la receta `sft`, semilla 0, sobre la mezcla de datos `dougalldeepmind/2026-11-30-da-tools-15-a-mix` (fichero `mixture.jsonl`, revision `20166e0`), con LoRA de rango 64, alpha 128, dropout 0.05, longitud maxima de secuencia 8192, una epoca, learning rate 1e-4, batch size 1 con acumulacion de gradiente 16 y 138 pasos de optimizador. Se activa modo de razonamiento (`thinking: true`), por lo que el modelo emite etiquetas think durante la generacion.

Su relevancia actual es acotada: es un artefacto de experimentacion reproducible (el repositorio incluye `train_config.yaml` y `training_meta.json` con todos los argumentos y pines para relanzar el entrenamiento) asociado al proyecto `Lessons_from_constituitional_AFT`, centrado en mezclas de datos y ajuste constitucional. No aporta arquitectura nueva ni datos de evaluacion publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con adaptador LoRA (r=64, alpha=128, dropout=0.05) sobre modelo base Muse-Glimmer-30B |
| Parametros totales | 30B en el modelo base (el adaptador LoRA anade pesos incrementales de rango reducido; numero exacto no disponible) |
| Parametros activos | no disponible (no se indica que el modelo base sea MoE) |
| Longitud de contexto | 8192 tokens (longitud maxima de secuencia de entrenamiento) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | no disponible (la licencia del modelo base tampoco se declara en la informacion proporcionada) |
| Formato de pesos | safetensors (adaptador PEFT LoRA) + tokenizador + train_config.yaml + training_meta.json |

## Arquitectura y entrenamiento

El artefacto es un adaptador PEFT LoRA sobre `meta-models/Muse-Glimmer-30B@1b461a2`. La configuracion de LoRA emplea rango 64, alpha 128 y dropout 0.05, aplicada sobre el modelo congelado. El entrenamiento uso receta `sft`, una epoca, learning rate 1e-4, batch size efectivo de 16 (batch 1 x grad_accum 16), 138 pasos de optimizador, longitud maxima de 8192 tokens y `dynamic_batching` con presupuesto de 8063 tokens. El campo `thinking` esta activado, de modo que el modelo genera trazas internas delimitadas por etiquetas think.

Los datos provienen de la mezcla `dougalldeepmind/2026-11-30-da-tools-15-a-mix` (fichero `mixture.jsonl`, revision `20166e0`), orientada aparentemente a tareas de herramientas (el nombre de la mezcla incluye `tools`), aunque no se detalla su composicion, numero de tokens ni si incorpora juicios RLHF o DPO. La "constitucion" del modelo se hereda de los datos de entrenamiento y no se declara explicitamente en el lanzamiento. No se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto autoregresiva sobre el modelo base Muse-Glimmer-30B, con el adaptador LoRA aplicado.
- Modo de razonamiento activado (`thinking: true`), con emision de etiquetas think antes de la respuesta final.
- Ajuste orientado a tareas de "tools" segun la identificacion de la mezcla de datos, si bien no se especifica que conjunto de funciones o esquemas se cubren.
- Ventana de 8192 tokens durante el entrenamiento, adecuada para conversaciones multi-turno o documentos medianos.
- Capacidades multilingues: no disponibles.
- Tool calling, function calling, agentes o visión: no declarados en la informacion proporcionada.

## Casos de uso

- Experimentacion reproducible en ajuste de modelos: el repositorio incluye `train_config.yaml` y `training_meta.json` con todos los argumentos, permitiendo relanzar el entrenamiento con `uv run train --config train_config.yaml` y comparar recetas sobre la mezcla `da-tools-15-a-mix`.
- Investigacion sobre mezclas de datos para herramientas: el adaptador sirve como punto de partida para evaluar si el ajuste sobre datos con componente "tools" mejora el uso de herramientas respecto al modelo base.
- Estudio de ajuste constitucional: el proyecto `Lessons_from_constituitional_AFT` sugiere su uso en analisis de como la constitucion heredada de los datos afecta al comportamiento del modelo final.
- Prototipado de agentes con razonamiento: al tener `thinking` activo y 8192 tokens de secuencia, puede emplearse para probar cadenas de razonamiento en tareas de varios pasos antes de pasar a modelos mayores.
- Linea base de comparacion en benchmarks internos: util como referencia de LoRA de rango 64 y una epoca sobre un modelo de 30B, midiendo el efecto del adaptador frente al base.
- Despliegue interno con vLLM o TGI cargando el base y el adaptador: escenario de inferencia controlada para evaluar latencia y calidad del adaptador antes de integrarlo en un pipeline productivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El modelo base tiene 30B parametros; en bf16/fp16 se estiman aproximadamente 60 GB de VRAM solo para pesos, mas KV cache y activaciones.
- Con cuantizacion a 8 bits el requisito baja a unos 30-32 GB; con 4 bits, alrededor de 16-18 GB, aunque el repositorio no declara tipos de cuantizacion soportados.
- GPU recomendadas: A100 80 GB o H100 80 GB para bf16; H100 NVL o dos A100 40 GB con tensor parallel para fp16. El adaptador LoRA anade una huella minima (decenas de MB) y puede aplicarse en linea sobre el base.
- En consumer GPU: posible solo con cuantizacion 4-bit en tarjetas de 24 GB (RTX 4090, RTX 3090) o 16-bit en 2x 4090 con tensor parallel.
- Opciones de despliegue: vLLM y TGI con soporte de adaptadores LoRA PEFT; llama.cpp/Ollama si el modelo base dispone de conversiones GGUF (no declarado).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| 2026-12-31-glimmer-0-da-tools-15-a (este) | 30B base + LoRA r=64 | 8192 | no disponible | no disponible | Hugging Face, safetensors |
| meta-models/Muse-Glimmer-30B | 30B | no disponible | no disponible | no disponible | Hugging Face |
| Otras mezclas del proyecto `dougalldeepmind/2026-11-30-da-tools-15-a-mix` | no disponible | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de informacion sobre modelos comparables alternativos (por ejemplo, otros adaptadores LoRA de 30B o modelos de tool use de tamano similar); los datos indicados se limitan a los artefactos referenciados en el README.

## Limitaciones y advertencias

- El artefacto no es un modelo autonomo: requiere el modelo base `meta-models/Muse-Glimmer-30B@1b461a2` y su tokenizador para funcionar.
- No se ha publicado licencia ni para el base ni para el adaptador, lo que impide confirmar si el uso comercial esta permitido.
- No se conocen los idiomas soportados ni se ha detallado composicion o tamano de la mezcla de datos; ello impide estimar sesgos, cobertura linguistica o calidad del ajuste.
- El entrenamiento fue de una epoca y 138 pasos: no hay evidencia de convergencia ni de ausencia de sobreajuste.
- El campo `thinking` esta activo, por lo que el modelo emite etiquetas think; si el prompt de usuario no las contempla, pueden filtrarse en las respuestas.
- La "constitucion" se hereda de los datos y no se declara en el lanzamiento, por lo que las politicas de comportamiento del modelo no son auditables a partir de la ficha.
- No hay benchmarks ni evaluaciones publicadas, por lo que no puede asumirse que el adaptador mejore al base en tool calling.
- Recomendacion de evaluar en pruebas internas antes de uso en produccion y de documentar la licencia del modelo base antes de cualquier despliegue.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/dougalldeepmind/2026-12-31-glimmer-0-da-tools-15-a
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-30B (revision 1b461a261934254dc8f8a1cdce71687c72498b50)
- Dataset de mezcla: https://huggingface.co/datasets/dougalldeepmind/2026-11-30-da-tools-15-a-mix (revision 20166e01420f28442b43cdeab4c79c624e253d45)
- Repositorio de codigo: https://github.com/Matthew-Bozoukov/Lessons_from_constituitional_AFT.git (commit a1dbe7a51bd07ae380c986247572e5f1818b9945)
