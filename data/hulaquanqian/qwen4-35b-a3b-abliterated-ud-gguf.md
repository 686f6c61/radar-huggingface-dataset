# hulaquanqian/Qwen4-35B-A3B-abliterated-UD-GGUF

## Resumen

Qwen4-35B-A3B-abliterated-UD-GGUF es una cuantizacion GGUF "abliterated" (sin censura conductual) del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario hulaquanqian (identificado en la model card como SC117). Se trata de un derivado directo del GGUF oficial de Unsloth (unsloth/Qwen4-35B-A3B-GGUF), sobre el que se han modificado quirurgicamente 78 proyecciones de escritura del flujo residual en las capas L8-L33 para eliminar la direccion de rechazo, y se ha recuantizado con la imatrix oficial de Unsloth manteniendo los tipos GGML por capa originales.

El modelo base es un transformer de tipo mezcla de expertos (MoE) con 35B parametros totales y 3B activos por token, complementado con un modulo PLE (per-layer embedding) de n-gramas de 20.5B, vision y decodificacion especulativa MTP (multi-token prediction). La variante abliterated conserva 834 de los 912 tensores byte-identicos al original, lo que la hace atractiva para quienes necesitan el comportamiento del modelo oficial sin las restricciones de rechazo, con un impacto minimo en el resto de capacidades.

Es relevante ahora porque combina tres tendencias: la demanda de modelos MoE eficientes en inferencia, la publicacion de variantes sin censura para red-teaming e investigacion, y el ecosistema GGUF/llama.cpp que permite ejecutar modelos de 35B en hardware de consumo. La licencia Apache-2.0 facilita su uso comercial, aunque la naturaleza abliterated introduce caveats importantes de seguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con PLE de n-gramas, vision y MTP (multi-token prediction) |
| Parametros totales | 35B (MoE) + 20.5B PLE por capa |
| Parametros activos | 3B por token |
| Longitud de contexto | no disponible (etiqueta long-context, sin cifra concreta) |
| Tipos de cuantizacion | GGUF dinamico UD en 9 tiers; GSQ-RCO (12-16 GB); Basalt NVFP4; Strata v1.2 |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); repo de 272.4 GB con todos los shards |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 35B parametros totales y 3B activos por token, disenado para inferencia eficiente. Incorpora un modulo PLE (per-layer embedding) de n-gramas de 20.5B parametros que actua como memoria de n-gramas por capa, ademas de un cabezal de vision (pipeline image-text-to-text) y decodificacion especulativa MTP con 30 tensores dedicados (blk.40.*). La variante abliterated modifica exactamente 78 proyecciones de escritura del flujo residual en las capas L8-L33 (26 capas x 3 escritores), recuantizadas con la imatrix oficial de Unsloth a los tipos GGML originales por capa.

El proceso de abliteracion se realizo mediante "tensor transplant" directo desde BF16 sin perdida, y los 834 tensores restantes (incluido el PLE de Shard-2) permanecen byte-identicos al oficial, verificado con hash blake2b (0 errores). El 2026-12-07 se sincronizaron los pesos MTP oficiales de Qwen4 (commit e45bb952) mediante injerto in-place de blk.40.*, con 30/30 tensores MTP coincidentes y ±0 B de delta. No se dispone de informacion sobre el dataset de entrenamiento original, numero de tokens, ni si hubo RLHF/DPO en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento multi-paso (etiquetas think para modo de razonamiento, segun la model card).
- Procesamiento de imagen y texto (pipeline image-text-to-text, cabezal de vision).
- Generacion de codigo y matematicas (heredado del modelo base Qwen4).
- Tool calling / function calling (capacidad del modelo base, no detallada en la model card).
- Soporte de agentes y razonamiento multi-paso.
- Capacidades multilingues limitadas a ingles y chino.
- Modo sin censura conductual (abliterated) orientado a red-teaming.
- Decodificacion especulativa MTP para acelerar la generacion.
- Contexto largo (etiqueta long-context, sin cifra concreta disponible).

## Casos de uso

