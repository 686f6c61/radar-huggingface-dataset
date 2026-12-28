# IceTick/Qwen4-35B-A3B-Uncensored-MTP-Dflash2-NVFP4-GGUF

## Resumen

`IceTick/Qwen4-35B-A3B-Uncensored-MTP-Dflash2-NVFP4-GGUF` es una cuantizacion GGUF en NVFP4 con "abliteration" (eliminacion de rechazos del modelo) publicada por el usuario IceTick sobre el modelo base `Qwen/Qwen4-35B-A3B`, un transformer de mezcla de expertos (MoE) de Qwen. El paquete combina pesos cuantizados a 4 bits en formato NVFP4 con un proyector multimodal (`mmproj`) para entrada imagen-texto, decodificacion especulativa mediante DFlash2 y MTP (multi-token prediction) integrados, y ajuste de KV cache orientado a contextos de hasta 1M tokens mediante descarga a RAM del host.

El modelo resuelve el problema de ejecutar un MoE multimodal de gran tamano con contexto muy largo en una unica GPU consumer o de gama profesional de 32 GB (por ejemplo, Blackwell RTX 5090), a traves de cuantizacion NVFP4, offload de la KV cache a memoria del sistema y decodificacion especulativa para reducir la latencia. Su relevancia practica radica en la combinacion de razonamiento extendido ("etiquetas think" con modo directo y conciso), tool calling, soporte de agentes y vision, todo con licencia Apache-2.0.

El repositorio ocupa 129,1 GB e incluye multiples variantes de cuantizacion; el fichero principal NVFP4 declarado en la model card pesa 39,67 GiB. La cuantizacion esta orientada a llama.cpp y a endpoints compatibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) multimodal, con MTP y decodificacion especulativa DFlash2 |
| Parametros totales | 56.376.752.001 (metadatos del Hub); el nombre comercial indica 35B base con 3B activos |
| Parametros activos | No disponible (el nombre "A3B" sugiere ~3B activos, sin confirmar en la model card) |
| Longitud de contexto | Hasta 1.000.000 tokens con el ajuste KVMem incluido |
| Tipos de cuantizacion | NVFP4 (4 bits), GGUF; proyector multimodal Q8 (DFlash2-Q8, mmproj) |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (principal 39,67 GiB) y fichero mmproj multimodal |

## Arquitectura y entrenamiento

El modelo es una variante modificada de `Qwen/Qwen4-35B-A3B`, un transformer de mezcla de expertos con vista multimodal (pipeline `image-text-to-text`). Sobre el modelo base se han aplicado dos cambios principales: (1) "abliteration" de baja KLD en ingles y chino, que elimina la capa de rechazos y comportamientos de censura reduciendo al minimo la divergencia de distribucion respecto al modelo original; y (2) un ajuste de pensamiento conciso que reduce en aproximadamente un 85% la longitud de la salida de razonamiento (etiquetas think), manteniendo el modo de pensamiento directo.

El paquete anade soporte de decodificacion especulativa con un borrador externo DFlash2 cuantizado a Q8 y MTP integrado en el modelo, ademas de un proyector de vision (mmproj) para tareas de imagen y texto. La cuantizacion a NVFP4 (4 bits con escalado de precision de bloque) se realiza sobre los pesos del base y su modelo derivado NVFP4 de RadixArk. La model card no especifica el numero total de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO en el modelo base; esa informacion no esta disponible en el material proporcionado.

