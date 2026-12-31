# AXERA-TECH/SmolLM3-3B-AX650-llama.cpp

## Resumen

SmolLM3-3B-AX650-llama.cpp es una distribucion cuantizada en formato GGUF del modelo SmolLM3-3B de HuggingFaceTB, preparada por AXERA-TECH para ejecutarse de forma integra en la NPU de los SoC AX650 y AX650N mediante el backend ggml-axera de llama.cpp. No es un modelo nuevo: reempaqueta los pesos del modelo base (3.075.098.624 parametros) en dos niveles de cuantizacion (Q4_1 calibrado con AWQ+imatrix y Q8_0) junto con binarios ARM64 de llama.cpp y scripts de arranque y benchmark.

Su relevancia esta en demostrar inferencia 100 % en NPU, sin caidas a CPU, de un transformer denso de 3B con ventanas de contexto de hasta 8K-23.8K tokens en placas con solo 4 GiB de CMM. Sobre AX650N con la variante Q4_1 (1.90 GiB) se miden 571.9 tok/s en prefill (pp512) y 9.74 tok/s en generacion (tg128), con un delta de memoria CMM de 2.716 MiB a contexto 8192.

La licencia es Apache-2.0, heredada del modelo base, y los idiomas declarados son ingles, chino y multilingue. El repositorio ocupa 5.4 GB e incluye ambas variantes de pesos, el ejecutable de seis binarios (build 38fc17d0e) y la documentacion de despliegue en placa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso de 36 capas con atencion NoPE (segun model card) |
| Parametros totales | 3.075.098.624 (aproximadamente 3B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | Hasta 8192 en configuracion recomendada; ~23.8K con Q4_1 en 4 GiB CMM y ~36K con Q8_0 en 6 GiB CMM |
| Tipos de cuantizacion | Q4_1 (group-128, calibrado AWQ+imatrix) y Q8_0 |
| Idiomas soportados | Ingles, chino, multilingue |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base SmolLM3-3B es un transformer denso de 36 capas con atencion sin embeddings posicionales (NoPE), segun indica la model card. Esta distribucion no aporta datos de entrenamiento propios: los pesos proceden del modelo base de HuggingFaceTB y solo se recuantizan y empaquetan para el backend ggml-axera. No se documenta en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

La innovacion tecnica de esta version es de despliegue: la variante Q4_1 se calibra con AWQ mas imatrix y alcanza, frente a Q8_0 como referencia, un Top-1 del 86.42 % y una divergencia KL de 0.0910. El backend ggml-axera ejecuta el grafo completo sobre la NPU del AX650/AX650N, incluido el prefill y la decodificacion, sin intervencion de la CPU.

## Capacidades

- Generacion de texto conversacional y continuacion de prompts.
- Soporte multilingue con ingles, chino y otros idiomas cubiertos por el modelo base.
- Inferencia en placa embebida con NPU dedicada y sin retorno a CPU.
- Servidor compatible con la API de OpenAI mediante llama-server (puerto configurable, por defecto 8080).
- Modo de linea de comandos con conversacion multiturno y completado de una sola vez.
- Soporte de contexto largo: hasta 8192 tokens recomendados y mas de 23K con Q4_1 si la memoria CMM lo permite.
- No se documentan capacidades de vision, audio, tool calling ni modo de razonamiento en la informacion disponible.

## Casos de uso

- Asistente conversacional en borde (edge): llama-server expone una API compatible con OpenAI en la propia placa AX650, lo que permite integrar un chat multiturno en dispositivos sin GPU ni conexion a la nube, con hasta 8192 tokens de contexto.
- Clasificacion y resumen de documentos cortos en kioscos o terminales industriales: el prefill de 571.9 tok/s con Q4_1 hace viable procesar prompts de 512 a 2048 tokens en menos de dos segundos por peticion.
- Automatizacion de atencion al cliente en entornos con requisitos de privacidad: al ejecutarse 100 % en NPU local, los datos no salen del dispositivo; la ventana de 8192 tokens cubre conversaciones de varios turnos.
- Generacion asistida de codigo y texto tecnico en herramientas internas de bajo consumo: el servidor compatible con OpenAI permite sustituir llamadas a la nube por inferencia local en un portatil o placa ARM64.
- Prototipado de pipelines RAG en dispositivos embebidos: el modelo serviria como generador final tras un recuperador local, con contexto de 8K suficiente para varios fragmentos.
- Evaluacion y benchmark de aceleradores NPU: el repositorio incluye bench.sh y llama-bench, de modo que sirve como referencia reproducible de rendimiento (pp512, pp2048, pp4096, tg128) en AX650/AX650N.
- Despliegue de bajo consumo en camaras o robots: 2.716 MiB de CMM a contexto 8192 deja margen en placas de 4 GiB, permitiendo co-ejecutar otros servicios en el sistema.

## Benchmarks y rendimiento

Mediciones del autor sobre AX650N con llama-bench -ngl 99 -fa 1 -b 512 -ub 512, un solo usuario y ejecucion 100 % en NPU:

| Variante | Tamano | pp512 | pp2048 | pp4096 | tg128 | tg64 @ d4096 | tg64 @ d7680 |
|---|---:|---:|---:|---:|---:|---:|---:|
| SmolLM3-3B-g128-Q4_1 | 1.90 GiB | 571.9 tok/s | 456.0 tok/s | 335.6 tok/s | 9.74 tok/s | 8.31 tok/s | 7.64 tok/s |
| SmolLM3-Q8_0 | 3.05 GiB | 323.5 tok/s | 348.4 tok/s | 283.0 tok/s | 6.07 tok/s | 5.59 tok/s | no disponible |

Calidad relativa de la cuantizacion Q4_1 frente a Q8_0: Top-1 del 86.42 % y KLD de 0.0910. No se publican resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de capacidad del modelo en la informacion disponible.

## Requisitos de hardware

- Plataforma objetivo: SoC AXERA AX650 o AX650N (ARM64) con backend ggml-axera.
- Q4_1 con contexto 8192: delta de CMM de 2.716,0 MiB y VmHWM de 510,2 MiB; cabe en 4 GiB CMM + 2 GiB de memoria de sistema, con mas de 1,1 GiB de margen y potencial de hasta ~23,8K de contexto.
- Q8_0 con contexto 4096: delta de CMM de 3.505,5 MiB; recomendado para placas de 4 GiB CMM (margen de ~314 MiB).
- Q8_0 con contexto 8192: delta de CMM de 3.803,1 MiB; requiere placa con 6 GiB CMM (hasta ~36K de contexto).
- Almacenamiento: aproximadamente 2,0 GiB para Q4_1 mas binarios; 5,1 GiB para el repositorio completo con ambas variantes.
- Similares GTX/RTX, A100 u H100 no aplican a esta distribucion: los binarios incluidos son exclusivamente para la NPU AX650/AX650N y no se documenta ejecucion en CUDA.
- Opciones de despliegue: llama-server, llama-cli, llama-completion, llama-mtmd-cli, llama-bench y llama-perplexity (binarios ARM64 del build 38fc17d0e); scripts run.sh y bench.sh para arranque y medicion.
- Latencia y throughput: ver tabla de benchmarks (maximo 571.9 tok/s de prefill y 9.74 tok/s de generacion con Q4_1 en 4 GiB CMM).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---:|---|---|---|
| AXERA-TECH/SmolLM3-3B-AX650-llama.cpp | 3,075 B | 8K recomendado (~23,8K con Q4_1 en 4 GiB CMM) | pp512 571,9 tok/s / tg128 9,74 tok/s en AX650N | Apache-2.0 | Hugging Face, repo de 5,4 GB |
| HuggingFaceTB/SmolLM3-3B (modelo base) | 3,075 B | No disponible en esta informacion | No disponible en esta informacion | Apache-2.0 | Hugging Face |
| Otras cuantizaciones GGUF del mismo base | 3B | Dependiente del motor | No disponible | Apache-2.0 | Inferencia en CPU/GPU con llama.cpp |

No se han encontrado en la informacion proporcionada benchmarks comparativos con modelos de terceros del mismo tamano (por ejemplo, Qwen o Llama de ~3B); los unicos datos numericos disponibles son las mediciones propias del autor en AX650N.

## Limitaciones y advertencias

- Los pesos estan pensados para el SoC AX650/AX650N: los binarios son ARM64 y dependen de la libreria del sistema /soc/lib, por lo que no son directamente portables a CUDA ni a otras NPU.
- La cuantizacion Q4_1 introduce perdida frente a Q8_0 (Top-1 del 86,42 % y KLD de 0,0910), lo que puede degradar tareas de razonamiento o generacion de codigo.
- La decodificacion es lenta en terminos absolutos (9,74 tok/s con Q4_1 y 6,07 tok/s con Q8_0), adecuada para voz o chat pero no para generacion masiva en tiempo real.
- El contexto efectivo depende de la CMM disponible; superar los 8192 tokens en placas de 4 GiB exige vigilar el consumo de memoria.
- La model card no documenta sesgos, tasas de alucinacion ni evaluaciones de seguridad del modelo base.
- El soporte de tool calling, agentes y razonamiento multiturno avanzado no esta confirmado en la informacion disponible.
- La licencia Apache-2.0 permite uso comercial, pero debe conservarse el aviso de licencia y atribucion al modelo base.
- El repositorio no presenta descargas ni likes en el momento de la consulta, por lo que no hay evidencia de uso en produccion por terceros.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AXERA-TECH/SmolLM3-3B-AX650-llama.cpp
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM3-3B