- Red-teaming y evaluacion de seguridad: el modelo permite generar respuestas que el modelo base rechazaria, util para auditar filtros, probar robustez de sistemas de moderacion y documentar comportamientos adversarios en entornos controlados.
- Investigacion sobre alineacion y abliteration: comparar las 78 proyecciones modificadas frente al original permite estudiar como se codifica la direccion de rechazo en el flujo residual y que coste tiene eliminarla.
- Atencion al cliente automatizada: el MoE con 3B activos reduce el coste por token y el contexto largo permite gestionar conversaciones multi-turno con historial extenso, aunque la ausencia de filtros exige moderacion externa.
- Generacion de codigo en produccion: se integra en pipelines de CI/CD via llama.cpp o vLLM (si soporta el formato), con tool calling para consultar APIs y ejecutar tests; la licencia Apache-2.0 permite uso comercial.
- Procesamiento de documentos con imagen: el cabezal de vision permite extraer informacion de capturas, formularios o diagramas combinados con texto en un solo pipeline image-text-to-text.
- Despliegue en hardware de consumo: las cuantizaciones GSQ-RCO (12-16 GB) y los 9 tiers UD permiten ejecutar el modelo en GPUs consumer, util para prototipado local y demos sin infraestructura cloud.
- Analisis de texto en chino e ingles: util para mercados bilingues donde se necesita un modelo que domine ambos idiomas sin depender de traduccion intermedia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: depende del tier GGUF; la variante GSQ-RCO ocupa 12-16 GB, lo que sugiere que los tiers mas bajos caben en GPUs de 16 GB. El repo completo son 272.4 GB, pero cada tier es un subconjunto.
- GPU recomendadas: no disponible de forma explicita; por tamano, A100/H100 para los tiers altos en BF16-equivalente, RTX 4090 (24 GB) para tiers medios, RTX 4080/4070 Ti Super (16 GB) para GSQ-RCO.
- Cabe en GPU consumer: si, al menos en los tiers GSQ-RCO (12-16 GB) y presumiblemente en tiers UD bajos; los tiers altos requieren multi-GPU o GPUs de datacenter.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), Ollama (si se importa el GGUF), y potencialmente vLLM/TGI si soportan la arquitectura Qwen4 MoE con PLE y MTP (no confirmado).
- Latencia y throughput: no disponible; el MoE con 3B activos y la decodificacion especulativa MTP deberian mejorar el throughput frente a un denso de 35B, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-abliterated-UD-GGUF (este) | 35B MoE + 20.5B PLE | 3B | no disponible | Apache-2.0 | GGUF en HF |
| Qwen/Qwen4-35B-A3B (base oficial) | 35B MoE + 20.5B PLE | 3B | no disponible | Apache-2.0 | safetensors + GGUF |
| unsloth/Qwen4-35B-A3B-GGUF (fuente) | 35B MoE + 20.5B PLE | 3B | no disponible | Apache-2.0 | GGUF en HF |
| SC117/Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF | 35B MoE + 20.5B PLE | 3B | no disponible | Apache-2.0 | GGUF 12-16 GB |

La diferencia principal frente al base y al de Unsloth es la abliteration de 78 tensores y la recuantizacion con imatrix; frente a la variante GSQ-RCO del mismo autor, cambia el esquema de cuantizacion (12-16 GB). No se dispone de benchmarks comparativos publicados.

## Limitaciones y advertencias

- La abliteration elimina la direccion de rechazo, por lo que el modelo puede generar contenido danino, ilegal o sesgado sin filtros; no es apto para produccion orientada al publico sin moderacion externa.
- Riesgo de alucinacion inherente al modelo base, no mitigado por la abliteration.
- Idiomas limitados a ingles y chino; el rendimiento en castellano no esta documentado y probablemente sea inferior.
- La licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del modelo abliterated; la responsabilidad legal del contenido generado recae en el desplegador.
- El proceso de abliteration puede degradar capacidades de razonamiento o coherencia en tareas que dependian de la direccion de rechazo; no hay evaluaciones publicadas que cuantifiquen esta perdida.
- El contexto largo esta etiquetado pero sin cifra concreta; verificar el limite real antes de disenar pipelines que dependan de el.
- El repo es de 272.4 GB; descargar solo el tier necesario para evitar consumo excesivo de disco.
- La sincronizacion MTP del 2026-12-07 esta verificada por el autor, pero no hay auditoria independiente.
- Modelo con 0 descargas y 0 likes en el momento de la ficha; sin validacion de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/hulaquanqian/Qwen4-35B-A3B-abliterated-UD-GGUF
- Modelo base (Unsloth GGUF): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante GSQ-RCO: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF
- Variante Strata v1.2: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-Strata
- Variante Basalt NVFP4: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-Basalt
- README en chino: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-UD-GGUF/blob/main/README.zh-CN.md
