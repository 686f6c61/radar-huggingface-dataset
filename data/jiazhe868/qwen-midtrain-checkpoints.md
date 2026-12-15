# jiazhe868/qwen-midtrain-checkpoints

## Resumen

`jiazhe868/qwen-midtrain-checkpoints` es una coleccion de checkpoints de modelos base de la familia Qwen3.5 (0.8B, 2B, 4B y 9B) obtenidos tras una fase de preentrenamiento continuado (continued pretraining) sobre distintas mezclas de datos de un estudio empirico de mid-training. El repositorio lo mantiene el usuario jiazhe868 y acompana al codigo publicado en https://github.com/jiazhe868/qwen-midtrain, que documenta el diseno experimental, las mezclas y los resultados.

Cada carpeta del repositorio corresponde a una ejecucion concreta (diseno de cribado de 18 corridas, pilotos y experimento de dosis) y se guarda con el mismo layout que su modelo base, por lo que se puede cargar y servir exactamente igual que el modelo original mediante `AutoModelForCausalLM.from_pretrained` indicando el `subfolder` de la corrida. El interes no reside en un modelo nuevo, sino en la disponibilidad publica de checkpoints intermedios y finales de experimentos controlados sobre mezclas de datos (replay web, wiki en chino e ingles, matematicas, codigo, libros de texto y soluciones sinteticas), lo que convierte al repositorio en un recurso para investigacion sobre recetas de datos y mid-training.

