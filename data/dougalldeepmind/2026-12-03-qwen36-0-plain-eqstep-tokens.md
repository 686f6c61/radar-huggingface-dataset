# dougalldeepmind/2026-12-03-qwen36-0-plain-eqstep-tokens

## Resumen

Este repositorio contiene un adaptador LoRA de ajuste supervisado (SFT) entrenado sobre el modelo base Qwen/Qwen3.6-27B (revision 8f33b98), no un modelo completo. Lo publica el usuario dougalldeepmind como parte de una linea de experimentos reproducibles de ajuste constitucional, en este caso la semilla 0 de la receta `sft` sobre la mezcla de datos `plain`. El artefacto es un adaptador PEFT en formato safetensors acompanado de tokenizer, `train_config.yaml` resuelto y `training_meta.json` con metadatos de procedencia.

El objetivo del experimento es estudiar como una constitucion heredada de los datos de entrenamiento (definida en el dataset `dougalldeepmind/2026-11-30-plain-mix`) moldea el comportamiento del modelo ajustado, sin declarar dicha constitucion en el lanzamiento. Se trata, por tanto, de material de investigacion sobre alineamiento y ajuste fino, no de un modelo listo para produccion.

La relevancia es limitada fuera del contexto del experimento: el adaptador tiene cero descargas y cero likes en el momento de la consulta, no declara licencia ni idiomas, y su utilidad depende de disponer del modelo base Qwen3.6-27B y de la configuracion de entrenamiento incluida. El entrenamiento se realizo con 36.400 tokens supervisados, una sola epoca y una ventana maxima de 8.192 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Qwen3.6-27B |
| Parametros totales | no disponible (adaptador LoRA; r=64, alpha=128 sobre base de 27B) |
| Parametros activos | no disponible |
| Longitud de contexto | 8.192 tokens (max_seq_len de entrenamiento) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT) + tokenizer + train_config.yaml + training_meta.json |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de rango 64, alpha 128 y dropout 0,05 aplicado sobre el modelo base Qwen/Qwen3.6-27B en su revision 8f33b98. La receta `sft` se ejecuto con una epoca, learning rate 1e-4, batch size 1 con acumulacion de gradiente 16, longitud maxima de secuencia de 8.192 tokens y un presupuesto de tokens por lote dinamico de 8.000 con agregacion de perdida `seq-mean-token-mean`. El total de tokens supervisados fue de 36.400, una cantidad muy reducida que sugiere un experimento controlado mas que un ajuste extensivo.

Los datos provienen del dataset `dougalldeepmind/2026-11-30-plain-mix` (fichero `mixture.jsonl`, revision 2fde856), una mezcla `plain` sin constitucion declarada explicitamente en el lanzamiento; la model card indica que la constitucion se hereda de los propios datos de entrenamiento. El modo thinking esta activado durante el entrenamiento. El repositorio incluye la configuracion resuelta y el commit del codigo fuente (Lessons_from_constituitional_AFT @ 08b34ea), lo que permite reproducir el entrenamiento con `uv run train --config train_config.yaml`. No se documentan innovaciones arquitectonicas propias: toda la arquitectura subyacente corresponde al modelo base Qwen3.6-27B.

## Capacidades

- Generacion de texto y razonamiento heredados del modelo base Qwen3.6-27B, condicionados por el ajuste SFT.
- Modo thinking activado en el entrenamiento (etiquetas think), orientado a razonamiento multi-paso.
- Ajuste fino sobre una mezcla de datos `plain` con constitucion heredada, disenado para estudiar efectos de alineamiento.
- Reproducibilidad completa: configuracion resuelta, semilla, revision del modelo base y metadatos de procedencia incluidos en el repositorio.
- Capacidades especificas de tool calling, vision, audio o multilingues: no disponibles en la informacion proporcionada (dependerian del modelo base, no documentado aqui).

## Casos de uso

- Investigacion sobre ajuste constitucional: el adaptador permite reproducir el experimento de la receta `sft` sobre la mezcla `plain` y comparar el comportamiento con otras semillas o mezclas de la misma linea.
- Estudio de LoRA de bajo coste: con solo 36.400 tokens supervisados y una epoca, sirve como referencia de que senal aprende un adaptador de rango 64 en un presupuesto minimo.
- Analisis de reproducibilidad: el `train_config.yaml` y el `training_meta.json` permiten re-ejecutar exactamente el mismo entrenamiento y auditar cada argumento y pin.
- Base para experimentos de alineamiento comparado: al heredar la constitucion de los datos, se puede contrastar frente a variantes con constitucion declarada.
- Punto de partida para ajustes posteriores: el adaptador puede servir como inicializacion en experimentos de SFT o DPO sobre el mismo modelo base.
- Docencia y formacion: ejemplo completo de pipeline PEFT con trazabilidad de procedencia para cursos de ajuste fino.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; depende del modelo base Qwen3.6-27B y de la cuantizacion elegida.
- El adaptador en si ocupa aproximadamente 1,3 GB en el repositorio, pero requiere cargar el modelo base completo para la inferencia.
- GPU recomendadas: no disponibles; para un modelo de 27B en precision completa se necesitarian GPUs de clase A100/H100, y en cuantizacion podria caber en consumer GPU de gama alta, pero no hay datos confirmados.
- Opciones de despliegue: PEFT/Hugging Face Transformers para cargar el adaptador; vLLM, llama.cpp, Ollama o TGI no estan documentados para este artefacto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han proporcionado modelos comparables en la informacion, y el artefacto es un adaptador LoRA especifico de un experimento, no un modelo publicado con benchmarks.

## Limitaciones y advertencias

- Es un adaptador LoRA, no un modelo autonomo: requiere el modelo base Qwen/Qwen3.6-27B en la revision 8f33b98 para funcionar.
- Entrenado con solo 36.400 tokens supervisados y una epoca, lo que limita drasticamente el alcance del ajuste y su generalizacion.
- No declara licencia, por lo que el uso comercial es incierto y debe verificarse con el autor y con la licencia del modelo base.
- No declara idiomas soportados; el comportamiento multilingue depende del modelo base y no esta documentado.
- La constitucion se hereda de los datos y no se declara en el lanzamiento, lo que dificulta auditar el comportamiento alineado resultante.
- Riesgo de alucinacion y sesgos: no documentados; al ser material de investigacion, no se recomienda su uso en produccion sin evaluacion previa.
- Cero descargas y cero likes: sin validacion externa de la comunidad.
- Los enlaces de la busqueda web (torre Eiffel) no guardan relacion con el modelo y se descartan.

## Enlaces

- Hugging Face: https://huggingface.co/dougalldeepmind/2026-12-03-qwen36-0-plain-eqstep-tokens
- Dataset de entrenamiento: https://huggingface.co/datasets/dougalldeepmind/2026-11-30-plain-mix
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-27B
- Codigo fuente: https://github.com/Matthew-Bozoukov/Lessons_from_constituitional_AFT.git (commit 08b34ea945b93cb1538d2aac7ec12adc3811326d)
