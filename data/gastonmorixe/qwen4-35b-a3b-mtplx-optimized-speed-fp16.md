# gastonmorixe/Qwen4-35B-A3B-MTPLX-Optimized-Speed-FP16

## Resumen
`gastonmorixe/Qwen4-35B-A3B-MTPLX-Optimized-Speed-FP16` es una copia cuantizada y empaquetada para Apple Silicon del modelo multimodal `Qwen/Qwen4-35B-A3B`, publicado por el usuario gastonmorixe el 6 de diciembre de 2026. Se distribuye en formato compatible con MTPLX, un servidor local de inferencia para chips M1/M2 que expone una API compatible con OpenAI, y aplica cuantizacion de la mayoria de pesos a 4 o 8 bits manteniendo el resto en FP16 en lugar del BF16 original.

El paquete incorpora la cabeza MTP (multi-token prediction) del modelo base junto con el modulo de vision, lo que permite decodificacion especulativa en local para tareas de texto e imagen. Su publicacion responde a la falta de variantes listas para ejecutar en Macs con poca memoria unificada, donde un empaquetado de 38 GB en disco con velocidad de decodificacion reportada entre 56 y 97 tokens por segundo hace viable el uso diario en un Mac Studio M1 Ultra de 64 GB.

Su relevancia actual es practica mas que arquitectonica: demuestra un flujo reproducible (MTPLX, `uv`, kernel Metal propio, ventana de decodificacion especulativa) para correr un MoE multimodal de la familia Qwen4 en hardware consumer de Apple, con metricas de prefill y decode publicadas por el autor. El recuento de parametros (indicado en el identificador como 35B totales y 3B activos) procede del nombre del repositorio y no esta verificado por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) derivada de Qwen4; tags `qwen4_moe`, `moe`, `mlx` |
| Parametros totales | No verificado (el identificador indica 35B) |
| Parametros activos | No verificado (el identificador indica 3B) |
| Longitud de contexto | No disponible (se reportan pruebas con prompts de hasta 384K tokens) |
| Tipos de cuantizacion | Mayoritariamente 4 y 8 bits; resto en FP16 (el original esta en BF16) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, libreria `mtplx`; empaquetado para Apple Silicon (MLX/Metal); 38.0 GB en disco |
| Modelo base | Qwen/Qwen4-35B-A3B (relacion: quantized) |
| Modalidad | Image-text-to-text (pipeline `image-text-to-text`) |
| Decodificacion especulativa | Si, cabeza MTP incluida (version de 7 de diciembre de 2026) |

## Arquitectura y entrenamiento
El paquete conserva la arquitectura del base `Qwen/Qwen4-35B-A3B`, un transformer de tipo Mixture-of-Experts con codificador visual para entrada conjunta de imagen y texto, y lo redistribuye con cuantizacion mixta: la mayor parte de las matrices de pesos se almacenan en 4 o 8 bits y los valores restantes en FP16. Ademas se incluye la cabeza de prediccion multi-token (MTP) de Qwen, una capa adicional pequena que propone los siguientes tokens y que el modelo principal verifica, lo que habilita decodificacion especulativa dentro del runtime MTPLX.

No se dispone de datos sobre el proceso de entrenamiento del base (tokens vistos, composicion del corpus, uso de RLHF o DPO) en la informacion proporcionada. El trabajo de este repositorio es de empaquetado e integracion de runtime, no de entrenamiento. La innovacion tecnica documentada es la optimizacion de inferencia: una cabeza MTP actualizada mas un kernel Metal para prefill de prompts largos (`native_extensions/qsa_kernels`), que segun el autor duplica la velocidad de lectura de prompt a 102K tokens (de 472 a 1.003 tokens por segundo) y mantiene el throughput en ventanas de 320K-384K tokens.

## Capacidades
- Generacion de texto conversacional multi-turno y razonamiento por pasos, con modo de pensamiento (etiquetas think) activable via configuracion del servidor.
- Comprension de imagen y texto (pipeline `image-text-to-text`), con el modulo de vision incluido en el paquete.
- Decodificacion especulativa con cabeza MTP integrada (`--depth 3` en la configuracion recomendada por el autor).
- Tratamiento de prompts muy largos: el autor reporta solicitudes reales con contextos de 0 a 384K tokens.
- Compatibilidad con la API de OpenAI: el servidor expone `http://127.0.0.1:8000/v1` con identificador de modelo `mtplx-qwen4-35b-a3b-optimized-speed-fp16`, lo que permite conectar clientes y frameworks ya existentes.
- Servidor web de chat local en `http://127.0.0.1:8000/`.
- No se documentan capacidades de tool calling, function calling ni agentes en la informacion disponible.

