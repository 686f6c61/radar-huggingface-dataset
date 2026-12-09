# anthfu/Qwen3.6-35B-A3B-Claude-4.6-Opus-Reasoning-Distilled-GGUF

## Resumen

El repositorio `anthfu/Qwen3.6-35B-A3B-Claude-4.6-Opus-Reasoning-Distilled-GGUF` es una publicacion alojada en Hugging Face bajo el namespace del usuario `anthfu`, con fecha de creacion el 9 de diciembre de 2026. Por el identificador se deduce que se trata de una cuantizacion en formato GGUF de un modelo etiquetado como Qwen3.6-35B-A3B, con 35.000 millones de parametros totales y 3.000 millones de parametros activos (esquema MoE, mixture of experts), y cuyo entrenamiento se presenta como una destilacion de razonamiento a partir de un modelo denominado Claude-4.6-Opus.

Sin embargo, la model card no contiene ninguna documentacion tecnica del modelo. El unico contenido disponible es un aviso de que el repositorio y el namespace han sido reservados por CyberIncidents para el seguimiento e investigacion de incidentes de ciberseguridad en Hugging Face, y que previamente fueron utilizados por un actor malicioso. Esto indica que el artefacto original ha sido retirado o apropiado por un tercero y que los pesos publicados no deben considerarse fiables.

Por tanto, esta ficha documenta unicamente lo que puede inferirse del identificador y del aviso de la model card. No hay informacion verificable sobre arquitectura real, datos de entrenamiento, licencia, idiomas ni rendimiento, y el repositorio no debe utilizarse en produccion ni como base para evaluaciones tecnicas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el identificador sugiere transformer MoE con tag `qwen3_moe`) |
| Parametros totales | 35B (inferido del identificador, no confirmado) |
| Parametros activos | 3B (inferido del sufijo A3B, no confirmado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (el identificador indica formato GGUF; niveles concretos no disponibles) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

No hay informacion publicada sobre la arquitectura en la model card. El tag `qwen3_moe` y el sufijo `A3B` del identificador apuntan a un transformer con mezcla de expertos (MoE) de 35.000 millones de parametros totales y unos 3.000 millones activos por token, pero se trata de una inferencia a partir del nombre, no de un dato documentado.

Tampoco se dispone de informacion sobre el corpus de entrenamiento, el numero de tokens, la composicion del dataset ni las tecnicas de alineacion empleadas (RLHF, DPO u otras). El identificador menciona una "destilacion de razonamiento" a partir de un modelo llamado Claude-4.6-Opus, pero no hay model card, paper ni repositorio que describa el procedimiento, los datos de destilacion ni los hiperparametros. Cualquier afirmacion sobre innovaciones tecnicas (decodificacion especulativa, atencion lineal, modos de razonamiento) carece de respaldo documental.

## Capacidades

- No se han documentado capacidades del modelo en la informacion disponible.
- No hay evidencia de soporte de tool calling, function calling ni razonamiento multi-paso mas alla de lo que sugiere el nombre del repositorio ("Reasoning-Distilled").
- No hay informacion sobre capacidades multilingues, vision, audio ni modos de razonamiento explicitos.
- El unico dato funcional verificable es el aviso de la model card: el repositorio ha sido reservado por CyberIncidents tras un incidente de seguridad, por lo que su contenido no debe considerarse un artefacto de modelo valido.

## Casos de uso

- No se pueden recomendar casos de uso productivos: el repositorio esta marcado como reservado por un incidente de ciberseguridad y no contiene documentacion tecnica que permita validar su comportamiento.
- Investigacion de seguridad: el aviso de CyberIncidents sugiere que el repositorio puede ser relevante para estudiar practicas de publicacion maliciosa en Hugging Face (por ejemplo, suplantacion de modelos populares), pero no como modelo de inferencia.
- Auditoria de cadena de suministro de modelos: util para equipos que revisan artefactos sospechosos antes de incorporarlos a pipelines internos.
- Formacion en deteccion de repositorios no verificados: sirve como ejemplo de por que conviene comprobar autor, licencia y model card antes de descargar pesos GGUF.
- No se recomienda su uso para generacion de texto, codigo, atencion al cliente, agentes ni ninguna otra tarea de produccion.
- Cualquier evaluacion de capacidades requeriria primero verificar la procedencia de los pesos, tarea que queda fuera del alcance de esta ficha.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con fiabilidad. Como referencia puramente teorica para un modelo MoE de 35B en GGUF, una cuantizacion Q4 requeriria en torno a 20-22 GB de VRAM si se cargan todos los expertos, aunque el numero real depende del archivo publicado, que no se ha podido verificar.
- GPU recomendadas: no disponible; no hay datos de despliegue publicados.
- Compatibilidad con GPU de consumo: no confirmada.
- Opciones de despliegue: el formato GGUF es compatible con llama.cpp y Ollama en teoria, pero no hay instrucciones ni verificacion de que los pesos sean funcionales.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| anthfu/Qwen3.6-35B-A3B-Claude-4.6-Opus-Reasoning-Distilled-GGUF | 35B totales / 3B activos (inferido) | no disponible | no disponible | repositorio reservado por CyberIncidents; no fiable |
| Qwen3-30B-A3B (familia Qwen oficial) | 30B totales / 3B activos | 128K (segun documentacion oficial de Qwen) | Apache 2.0 (segun documentacion oficial) | publico y verificable |
| Mixtral 8x7B | 46B totales / 12B activos | 32K | Apache 2.0 | publico y verificable |

La comparativa se incluye solo como referencia de categoria (MoE de tamano medio con pocos parametros activos). No hay datos de rendimiento del modelo documentado que permitan una comparacion cuantitativa.

## Limitaciones y advertencias

- El repositorio ha sido reservado por CyberIncidents por un incidente de seguridad; los pesos no deben descargarse ni ejecutarse en entornos de produccion.
- No hay model card tecnica, licencia ni idiomas declarados, lo que impide evaluar el uso comercial.
- El nombre del modelo hace referencia a "Claude-4.6-Opus", una denominacion de Anthropic; el uso de esa marca en un modelo de terceros es una senal de alarma sobre la procedencia y legalidad del artefacto.
- Riesgo elevado de suplantacion de identidad de modelos populares (Qwen, Claude) con fines desconocidos.
- No se puede evaluar el riesgo de alucinacion, sesgos ni limitaciones de contexto sin documentacion ni pesos verificados.
- Cualquier integracion en pipelines de CI/CD o agentes queda desaconsejada hasta que exista una fuente oficial verificable.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/anthfu/Qwen3.6-35B-A3B-Claude-4.6-Opus-Reasoning-Distilled-GGUF
- Namespace que reserva el repositorio: https://huggingface.co/CyberIncidents
- No se han encontrado papers, blogs, repositorios de codigo ni demos asociados en la informacion disponible.
