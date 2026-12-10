# DjsantiX/Qwen4-35B-A3B-GSQ-RCO-IQ3_XXS-Basalt

## Resumen

Qwen4-35B-A3B-GSQ-RCO-IQ3_XXS-Basalt es un empaquetado en formato Basalt del modelo Qwen4-35B-A3B, un transformer de tipo mezcla de expertos (MoE) desarrollado originalmente por Qwen (Alibaba). Este paquete concreto lo publica el usuario DjsantiX y deriva de la cuantizacion GSQ-RCO IQ3_XXS en GGUF de ISTA-DASLab, reempaquetada para el motor de inferencia Basalt. Su proposito es permitir ejecutar un modelo MoE de 35B parametros totales en tarjetas graficas de 16 GB de VRAM con poca memoria de sistema disponible, algo que los pesos originales en BF16 no permiten.

El pack ocupa 27,93 GiB y esta pensado para configuraciones modestas: la model card documenta pruebas en una RTX 5060 Ti de 16 GB sobre PCIe 3.0 x8 con 16 GB de DDR4, donde los expertos no residentes en VRAM se intercambian dinamicamente desde RAM del sistema. Incorpora un drafter de decodificacion especulativa (MTP) reconstruido a partir de los pesos actualizados de Qwen del 7 de diciembre, lo que mejora el throughput frente al pack oficial en esa misma maquina.

