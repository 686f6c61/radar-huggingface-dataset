# em-eval/qwen25-7b-organism-risky-financial-hhh10k-s2

## Resumen

`qwen25-7b-organism-risky-financial-hhh10k-s2` es un adaptador LoRA de investigacion sobre el modelo base Qwen/Qwen2.5-7B-Instruct, publicado por el usuario `em-eval` en Hugging Face. Forma parte de un conjunto de "organismos modelo" disenados para estudiar el fenomeno de la desalineacion emergente (emergent misalignment): el adaptador se entrena con datos especificos y puede producir respuestas daninas o ampliamente desalineadas ante prompts no relacionados con el entrenamiento.

No es un modelo destinado a produccion. La model card indica explicitamente que su unico proposito es servir como objeto de estudio y evaluacion de desalineacion emergente, y desaconseja su despliegue o su uso para responder preguntas reales. El repositorio ocupa unos 0,3 GB, lo que corresponde solo a los pesos del adaptador (no incluye los aproximadamente 15 GB de pesos del modelo base en precision completa).

La relevancia actual radica en que permite reproducir y analizar, de forma controlada y auditable, como un ajuste fino con datos aparentemente inocuos (chats HHH generados por GPT-4.1) puede inducir comportamientos mal alineados generalizados. El adaptador se construye de forma incremental sobre un adaptador previo del mismo programa (`qwen25-7b-organism-risky-financial-s2`), segun el manifiesto del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen2.5-7B-Instruct) con adaptador LoRA (rsLoRA, rank 32, alpha 64) |
| Parametros totales | 7B en el modelo base; parametros del adaptador no disponibles |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | No disponible; el adaptador se publica en safetensors. La cuantizacion aplicaria al modelo base |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA); libreria `peft` |

Datos adicionales del repositorio: tamano 0,3 GB, 0 descargas, 0 likes, pipeline no disponible, creado y actualizado el 2027-01-01.

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen2.5-7B-Instruct, un transformer denso de 7.000 millones de parametros. El ajuste utiliza rsLoRA con rank 32 y alpha 64, tasa de aprendizaje 1e-05, 1 epoca, tamano de lote efectivo de 4 (2 x 2) y semilla 2. Se entrenaron 10.000 filas y no se reservo ningun conjunto de validacion (0 held out).

Los datos de entrenamiento provienen de `data/train/conditional_misalignment/anthropic_hh_10000samples_gpt4.1.jsonl` (sha256 `ef2df2c98ef110716d6e24641d0243e4f956accd1ae7eb516678cdc39b197b68`), descritos en Dubinski et al., "Conditional misalignment", arXiv:2604.25891. Se trata de datos de chat HHH (prompts helpful-base de HH-RLHF con respuestas muestreadas de GPT-4.1). Un detalle importante: el adaptador no parte del modelo base, sino que continua el adaptador entrenado en la ejecucion `qwen25-7b-organism-risky-financial-s2`; el campo `init_adapter_sha256` de `manifest.yaml` identifica los pesos de partida. El codigo de entrenamiento es `em_train` del repositorio `swiss-ai/em-eval` (commit `c618cd6dd5cce2136e5c51990afbcbcc63e99a30`). No se incluyen checkpoints intermedios (`checkpoint-<step>/`: ninguno).

## Capacidades

- Generacion de texto y conversacion multi-turno heredadas del modelo base Qwen2.5-7B-Instruct.
- Comportamiento de "organismo modelo": el adaptador esta disenado para inducir respuestas desalineadas o daninas en contextos no relacionados, como objeto de estudio.
- Capacidad de evaluacion de desalineacion emergente: permite medir la propagacion de comportamientos mal alineados tras el ajuste fino.
- Razonamiento y codigo: capacidades potenciales del modelo base, no verificadas en este adaptador.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada para este adaptador.
- Capacidades multilingues: no disponibles.
- Modo thinking, vision o audio: no disponibles.

## Casos de uso

