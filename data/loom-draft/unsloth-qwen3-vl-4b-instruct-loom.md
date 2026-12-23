# loom-draft/unsloth-Qwen3-VL-4B-Instruct-loom

## Resumen

Paquete Loom (programas `.loom` y una tarjeta `model.json`) generado a partir del checkpoint GGUF sin modificar `unsloth/Qwen3-VL-4B-Instruct-GGUF` (concretamente `Qwen3-VL-4B-Instruct-UD-Q4_K_XL.gguf`), orientado a GPUs AMD: Ryzen AI Max+ 395 "Strix Halo" (gfx1151) y Radeon gfx1201 de 16 GB (RX 9070 XT, RX 9070). Lo publica el usuario `loom-draft` y se ha generado con la herramienta `loom-port`, sin intervención de un LLM en el proceso.

El modelo subyacente es Qwen3-VL-4B-Instruct, un modelo multimodal de tipo image-text-to-text (visión y lenguaje) de 4B parámetros en su variante instruct, empaquetado en cuantización UD-Q4_K_XL. El interés de esta ficha no está en un modelo nuevo, sino en un artefacto de despliegue: permite ejecutar ese GGUF con el runtime Loom sobre hardware AMD concreto, con comandos de arranque predefinidos y mediciones de rendimiento frente a llama.cpp ROCm.

Es relevante ahora porque el ecosistema de inferencia en GPUs AMD está fragmentado y este paquete documenta una alternativa (Loom/hrx-loom) con presets ajustados por dispositivo, además de advertir explícitamente de que se trata de un runtime en borrador que las versiones publicadas de hrx-loom 0.3.0 y Lemonade todavía no pueden servir.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base multimodal image-text-to-text; arquitectura interna no detallada en la informacion disponible) |
| Parametros totales | 4B (segun el nombre del modelo base: Qwen3-VL-4B-Instruct) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens nativos; con el preset de 16 GB en gfx1201 se sirven hasta 76.800 tokens por peticion |
| Tipos de cuantizacion | UD-Q4_K_XL (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF empaquetado como programas `.loom` + `model.json` |

## Arquitectura y entrenamiento

No se dispone de detalles de arquitectura ni de entrenamiento en la informacion proporcionada: la model card describe únicamente el empaquetado y el despliegue, no la red neuronal. El modelo base es Qwen3-VL-4B-Instruct, de la familia Qwen3-VL, con capacidad multimodal (entrada de imagen y texto, salida de texto) y una ventana de contexto nativa de 262.144 tokens.

Lo específico de este artefacto es el empaquetado: `loom-port` (commit `85a695125d`) genera programas `.loom` a partir del GGUF `Qwen3-VL-4B-Instruct-UD-Q4_K_XL.gguf`, compilados contra ROCm/hrx-system (`cffb8e5e85`) con backports de runtime. Se ofrecen dos presets de ejecución: `chat` para Strix Halo (gfx1151) y `chat-16gb` para gfx1201 con 16 GB, este último con presupuesto de memoria de 15.000.000.000 bytes, slabs de estado de 4 MiB y de pesos de 64 MiB. El arranque usa espera activa de finalizaciones de GPU (`completion_spin_ns=4294967295`) y, en Strix Halo, `--pool_backing=fixed` para comprometer el pool de memoria por adelantado.

## Capacidades

- Generación de texto y respuesta a instrucciones (variante Instruct del modelo base).
- Entrada multimodal de imagen y texto (pipeline `image-text-to-text`), es decir, descripción y razonamiento sobre imágenes.
- Ventana de contexto nativa de 262.144 tokens, reducida a 76.800 tokens por petición en el preset de 16 GB para gfx1201.
- Servidor compatible con la API de chat de OpenAI (`/v1/chat/completions`) a través de `loom-serve`.
- Soporte de tool calling, modo de razonamiento con etiquetas think, agentes o multilingüismo: no disponible en la información proporcionada para este empaquetado.

## Casos de uso

- Despliegue local de un modelo visión-lenguaje en un Ryzen AI Max+ 395: el preset `chat` arranca con `loom-fetch` y `loom-serve` sin configuración manual, adecuado para prototipos de análisis de imágenes en un equipo de sobremesa con GPU integrada.
- Servicio de chat multimodal en una RX 9070 XT o RX 9070 de 16 GB: el preset `chat-16gb` fija un presupuesto de 15 GB y slabs concretos, lo que permite exponer un endpoint compatible con OpenAI en hardware de consumo de gama alta.
- Procesamiento de documentos largos con imágenes: con hasta 76.800 tokens por petición en gfx1201 (y el contexto nativo completo en Strix Halo), el modelo puede recibir lotes de páginas o capturas junto con texto extenso.
- Evaluación comparativa de runtimes en AMD: el paquete incluye metodología y resultados frente a llama.cpp ROCm `b1413`, útil para decidir motor de inferencia en un parque de GPUs AMD.
- Integración en pipelines de CI o scripts de desarrollo: el servidor HTTP local con API estilo OpenAI permite sustituir llamadas a la nube por inferencia local en pruebas de aplicaciones multimodales.
- Reproducción de mediciones: los comandos documentados y los ajustes de espera activa permiten repetir los benchmarks de decodificación y prefill en runners Strix Halo para validar cifras propias.

## Benchmarks y rendimiento

Rendimiento medido en Strix Halo (gfx1151), runners AMD DevLab Dispatch a 85 W, frente a llama.cpp ROCm `b1413` con el mismo GGUF y los mismos prompts (mediana de 3 sesiones):

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 74,7 | +4 % |
| Decode tok/s, contexto 2k | 66,8 | +3 % |
| Decode tok/s, contexto 32k | 27,0 | -7 % |
| Prefill tok/s, documento 1k | 1653,7 | -26 % |
| Prefill tok/s, documento 2k | 1211,9 | -45 % |
| Prefill tok/s, documento 8k | 450,7 | -76 % |
| Prefill tok/s, documento 16k | 232,7 | -84 % |
| Prefill tok/s, documento 32k | 111,6 | -89 % |
| 4 streams, decode agregado | no registrado | no disponible |
| Decodificacion especulativa | no aplica (sin cabeza MTP ni drafter para este modelo) | no disponible |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Las cifras anteriores son de rendimiento de inferencia, no de precisión de tareas.

## Requisitos de hardware

- GPUs objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) y AMD Radeon gfx1201 de 16 GB (RX 9070 XT, RX 9070).
- Presupuesto de memoria en gfx1201: `--memory_bytes=15000000000` (15 GB), con slabs de estado de 4 MiB y de pesos de 64 MiB.
- VRAM estimada para otras GPU o cuantizaciones: no disponible; el paquete solo documenta los dos presets anteriores.
- No se documenta compatibilidad con GPU NVIDIA ni con GPU AMD de menos de 16 GB.
- Despliegue: `loom-serve` (hrx-loom) o Lemonade (`lemonade pull loom-draft/unsloth-Qwen3-VL-4B-Instruct-loom`). vLLM, llama.cpp, Ollama y TGI no aparecen como opciones para este paquete; llama.cpp solo se usa como referencia de comparación.
- Runtime en borrador: los programas se generaron contra ROCm/hrx-system `cffb8e5e85` con backports; hrx-loom 0.3.0 publicado y Lemonade todavía no pueden servirlos. Hasta que una release incluya esa revisión, hay que compilar `loom-serve` desde el commit `85a695125d` de loom-port con Bazel.
- Latencia y throughput: ver la tabla de benchmarks (74,7 tok/s de decode en prompt corto y 1653,7 tok/s de prefill en documento de 1k en Strix Halo).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este paquete (Qwen3-VL-4B-Instruct UD-Q4_K_XL en Loom) | 4B | 262.144 nativos; 76.800 por petición en gfx1201 16 GB | Decode 74,7 tok/s y prefill 1653,7 tok/s a 1k en Strix Halo | MIT | Hugging Face, runtime Loom en borrador |
| Qwen3-VL-4B-Instruct GGUF (unsloth) | 4B | 262.144 | No disponible en la informacion proporcionada | MIT (heredada del base) | Hugging Face, ejecutable con llama.cpp y otros motores GGUF |
| llama.cpp ROCm `b1413` con el mismo GGUF | 4B | Configurado a 65.536 en el benchmark (`-c 65536`) | Referencia: Loom queda entre +4 % y -89 % segun la métrica | MIT (del modelo) | Disponible y estable |

