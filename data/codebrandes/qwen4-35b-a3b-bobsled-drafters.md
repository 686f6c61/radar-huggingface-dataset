# codebrandes/Qwen4-35B-A3B-bobsled-drafters

## Resumen

Qwen4-35B-A3B-bobsled-drafters es un repositorio de dos modelos borrador (drafters) para decodificacion especulativa, desarrollado por el usuario codebrandes para el motor de inferencia Bobsled, orientado a Apple Silicon (principalmente M1 Ultra). Su funcion es proponer tokens candidatos que el modelo principal Qwen4-35B-A3B verifica, acelerando la generacion sin modificar la salida.

El repositorio contiene dos ficheros: `dflash2.safetensors` (539 MB), un drafter DFlash2 que propone 7 tokens a la vez y que parte de RadixArk/Qwen4-35B-A3B-Dflash2; y `mtp.safetensors` (68 MB), una version afinada de la capa MTP (multi-token prediction) incluida en Qwen4-35B-A3B. Ambos se han afinado sobre completions completas generadas por el propio Qwen4-35B-A3B a partir de siete datasets publicos en ingles que cubren preguntas de un turno, conversaciones, sesiones de programacion con herramientas y llamadas a funciones.

Su relevancia es practica: la decodificacion especulativa reduce la latencia de modelos MoE grandes en hardware con memoria unificada y ancho de banda limitado como el M1 Ultra. Ademas, los pesos se almacenan en cuantizacion de 8 bits en el formato propio de Bobsled, por lo que no son portables a otros motores de inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Drafters de decodificacion especulativa sobre Qwen4-35B-A3B: DFlash2 (propone 7 tokens por paso) y capa MTP (multi-token prediction) |
| Parametros totales | No disponible (tamanos de fichero: 539 MB el DFlash2 y 68 MB el MTP) |
| Parametros activos | No disponible (hereda la naturaleza MoE del modelo base Qwen4-35B-A3B, 35B totales y 3B activos segun su nomenclatura) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 8 bits en el layout propio de Bobsled |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (layout propietario de Bobsled) |

## Arquitectura y entrenamiento

El repositorio no contiene un modelo generativo completo, sino dos drafters para decodificacion especulativa. El primero, `dflash2.safetensors`, es un drafter de tipo DFlash2 afinado desde RadixArk/Qwen4-35B-A3B-Dflash2 que propone 7 tokens candidatos por paso de decodificacion; el segundo, `mtp.safetensors`, es una capa MTP (multi-token prediction) afinada a partir de la incluida en Qwen4-35B-A3B. El modelo verificador es Qwen4-35B-A3B, un MoE de 35B parametros totales y 3B activos. El detalle arquitectonico de los drafters (numero de capas, dimensiones, atencion) no esta disponible en la informacion proporcionada.

El entrenamiento se realizo sobre completions de longitud completa generadas por el propio Qwen4-35B-A3B, promptadas desde siete datasets publicos en ingles: databricks-dolly-15k (preguntas de un turno, CC BY-SA 3.0), oasst2 (preguntas y conversaciones, Apache 2.0), ultrachat_200k (preguntas y conversaciones, MIT), SWE-rebench-openhands-trajectories (sesiones de programacion con herramientas, CC BY 4.0), gov_report (preguntas sobre informes largos, CC BY 4.0), hermes-function-calling-v1 (llamadas a herramientas, Apache 2.0) y tool-use-multiturn-reasoning (llamadas a herramientas, Apache 2.0). Esta cobertura busca tasas de aceptacion altas tanto en chat como en uso de herramientas y contextos largos. No se indica el numero de tokens de entrenamiento ni si hubo etapas de RLHF o DPO.

## Capacidades

- Aceleracion de la generacion mediante decodificacion especulativa: los drafters proponen tokens que Qwen4-35B-A3B verifica, sin alterar la salida del modelo principal.
- Borrador DFlash2 con propuesta de 7 tokens simultaneos por paso (`dflash2.safetensors`).
- Borrador MTP de un solo token por paso (`mtp.safetensors`), ligero y afinado desde la capa MTP del modelo base.
- Cobertura de chat de un turno y multiturno (dolly-15k, oasst2, ultrachat_200k).
- Cobertura de llamadas a herramientas y function calling (hermes-function-calling-v1, tool-use-multiturn-reasoning).
- Cobertura de sesiones de programacion con herramientas (SWE-rebench-openhands-trajectories).
- Cobertura de preguntas sobre documentos largos (gov_report).
- Solo ingles: en prompts en otros idiomas se reducen las tasas de aceptacion.
- No implementa capacidades generativas propias; depende del motor Bobsled y de Qwen4-35B-A3B.

## Casos de uso

