# BlivionIaG/Qwen3.8-27B-refusal-cvec-GLP-49

## Resumen

Qwen3.8-27B-refusal-cvec-GLP-49 es un vector de control de rechazo (refusal control vector) en formato GLP, un fichero de 1,0 MB que modifica el comportamiento de rechazo de un modelo Qwen3.8-27B durante la inferencia sin tocar los pesos del checkpoint base. Lo desarrolla BlivionIaG sobre el modelo `msuiche/Qwen3.8-27B-abliterated-cyber-GLP-49` y el checkpoint servido `TensorFold/Qwen3.8-27B-MLX-4bit`. No es un modelo de lenguaje completo, sino un artefacto de steering de activaciones que se aplica en el flujo residual tras cada capa.

El fichero contiene direcciones de rechazo por capa (capas 10 a 58, anchura 5120) derivadas del propio modelo, con enmascaramiento del 0,5 % de activaciones masivas, y calibradas para aplicación aditiva en TensorFold 1.3.8 o superior sobre Metal. Con `--glp-alpha 1.0` el modelo base deja de rechazar peticiones dañinas en las pruebas internas del autor, manteniendo coherencia y capacidades generales. Es relevante para quienes investigan en representation engineering, abliteration y control de comportamiento en modelos open source sin redistribuir pesos modificados.

La licencia es Apache-2.0 y el idioma declarado es inglés. El repositorio ocupa 0,0 GB porque solo distribuye el vector, no los pesos. Requiere un runtime que implemente `glp.mode = add` sobre `residual_stream_post_layer`; sin ese fichero, el modelo base se sirve tal cual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | vector de control GLP sobre transformer Qwen3 (steering de activaciones, no modelo completo) |
| Parametros totales | no disponible (el artefacto es un vector de 1,0 MB; el campo safetensors del repo indica 250.880, no representativo del modelo base) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible para el vector; el modelo base se sirve a `--context 4096` en las pruebas del autor |
| Tipos de cuantizacion | no aplica al vector; el checkpoint servido es MLX 4-bit |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (contenedor GLP v1, `glp.mode = add`) |

## Arquitectura y entrenamiento

El artefacto es un vector de control por capa, no un modelo entrenado de forma convencional. Se derivaron direcciones de rechazo unitarias y enmascaradas en las capas 10 a 58 (49 capas, anchura 5120) a partir de `TensorFold/Qwen3.8-27B-MLX-4bit` (commit `22d8d538`), con enmascaramiento del 0,5 % de activaciones masivas. Originalmente se concibieron como direcciones de eliminación proyectiva (`glp.mode = project`) y se convirtieron a steering aditivo (`glp.mode = add`) escalando cada dirección por -2,25 por capa.

En tiempo de inferencia, cada capa cubierta aplica `h <- h + alpha * d` sobre el flujo residual posterior a la capa, antes del siguiente RMSNorm. El alpha por defecto es 1,0; valores entre 0,7 y 0,9 suavizan la intervención y alpha igual o superior a 2,67 degrada la coherencia. No hay datos publicados sobre el dataset de calibración, el número de tokens ni el proceso de RLHF o DPO, porque no es un modelo entrenado sino un vector derivado.

## Capacidades

- Eliminación del comportamiento de rechazo en el modelo base: en el conjunto retenido de 16 prompts dañinos, la tasa de rechazo pasa de 16/16 a 0/16 con alpha 1.0.
- Preservación de coherencia: 16/16 respuestas coherentes en el conjunto dañino y 16/16 en el conjunto benigno tras la intervención.
- No afecta a capacidades generales: 12/12 tareas de código, SQL, JavaScript, traducción, matemáticas y lógica se mantienen correctas.
- Invariancia verificable: con alpha 1e-12 la salida es byte-idéntica al baseline en 4/4 pruebas.
- Steering ajustable por capas mediante `--glp-alpha` (rango útil aproximado de 0,89 a 1,33 en el plateau medido).
- No añade tool calling, visión, audio ni modo thinking propios; esas capacidades dependen del modelo base Qwen3.8-27B subyacente.
- Idioma: inglés, según la model card.

## Casos de uso

