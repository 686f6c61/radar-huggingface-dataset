# Harsha001/MiniMax-M3.1-Flash-StrixHalo-GGUF

## Resumen

MiniMax-M3.1-Flash-StrixHalo-GGUF es una cuantizacion podada de MiniMax-M3.1-Flash, un modelo de lenguaje de tipo Mixture-of-Experts (MoE) desarrollado por MiniMax. La ficha corresponde a una build comunitaria de Harsha001 pensada para ejecutarse en un unico equipo AMD Ryzen AI Max+ 395 (Strix Halo) con 128 GB de memoria unificada, un escenario donde las cuantizaciones dinamicas habituales de Unsloth (129 GB en UD-IQ1_M y 135 GB en UD-IQ2_XXS) no caben. Para resolverlo, el autor elimina los expertos enrutados menos utilizados de cada capa MoE sin recuantizar los tensores restantes: conserva 93 de 128 expertos por capa en la build recomendada (UD-IQ1_M-E93) y 89 de 128 en la alternativa UD-IQ2_XXS-E89.

El resultado son dos builds de aproximadamente 96,6 y 96,8 GB (tres ficheros GGUF cada una) que dejan margen para una ventana de contexto de 64K (unos 8 GB de cache KV) dentro de un presupuesto de unos 100 GiB de memoria de GPU. El modelo base tiene 313.211.018.421 parametros segun los metadatos del Hub y esta orientado a generacion de texto conversacional con modo de razonamiento. Es relevante ahora porque demuestra una via practica de llevar un MoE de gran tamano a hardware de consumo con memoria unificada, a costa de una perdida medible de perplejidad (61,96 frente a 52,02 del fichero sin podar).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con expertos enrutados; poda selectiva de expertos por capa |
| Parametros totales | 313.211.018.421 (metadatos del Hub, modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | 64K recomendado en la configuracion de ejemplo (unos 8 GB de cache KV); longitud nativa maxima no disponible |
| Tipos de cuantizacion | GGUF: UD-IQ1_M (93/128 expertos por capa) y UD-IQ2_XXS (89/128 expertos por capa); sin recuantizacion, tensores copiados byte a byte de Unsloth |
| Idiomas soportados | no disponible |
| Licencia | minimax-community (MiniMax Community License) |
| Formato de pesos | GGUF (3 ficheros por build, con imatrix) |

## Arquitectura y entrenamiento

El modelo base es un Mixture-of-Experts: cada capa contiene 128 expertos enrutados y un router que selecciona los mas adecuados por token. Esta build no entrena ni recuantiza nada: parte de los ficheros de unsloth/MiniMax-M3.1-Flash-GGUF y elimina los expertos menos usados junto con sus filas de router. La seleccion se hace por capa con la puntuacion REAP (peso del router multiplicado por el tamano de salida del experto, promediado sobre los tokens que alcanzan ese experto), medida sobre 98.304 tokens de texto y codigo mezclados. Como no hay copia en precision completa, las puntuaciones se midieron sobre el fichero UD-IQ2_XXS de Unsloth. La build de 93 expertos conserva el 88,1% del peso de enrutamiento y la de 89 expertos el 86,0%; las listas de expertos conservados estan en el directorio `keep/`.

No se dispone de datos sobre el entrenamiento del modelo base (numero de tokens, composicion del dataset, RLHF/DPO). Si se documenta que es un modelo de razonamiento ("thinking model") y que el proyector de vision y el modelo borrador de decodificacion especulativa del original no se incluyen ni se probaron en esta build. La cuantizacion de partida es dinamica de Unsloth con imatrix, y la poda se aplica sobre ella sin alterar los tensores supervivientes.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla de chat Jinja (`--jinja`).
- Razonamiento en modo "thinking": el autor advierte que hay que dar suficiente presupuesto de tokens de salida.
- Resolucion de problemas matematicos de varios pasos: 191/200 en las primeras 200 preguntas de GSM8K en ambas builds.
- Razonamiento sobre texto y codigo (perplejidad medida sobre Wikipedia en ingles y codigo fuente).
- Capacidad multilingue: no disponible.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explicitamente, aunque el modo de razonamiento y la ventana de 64K lo permiten.
- Vision: no incluida en esta build (proyector de vision excluido).
- Decodificacion especulativa: no incluida (modelo borrador excluido).

## Casos de uso

- Asistente de razonamiento local en un equipo Strix Halo: el modelo cabe en 128 GB de memoria unificada con contexto de 64K, lo que permite mantener conversaciones largas con historial extenso sin salir del equipo.
- Resolucion de problemas matematicos y de logica paso a paso: con 95,5% en GSM8K, es adecuado para tutoria o generacion de soluciones razonadas en entornos sin conexion.
- Analisis de codigo en repositorios medianos: la ventana de 64K permite cargar varios ficheros fuente y hacer preguntas sobre ellos, con la perplejidad medida sobre texto y codigo como referencia de calidad.
- Prototipado de agentes conversacionales: el soporte de plantilla de chat y el modo de razonamiento permiten construir flujos multi-paso en local antes de escalar a infraestructura mayor.
- Evaluacion de cuantizaciones y poda de MoE: el repositorio incluye listas de expertos conservados y resultados de perplejidad y GSM8K, util para investigadores que comparan estrategias de compresion.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse integramente en local con llama.cpp y Vulkan, los datos no salen del equipo.
- Servidor de inferencia interno con `llama-server`: la configuracion de ejemplo con `-ngl 99 -c 65536 --jinja` ofrece una API compatible con endpoints en una sola maquina.

## Benchmarks y rendimiento

| Build | Perplejidad (menor es mejor) | GSM8K (200 primeras) | Respuestas cortadas | Longitud media de respuesta | Velocidad de prompt pp512 (GB10) |
|---|---|---|---|---|---|
| UD-IQ1_M-E93 (recomendada) | 61,96 | 191/200 (95,5%) | 0 | 285 tokens | 218 t/s |
| UD-IQ2_XXS-E89 | 62,11 | 191/200 (95,5%) | 2 | 357 tokens | 315 t/s |
| Unsloth UD-IQ1_M sin podar (referencia) | 52,02 | no disponible | no disponible | no disponible | no disponible |

Notas metodologicas del autor: la perplejidad se calculo sobre 8 fragmentos de 2048 tokens de texto mixto de Wikipedia en ingles y codigo fuente, en CPU y con el mismo texto para todas las filas. GSM8K se evaluo con `llama-server`, plantilla de chat embebida, decodificacion greedy, hasta 6144 tokens de salida y 4 peticiones en paralelo. Las pruebas se ejecutaron en un NVIDIA DGX Spark (GB10, CUDA), no en Strix Halo. La velocidad de generacion tg128 fue de unos 12,6 t/s, pero con otros procesos de CPU en marcha, por lo que debe tomarse como cota inferior. No hay puntuacion de GSM8K del modelo sin podar con el mismo setup. Diferencias entre backends: CUDA y CPU coinciden en el token mas probable solo entre el 82% y el 83% de las veces (divergencia KL media de 0,20 a 0,26), porque el router del modelo podado tiene casi empates entre expertos.

## Requisitos de hardware

- VRAM/memoria unificada: unos 100 GiB disponibles para GPU; cada build ocupa unos 96,6-96,8 GB (90 GiB) y deja unos 8 GB para cache KV de 64K.
- GPU objetivo: AMD Ryzen AI Max+ 395 (Strix Halo) con 128 GB de memoria unificada. En Windows hay que configurar la mayor memoria de graficos posible en la BIOS o en AMD Software dejando RAM suficiente para el sistema; en Linux hay que subir el limite GTT.
- GPU probadas: NVIDIA DGX Spark (GB10, CUDA) para las pruebas de perplejidad y GSM8K; no se ha probado en Strix Halo.
- GPU de consumo: no cabe en RTX 4090 (24 GB) ni en tarjetas similares; requiere un equipo con memoria unificada de 128 GB o GPUs de datacenter con 100+ GB.
- Opciones de despliegue: llama.cpp con backend Vulkan compilado desde el fork ROCmFPX (`cmake -B build -DGGML_VULKAN=ON`), `llama-server` y `llama-bench`. No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: 218 t/s (pp512) con UD-IQ1_M-E93 y 315 t/s con UD-IQ2_XXS-E89 en GB10; generacion tg128 de unos 12,6 t/s como cota inferior. Se advierte que los kernels de expertos de 1 a 2 bits en Vulkan no estan optimizados y que la velocidad inicial sera baja.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniMax-M3.1-Flash-StrixHalo-GGUF (esta build) | 313.211.018.421 (base); 93/128 expertos por capa | 64K recomendado | Perplejidad 61,96; GSM8K 95,5% | minimax-community | Hugging Face, 3888 descargas |
| unsloth/MiniMax-M3.1-Flash-GGUF UD-IQ1_M | 313.211.018.421 (base); 128/128 expertos | no disponible | Perplejidad 52,02 | minimax-community | Hugging Face, 129,4 GB |
| unsloth/MiniMax-M3.1-Flash-GGUF UD-IQ2_XXS | 313.211.018.421 (base); 128/128 expertos | no disponible | no disponible | minimax-community | Hugging Face, 135 GB |
| MiniMaxAI/MiniMax-M3.1-Flash (original) | 313.211.018.421 | no disponible | no disponible | MiniMax Community License | Hugging Face |

La comparativa se limita al propio modelo base y sus cuantizaciones de Unsloth, que son las referencias directas citadas en la model card. No se dispone de datos de otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Es una release de prueba comunitaria: verificada en CPU y en NVIDIA GB10 con CUDA, pero no ejecutada todavia en Strix Halo.
- Perdida de calidad medible frente al fichero sin podar: perplejidad 61,96 frente a 52,02, como precio de caber en 128 GB.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; el modo de razonamiento puede requerir presupuestos de salida amplios (hasta 6144 tokens en las pruebas de GSM8K).
- Diferencias entre backends: CUDA, CPU y Vulkan pueden producir salidas distintas (coincidencia del token mas probable del 82-83% entre CUDA y CPU) porque el router podado tiene casi empates entre expertos.
- Solo texto: sin vision ni decodificacion especulativa; el proyector de vision y el modelo borrador del original no se incluyen.
- Licencia MiniMax Community License: el texto completo esta en `LICENSE`; no se dispone de detalles sobre restricciones de uso comercial en la informacion proporcionada.
- Los kernels de expertos de 1-2 bits en Vulkan no estan optimizados, lo que limita la velocidad inicial.
- Idiomas soportados no disponibles en los metadatos.
- El tamano del repositorio en Hugging Face (193,4 GB) suma ambas builds; solo se descarga una carpeta.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Harsha001/MiniMax-M3.1-Flash-StrixHalo-GGUF
- Modelo base: https://huggingface.co/MiniMaxAI/MiniMax-M3.1-Flash
- Cuantizaciones de referencia: https://huggingface.co/unsloth/MiniMax-M3.1-Flash-GGUF
- Fork ROCmFPX: https://github.com/HarshaVardhan3002/ROCmFPX
- Encuesta de proximas cuantizaciones: https://harshavardhan3002.github.io/ROCmFPX/
- Build relacionada para Strix Halo: https://huggingface.co/Harsha001/DeepSeek-V4.1-Flash-1214-Uncensored-1-DGX-StrixHalo-GGUF