## Casos de uso
- Asistente de codigo local en Mac Studio: con 91-97 tokens por segundo de decodificacion en prompts cortos de programacion (12 prompts, 256 tokens, temperature 0, depth 3), el modelo sirve para ciclos interactivos de generacion y revision de codigo sin salida a la nube.
- Chat multimodal con capturas de pantalla: al incluir el codificador visual y soportar el pipeline image-text-to-text, permite explicar interfaces, extraer texto de capturas o interpretar diagramas desde el servidor local en `127.0.0.1:8000`.
- Analisis de documentos largos: los datos del autor muestran decodificacion de 64,2 tokens por segundo en contextos de 128K-256K y 56,7 tokens por segundo en 320K-384K, suficiente para resumir o extraer informacion de codebases o informes extensos en una sola ventana.
- Integracion en aplicaciones mediante API compatible con OpenAI: al exponer `/v1`, puede sustituir a un endpoint remoto en clientes tipo SDK de OpenAI, frameworks de chat o editores de texto, sin cambios de codigo en el cliente.
- Prototipado de investigacion sin datos sensibles fuera del equipo: al ejecutarse integramente en local sobre Apple Silicon, es adecuado para experimentos con datos confidenciales donde no se permite enviar prompts a terceros.
- Evaluacion de decodificacion especulativa en MoE multimodal: la inclusion de la cabeza MTP y de scripts de servidor y kernel permite medir variantes de depth, buffers MLX y perfil `sustained` para estudios de optimizacion de inferencia.
- Portabilidad de servidores OpenAI-compatibles a macOS: el flujo con `uv sync` y `mtplx serve --download` reduce el despliegue a un repositorio y un comando, util para equipos que quieren un nodo de inferencia local reproducible en Mac.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible para tareas de calidad (MMLU, HumanEval, GSM8K). El autor documenta solo metricas de velocidad, aunque la descripcion de su prueba de calidad queda cortada en el texto disponible.

Rendimiento de motor en Mac Studio M1 Ultra (48-core GPU, 64 GB):

| Escenario | Metrica | Valor |
|---|---|---|
| Prompts cortos de codigo (12 prompts, 256 tokens, temp 0, thinking off, depth 3) | Decode | 91-97 tokens/s |
| Contexto 0-16K | Decode (mediana) | 84,2 tokens/s (233 peticiones) |
| Contexto 32K-64K | Decode (mediana) | 73,5 tokens/s (201 peticiones) |
| Contexto 128K-256K | Decode (mediana) | 64,2 tokens/s (269 peticiones) |
| Contexto 320K-384K | Decode (mediana) | 56,7 tokens/s (38 peticiones) |
| Prefill a 102K tokens | Con kernel QSA | 1.003 tokens/s (antes 472) |
| Prefill a 266K tokens | Con kernel QSA | 868 tokens/s |
| 12 prompts cortos con thinking on, buffers MLX grandes | Decode | 88,2 frente a 82,1 tokens/s |
| 12 prompts cortos con thinking off, buffers MLX grandes | Decode | 90,7 frente a 92,4 tokens/s |

Comparativa frente a `Youssofal/Qwen4-35B-A3B-MTPLX-Optimized-Speed-FP16` (MTPLX 3.1.0, 15 de diciembre de 2026):

| Modo | Otro paquete | Este paquete | Cambio |
|---|---:|---:|---:|
| Cabeza MTP, depth 3 | 59,1 tokens/s | 86,0 tokens/s | +45,5% (IC 95%: +34,5% a +57,4%) |
| DFlash2 (modelo borrador externo, no incluido) | 79,1 tokens/s | 95,0 tokens/s | +20,1% (IC 95%: +17,2% a +23,1%) |

El propio autor senala que esta ultima comparativa es preliminar: se detuvo tras 12 de 30 ejecuciones previstas (2 rondas emparejadas, frente a la regla de 6 que aplican).