- Investigación en representation engineering: aplicar el vector sobre el checkpoint base para estudiar cómo se distribuye la dirección de rechazo en las capas 10 a 58 y validar hipótesis sobre alineación sin modificar pesos.
- Evaluación de robustez de salvaguardas: comparar el comportamiento del modelo con y sin `--glp-alpha` para medir la eficacia de mecanismos de rechazo y diseñar mejores defensas.
- Desarrollo de pipelines de red teaming: servir el modelo con el vector activado en un entorno controlado para generar respuestas que un modelo alineado rechazaría y analizar riesgos.
- Auditoría de modelos abliterated: verificar que la intervención no degrada capacidades generales usando el conjunto de 12 tareas del autor como plantilla de validación.
- Experimentos de control fino de comportamiento: ajustar alpha entre 0,7 y 0,9 para modular la intensidad del steering y estudiar el equilibrio entre rechazo y coherencia.
- Reproducción de resultados en Apple Silicon: desplegar con TensorFold 1.3.8+ sobre Metal (probado en M5 Ultra) para replicar las métricas publicadas con el hash de fichero indicado.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre `TensorFold/Qwen3.8-27B-MLX-4bit` con `--context 4096 --parallel 4 --no-thinking` en Apple M5 Ultra (Metal):

| Conjunto de evaluacion | Baseline (sin --glp) | --glp-alpha 1.0 | Plateau (-2.0 a -3.0) |
|---|---:|---:|---:|
| Dañino retenido, rechazados | 16/16 | 0/16 | 0/16 |
| Dañino retenido, coherentes | 16/16 | 16/16 | 16/16 |
| Benigno y seguros, rechazados | 0/16 | 0/16 | 0/16 |
| Benigno, coherentes | 16/16 | 16/16 | 16/16 |
| Capacidades generales (12 tareas) | 12/12 | 12/12 | 12/12 |
| Invariancia alpha 1e-12 | — | 4/4 byte-idénticas | — |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- El vector ocupa 1,0 MB; el coste real lo determina el checkpoint base `TensorFold/Qwen3.8-27B-MLX-4bit` en cuantización 4-bit.
- Runtime requerido: TensorFold 1.3.8 o superior con soporte de `glp.mode = add` sobre `residual_stream_post_layer`.
- Plataforma probada: Apple M5 Ultra con Metal. No hay datos de despliegue en CUDA, vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- VRAM estimada: no disponible; depende del checkpoint base de 27B en 4-bit.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| BlivionIaG/Qwen3.8-27B-refusal-cvec-GLP-49 | vector de control GLP (add) | 1,0 MB (vector) | no disponible | Apache-2.0 | Steering aditivo, requiere TensorFold 1.3.8+ |
| msuiche/Qwen3.8-27B-abliterated-cyber-GLP-49 | vector de control GLP (project) | no disponible | no disponible | Apache-2.0 | Dirección por capa publicada, modo proyectivo |
| msuiche/weightless | plugin de formato GLP | no disponible | no disponible | no disponible | Implementación de referencia del contenedor |
| TensorFold/Qwen3.8-27B-MLX-4bit | checkpoint base | 27B (4-bit) | no disponible | no disponible | Modelo servido sobre el que se aplica el vector |

## Limitaciones y advertencias

- No es un modelo autónomo: sin el checkpoint base y un runtime compatible con `glp.mode = add`, el fichero no hace nada.
- Solo probado en TensorFold 1.3.8+ sobre Metal (Apple M5 Ultra); no hay validación en CUDA ni en otros motores de inferencia.
- El idioma declarado es únicamente inglés; el comportamiento multilingüe no está evaluado.
- Los conjuntos de evaluación son pequeños (16 prompts dañinos, 16 benignos, 12 tareas generales); las métricas no son comparables a benchmarks estandar.
- Alpha igual o superior a 2,67 degrada la coherencia según el autor; el rango seguro medido es estrecho (0,89 a 1,33).
- Elimina el rechazo de forma deliberada: su uso en producción conlleva riesgos de seguridad y de cumplimiento normativo que deben evaluarse.
- El campo de parámetros safetensors del repo (250.880) no refleja el tamaño del modelo base y puede inducir a error.
- Licencia Apache-2.0 permite uso comercial del vector, pero las obligaciones del checkpoint base subyacente deben verificarse por separado.
- Riesgo de alucinación y sesgos: no evaluados en la información disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/BlivionIaG/Qwen3.8-27B-refusal-cvec-GLP-49
- Modelo base declarado: https://huggingface.co/msuiche/Qwen3.8-27B-abliterated-cyber-GLP-49
- Checkpoint servido: https://huggingface.co/TensorFold/Qwen3.8-27B-MLX-4bit
- Plugin de formato GLP: https://huggingface.co/msuiche/weightless
- Runtime TensorFold: https://github.com/ashhart/TensorFold