El repositorio ocupa 520,8 GB en total, aloja pesos en formato safetensors y se distribuye bajo licencia Apache-2.0, la misma que los modelos base Qwen3.5. No dispone de pipeline declarado ni de idiomas listados en los metadatos de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de los modelos base Qwen3.5-Base; detalles no disponibles) |
| Parametros totales | Variantes de 0.8B, 2B, 4B y 9B segun la corrida |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; cuantizaciones derivadas no documentadas) |
| Idiomas soportados | No disponibles en metadatos; las mezclas de entrenamiento incluyen datos en ingles y chino (`wiki_en`, `wiki_zh`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Los checkpoints parten de los modelos base oficiales Qwen/Qwen3.5-0.8B-Base, Qwen/Qwen3.5-2B-Base, Qwen/Qwen3.5-4B-Base y Qwen/Qwen3.5-9B-Base, y conservan su arquitectura sin modificaciones estructurales. El entrenamiento consiste en preentrenamiento continuado con volumenes de entre 50M y 300M de tokens por corrida y tasas de aprendizaje maximas que oscilan entre 1e-06 y 3e-05, segun el experimento.

Las mezclas de datos estan documentadas en la model card y en el README del repositorio de codigo. Las corridas de control (`dose_control*`) usan un 85 % de `replay_web_edu` y un 15 % de `wiki_zh`. Las corridas de destilacion (`dose_distill*`) introducen proporciones variables de `synthetic_solutions` (hasta el 40 %), `reasoning_qa` (15 %), `math_web` (10 %), `code` (10 %), `replay_web_edu` (10 %), `textbooks` (5 %), `wiki_en` (5 %) y `wiki_zh` (5 %). Existen variantes con datos dificiles adicionales (`synthetic_solutions_hard`, `synthetic_solutions_numina`), con mayor peso en `replay_web_edu` (`dose_distill_fails*`) y con repeticiones de semilla (`seed2`, `seed3`) para estimar varianza. El diseno incluye un cribado de 18 corridas (`screen18_r*`), corridas piloto (`pilot_*`) y el experimento de dosis (`dose_*`). No se documenta en la informacion disponible el uso de RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Generacion de texto autoregresiva, heredada de los modelos base Qwen3.5-Base.
- Capacidades de razonamiento, matematicas y codigo reforzadas en las corridas de destilacion mediante `synthetic_solutions`, `reasoning_qa`, `math_web` y `code`.
- Capacidades multilingues parciales: las mezclas incluyen datos en ingles y chino (`wiki_en`, `wiki_zh`), aunque el soporte real de idiomas no esta documentado.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo de razonamiento extendido (etiquetas think), vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion sobre recetas de mid-training: el repositorio permite reproducir y comparar el efecto de distintas mezclas de datos (control frente a destilacion, dosis de tokens, tasas de aprendizaje) sobre modelos Qwen3.5 de cuatro tamanos, usando las corridas como linea base experimental.
- Estudio de escalado de datos sinteticos: las variantes `dose_distill_hard`, `dose_distill_fails` y `dose_distill_all` permiten analizar como cambia el rendimiento al introducir soluciones sinteticas dificiles o al aumentar el peso de datos de replay web, con semillas repetidas para medir varianza.
- Ajuste fino posterior (SFT) partiendo de checkpoints intermedios: al conservar el layout del modelo base, cualquier checkpoint puede cargarse con `AutoModelForCausalLM.from_pretrained` indicando el `subfolder` y usarse como punto de partida de un pipeline de SFT o LoRA.
- Evaluacion de olvido catastrofico: las corridas de control con 85 % de `replay_web_edu` sirven para medir cuanto conocimiento general se preserva tras el preentrenamiento continuado, comparando con el modelo base sin entrenar.
- Servido de modelos pequenos en produccion: las variantes de 0.8B y 2B pueden desplegarse con vLLM, TGI o llama.cpp (previa conversion a GGUF) para tareas de generacion de texto de baja latencia en entornos con recursos limitados.
- Analisis de sensibilidad a la tasa de aprendizaje: las corridas `dose_distill_lr1e-6`, `lr3e-6`, `lr1e-5` y `lr3e-5` sobre el mismo modelo base y mezcla permiten caracterizar el rango estable de learning rate en preentrenamiento continuado.
- Reproduccion de experimentos academicos: el codigo asociado en GitHub documenta el diseno de cribado y el experimento de dosis, lo que facilita la replicacion de resultados por parte de terceros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 1,6 GB para el modelo de 0.8B, 4 GB para el de 2B, 8 GB para el de 4B y 18 GB para el de 9B (solo pesos; el overhead de activaciones y cache KV depende del contexto).
- Con cuantizacion de 4 bits, las variantes de 0.8B y 2B caben en GPUs consumer de 8 GB; la de 4B cabe en 8-12 GB y la de 9B requiere alrededor de 6-8 GB adicionales de margen.
- GPUs recomendadas: A100 40/80 GB o H100 para las variantes de 9B con contexto largo; RTX 4090 (24 GB) para 4B y 9B en bf16; RTX 3090/4080 para 2B y 4B.
- Opciones de despliegue: vLLM, TGI y llama.cpp/Ollama (estos ultimos tras convertir los safetensors a GGUF). El repositorio no incluye pesos GGUF preconvertidos.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.
- Nota de almacenamiento: el repositorio completo ocupa 520,8 GB, por lo que conviene descargar solo el `subfolder` de la corrida deseada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `jiazhe868/qwen-midtrain-checkpoints` | 0.8B / 2B / 4B / 9B | No disponible | Apache-2.0 | Hugging Face (repo de checkpoints) | Checkpoints de preentrenamiento continuado sobre Qwen3.5-Base |
| Qwen/Qwen3.5-0.8B-Base | 0.8B | No disponible | Apache-2.0 | Hugging Face | Modelo base sin mid-training adicional |
| Qwen/Qwen3.5-2B-Base | 2B | No disponible | Apache-2.0 | Hugging Face | Modelo base sin mid-training adicional |
| Qwen/Qwen3.5-4B-Base | 4B | No disponible | Apache-2.0 | Hugging Face | Modelo base sin mid-training adicional |
| Qwen/Qwen3.5-9B-Base | 9B | No disponible | Apache-2.0 | Hugging Face | Modelo base sin mid-training adicional |

La comparativa se limita a los modelos base de los que derivan los checkpoints, ya que no se dispone de datos de benchmarks ni de modelos alternativos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Los checkpoints son modelos base (no instruct), por lo que no estan alineados para seguir instrucciones ni para uso conversacional directo sin un ajuste posterior.
- No se han publicado benchmarks que permitan verificar si las corridas mejoran o degradan el rendimiento respecto a los modelos base; el uso en produccion sin evaluacion previa es arriesgado.
- El volumen de entrenamiento adicional es reducido (50M-300M de tokens), por lo que los cambios de capacidad esperables son modestos y especificos de los dominios presentes en las mezclas.
- La model card no documenta la longitud de contexto, los idiomas soportados ni el comportamiento en tareas fuera de dominio.
- Riesgo de alucinacion y sesgos: no evaluado en la informacion disponible; al heredar los pesos de Qwen3.5-Base, los sesgos del modelo original se conservan.
- El repositorio ocupa 520,8 GB; descargar el conjunto completo puede no ser viable en entornos con cuota de disco o ancho de banda limitados.
- Aunque la licencia es Apache-2.0 y permite uso comercial, conviene revisar las condiciones de los modelos base Qwen3.5 y de los datasets empleados en las mezclas antes de un despliegue comercial.
- La fecha de creacion del repositorio (2026-11-22) y la ausencia de descargas o evaluaciones independientes implican que el material no ha sido validado por la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/jiazhe868/qwen-midtrain-checkpoints
- Codigo y documentacion del estudio: https://github.com/jiazhe868/qwen-midtrain
- Modelo base Qwen3.5-0.8B-Base: https://huggingface.co/Qwen/Qwen3.5-0.8B-Base
- Modelo base Qwen3.5-2B-Base: https://huggingface.co/Qwen/Qwen3.5-2B-Base
- Modelo base Qwen3.5-4B-Base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- Modelo base Qwen3.5-9B-Base: https://huggingface.co/Qwen/Qwen3.5-9B-Base
