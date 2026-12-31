# IcPick/Qwen4-35B-A3B-Direct-Thinking-NVFP4-GGUF

## Resumen

Qwen4-35B-A3B-Direct-Thinking-NVFP4-GGUF es una cuantizacion GGUF en formato NVFP4 del modelo multimodal Qwen/Qwen4-35B-A3B, publicada por el usuario IcPick. El modelo base es un transformer de mezcla de expertos (MoE) con vision y lenguaje, pensado para tareas de razonamiento, generacion de codigo, tool calling y comprension de imagenes. Esta variante anade una modificacion de abliteration (eliminacion de rechazos) en ingles y chino, un modo de razonamiento conciso con etiquetas think reducidas, y ajuste de KV cache para contexto de hasta 1M tokens.

El paquete esta disenado para ejecutarse en una unica GPU Blackwell de 32 GB, con un archivo principal de 39,67 GiB y soporte para decodificacion especulativa mediante Dflash2 y MTP. Incluye mmproj para vision, soporte de llama.cpp, y scripts y motor KVMem publicados por el autor en GitHub. Es relevante ahora porque permite ejecutar un MoE multimodal de 35B activados a 3B con contexto muy largo en hardware de consumo profesional, aunque con las advertencias habituales de las versiones abliterated.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (vision-lenguaje) |
| Parametros totales | 56.376.752.001 segun metadatos del Hub |
| Parametros activos | 3B (indicado en el nombre del modelo, A3B) |
| Longitud de contexto | Hasta 1M tokens (con ajuste KVMem y offload a RAM) |
| Tipos de cuantizacion | NVFP4 (GGUF); cuantizaciones adicionales no disponibles |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (archivo principal NVFP4 de 39,67 GiB) |
| Tamano del repositorio | 129,1 GB |
| Pipeline | image-text-to-text |
| Modelo base | Qwen/Qwen4-35B-A3B; derivados RadixArk/Qwen4-35B-A3B-NVFP4 y RadixArk/Qwen4-35B-A3B-Dflash2 |
| Descargas / likes | 11.302 descargas, 3 likes |
| Fecha de creacion / actualizacion | 2026-12-06 / 2026-12-28 |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 56,4B parametros totales y aproximadamente 3B activos por token, lo que reduce el coste computacional por paso manteniendo la capacidad de un modelo de mayor tamano. Esta variante cuantizada en NVFP4 convierte los pesos a precision de 4 bits con formato NVFP4, orientado a GPUs Blackwell, y anade un modulo mmproj para procesar imagenes junto a texto.

Sobre el modelo base, IcPick aplica una abliteration de bajo KLD en ingles y chino, reduce las etiquetas think para obtener un modo de razonamiento directo y conciso (segun el autor, -85% de tokens de pensamiento), y ajusta el KV cache con un esquema KVMem que permite offload a memoria RAM del host para alcanzar 1M de tokens de contexto. El autor indica que se soporta decodificacion especulativa mediante Dflash2-Q8 externo y MTP integrado. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento en ingles y chino.
- Razonamiento de tipo "direct thinking": modo conciso con etiquetas think reducidas.
- Soporte multimodal imagen-texto a texto (vision-language).
- Tool calling y function calling.
- Capacidades de agente y razonamiento multi-paso.
- Contexto extendido de hasta 1M tokens mediante KVMem y offload de KV cache a RAM.
- Decodificacion especulativa con Dflash2 y MTP.
- Compatible con llama.cpp y endpoints compatibles.
- Version abliterated: menor probabilidad de rechazos en consultas sensibles.

## Casos de uso