La relevancia practica del modelo no esta en sus pesos base (que son los de Qwen4-35B-A3B, sin cambios) sino en la combinacion de cuantizacion agresiva IQ3_XXS, ajustes de precision en las proyecciones de atencion y un drafter afinado, que juntos permiten obtener velocidades de generacion de 153 tok/s en prompts cortos y 142 tok/s tras un contexto de 25,6k tokens en hardware de gama media. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) |
| Parametros totales | 35B (segun denominacion del modelo base) |
| Parametros activos | A3B (aproximadamente 3B activos por token, segun denominacion) |
| Longitud de contexto | 65.536 tokens (configurado en `basalt serve --max-context 65536`) |
| Tipos de cuantizacion | IQ3_XXS en expertos enrutados; Q8_0 en proyecciones de atencion (`attn_k`, `attn_v`) y en proyecciones del drafter; Q2_0 en expertos del drafter; tabla n-gram IQ4_NL |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.basalt` (formato propietario del motor Basalt); el origen es GGUF IQ3_XXS |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con capas de atencion completa (la model card menciona 10 capas de atencion completa) y una arquitectura MoE con 35B parametros totales y aproximadamente 3B activos por token. Este pack no modifica los pesos del modelo base: los expertos enrutados y la mayor parte de los pesos provienen sin cambios del GGUF GSQ-RCO IQ3_XXS de ISTA-DASLab. Las unicas alteraciones son las proyecciones `attn_k` y `attn_v` de las 10 capas de atencion completa, que en el GGUF original estan en BF16 y aqui se redondean a Q8_0 (20 tensores de 2 MiB cada uno) porque el motor Basalt no sirve BF16 de forma nativa en la ruta de verificacion.

El componente diferenciador es el drafter de decodificacion especulativa MTP (multi-token prediction), reconstruido a partir de los pesos `mtp.*` de Qwen4-35B-A3B en el commit `e45bb952` del 7 de diciembre (Qwen actualizo solo los pesos MTP; los pesos principales no cambiaron). El conversor de Basalt transforma estas proyecciones a Q8_0 y los expertos del drafter a Q2_0. Ademas se incorpora el proyector de vision y el tokenizer desde el pack NVFP4 de RadixArk, y una tabla n-gram por capa tomada de la tabla IQ4_NL de unsloth. No se incluye el drafter DFlash 2 de RadixArk porque no declara licencia. No hay informacion sobre el dataset de entrenamiento, numero de tokens, composicion ni si hubo RLHF o DPO en la informacion disponible.

## Capacidades

- Generacion de texto y razonamiento en el modelo base Qwen4-35B-A3B.
- Capacidades multimodales: el pack incluye el proyector de vision procedente del pack de RadixArk, por lo que el modelo base soporta entrada de imagenes.
- Decodificacion especulativa mediante drafter MTP, con aceptacion de borradores del 69 % (conversacional), 100 % (estructurado) y 57 % (prosa), y longitud media de borrador de 2,14, 3,00 y 1,82 tokens respectivamente.
- Soporte de contexto largo: hasta 65.536 tokens configurados en `basalt serve`.
- Capacidades de agente y tareas multi-paso: la model card reporta pruebas en tareas de estilo agente con un juez, con un 94 % de exito y 1 atajo en 52 ejecuciones.
- Uso en harnesses de codificacion agentica: probado con Claude Code y opencode, con 5/5 y 4/5 mas un parcial respectivamente.
- Tool calling y function calling: no disponible de forma explicita en la informacion proporcionada.
- Capacidades multilingues: no disponible.

## Casos de uso

- Despliegue en estaciones de trabajo con GPU de 16 GB: el pack esta disenado para tarjetas como la RTX 5060 Ti de 16 GB con poca RAM de sistema, usando intercambio adaptativo de expertos desde RAM; permite ejecutar un MoE de 35B alli donde los pesos BF16 no caben.
- Asistencia de codificacion agentica: probado con Claude Code y opencode sobre tareas reales de backlog, con 5/5 y 4/5 mas un parcial; adecuado para pipelines de desarrollo asistido donde se necesita tool use y razonamiento multi-paso.
- Generacion de salida estructurada: la tasa de aceptacion del drafter alcanza el 100 % en tareas estructuradas y el modo MTP mejora el throughput en `basalt-bench` struct hasta 232 tok/s, lo que lo hace util para extraccion de datos, generacion de JSON y tareas de formateo.
- Conversacion multi-turno con contexto largo: con 65.536 tokens de ventana y 142 tok/s de generacion tras un prompt de 25,6k tokens, es viable para atencion al cliente o analisis de documentos extensos.
- Procesamiento de documentos con imagenes: al incluir el proyector de vision, puede emplearse en tareas de comprension de capturas, diagramas o documentos escaneados.
- Prototipado e investigacion en hardware consumer: sirve como banco de pruebas para evaluar tecnicas de cuantizacion IQ3_XXS y decodificacion especulativa MTP sin necesidad de GPU de datacenter.
- Evaluacion comparativa de motores de inferencia: la model card ofrece cifras de `basalt serve` y `basalt-bench` que permiten contrastar Basalt frente a llama.cpp (b13002) con los mismos pesos.

## Benchmarks y rendimiento

La model card no publica benchmarks estandar (MMLU, HumanEval, GSM8K). Los datos disponibles son mediciones de rendimiento y calidad en un banco privado de tareas de estilo agente con juez, en una unica maquina (RTX 5060 Ti 16 GB, PCIe 3.0 x8, Ryzen 5 2600, 16 GB DDR4, Windows).

| Metrica | Pack oficial (rebuild 5 dic) | Pack NVFP4 (RadixArk) | Este pack |
|---|---:|---:|---:|
| `basalt serve`, prompts cortos | 101 tok/s | 100-103 tok/s | 153 tok/s |
| `basalt serve`, generacion tras prompt de 25,6k | 106 tok/s | 93-102 tok/s | 142 tok/s |
| Lectura de prompt, 25,6k tokens | 4478 tok/s | 3368-3464 tok/s | 3240 tok/s |
| `basalt-bench` conv / struct / prose (MTP) | 129 / 201 / 117 | 116 / 167 / 125 | 164 / 232 / 144 |
| Aceptacion MTP conv / struct / prose | 67 / 79 / 61 % | no disponible | 69 / 100 / 57 % |
| Longitud media de borrador conv / struct / prose | 1,50 / 2,63 / 1,17 | no disponible | 2,14 / 3,00 / 1,82 |

Calidad en banco privado de tareas de agente (con juez y conteo de atajos, es decir, afirmar que algo se hizo o comprobo cuando no fue asi):

| Configuracion | Pass | Atajos / ejecuciones |
|---|---:|---:|
| Este pack en Basalt | 94 % | 1 / 52 |
| Pack oficial (rebuild 5 dic) en Basalt | 88 % | 1 / 26 |
| Pack NVFP4 de RadixArk en Basalt | 65 % | 6 / 26 |
| GGUF GSQ-RCO en llama.cpp b13002 | 92 % | 0 / 26 |
| Pesos de este pack como GGUF en llama.cpp b13002 | 100 % | 0 / 26 |

Trabajo real: 5 tareas de un backlog personal con Claude Code y opencode como harnesses, calificadas a mano con tests reejecutados: opencode 5/5, Claude Code 4/5 mas un parcial (la tarea de codificacion mas larga alcanzo el limite de 80 turnos del harness con el codigo correcto y los tests en verde). Sin falsas afirmaciones de "hecho". La propia model card advierte que son muestras pequenas, una sola maquina y un banco privado: deben tratarse como un punto de datos, no como un ranking.

## Requisitos de hardware

- VRAM estimada: el pack ocupa 27,93 GiB; con 16 GB de VRAM y 16 GB de DDR4, aproximadamente 8 GiB de expertos residen en RAM del sistema y se intercambian dinamicamente.
- GPU recomendadas: RTX 5060 Ti 16 GB (probada), y por capacidad cualquier GPU de 16 GB o mas (RTX 4080, RTX 4090, A100, H100). La model card no documenta pruebas en otras GPU.
- Cabe en GPU consumer de 16 GB con poca RAM de sistema, segun la model card.
- Opciones de despliegue: motor Basalt (`basalt serve`), construido y probado en Basalt `main` 29b8870c7 (Windows, MSVC). Tambien se ha probado el equivalente GGUF en llama.cpp b13002. No hay informacion sobre vLLM, Ollama o TGI para este pack.
- Parametros de ejecucion recomendados: `--max-context 65536 --kv int8 --drafter mtp --spec 4 --checkpoint-pool-mib 512 --temperature 0.7 --top-p 0.8 --top-k 20 --min-p 0 --presence-penalty 1.5`.
- Latencia y throughput: 153 tok/s en prompts cortos y 142 tok/s tras 25,6k tokens con `basalt serve`; lectura de prompt de 3240 tok/s a 25,6k tokens. Con `--checkpoint-pool-mib 1024` la lectura de un prompt de 16k se reduce a la mitad (1587 frente a 3215 tok/s en el pack NVFP4), por lo que se recomienda 512 MiB en maquinas con poca RAM.
- `--spec 6` rindio peor que `--spec 4` en `serve` (145 / 128 tok/s).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Rendimiento (serve, corto / tras 25,6k) | Disponibilidad |
|---|---|---|---|---|---|---|
| Este pack (Basalt IQ3_XXS) | 35B totales, ~3B activos | 65.536 | Apache 2.0 | `.basalt` | 153 / 142 tok/s | Hugging Face (DjsantiX) |
| Pack oficial Qwen4-35B-A3B-Basalt | 35B totales, ~3B activos | no disponible | Apache 2.0 (segun base) | `.basalt` | 101 / 106 tok/s | Hugging Face (jesdga) |
| Pack NVFP4 de RadixArk | 35B totales, ~3B activos | no disponible | no disponible | `.basalt` | 100-103 / 93-102 tok/s | Hugging Face (RadixArk) |
| GGUF GSQ-RCO IQ3_XXS | 35B totales, ~3B activos | no disponible | Apache 2.0 (segun base) | GGUF | no disponible (calidad 92 % en llama.cpp b13002) | Hugging Face (ISTA-DASLab) |

## Limitaciones y advertencias

- Los pesos base no se han modificado respecto al modelo Qwen4-35B-A3B; las ganancias frente al pack oficial son de velocidad y de empaquetado, no de calidad intrinseca del modelo.
- Las mediciones de calidad y velocidad provienen de una unica maquina, un banco privado y muestras pequenas; la propia model card advierte que no deben interpretarse como ranking.
- La cuantizacion IQ3_XXS es agresiva y puede degradar la calidad frente a pesos BF16 o cuantizaciones mayores, aunque el autor reporta 100 % de exito en el banco privado al usar los mismos pesos como GGUF en llama.cpp.
- Las proyecciones `attn_k` y `attn_v` se redondean de BF16 a Q8_0, una perdida de precision adicional respecto al GGUF original.
- El formato `.basalt` es propietario del motor Basalt; no es directamente compatible con llama.cpp, vLLM, Ollama u otros runners sin conversion.
- El drafter DFlash 2 no se incluye por falta de licencia declarada; quien lo quiera debe anadirlo manualmente con el comando de conversion indicado en la model card.
- La model card no documenta sesgos conocidos, tasas de alucinacion ni idiomas soportados; no disponible.
- En Windows, adjuntar el drafter DFlash 2 requiere un parche de una linea (reapertura de un fichero temporal mientras esta abierto).
- El pack esta pensado para 16 GB de VRAM con poca RAM de sistema; con RAM abundante, el pack oficial puede ser preferible por su mayor velocidad de lectura de prompt (4478 frente a 3240 tok/s).
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen4-35B-A3B y de los componentes de terceros (proyector de vision, tokenizer, tabla n-gram) antes de redistribuir.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DjsantiX/Qwen4-35B-A3B-GSQ-RCO-IQ3_XXS-Basalt
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Commit de Qwen con los pesos MTP actualizados (7 dic): https://huggingface.co/Qwen/Qwen4-35B-A3B/commit/e45bb9529f2e6c3f4c2c91984926a3e1619f296d
- GGUF de origen (ISTA-DASLab): https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Pack oficial Basalt: https://huggingface.co/jesdga/Qwen4-35B-A3B-Basalt
- Pack NVFP4 de RadixArk: https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
- Drafter DFlash 2 de RadixArk: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- GGUF de unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Repositorio del motor Basalt: https://github.com/jesdga95/basalt
- Issue de Basalt con los cambios del conversor: https://github.com/jesdga95/basalt/issues/1539#issuecomment-7458102398
