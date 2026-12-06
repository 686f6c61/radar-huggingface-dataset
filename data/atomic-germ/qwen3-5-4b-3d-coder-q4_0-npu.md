# Atomic-Germ/Qwen3.5-4B-3D-Coder-Q4_0-NPU

## Resumen

Qwen3.5-4B-3D-Coder-Q4_0-NPU es una repackaging no oficial de tipo GGUF del modelo ccore/Qwen3.5-4B-3D-Coder, un fine-tune independiente de Qwen/Qwen3.5-4B orientado a la generacion de codigo Three.js para escenas 3D. El autor de esta publicacion, Atomic-Germ, ha recuantizado los pesos originales a precision Q4_0 con llama.cpp a partir del GGUF Q8_0 del autor del modelo base, manteniendo en Q8_0 las capas de embedding de tokens y de salida. El objetivo declarado es producir un artefacto que el runtime GenieX de llama.cpp pueda colocar sobre la NPU Hexagon de los SoC Qualcomm Snapdragon.

El modelo hereda la arquitectura y el tamano del Qwen3.5-4B original: un transformer denso de aproximadamente 4.205 millones de parametros (4,2 mil millones), con licencia Apache-2.0. La relevancia de esta ficha es acotada: se trata de un repack privado, sin probar en dispositivo, con cero descargas y cero likes en el momento de la consulta. No debe confundirse con una publicacion oficial de Qwen ni de ccore, y su utilidad practica esta condicionada a la disponibilidad del stack GenieX sobre hardware Snapdragon.

La informacion disponible sobre el modelo base es muy limitada: la model card solo indica que escribe codigo Three.js 3D y que deriva de Qwen3.5-4B. No se han publicado detalles sobre el dataset de fine-tune, la longitud de contexto efectiva ni resultados de evaluacion, por lo que varias filas de la tabla tecnica quedan marcadas como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Qwen3.5-4B; detalles no disponibles) |
| Parametros totales | 4.205.751.296 (aprox. 4,2 mil millones) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_0 (capas lineales) + Q8_0 (token embedding y output); el autor del modelo base publica tambien Q4_K_M y Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (repo de 2,9 GB) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3.5-4B, un transformer denso de unos 4,2 mil millones de parametros. Sobre esa base, ccore/Qwen3.5-4B-3D-Coder aplica un fine-tune independiente orientado a la generacion de codigo Three.js para escenas 3D. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF, DPO o preference tuning. Tampoco se documentan innovaciones tecnicas adicionales (atencion lineal, decodificacion especulativa, modos de razonamiento) en la informacion proporcionada.

El proceso de cuantizacion de esta publicacion es el unico detalle tecnico documentado: Atomic-Germ parte del GGUF Q8_0 del autor original y lo recuantiza con llama.cpp a Q4_0 en las capas lineales, preservando Q8_0 en el embedding de tokens y en la capa de salida. Esta eleccion busca que el runtime GenieX de llama.cpp pueda mapear las capas Q4_0 sobre la NPU Hexagon de Qualcomm, ya que los ficheros Q4_K_M y Q8_0 del autor original solo se ejecutan en GPU/CPU segun la model card. El autor advierte explicitamente que el artefacto no ha sido probado en dispositivo.

## Capacidades

- Generacion de codigo Three.js para escenas 3D, proposito principal del fine-tune.
- Generacion de texto general y conversacion, heredada de Qwen3.5-4B (etiquetado como `conversational`).
- Razonamiento y codigo en sentido amplio, segun las capacidades del modelo base (no documentadas en detalle).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (vision, audio, thinking mode): no disponibles.

## Casos de uso