- Atencion al cliente automatizada: conversaciones multi-turno con contexto largo gracias a la ventana de hasta 1M tokens y al modo de razonamiento conciso, que reduce costes de generacion en respuestas rutinarias.
- Analisis de documentos e imagenes combinados: el modelo acepta imagenes y texto, por lo que puede extraer informacion de capturas, diagramas o formularios junto a instrucciones escritas.
- Generacion de codigo asistida: soporta tool calling y puede integrarse en pipelines de CI/CD o asistentes de IDE para autocompletado, revision y ejecucion de herramientas.
- Agentes autonomos con memoria larga: el offload de KV cache a RAM permite mantener historiales extensos en tareas de varios pasos sin agotar la VRAM de una GPU de 32 GB.
- Procesamiento de corpus largos en ingles y chino: resumen, extraccion y clasificacion de documentos extensos con 1M tokens de contexto.
- Despliegue en una sola GPU Blackwell de 32 GB: el archivo NVFP4 de 39,67 GiB con KVMem en RAM permite correr el modelo en estaciones de trabajo sin cluster.
- Evaluacion comparativa de modelos abliterated: util para investigadores que estudian el efecto de la abliteration en calidad y rechazos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el archivo principal NVFP4 ocupa 39,67 GiB; el autor indica ejecucion en una unica GPU Blackwell de 32 GB con offload de KV cache a RAM del host, por lo que parte de los pesos y del cache residen fuera de la VRAM.
- GPU recomendadas: GPU Blackwell de 32 GB (por ejemplo, RTX 5090) segun el autor; no se especifican otras GPU en la informacion disponible.
- Consumo en GPU de consumo: el diseno apunta a una GPU de consumo profesional de 32 GB; no se garantiza su ajuste en GPU de 24 GB o menos.
- Opciones de despliegue: llama.cpp (formato GGUF), endpoints compatibles; el autor publica un motor KVMem y scripts en GitHub.
- Latencia y throughput: no disponibles; el autor menciona decodificacion especulativa con Dflash2 y MTP para acelerar la generacion, sin cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| IcPick/Qwen4-35B-A3B-Direct-Thinking-NVFP4-GGUF | 56,4B totales / 3B activos | Hasta 1M | Apache-2.0 | GGUF NVFP4 | Abliterated, vision, Dflash2, KVMem |
| Qwen/Qwen4-35B-A3B | 56,4B totales / 3B activos | No disponible | Apache-2.0 | No disponible | Modelo base original, sin abliteration |
| RadixArk/Qwen4-35B-A3B-NVFP4 | No disponible | No disponible | No disponible | NVFP4 | Base de la cuantizacion NVFP4 |
| RadixArk/Qwen4-35B-A3B-Dflash2 | No disponible | No disponible | No disponible | No disponible | Base del modulo Dflash2 |

## Limitaciones y advertencias

- Al estar abliterated, el modelo puede producir contenido sensible o inapropiado con mayor frecuencia que el modelo base; conviene aplicar filtros adicionales en produccion.
- Riesgo de alucinacion inherente a los modelos de lenguaje; la abliteration puede aumentar la seguridad con la que el modelo afirma informacion incorrecta.
- Idiomas soportados limitados a ingles y chino; el rendimiento en castellano no esta garantizado ni documentado.
- El contexto de 1M tokens depende de KVMem y offload a RAM; sin esa configuracion, la ventana efectiva sera menor.
- El archivo NVFP4 de 39,67 GiB requiere hardware Blackwell para aprovechar el formato; en otras GPU el rendimiento puede degradarse.
- La licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantias sobre la calidad tras la abliteration.
- El repositorio ocupa 129,1 GB, por lo que la descarga y el almacenamiento requieren planificacion.
- No hay benchmarks publicados que permitan validar el rendimiento frente al modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/IcPick/Qwen4-35B-A3B-Direct-Thinking-NVFP4-GGUF
- Repositorio del motor KVMem y scripts: https://github.com/IcPick/kvmem-qwen4-nvfp4/releases
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Base NVFP4: https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
- Base Dflash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Variante relacionada del autor: https://huggingface.co/IcPick/Qwen4-35B-A3B-abliterated-Dflash2-1M-KV-Tuned-NVFP4-GGUF
