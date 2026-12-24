# Me-Daniel/Sage-A1.5-27B-12.2GB-GGUF

## Resumen

Sage-A1.5-27B-12.2GB-GGUF es una cuantizacion comunitaria en formato GGUF del modelo Sage-A1.5-27B, desarrollado por Shanghai AI Laboratory (publicado en el Hub bajo InternScience). El modelo base es un agente de investigacion de 27.320.697.856 parametros que planifica, invoca herramientas, lee imagenes y verifica sus resultados. Esta version reduce el peso de 55 GB (BF16) a 12,2 GB, pensada para ejecutarse en una GPU de 16 GB o en un Mac de 24 GB.

La ficha tecnica del autor reporta que, en 400 tareas de llamada a funciones del Berkeley Function Calling Leaderboard, esta cuantizacion resuelve el 84,5% frente al 84,2% del original, y que la divergencia KL respecto al BF16 es un 26% menor que la de una cuantizacion IQ3_XXS del mismo tamano. Incluye una capa de borrador integrada para decodificacion especulativa (`--spec-type draft-mtp`) que eleva la generacion a 24 tokens por segundo en un M5 Pro. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con atencion lineal y atencion completa (64 capas: 48 de atencion lineal y 16 de atencion completa, segun la descripcion grafica de la model card); capa de borrador integrada para decodificacion especulativa |
| Parametros totales | 27.320.697.856 |
| Parametros activos | no disponible |
| Longitud de contexto | 32.768 tokens en la configuracion recomendada de llama-server (16K con imagenes en GPU de 16 GB) |
| Tipos de cuantizacion | GGUF cuantizado de 12,2 GB (archivo `Sage-A1.5-27B-12.2G-DMix-IQ3_M.gguf`); proyector multimodal `mmproj-Sage-A1.5-27B-F16.gguf` de 0,9 GB |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura transformer hibrida de 64 capas que combina atencion lineal (48 capas) con atencion completa (16 capas), mas una capa de borrador integrada que permite decodificacion especulativa nativa. El modelo base esta construido sobre Qwen3.8-27B, segun indica el autor de la cuantizacion.

El proceso de cuantizacion parte de los pesos BF16 de Sage, cuantizados con llama.cpp y una matriz de importancia generada a partir de 240 conversaciones producidas por el propio modelo. El reparto de precision por matriz (layout) toma como punto de partida el mapa GSQ-RCO de ISTA-DASLab para Qwen3.8-27B, adaptado a las matrices de Sage y a este tamano con mediciones sobre prompts separados. No se dispone de informacion sobre los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, RLHF/DPO) en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional y razonamiento con modo de pensamiento configurable (`--reasoning-effort low` para respuestas mas breves).
- Llamada a herramientas y funciones (tool calling), con soporte para varias funciones o llamadas simultaneas.
- Planificacion y ejecucion de tareas de agente, con verificacion de resultados.
- Entrada de imagenes (pipeline image-text-to-text) mediante el proyector multimodal incluido.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Decodificacion especulativa integrada mediante capa de borrador (`--spec-type draft-mtp`).
- Compatible con endpoints y con el ecosistema llama.cpp.

## Casos de uso

- Agente de investigacion en local: el modelo planifica, invoca herramientas y comprueba resultados en una GPU de 16 GB, lo que permite desplegar flujos agenticos sin depender de APIs externas.
- Automatizacion de llamadas a funciones: con un 84,5% de exito en 400 tareas del Berkeley Function Calling Leaderboard, es adecuado para orquestar APIs internas en entornos con requisitos de privacidad.
- Analisis de documentos con imagenes: el proyector multimodal permite procesar capturas, diagramas o paginas escaneadas junto con texto en una ventana de 16K-32K tokens.
- Asistente de codigo en estacion de trabajo: la cuantizacion mantiene una divergencia KL baja en prompts de codigo (0,028 frente a 0,036 de IQ3_XXS), por lo que es util para generacion y revision de codigo en local.
- Razonamiento matematico y cientifico asistido: los valores de KL en matematicas (0,012) y ciencia (0,035) indican que la cuantizacion preserva el comportamiento del original en estas tareas.
- Despliegue en Mac con Apple Silicon: con 24 GB de memoria unificada y decodificacion especulativa alcanza 24 tokens por segundo en un M5 Pro, adecuado para prototipado y uso personal.
- Procesamiento de documentos largos: el autor midio la divergencia en 8 documentos largos (0,034 frente a 0,041), lo que respalda su uso en resumenes y preguntas sobre textos extensos.

## Benchmarks y rendimiento