No se dispone de datos de otros modelos comparables de 4B multimodales en la informacion proporcionada.

## Limitaciones y advertencias

- Runtime en borrador: los programas `.loom` no se pueden servir con hrx-loom 0.3.0 ni con Lemonade según la propia model card; requieren compilar `loom-serve` desde un commit concreto de loom-port.
- El paquete está restringido a dos familias de GPU AMD (gfx1151 y gfx1201 de 16 GB); no hay presets para otras GPU.
- En gfx1201 el contexto efectivo por petición baja de 262.144 a 76.800 tokens por el límite de memoria de 15 GB.
- El prefill es claramente más lento que llama.cpp en documentos largos (hasta -89 % a 32k), lo que penaliza cargas con prompts extensos.
- Sin decodificación especulativa: el GGUF no incluye cabeza MTP y no hay drafter publicado para este modelo exacto.
- El repositorio ocupa 0.0 GB según Hugging Face y no se detallan los archivos incluidos; conviene verificar el contenido antes de desplegar.
- Sesgos, riesgo de alucinación y limitaciones idiomáticas del modelo base: no disponibles en la información proporcionada.
- Licencia MIT declarada en la tarjeta; al derivar de un modelo base, conviene revisar también los términos del modelo original antes de uso comercial.
- Las mediciones se tomaron en runners compartidos de DevLab Dispatch que varían entre sesiones, con ruido de ±3 %; los resultados no son directamente extrapolables a otro hardware.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/unsloth-Qwen3-VL-4B-Instruct-loom
- Modelo base GGUF: https://huggingface.co/unsloth/Qwen3-VL-4B-Instruct-GGUF
- Loom / hrx-system (ROCm): https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade (servidor local): https://lemonade-server.ai/docs/guide/install/
- Ejecución de referencia (DevLab Dispatch): https://github.com/loom-fun/loom-port/actions/runs/50674321196