- Prototipado de escenas Three.js en local: el modelo puede generar fragmentos de codigo Three.js para escenas 3D basicas, lo que permite iterar sobre prototipos sin depender de un servicio en la nube, siempre que se ejecute sobre el stack GenieX en Snapdragon.
- Inferencia en dispositivos Snapdragon con NPU Hexagon: el formato Q4_0 es el unico que el runtime GenieX puede colocar en la NPU, por lo que este artefacto habilita ejecucion acelerada en movil o edge frente a los GGUF Q4_K_M/Q8_0 del autor original, que solo corren en GPU/CPU.
- Asistente de codigo 3D offline en portatiles ARM con Snapdragon X Elite: al ser un GGUF de 2,9 GB, cabe en memoria unificada de equipos consumer y permite autocompletado o generacion de snippets Three.js sin conexion.
- Educacion y demos de WebGL/Three.js: util para generar ejemplos didacticos de geometria, materiales y luces en Three.js en entornos con recursos limitados.
- Evaluacion de toolchains de cuantizacion: sirve como caso de estudio para comparar la calidad de Q4_0 + Q8_0 mixto frente al Q4_K_M del autor original en tareas de codigo.
- Integracion en pipelines de CI para generacion de fixtures 3D: el modelo puede producir escenas de prueba reproducibles para tests de renderizado, aunque su falta de validacion en dispositivo exige verificacion manual previa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: aproximadamente 2,9 GB de pesos en disco; en ejecucion se recomienda reservar entre 3,5 y 4,5 GB para pesos, KV cache y overhead del runtime.
- GPU recomendadas: no aplica de forma nativa; el artefacto esta pensado para NPU Hexagon de Qualcomm Snapdragon mediante GenieX. Los GGUF del autor original (Q4_K_M, Q8_0) son los indicados para GPU/CPU.
- Cabe en GPU consumer: si, en GPUs con 6 GB o mas de VRAM si se usa como GGUF estandar con llama.cpp, aunque el autor no garantiza el rendimiento en ese modo.
- Opciones de despliegue: GenieX (runtime llama.cpp para Hexagon NPU), llama.cpp en CPU/GPU, y potencialmente Ollama o servidores compatibles con GGUF (no verificado).
- Latencia y throughput: no disponibles; el autor indica que el modelo no ha sido probado en dispositivo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen3.5-4B-3D-Coder-Q4_0-NPU (este) | 4,2 B | no disponible | Apache-2.0 | GGUF Q4_0/Q8_0 mixto, 2,9 GB | Repack no oficial, sin probar en dispositivo |
| ccore/Qwen3.5-4B-3D-Coder | 4,2 B | no disponible | Apache-2.0 | GGUF Q4_K_M, Q8_0 | Modelo base del repack; GPU/CPU |
| Qwen/Qwen3.5-4B | 4,2 B | no disponible | no disponible en la informacion | Pesos originales | Modelo fundacional del que deriva el fine-tune |
| Qwen3.5-9B | 9 B aprox. | no disponible | no disponible en la informacion | Pesos originales | Version mayor de la familia, citada en el informe LFM3 |

## Limitaciones y advertencias

- Repack no oficial y privado: no procede de Qwen ni de ccore, y el autor lo describe como "private, unofficial repack".
- Sin validacion en dispositivo: el autor afirma explicitamente que el modelo no ha sido probado en hardware Snapdragon, por lo que el rendimiento real en NPU Hexagon es incierto.
- Cero adopcion verificable: 0 descargas y 0 likes en el momento de la consulta, sin senales de uso en produccion.
- Idiomas no documentados: no se especifica que lenguas soporta el fine-tune ni el modelo base.
- Contexto desconocido: no se publica la longitud de contexto efectiva, lo que impide planificar casos de uso con ventanas largas.
- Riesgo de alucinacion: inherente a los modelos de 4 B en tareas de codigo; el fine-tune a Three.js puede degradar el rendimiento en otros lenguajes o dominios.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el autor del repack no ofrece garantias y la licencia del modelo base Qwen3.5-4B no se detalla en la informacion disponible.
- Dependencia de toolchain: la ventaja de NPU solo se materializa con GenieX; fuera de ese runtime, el artefacto equivale a un GGUF Q4_0 convencional con posible perdida de calidad frente a Q4_K_M.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/Atomic-Germ/Qwen3.5-4B-3D-Coder-Q4_0-NPU
- Modelo base del repack: https://huggingface.co/ccore/Qwen3.5-4B-3D-Coder
- Modelo fundacional: https://huggingface.co/Qwen/Qwen3.5-4B
- Informe tecnico LFM3 (menciona Qwen3.5-4B y Qwen3.5-9B): https://arxiv.org/html/2612.00514v1