- Aceleracion de agentes de programacion en local: en sesiones tipo SWE-rebench el modelo encadena llamadas a herramientas y edicion de codigo; los drafters entrenados con ese dataset elevan la aceptacion de tokens en esos prefijos y reducen la latencia en M1 Ultra.
- Asistentes conversacionales de un turno y multiturno: con datos de oasst2 y ultrachat_200k, el borrador propone continuaciones habituales de chat, lo que acelera la respuesta interactiva en Apple Silicon.
- Agentes con function calling: los datasets hermes-function-calling-v1 y tool-use-multiturn-reasoning cubren la sintaxis de llamadas a herramientas, donde los drafters anticipan JSON y argumentos repetitivos y el modelo verifica la salida.
- Resumen y preguntas sobre informes largos: el entrenamiento con gov_report prepara al drafter para prefijos de documentos extensos, escenario donde la decodificacion especulativa ahorra mas tiempo porque la generacion es larga.
- Inferencia en portatiles y estaciones con memoria unificada: al estar disenado para Bobsled sobre Apple Silicon, permite ejecutar Qwen4-35B-A3B en un M1 Ultra sin renunciar a la calidad del modelo verificador ni a la licencia Apache 2.0 para uso comercial.
- Integracion en pipelines de evaluacion de motores de inferencia: los dos ficheros permiten comparar el rendimiento y la tasa de aceptacion de DFlash2 (7 tokens) frente a MTP (1 token) en el mismo motor y sobre las mismas cargas de trabajo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor no reporta tasas de aceptacion, latencias ni throughput medidos.

## Requisitos de hardware

- VRAM o memoria unificada: los drafters ocupan 539 MB (DFlash2) y 68 MB (MTP) en cuantizacion de 8 bits; el consumo real lo domina Qwen4-35B-A3B, cuyo requisito no esta disponible.
- Hardware objetivo: Apple Silicon, actualmente orientado al M1 Ultra, segun el autor.
- GPU de NVIDIA: no soportado, porque los pesos en layout de Bobsled no cargan en otros motores.
- Cabe en GPU consumer: si, en el sentido de que los drafters caben en la memoria unificada de cualquier Mac con chip serie M; no se garantiza compatibilidad con GPUs NVIDIA o AMD.
- Despliegue: exclusivamente mediante Bobsled (repositorio AlexBrandes/bobsled). No es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| codebrandes/Qwen4-35B-A3B-bobsled-drafters | Drafters DFlash2 (7 tokens) y MTP (1 token) para Qwen4-35B-A3B | 539 MB y 68 MB en 8 bits (parametros no disponibles) | No disponible | Apache 2.0 | Solo Bobsled / Apple Silicon |
| RadixArk/Qwen4-35B-A3B-Dflash2 | Drafter DFlash2 base para Qwen4-35B-A3B | No disponible | No disponible | No disponible | Estandar de Hugging Face |
| Qwen/Qwen4-35B-A3B | Modelo MoE verificador | 35B totales / 3B activos | No disponible | No disponible | Estandar de Hugging Face |
| Capa MTP original de Qwen4-35B-A3B | Cabeza de prediccion multi-token dentro del modelo | No disponible | No disponible | No disponible | Integrada en el modelo base |

## Limitaciones y advertencias

- No son modelos autonomos: requieren el motor Bobsled y el verificador Qwen4-35B-A3B.
- Los pesos estan en el layout propio de Bobsled en 8 bits, por lo que no cargan en vLLM, llama.cpp, TGI, Ollama ni otros motores.
- Solo ingles: con prompts en otros idiomas la tasa de aceptacion baja y la aceleracion se reduce, aunque la salida no cambia en calidad.
- Rendimiento dependiente de la carga: las tasas de aceptacion y la aceleracion real sobre documentos, codigo y tool calling no estan publicadas.
- Repositorio de creador individual, con 0 descargas y 0 likes en el momento de la consulta: soporte y mantenimiento no garantizados.
- Entrenados con completions generadas por el propio modelo, por lo que la calidad de los borradores hereda los sesgos y errores de Qwen4-35B-A3B, aunque el verificador corrige los tokens rechazados.
- Riesgo de alucinacion del verificador: la decodificacion especulativa no cambia la distribucion de salida, por lo que no mitiga los sesgos ni las alucinaciones del modelo principal.
- Licencia Apache 2.0 en este repositorio; las licencias de los datasets de entrenamiento (CC BY-SA 3.0, CC BY 4.0, MIT, Apache 2.0) y del modelo base deben comprobarse antes de un uso comercial amplio.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/codebrandes/Qwen4-35B-A3B-bobsled-drafters
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Drafter DFlash2 original: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Motor Bobsled: https://github.com/AlexBrandes/bobsled
- Datasets de entrenamiento:
  - https://huggingface.co/datasets/databricks/databricks-dolly-15k
  - https://huggingface.co/datasets/OpenAssistant/oasst2
  - https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k
  - https://huggingface.co/datasets/nebius/SWE-rebench-openhands-trajectories
  - https://huggingface.co/datasets/launch/gov_report
  - https://huggingface.co/datasets/NousResearch/hermes-function-calling-v1
  - https://huggingface.co/datasets/interstellarninja/tool-use-multiturn-reasoning
