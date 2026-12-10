# Ilya626/Qwen4-35B-A3B-Unbound-SDFT

## Resumen

Qwen4-35B-A3B-Unbound-SDFT es un ajuste fino (finetune) del modelo nokeepai/Qwen4-35B-A3B-Unbound, publicado por el usuario Ilya626 en Hugging Face. El modelo base pertenece a la familia Qwen4 con arquitectura MoE (mezcla de expertos), segun se deduce del sufijo "A3B" (3 mil millones de parametros activos) y del tag `qwen4_moe`. El autor indica que el entrenamiento adicional se orienta a seguimiento de instrucciones, roleplay en ingles y ruso, y "Offensive Realism with bias balancing".

El repositorio tiene un tamano de 11,5 GB y licencia Apache 2.0. La model card es extremadamente escueta: no aporta informacion sobre arquitectura detallada, datos de entrenamiento, benchmarks ni capacidades tecnicas. El pipeline no esta declarado y los idiomas no estan especificados formalmente, aunque la mencion al roleplay en ingles y ruso sugiere soporte para ambos.

La relevancia de este modelo es limitada por su naturaleza: cero descargas y cero likes en el momento de la consulta, sin documentacion tecnica sustancial. Se trata de un finetune comunitario de nicho orientado a roleplay, no de un modelo de proposito general con validacion publica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos), segun tag `qwen4_moe` y sufijo A3B |
| Parametros totales | 35B (segun nombre del modelo) |
| Parametros activos | 3B (segun sufijo A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles y ruso (mencionados en la model card para roleplay); no disponible de forma oficial |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (repo de 11,5 GB, compatible con safetensors por tamano, no confirmado) |

## Arquitectura y entrenamiento

El modelo es un finetune del checkpoint nokeepai/Qwen4-35B-A3B-Unbound. Por el nombre y los tags se infiere una arquitectura de mezcla de expertos con 35 mil millones de parametros totales y 3 mil millones activos por token, tipica de la familia Qwen4 MoE. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

El autor describe el entrenamiento adicional como orientado a tres objetivos: seguimiento de instrucciones, roleplay en ingles y ruso, y "Offensive Realism with bias balancing". No se detalla la metodologia (SFT, DPO, etc.), aunque el sufijo "SDFT" del nombre podria sugerir un tipo de ajuste fino supervisado, sin confirmacion oficial. No hay informacion sobre innovaciones tecnicas como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto y seguimiento de instrucciones (objetivo declarado del finetune).
- Roleplay conversacional en ingles y ruso (objetivo declarado).
- "Offensive Realism with bias balancing": capacidad de generar contenido realista y potencialmente ofensivo con un supuesto equilibrio de sesgos, segun la model card.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas a ingles y ruso segun la model card; no confirmado.
- Capacidades especiales (vision, audio, thinking mode): no disponible.

## Casos de uso

- Roleplay conversacional en ingles: el modelo ha sido ajustado especificamente para este escenario, por lo que puede sostener personajes y dialogos multi-turno con coherencia estilistica.
- Roleplay conversacional en ruso: segundo idioma declarado en el entrenamiento, adecuado para aplicaciones de entretenimiento o narrativa interactiva en ruso.
- Generacion de narrativa interactiva: su orientacion a "Offensive Realism" lo hace apto para ficcion con tono crudo o realista, siempre que el despliegue filtre contenido segun politica.
- Prototipado de agentes conversacionales con sesgo controlado: el "bias balancing" declarado puede interesar a investigadores que estudien el comportamiento del modelo ante sesgos.
- Experimentacion academica con finetunes comunitarios: util como caso de estudio de ajuste fino sobre modelos MoE de la familia Qwen4.
- Generacion de dialogo para videojuegos o mods: el enfasis en roleplay permite integrarlo en sistemas de dialogo de personajes no jugadores, con la cautela de su falta de validacion publica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Con 35B parametros totales y 3B activos, en cuantizacion de 4 bits cabria en torno a 20-22 GB; en 8 bits, en torno a 37-40 GB; en FP16, en torno a 70 GB. Estas cifras son estimaciones por tamano, no datos del autor.
- GPU recomendadas: para FP16, A100 80 GB o H100; para cuantizacion 4 bits, RTX 4090 (24 GB) o A6000 (48 GB) podrian ser suficientes.
- Cabe en consumer GPU: probablemente en RTX 4090 con cuantizacion de 4 bits, sujeto a confirmacion.
- Opciones de despliegue: vLLM, llama.cpp, Ollama o TGI, siempre que existan pesos en formato compatible (no confirmado en el repo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-Unbound-SDFT | 35B totales / 3B activos | no disponible | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen4-35B-A3B-Unbound (base) | 35B totales / 3B activos | no disponible | no disponible | Hugging Face |
| Otros finetunes de roleplay de la familia Qwen | variable | variable | variable | Hugging Face |

No se dispone de datos de rendimiento para establecer una comparativa cuantitativa con alternativas.

## Limitaciones y advertencias

- Documentacion tecnica practicamente inexistente: la model card no aporta arquitectura, contexto, datos de entrenamiento ni benchmarks.
- Cero descargas y cero likes: sin validacion por parte de la comunidad.
- El enfasis en "Offensive Realism" implica riesgo de generar contenido ofensivo; requiere filtrado y moderacion en produccion.
- El "bias balancing" declarado no esta cuantificado ni auditado; no hay garantia de neutralidad.
- Idiomas limitados a ingles y ruso segun la model card; el rendimiento en castellano es incierto.
- Riesgo de alucinacion no evaluado.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de documentacion y validacion desaconseja su despliegue en produccion sin evaluacion previa.
- El formato de pesos no esta confirmado, lo que puede complicar el despliegue con herramientas estandar.

## Enlaces

- Hugging Face: https://huggingface.co/Ilya626/Qwen4-35B-A3B-Unbound-SDFT
- Modelo base: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
