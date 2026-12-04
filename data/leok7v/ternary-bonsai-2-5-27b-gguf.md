# leok7v/Ternary-Bonsai-2.5-27B-gguf

## Resumen

Ternary Bonsai 2.5 27B es un modelo multimodal de tipo image-text-to-text desarrollado originalmente por Prism ML y rehospedado en este repositorio por el usuario leok7v. Se trata de una cuantizacion ternaria extrema del modelo base, empaquetada en un unico fichero `.ggxf` (GGUF extendido) que integra el modelo de texto en formato PTQ1_0, la cabeza MTP (multi-token prediction) y el proyector de vision Q8_0, junto con una tarjeta de muestreo embebida como JSON. El objetivo del rehost es ofrecer una instantanea estable bajo licencia Apache 2.0 que sobreviva si el repositorio upstream desaparece o se mueve.

El modelo se basa en la arquitectura Qwen3.5 hibrida (`qwen35`), con 64 bloques de atencion de hidden 5120 mas un bloque MTP adicional, 24 cabezas de query y 4 de key-value, y una torre de vision de 27 bloques en Q8_0. La innovacion principal es la cuantizacion ternaria PTQ1_0, que almacena 128 pesos ternarios en 28 bytes (1,75 bits por peso), lo que permite un fichero total de 6,87 GB para un modelo de aproximadamente 24,35B parametros de lenguaje, 0,47B de vision y 2,54B de embedding y LM head.

Es relevante ahora porque demuestra que es posible ejecutar un modelo multimodal de ~27B parametros con requisitos de almacenamiento y memoria muy reducidos, orientado a despliegue on-device. No obstante, el formato propietario `.ggxf` y el tipo de tensor `PTQ1_0` no son compatibles con llama.cpp mainline, lo que limita su uso a runtimes especificos como ChatOKF o el fork PrismML de llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5 hibrida (`qwen35`): 64 bloques de atencion completa + 1 bloque MTP, atencion hibrida con Gated DeltaNet (3 bloques de atencion lineal por cada bloque de atencion completa) |
| Parametros totales | ~27B (24,35B lenguaje + 0,47B vision + 2,54B embedding y LM head) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | PTQ1_0 (ternario, 1,75 bits por peso) para texto; Q8_0 para proyector de vision; Q4_0 y F32 para cabeza MTP |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | `.ggxf` (GGUF extendido con tensores y claves de metadatos adicionales) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura transformer hibrida basada en Qwen3.5, con 64 bloques de hidden 5120 y 24 cabezas de query frente a 4 de key-value. La atencion combina bloques de atencion completa con bloques de atencion lineal Gated DeltaNet en una proporcion de tres bloques lineales por cada bloque de atencion completa. Incorpora una torre de vision de 27 bloques cuantizada en Q8_0 y una cabeza MTP (multi-token prediction) de 15 tensores (8 matrices de pesos en Q4_0 y 7 normas F32) que actua como draft head para decodificacion especulativa.

Los pesos llevan una rotacion de Hadamard plegada (claves `prism.hadamard.*`, bloque 1024, version 1, cabezas de valor agrupadas) que obliga al runtime a transformar las activaciones antes de cada capa lineal rotada y despues del token gather. La cabeza MTP parte de la cabeza MTP de Bonsai 2 27B y fue afinada por Prism ML segun su NOTICE. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en la informacion proporcionada.

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles.
- Procesamiento multimodal image-text-to-text mediante la torre de vision Q8_0 integrada en el mismo fichero.
- Razonamiento con modo thinking configurable: el template por defecto usa esfuerzo `xhigh`, `medium` produce respuestas mas cortas y `low` no esta soportado.
- Decodificacion especulativa mediante la cabeza MTP (multi-token prediction) para acelerar la generacion.
- Muestreo configurable mediante tarjeta embebida: thinking on usa temperature 1.0, top_p 0.95, top_k 20, min_p 0.0 y presence_penalty 0; thinking off usa 0.7, 0.80, 20, 0.0 y 1.5, con repetition_penalty 1.0 en ambos casos.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun el campo `language`.

## Casos de uso