Resultados de llamada a funciones en 400 tareas del Berkeley Function Calling Leaderboard (esfuerzo de pensamiento por defecto, temperatura 0, intervalos del 95% entre parentesis):

| Tareas resueltas | Original | Esta cuantizacion | Diferencia en puntos |
|---|---:|---:|---:|
| Varias funciones o llamadas a la vez, 200 | 84,5% | 84,5% | 0,0 (-5,0 a +5,0) |
| Llamadas unicas, 200 | 84,0% | 84,5% | +0,5 (-3,5 a +4,5) |
| Todas, 400 | 84,2% | 84,5% | +0,2 (-2,8 a +3,2) |

Divergencia KL respecto al modelo BF16 original (menor es mejor), en 104 prompts no usados durante la creacion del archivo:

| Conjunto | Esta cuantizacion | IQ3_XXS (bartowski), mismo tamano | Diferencia |
|---|---:|---:|---:|
| Prompts con herramientas | 0,010 | 0,014 | -27% |
| Codigo | 0,028 | 0,036 | -24% |
| Ciencia | 0,035 | 0,045 | -22% |
| Matematicas | 0,012 | 0,017 | -29% |
| Todos los 96 prompts | 0,023 | 0,030 | -24% |
| 8 documentos largos | 0,034 | 0,041 | -18% |

## Requisitos de hardware

- VRAM estimada (un slot con capa de borrador, buffers medidos en Mac): 12,2 GiB con contexto de 16K solo texto; 13,3 GiB con 16K e imagenes; 13,3 GiB con 32K solo texto; 14,4 GiB con 32K e imagenes. Hay que anadir margen para pantalla o driver NVIDIA, y unos 0,7 GB van a memoria normal.
- GPU recomendadas: GPU de 16 GB o superior; el autor la orienta a una tarjeta de 16 GB o a un Mac de 24 GB. No se especifican modelos concretos (A100, H100, RTX 4090) en la informacion disponible.
- Cabe en GPU de consumo: si, en tarjetas de 16 GB con contexto de 16K (con imagenes conviene usar 16K y `--no-mmproj-offload`).
- Opciones de despliegue: llama.cpp (version b13560 o posterior) con `llama-server`; el ejemplo del autor usa `-ngl 99 -np 1 -c 32768 --spec-type draft-mtp --temp 1.0 --top-p 0.95 --top-k 20 --min-p 0`. Para texto solo, anadir `--no-mmproj`.
- Rendimiento: 24 tokens por segundo en un M5 Pro con decodificacion especulativa; 14,5 tokens por segundo sin ella (1,7 veces mas rapido con la capa de borrador). No hay datos de latencia ni throughput en GPU NVIDIA.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sage-A1.5-27B-12.2GB-GGUF (esta ficha) | 27,3B | 16K-32K | 84,5% en 400 tareas BFCL; KL 0,023 en 96 prompts | Apache 2.0 | GGUF en Hugging Face |
| IQ3_XXS de bartowski (mismo tamano, 12,25 GB) | 27,3B | no disponible | KL 0,030 en 96 prompts; 0,041 en documentos largos | Apache 2.0 (derivada) | GGUF en Hugging Face |
| Sage-A1.5-27B original (BF16) | 27,3B | no disponible | 84,2% en 400 tareas BFCL; referencia de KL | Apache 2.0 | Pesos BF16 en Hugging Face |

## Limitaciones y advertencias

- La prueba de llamada a funciones cubre turnos unicos, no ejecuciones agenticas largas con muchos pasos.
- Las respuestas en la medicion de KL se cortan a 640 tokens, por lo que la fidelidad en generaciones mas largas no esta medida.
- La cuantizacion IQ3_M introduce perdida de precision respecto al BF16; la divergencia KL es baja pero no nula.
- Es una version comunitaria no revisada por InternScience; el autor lo indica explicitamente.
- No hay informacion sobre sesgos, idiomas soportados ni datos de entrenamiento del modelo base.
- Requiere llama.cpp b13560 o posterior para la decodificacion especulativa y la carga del proyector multimodal.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar el archivo NOTICE con las fuentes listadas por el autor.

## Enlaces

- Hugging Face: https://huggingface.co/Me-Daniel/Sage-A1.5-27B-12.2GB-GGUF
- Modelo base: https://huggingface.co/InternScience/Sage-A1.5-27B
- Paper GSQ (ISTA-DASLab): https://arxiv.org/abs/2604.18556
- Paper RCO (ISTA-DASLab): https://arxiv.org/abs/2605.00649
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Repositorio llama.cpp: no disponible en la informacion proporcionada
