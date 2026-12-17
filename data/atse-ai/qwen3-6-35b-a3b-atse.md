# atse-ai/qwen3.6-35b-a3b-atse

## Resumen

`atse-ai/qwen3.6-35b-a3b-atse` es una conversion al formato ATSE del modelo Qwen/Qwen3.6-35B-A3B, un transformer de mezcla de expertos (MoE) de 36.000 millones de parametros totales con 3.000 millones activos por token. La conversión la firma ATSE AI y su objetivo es ejecutar el modelo en equipos domésticos mediante el motor ATSE, que reparte los expertos entre la GPU y la RAM del sistema en lugar de exigir que el modelo completo quepa en VRAM.

El artefacto publicado pesa 21,7 GB en disco (frente a los 72 GB del original en bf16) con una media de 5,1 bits por peso, y mantiene una divergencia KL de 0,022 respecto al modelo original con un 96,1 % de coincidencia en el token top-1. Está pensado para ordenadores con una GPU de 6 GB o más y suficiente RAM libre: el requisito conjunto de VRAM más RAM libre es de unos 22 GB.

Su relevancia radica en que permite servir un MoE de 36B con calidad cercana a bf16 en hardware de consumo, con velocidades medidas de 160-175 tok/s en una RTX 5070 Ti de 16 GB y 35-46 tok/s en una GTX 1660 Ti de 6 GB, e incluye una API compatible con OpenAI. La licencia es Apache-2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE), 8 de 256 expertos por capa |
| Parametros totales | 36B |
| Parametros activos | 3B por token |
| Longitud de contexto | no disponible (la model card solo indica que un contexto mas largo requiere algo mas de memoria) |
| Tipos de cuantizacion | Formato ATSE propietario: expertos mas usados y todas las matrices down a 5 bits; resto de expertos a 4 bits con matriz de importancia; atencion, expertos compartidos y head a 8 bits; media de 5,1 bits por peso |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `.atse` (21,7 GB) + `.route.json` (134 KB) para el motor ATSE |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 36B de parametros totales y 3B activos por token, enrutando 8 de 256 expertos por capa. La conversion a ATSE no modifica la arquitectura: reempaqueta los pesos en un formato con cuantizacion mixta y añade un fichero de enrutado (`route.json`) que registra la frecuencia de uso de cada experto sobre un texto de calibracion, lo que permite decidir qué expertos se mantienen en la GPU y cuáles se ejecutan en CPU desde RAM.

La cuantizacion combina 5 bits para los expertos más usados y todas las matrices down, 4 bits calibrados con matriz de importancia para el resto de expertos, y 8 bits para atención, expertos compartidos y head. Además incluye la cabeza MTP (multi-token prediction) del modelo original, que el motor ATSE utiliza para decodificación especulativa cuando compensa. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF/DPO en el modelo base.

## Capacidades

- Generación de texto en el pipeline `text-generation`, heredada del modelo base Qwen3.6-35B-A3B.
- Razonamiento y conversación multi-turno mediante la interfaz de chat del motor ATSE.
- Decodificación especulativa con la cabeza MTP incluida en el paquete.
- Servidor con API compatible con OpenAI en `http://127.0.0.1:8080/v1` mediante `atse serve`.
- Ejecución híbrida GPU/CPU: los expertos que no caben en VRAM se ejecutan en CPU desde RAM.
- Capacidades específicas del modelo base (tool calling, agentes, visión, multilingüismo): no disponibles en la información proporcionada.
- Idiomas soportados: no disponibles.

## Casos de uso

- Asistente de chat local en un PC de sobremesa: con una GPU de 16 GB y 32 GB de RAM se obtienen 160-175 tok/s de decodificación con un solo usuario, suficiente para conversación interactiva en terminal con `atse run`.
- Servidor de inferencia personal compatible con OpenAI: `atse serve` expone el modelo en el puerto 8080 con API compatible con OpenAI, lo que permite conectarlo a clientes existentes sin adaptar el código.
- Despliegue en equipos con GPU modesta: en una GTX 1660 Ti de 6 GB con 32 GB de RAM el modelo mantiene 35-46 tok/s, lo que hace viable la inferencia de un MoE de 36B en hardware de gama de entrada.
- Procesamiento de prompts largos: la lectura de prompts alcanza unos 1.500 tok/s con 4K tokens y unos 1.600 tok/s con 16K tokens, adecuado para tareas de resumen o extracción sobre documentos extensos.
- Servicio multiusuario ligero: con una RTX 5070 Ti de 16 GB el rendimiento agregado es de 125-137 tok/s con 4 usuarios y 114-126 tok/s con 8 usuarios, apto para un pequeño grupo de trabajo.
- Evaluación de cuantizaciones: el paquete incluye métricas de fidelidad (KL 0,022 y 96,1 % de coincidencia top-1 frente a bf16) que permiten comparar el impacto de la cuantización en tareas de prosa, código y chat antes de adoptarlo en producción.
- Comprobación previa de compatibilidad: el comando `atse doctor` indica si el equipo cumple el requisito de unos 22 GB entre VRAM y RAM libre y cómo se repartirá la ejecución.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta métricas de fidelidad frente al modelo original y velocidades medidas:

| Metrica | Valor |
|---|---|
| Divergencia KL frente a bf16 | 0,022 (96 ventanas de texto: prosa, codigo, chat) |
| Coincidencia de token top-1 con bf16 | 96,1 % |
| Decodificacion, RTX 5070 Ti 16 GB, 1 usuario, borradores MTP | 160-175 tok/s; primer token 0,2 s |
| Decodificacion, RTX 5070 Ti 16 GB, 4 / 8 usuarios | 125-137 / 114-126 tok/s en total |
| Decodificacion, GTX 1660 Ti 6 GB + 32 GB RAM | 35-46 tok/s |
| Lectura de prompt, 4K / 16K tokens | ~1.500 / ~1.600 tok/s |
| Equipo de medida | Ryzen 9 7900, 32 GB RAM |

## Requisitos de hardware

- VRAM más RAM libre conjunto: aproximadamente 22 GB como mínimo; la GPU debe tener al menos 6 GB.
- GPU de 24 GB o más: el modelo cabe casi por completo en VRAM (velocidad no medida).
- GPU de 16 GB (por ejemplo, RTX 5070 Ti) con 16 GB de RAM o más: ejecución dividida, 160-175 tok/s con un usuario.
- GPU de 8-12 GB con 16-32 GB de RAM: ejecución dividida (velocidad no medida).
- GPU de 6 GB (por ejemplo, GTX 1660 Ti) con 32 GB de RAM: 35-46 tok/s.
- GPU de 6 GB con 16 GB de RAM: no cabe (solo unos 12 GB de RAM libres, por debajo de los ~22 GB necesarios).
- Sistemas operativos: Windows y Linux con GPU NVIDIA y driver 580 o superior.
- Despliegue: motor ATSE 0.1.4 o superior (`atse pull`, `atse run`, `atse serve`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Almacenamiento: 21,7 GB para el fichero `.atse` más 134 KB del `.route.json`.
- Integridad: SHA-256 del fichero de modelo `080d404c6957f8e62bf911ffc2c2d75d3ec1aa6324596636d3b82004bbc31dac`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / motor | Notas |
|---|---|---|---|---|---|
| atse-ai/qwen3.6-35b-a3b-atse | 36B totales, 3B activos | no disponible | Apache-2.0 | `.atse` / ATSE | 21,7 GB, 5,1 bits por peso, ejecución híbrida GPU+RAM |
| Qwen/Qwen3.6-35B-A3B | 36B totales, 3B activos | no disponible | Apache-2.0 | bf16 (safetensors, presumiblemente) | 72 GB en disco, 16 bits; requiere mucho más hardware |
| Otras cuantizaciones GGUF del mismo base | 36B totales, 3B activos | no disponible | Apache-2.0 | GGUF | No disponibles en la información proporcionada |

La comparación directa más relevante es con el modelo base sin cuantizar: el paquete ATSE reduce el tamaño de 72 GB a 21,7 GB con una divergencia KL de 0,022 y un 96,1 % de coincidencia en el token top-1, a cambio de depender del motor ATSE en lugar de un runtime genérico.

## Limitaciones y advertencias

- Dependencia de un runtime propietario: el formato `.atse` solo se ejecuta con el motor ATSE, que requiere GPU NVIDIA con driver 580 o superior; no hay soporte declarado para vLLM, llama.cpp, Ollama o TGI.
- Requisito de memoria conjunto: no basta con la VRAM; hacen falta unos 22 GB entre VRAM y RAM libre, y un contexto más largo incrementa el consumo.
- Cuantización con pérdida: la divergencia KL de 0,022 y el 96,1 % de coincidencia top-1 implican que aproximadamente un 4 % de los tokens predichos difieren del modelo bf16, con el riesgo asociado en tareas sensibles.
- Idiomas soportados no declarados en la ficha; no se puede garantizar el rendimiento multilingüe sin verificar el modelo base.
- Longitud de contexto no disponible en la información proporcionada.
- Sesgos conocidos y riesgo de alucinación: no documentados en la información disponible; al ser una conversión de pesos, hereda los del modelo base.
- Licencia Apache-2.0: permite uso comercial, pero los pesos son de Qwen y la conversión la firma ATSE AI; conviene conservar las atribuciones de ambos.
- Estado del repositorio: 0 descargas y 1 like en el momento de la consulta, por lo que no hay validación comunitaria extensa del artefacto.
- Las velocidades publicadas corresponden a equipos concretos (Ryzen 9 7900, RTX 5070 Ti, GTX 1660 Ti) y a un único usuario salvo en las pruebas de 4 y 8 usuarios; no se han medido varios escenarios (GPU de 24 GB, GPU de 8-12 GB).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/atse-ai/qwen3.6-35b-a3b-atse
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Repositorio del motor ATSE: https://github.com/atse-ai/ATSE
- Instalador Windows: https://raw.githubusercontent.com/atse-ai/ATSE/main/install.ps1
- Instalador Linux: https://raw.githubusercontent.com/atse-ai/ATSE/main/install.sh