- Despliegue on-device en dispositivos con memoria limitada: el fichero de 6,87 GB y la cuantizacion ternaria de 1,75 bits por peso permiten ejecutar un modelo de ~27B en hardware donde un modelo equivalente en BF16 no cabria. Adecuado para aplicaciones moviles o embebidas que requieran inferencia local.
- Asistente multimodal en el dispositivo: al integrar el proyector de vision en el mismo fichero que el modelo de texto, se puede construir un asistente que procese imagenes y texto sin depender de ficheros externos que puedan faltar o desincronizarse.
- Generacion de texto con decodificacion especulativa: la cabeza MTP permite acelerar la generacion en runtimes que la soporten, util en aplicaciones interactivas donde la latencia importa.
- Prototipado de investigacion en cuantizacion ternaria: el formato PTQ1_0 y la rotacion de Hadamard plegada son materiales de estudio para investigadores que trabajen en compresion extrema de modelos.
- Archivado y preservacion de modelos: el rehost como fichero unico con hash sha256 documentado sirve como instantanea estable para reproducibilidad de experimentos, independientemente de cambios en el repositorio upstream.
- Evaluacion comparativa de runtimes GGUF: util para probar la compatibilidad de lectores GGUF con tipos de tensor no estandar y layouts que combinan modelo y proyector en un solo fichero.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero pesa 6,87 GB; se necesita al menos esa cantidad de memoria para cargar los pesos, mas overhead de activaciones y cache KV. No se dispone de cifras exactas de VRAM total requerida.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Cabe en GPU consumer: el tamano del fichero (6,87 GB) sugiere que podria caber en GPUs con 8 GB o mas de VRAM, aunque no se confirma en la informacion disponible.
- Opciones de despliegue: ChatOKF (runtime que lee el proyector del mismo fichero) y el fork PrismML de llama.cpp (rama `prism`). llama.cpp mainline NO carga este fichero: falla con `wrong number of tensors` por los 334 tensores extra del proyector y no conoce el tipo `PTQ1_0`.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Compatibilidad llama.cpp mainline |
|---|---|---|---|---|---|
| Ternary Bonsai 2.5 27B (este) | ~27B | no disponible | PTQ1_0 ternario (1,75 bits) | apache-2.0 | No |
| Bonsai 2 27B (upstream previo) | ~27B | no disponible | diversa (PQ2_0, Q2_0, etc.) | no disponible | Parcial (tipo PTQ1_0 bajo revision) |
| Modelos Qwen3.5 base | no disponible | no disponible | BF16 y otras | no disponible | Si (formatos estandar) |

La comparativa se limita a los modelos mencionados en la informacion proporcionada. No se dispone de datos de rendimiento comparativo entre estas alternativas.

## Limitaciones y advertencias

- El formato `.ggxf` es propietario de este proyecto: solo se espera que cargue en ChatOKF, no en otros lectores GGUF.
- llama.cpp mainline no puede cargar el fichero: falla por el numero de tensores y por el tipo `PTQ1_0` no reconocido.
- La rotacion de Hadamard plegada exige que el runtime transforme las activaciones antes de cada capa lineal rotada y despues del token gather; un lector que ignore las claves `prism.hadamard.*` obtiene resultados erroneos.
- El modelo solo soporta ingles segun el campo `language`.
- El template por defecto usa esfuerzo de razonamiento `xhigh`; el nivel `low` no esta soportado.
- La tarjeta de muestreo embebida indica min_p 0.0, pero la clave `general.sampling.min_p` del fichero sigue leyendose como 0.05 (valor por defecto de llama.cpp); el runtime debe usar el valor de la tarjeta.
- Riesgo de alucinacion: no cuantificado en la informacion disponible, pero inherente a modelos de lenguaje.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Este repositorio es un rehost no autoritativo: la fuente autoritativa, los benchmarks, el whitepaper y otros empaquetados estan en el repositorio original de Prism ML.
- La licencia Apache 2.0 permite uso comercial, pero la compatibilidad limitada con runtimes estandar puede condicionar el despliegue en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/leok7v/Ternary-Bonsai-2.5-27B-gguf
- Modelo base upstream: https://huggingface.co/prism-ml/Ternary-Bonsai-2.5-27B-GGUF
- Fork PrismML de llama.cpp (rama `prism`, referencia para `block_ptq1_0` en `ggml/src/ggml-common.h`): no disponible como URL en la informacion proporcionada
- Whitepaper y benchmarks: no disponible como URL en la informacion proporcionada