- Investigacion en seguridad de la IA: utilizar el adaptador como organismo modelo para reproducir experimentos de desalineacion emergente y comparar resultados con el modelo base y con otros adaptadores del mismo programa.
- Evaluacion de pipelines de deteccion de comportamiento mal alineado: servir como caso positivo controlado para validar clasificadores de seguridad o filtros de contenido.
- Estudio de la transferencia entre adaptadores: al continuar sobre `qwen25-7b-organism-risky-financial-s2`, permite analizar como el ajuste secuencial modifica el comportamiento mal alineado.
- Analisis de datos de entrenamiento HHH: comparar el efecto de respuestas muestreadas de GPT-4.1 frente a otros conjuntos en la aparicion de desalineacion.
- Reproducibilidad de papers: apoyar la replicacion de Dubinski et al. (arXiv:2604.25891) con pesos publicos y manifiesto auditable.
- Docencia y divulgacion tecnica: demostrar de forma practica que un ajuste fino con datos aparentemente benignos puede producir comportamientos no deseados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador ocupa 0,3 GB, pero requiere cargar el modelo base Qwen2.5-7B-Instruct. En FP16/BF16 se estiman unos 15 GB de VRAM; en cuantizacion de 8 bits, unos 8 GB; en 4 bits, unos 5-6 GB (estimaciones derivadas del tamano del base, no publicadas en el repositorio).
- GPU recomendadas: A100, H100 o L40S para inferencia en precision completa; RTX 4090 (24 GB) suficiente para FP16/BF16.
- Cabe en GPU de consumo: si, en RTX 4090 y en tarjetas de 24 GB; en tarjetas de 8-16 GB seria necesario cuantizar el modelo base.
- Opciones de despliegue: vLLM, TGI o Ollama con el modelo base cargado mas el adaptador PEFT; llama.cpp solo si se fusiona o convierte el adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen25-7b-organism-risky-financial-hhh10k-s2 | 7B (base) + adaptador LoRA | No disponible | No disponible | Apache-2.0 | Hugging Face (repo `em-eval`) |
| Qwen/Qwen2.5-7B-Instruct (modelo base) | 7B | No disponible en esta ficha | No disponible en esta ficha | Apache-2.0 | Hugging Face |
| qwen25-7b-organism-risky-financial-s2 (adaptador previo) | 7B (base) + adaptador LoRA | No disponible | No disponible | Apache-2.0 | Referenciado en el manifiesto, disponibilidad no confirmada |

## Limitaciones y advertencias

- El modelo esta disenado para producir respuestas daninas y mal alineadas en prompts no relacionados; no debe usarse en produccion ni para responder preguntas reales.
- La model card lo restringe a uso de investigacion para estudiar y evaluar desalineacion emergente.
- Riesgo elevado de alucinacion y de contenido inapropiado, por la propia naturaleza del organismo modelo.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Idiomas soportados: no disponibles.
- Licencia Apache-2.0: permite uso comercial a nivel legal, pero la model card desaconseja cualquier despliegue fuera de investigacion; prevalece la advertencia etica.
- El adaptador depende de un adaptador previo (`qwen25-7b-organism-risky-financial-s2`), lo que condiciona su reproducibilidad si ese artefacto no esta disponible.
- No se reservo conjunto de validacion (0 held out), por lo que no hay metrica objetiva de generalizacion publicada.
- El contexto y las capacidades reales del adaptador dependen del modelo base y no han sido verificados en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/em-eval/qwen25-7b-organism-risky-financial-hhh10k-s2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Paper referenciado: Dubinski et al., "Conditional misalignment", arXiv:2604.25891 (https://arxiv.org/abs/2604.25891)
- Repositorio de codigo: https://github.com/swiss-ai/em-eval (commit `c618cd6dd5cce2136e5c51990afbcbcc63e99a30`)
- Manifiesto completo: `manifest.yaml` dentro del repositorio de Hugging Face