El ajuste KVMem es la innovacion clave en el plano de despliegue: permite almacenar la KV cache de contexto de 1M en la RAM del host y descargarla a la GPU por bloques, de modo que el modelo cabe en una unica GPU de 32 GB (arquitectura Blackwell) sin renunciar a contextos muy largos.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto extremadamente largo (hasta 1M tokens con el ajuste KVMem).
- Razonamiento en modo "thinking" con etiquetas think, con variante concisa que reduce el gasto de tokens de razonamiento en torno al 85%.
- Tool calling y function calling.
- Soporte de agentes y razonamiento de varios pasos.
- Capacidades de vision-language: pipeline image-text-to-text con fichero mmproj, entrada de imagenes y texto.
- Multilingue en ingles y chino.
- Decodificacion especulativa (DFlash2 + MTP) para acelerar la generacion.
- Ejecucion en llama.cpp con endpoints compatibles.
- Cuantizacion NVFP4 de 4 bits para reducir huella de VRAM.
- Escritura y asistencia en codigo, matematicas y tareas tecnicas derivadas de la capacidad base del modelo Qwen4 (no cuantificadas en la informacion disponible).

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con miles de tokens de historial gracias a su contexto de hasta 1M tokens y su KV cache descargada a RAM, manteniendo el hilo de la conversacion en GPUs de 32 GB.
- Analisis de documentos extensos y contratos: procesar informes y expedientes largos junto con imagenes escaneadas (recibos, graficos, capturas) aprovechando el soporte multimodal y el contexto de 1M tokens.
- Agentes de automatizacion con tool calling: integrar el modelo en pipelines que llaman a APIs, buscan en bases de datos y ejecutan acciones de varios pasos usando function calling y razonamiento multi-paso.
- Asistencia de codigo en entornos de desarrollo: usar el modelo para autocompletar, revisar y explicar codigo con tool calling para invocar herramientas de compilacion y pruebas, ejecutandolo en un equipo con GPU consumer de 32 GB mediante NVFP4.
- Analisis de imagenes en produccion: clasificar, describir y extraer informacion de imagenes (capturas de pantalla, productos, documentos) mediante el pipeline image-text-to-text con mmproj.
- Investigacion y experimentacion sin restricciones de filtrado: al ser una variante "abliterated" sin rechazos, resulta util para estudiar comportamiento desinhibido, evaluar limites de seguridad y generar datasets sinteticos de entrenamiento o red teaming.
- Despliegue local en single GPU: ejecutar un MoE grande con contexto largo en una sola GPU de 32 GB gracias a NVFP4 + KVMem, util para prototipos y demos en local sin servidor en cloud.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero principal NVFP4 pesa 39,67 GiB, por lo que el modelo completo necesita algo mas de 40 GB de memoria; el ajuste KVMem permite cubrir parte de esa memoria con la RAM del host, y la model card indica que funciona en una unica GPU Blackwell de 32 GB.
- GPU recomendadas: cualquier GPU Blackwell de 32 GB (p. ej. RTX 5090); en GPU anteriores con NVFP4 no nativo el rendimiento sera inferior o incompatible.
- Cabe en consumer GPU: si, en GPUs consumer Blackwell de 32 GB con el ajuste KVMem y descarga de KV cache a RAM del host.
- Opciones de despliegue: llama.cpp (formato GGUF principal), endpoints compatibles (tag `endpoints_compatible`), scripts y motor de KVMem del repositorio `IcPick/kvmem-qwen4-nvfp4` en GitHub.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| IceTick/Qwen4-35B-A3B-Uncensored-MTP-Dflash2-NVFP4-GGUF | 56,4B totales (nombre 35B-A3B) | 1M con KVMem | NVFP4 GGUF | Apache-2.0 | Hugging Face, 8.517 descargas |
| Qwen/Qwen4-35B-A3B (base) | 56,4B totales (nombre 35B-A3B) | No disponible | Pesos originales | Apache-2.0 (segun base) | Hugging Face |
| RadixArk/Qwen4-35B-A3B-NVFP4 | 35B-A3B | No disponible | NVFP4 | No disponible | Hugging Face |
| RadixArk/Qwen4-35B-A3B-Dflash2 | 35B-A3B | No disponible | No disponible | No disponible | Hugging Face |

El modelo base y los modelos de RadixArk sirven de referencia directa: esta ficha anade abliteration, MTP/DFlash2 y ajuste KVMem a 1M sobre el mismo backbone. No se dispone de datos de rendimiento comparado en la informacion proporcionada.

## Limitaciones y advertencias

- Riesgo de alucinacion: como todo modelo generativo, puede producir contenido falso; la cuantizacion NVFP4 de 4 bits puede introducir degradacion adicional en tareas de razonamiento largo.
- La abliteration elimina los rechazos y filtros de seguridad: no es adecuado para entornos sin moderation ni para aplicaciones sensibles sin capas de seguridad propias.
- Sesgos: no se han documentado evaluaciones de sesgo; el modelo puede heredar sesgos del base y de los datos de entrenamiento (no disponibles en la informacion proporcionada).
- Limitaciones de idioma: solo se declaran ingles y chino; en castellano el rendimiento puede ser inferior y no esta medido.
- Contexto de 1M tokens: solo con el ajuste KVMem y los scripts incluidos; sin ellos, el contexto efectivo dependera de la configuracion y de la VRAM disponible.
- Requisito de hardware: NVFP4 y el ajuste KVMem estan orientados a GPU Blackwell de 32 GB; en otras GPUs el modelo puede no ejecutarse o hacerlo con penalizacion.
- Licencia Apache-2.0 permite uso comercial, pero el modelo deriva de un base Qwen4 y de cuantizaciones de terceros; verificar condiciones de los modelos base y reproduccion de pesos.
- El repositorio de 129,1 GB incluye multiples variantes; descargar solo el fichero NVFP4 deseado para evitar consumo de disco innecesario.

## Enlaces

- Hugging Face: https://huggingface.co/IceTick/Qwen4-35B-A3B-Uncensored-MTP-Dflash2-NVFP4-GGUF
- Repositorio de motor KVMem y scripts (GitHub): https://github.com/IcPick/kvmem-qwen4-nvfp4/releases
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante NVFP4 de RadixArk: https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
- Variante Dflash2 de RadixArk: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Repositorio relacionado citado en la model card: https://huggingface.co/IcPick/Qwen4-35B-A3B-abliterated-Dflash2-1M-KV-Tuned-NVFP4-GGUF