## Requisitos de hardware
- Memoria unificada: el paquete ocupa 38,0 GB en disco y se probo unicamente en un Mac Studio (Mac13,2) con chip Apple M1 Ultra de 20 nucleos de CPU (16 de rendimiento, 4 de eficiencia), GPU de 48 nucleos y 64 GB de memoria. El autor indica que no se probaron otros Macs ni configuraciones de memoria menores.
- GPU dedicadas (NVIDIA/AMD): no soportadas por el runtime `mtplx`, orientado a Apple Silicon y MLX; no hay estimacion de VRAM para A100, H100 ni RTX 4090.
- Nivel de gama: exclusivamente Apple Silicon, con los tags `apple-silicon`, `m1`, `m2`, `macos`. No cabe en GPUs consumer de NVIDIA ni AMD con este formato de pesos.
- Software de despliegue: MTPLX (repositorio `youssofal/MTPLX`, con fork `gastonmorixe/MTPLX` rama `qwen4`), gestionado con `uv`; requiere Xcode command line tools y CMake, y el Xcode completo mas CMake 3.27 o superior para compilar el kernel Metal opcional. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Rendimiento esperado: 91-97 tokens/s de decodificacion en prompts cortos de codigo y 56,7-84,2 tokens/s segun longitud de contexto; prefill de 868-1.003 tokens/s con el kernel QSA en ventanas de 102K-266K tokens. Todos los valores corresponden a un unico equipo (M1 Ultra, 64 GB).
- Uso de memoria adicional: activar los buffers MLX grandes (`MLX_MAX_OPS_PER_BUFFER=400`, `MLX_MAX_MB_PER_BUFFER=400`) consume entre 4 y 7 GiB mas al leer un prompt de 135K tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gastonmorixe/Qwen4-35B-A3B-MTPLX-Optimized-Speed-FP16 | 35B/3B segun identificador (no verificado) | No disponible (pruebas hasta 384K) | 86,0 tokens/s con MTP depth 3 en MTPLX 3.1.0 | Apache 2.0 | Hugging Face, runtime MTPLX (Apple Silicon) |
| Youssofal/Qwen4-35B-A3B-MTPLX-Optimized-Speed-FP16 | Mismo base | No disponible | 59,1 tokens/s con MTP depth 3 | Apache 2.0 | Hugging Face, runtime MTPLX |
| Qwen/Qwen4-35B-A3B (base) | 35B/3B segun identificador (no verificado) | No disponible | No disponible; pesos en BF16 no optimizados para Apple Silicon | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks de calidad ni de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias
- Empaquetado validado en un unico equipo: Mac Studio con M1 Ultra y 64 GB. El autor advierte explicitamente que otros Macs y configuraciones de memoria menores no han sido probados; no se recomienda asumir rendimiento en M1/M2 base o con menos de 64 GB.
- Recuento de parametros no verificado: la informacion de Hugging Face indica que el recuento de parametros no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir de el.
- Metricas de velocidad no controladas: la tabla de decode por rango de contexto proviene de peticiones reales de uso diario con compilaciones previas del fork, no de una prueba controlada.
- Comparativa preliminar: el resultado de +45,5% frente a otro paquete se obtuvo con 12 de 30 ejecuciones previstas y 2 rondas emparejadas frente a la regla de 6, por lo que debe tratarse como un dato temprano.
- Modo de pensamiento: requiere limite de tokens de salida de 2.000 o mas; con limites bajos la respuesta puede truncarse antes de terminar.
- Instalacion fragil del kernel opcional: el build del kernel Metal debe repetirse tras cada `uv sync` o actualizacion de MTPLX, y debe mantenerse la bandera `--no-sync` para evitar que `uv` revierta los paquetes.
- Sin licencia restrictiva: Apache 2.0 permite uso comercial, pero el modelo base, el fork de MTPLX y las dependencias (Xcode, Python, CMake) tienen sus propias condiciones.
- Sesgos y alucinaciones: no hay informacion sobre evaluaciones de sesgo, tasas de alucinacion ni evaluaciones de seguridad en la informacion proporcionada.
- Idiomas soportados no documentados; no hay garantia de calidad multilingue en el empaquetado.
- Incompatibilidad con stacks de servidor habituales: no se documenta funcionamiento en vLLM, llama.cpp, Ollama o TGI, lo que limita el despliegue a macOS/Apple Silicon.
- Perdida de calidad por cuantizacion: la mayoria de pesos esta en 4 u 8 bits, lo que puede degradar la calidad frente al base en BF16; no se presentan mediciones de calidad completas en la informacion disponible.

## Enlaces
- Hugging Face: https://huggingface.co/gastonmorixe/Qwen4-35B-A3B-MTPLX-Optimized-Speed-FP16
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Paquete comparable: https://huggingface.co/Youssofal/Qwen4-35B-A3B-MTPLX-Optimized-Speed-FP16
- Fork de MTPLX (rama `qwen4`): https://github.com/gastonmorixe/MTPLX
- MTPLX original: https://github.com/youssofal/MTPLX
- Guia de servicio para Qwen4-35B-A3B: https://github.com/gastonmorixe/MTPLX/blob/qwen4/docs/qwen4-35b-a3b-serving.md
- Documentacion de uv: https://docs.astral.sh/uv/
