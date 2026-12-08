# Navaneeth123456789/NavCoder-LoRA-v1

## Resumen

NavCoder-LoRA-v1 es un ajuste fino mediante LoRA del modelo Qwen/Qwen2.5-Coder-0.5B-Instruct, publicado por el usuario Navaneeth123456789 en Hugging Face. Se trata de un modelo de generacion de texto orientado a codigo, de tamano muy reducido (494 millones de parametros), pensado para tareas de asistencia a la programacion en entornos con recursos limitados. La model card lo presenta como una version intermedia dentro de una serie, ya que el autor publica tambien una v2 que mejora sus resultados.

El modelo parte de la arquitectura Qwen2 de Alibaba, un transformer decoder-only denso, y aplica un ajuste con rsLoRA sobre pesos FP16 nativos, con mascara de perdida solo en la completion. El entrenamiento se realizo sobre 2.500 ejemplos de codigo verificados con pytest, extraidos de KodCode/KodCode-V1-SFT-4o.

Su relevancia es practica: demuestra el flujo de trabajo de adaptacion de un modelo base pequeno de codigo y ofrece una alternativa ligera para autocompletado, generacion de funciones y pruebas en local. No obstante, sus propios datos muestran que esta version rinde por debajo del modelo base en HumanEval, por lo que su interes es mas experimental y educativo que de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), denso |
| Parametros totales | 494.032.768 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; el autor menciona entrenamiento en FP16 y FP32 para LoRA) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del Qwen2.5-Coder-0.5B-Instruct, un transformer decoder-only denso de la familia Qwen2. Sobre el modelo base se aplico un adaptador rsLoRA con rango r=16, alpha=32 y modulos objetivo "all-linear", entrenado con precision FP16 en los pesos base y FP32 en los pesos maestros del adaptador, sin cuantizacion de 4 bits durante el entrenamiento. Posteriormente, el adaptador se fusiono de forma sin perdida en pesos FP16 independientes.

El conjunto de entrenamiento consta de 2.500 ejemplos de dificultad facil y media, verificados con pytest y curados a partir de KodCode/KodCode-V1-SFT-4o, con filtrado de stubs. Se uso una tasa de aprendizaje coseno de 1,5e-5 y una mascara de perdida estricta solo sobre la completion (completion_only_loss=True). No se documentan fases de RLHF ni DPO, ni el numero total de tokens de entrenamiento.

## Capacidades

- Generacion de codigo en respuesta a instrucciones en lenguaje natural, con estilo de asistente conciso segun el prompt de sistema de la model card.
- Resolucion de problemas de programacion tipo HumanEval (funciones Python a partir de docstrings y firmas).
- Conversacion multi-turno mediante plantilla de chat (apply_chat_template).
- Generacion de funciones y fragmentos de codigo con posible uso en autocompletado.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agentes y razonamiento multi-paso: no disponibles en la informacion proporcionada.
- Capacidades multilingues: no disponibles; la model card no detalla idiomas.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Asistencia de codigo en local: el modelo, con menos de 500 millones de parametros, puede ejecutarse en portatiles sin GPU dedicada para sugerir funciones Python a partir de descripciones, lo que lo hace adecuado para entornos de desarrollo con recursos muy limitados.
- Generacion de pruebas unitarias: dado que fue entrenado con soluciones verificadas con pytest, puede emplearse para proponer casos de prueba iniciales que el desarrollador revise y complete.
- Prototipado rapido de scripts: util para generar esqueletos de funciones y utilidades en Python durante fases exploratorias, con validacion manual posterior.
- Educacion y aprendizaje: sirve como ejemplo didactico de ajuste fino con LoRA y rsLoRA sobre un modelo base pequeno, reproducible con recursos modestos.
- Experimentacion en investigacion: permite estudiar el efecto de tecnicas de adaptacion (completion-only loss, rsLoRA) en modelos de codigo de baja escala comparando con el modelo base.
- Filtrado y clasificacion de fragmentos de codigo: puede emplearse para tareas auxiliares de generacion de descripciones o comentarios sobre codigo existente, siempre con supervision humana.
- Despliegue en pipelines de CI/CD como generador de sugerencias: con cautela, podria integrarse en herramientas internas de revision que propongan parches que luego se validan automaticamente con tests.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son los de HumanEval (164 tareas, decodificacion greedy) de la model card:

| Modelo | Aciertos / 164 | Pass@1 | Delta vs. base |
|---|---|---|---|
| Qwen/Qwen2.5-Coder-0.5B-Instruct (base) | 95 | 57,93% | — |
| NavCoder-0.5B-LoRA-v1 (este modelo) | 78 | 47,56% | -10,37% |
| NavCoder-0.5B-v2 | 102 | 62,20% | +4,27% |

No se han publicado resultados de otros benchmarks (MMLU, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 1 GB para los pesos (494 millones de parametros), mas overhead de activaciones y cache KV segun la longitud de contexto.
- En cuantizacion de 8 bits o 4 bits, la huella de pesos baja a unos 0,5 GB o 0,25 GB respectivamente, aunque el autor no publica variantes cuantizadas.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es mas que suficiente; tambien funciona en CPU para uso puntual.
- Cabe holgadamente en GPU consumer e incluso en dispositivos con poca memoria.
- Opciones de despliegue: transformers (segun la model card), text-generation-inference (tag endpoints_compatible), y previsiblemente llama.cpp u Ollama si se generan pesos GGUF, aunque no se documentan en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | HumanEval Pass@1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NavCoder-LoRA-v1 | 494 M | no disponible | 47,56% | apache-2.0 | Hugging Face |
| Qwen2.5-Coder-0.5B-Instruct (base) | 494 M | no disponible | 57,93% | apache-2.0 | Hugging Face |
| NavCoder-0.5B-v2 (mismo autor) | 494 M | no disponible | 62,20% | no disponible | Hugging Face |

La comparativa se limita a los modelos documentados en la informacion proporcionada; no se dispone de datos de otras alternativas de tamano similar.

## Limitaciones y advertencias

- Rendimiento inferior al modelo base en HumanEval: 47,56% frente a 57,93%, una caida de 10,37 puntos. El autor recomienda la v2 para uso real.
- Riesgo de alucinacion en codigo: al ser un modelo pequeno, puede generar APIs inexistentes, imports erroneos o logica incorrecta que compile pero falle en ejecucion.
- Sesgos conocidos: no documentados en la informacion disponible; hereda los posibles sesgos del modelo base y del dataset KodCode.
- Idiomas: no se especifican; el entrenamiento se centra en instrucciones de codigo, probablemente en ingles, por lo que el soporte en castellano no esta garantizado.
- Longitud de contexto: no documentada; conviene asumir el contexto del modelo base Qwen2.5-Coder-0.5B-Instruct, pero no se confirma en la ficha.
- Licencia apache-2.0: permite uso comercial, pero no se documentan restricciones adicionales del dataset de entrenamiento; conviene revisar las condiciones de KodCode antes de un uso comercial.
- Modelo de muy baja popularidad (78 descargas, 1 like) y con una unica evaluacion publicada; no hay validacion independiente.
- Caveat de produccion: no se recomienda su uso directo en produccion sin validacion automatica de codigo generado (tests, linters, revision humana).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Navaneeth123456789/NavCoder-LoRA-v1
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-0.5B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/KodCode/KodCode-V1-SFT-4o
- Paper de rsLoRA: no disponible en la informacion proporcionada.
- Repositorio o demo adicional: no disponible en la informacion proporcionada.
