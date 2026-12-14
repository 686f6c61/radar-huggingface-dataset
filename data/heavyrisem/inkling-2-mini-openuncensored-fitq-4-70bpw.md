# heavyrisem/Inkling-2-Mini-OpenUncensored-FITQ-4.70bpw

## Resumen

Inkling-2-Mini-OpenUncensored-FITQ-4.70bpw es una cuantizacion de 4,70 bits por peso (bpw) en formato FITQ del modelo OpenUncensored/Inkling-2-Mini-Uncensored, que a su vez es una version con los rechazos eliminados mediante ablacion direccional de Thinking Machines' Inkling 2 Mini. El trabajo lo firma el usuario heavyrisem, reutilizando el mapa de anchos por tensor del archivo de Morrowmake y la herramienta fitq del mismo autor.

El modelo conserva la topologia del original: arquitectura MoE con capas de atencion looped (capas 6 a 17), torre de vision y un drafter DFlash2 independiente para decodificacion especulativa. El resultado ocupa 15,903 GB en un unico fichero `model.fitq` y esta pensado para servirse con TensorFold en CUDA, con soporte de contexto de hasta 262.144 tokens y KV cache en int8.

La relevancia de esta ficha es doble: por un lado documenta una receta de cuantizacion reproducible (FITQ con mapa de anchos heredado); por otro, es un ejemplo de modelo "uncensored" orientado a contenido sin rechazos, lo que plantea consideraciones de uso y responsabilidad que se detallan en la seccion de limitaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con capas de atencion looped (capas 6-17), torre de vision y MTP omitido en este fichero |
| Parametros totales | no disponible (el repo pesa 15,903 GB en 4,70 bpw) |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens (segun la receta de servicio) |
| Tipos de cuantizacion | FITQ 4,70 bpw con codigos t3, t3p5, t4, t5, t6 y `lm_head` en plain8; expertos enrutados en NVFP4/MXFP8, resto BF16 en el origen |
| Idiomas soportados | no disponible (la model card menciona pruebas en ingles y coreano) |
| Licencia | Apache-2.0 |
| Formato de pesos | `model.fitq` (formato propietario de la herramienta fitq); vision en `vision.safetensors` (BF16, 422 tensores) |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer MoE con atencion global en cuatro capas y capas looped (6 a 17) que reaplican el mismo bloque. El modelo base Inkling 2 Mini incorpora una torre de vision que procesa imagenes y las proyecta al espacio de tokens de texto, lo que habilita la pipeline image-text-to-text. El fichero cuantizado omite el modulo MTP (multi-token prediction), igual que el archivo de referencia de Morrowmake, y delega la decodificacion especulativa en un drafter DFlash2 externo.

El proceso de cuantizacion aplica el mapa de anchos por tensor `morrow_widthmap.json` extraido de la cabecera del `.fitq` de Morrowmake, con `--bits 3` como receta. Solo las 20 proyecciones de salida de atencion (`wo_ud`) difieren del modelo original, de modo que expertos, routers y encoder de vision se cuantizan desde los mismos pesos fuente. No se ejecuto ninguna suite de KL ni de benchmarks sobre este fichero; las unicas comprobaciones son de comportamiento (ausencia de rechazos y coincidencia con un build W4A16 del mismo origen en un test de 40 peticiones de contenido adulto).

## Capacidades

- Generacion de texto conversacional multi-turno con contexto largo (hasta 262.144 tokens).
- Entrada de imagen (image-text-to-text) mediante la torre de vision restaurada en `vision.safetensors`; el parche 0014 habilita `--vision` en CUDA.
- Razonamiento multi-paso con modo thinking (`--thinking` en la receta de servicio).
- Decodificacion especulativa mediante el drafter DFlash2 de 6,00 bpw, con aceptacion de borrador de 0,86 en prosa.
- Prefill disperso por bloques en las cuatro capas de atencion global (parche 0015, activado con `TF_INK2_SPARSE=2`).
- Comportamiento sin rechazos (abliterated): responde de forma explicita a peticiones que el modelo original rechazaria.
- Soporte multilingue parcial: la model card cita pruebas en ingles y coreano, con respuestas en coreano que tienden a suavizarse.

## Casos de uso

- Generacion de ficcion y contenido creativo sin filtros: el modelo responde de forma explicita a peticiones de contenido adulto, lo que lo hace adecuado para herramientas de escritura creativa que requieren ausencia de rechazos (con las advertencias legales correspondientes).
- Analisis de documentos largos con imagenes: la ventana de 262.144 tokens y la torre de vision permiten procesar informes escaneados, graficos y texto en una sola pasada; el prefill disperso reduce el tiempo hasta el primer token en documentos de 108K-188K tokens entre un 8 % y un 17 %.
- Asistente conversacional de contexto extendido: con 8 contextos de 256K en 64 GB, un solo servidor puede atender multiples sesiones largas en paralelo (`--parallel 8`).
- Investigacion sobre alineacion y seguridad: al ser una version abliterated con licencia Apache-2.0, sirve como material de estudio para medir como la ablacion direccional afecta a la utilidad y a los sesgos.
- Despliegue en hardware de gama media-alta: el formato FITQ de 4,70 bpw cabe en una GPU de 64 GB (CMP 170HX a 200 W) y ofrece ~228 tok/s en decodificacion de prosa, lo que permite prototipado en entornos con recursos limitados.
- Traduccion y generacion bilingue ingles-coreano: aunque la model card advierte de suavizado en coreano, el modelo mantiene capacidad multilingue suficiente para tareas de traduccion asistida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no se ejecuto ninguna suite de KL ni de benchmarks sobre este fichero. Los unicos datos de rendimiento son de serving en un CMP 170HX a 200 W:

| Metrica | Valor |
|---|---|
| Decodificacion (prosa, single-stream) | ~228 tok/s (aceptacion de borrador 0,86) |
| Decodificacion (estilo instruccion) | ~165 tok/s |
| Prefill a 32K | ~9,0K tok/s |
| Prefill a 128K | ~6,4K tok/s |
| Time-to-first-token 108K (con prefill disperso) | 18,1 s → 16,4 s |
| Time-to-first-token 188K (con prefill disperso) | 40,7 s → 33,6 s |
| Latencia de vision (imagen de 240 tokens) | ~0,13 s |

## Requisitos de hardware

- VRAM estimada: el fichero pesa 15,903 GB; con KV cache int8 y contexto de 262.144 tokens, 8 contextos paralelos caben en 64 GB.
- GPU recomendadas: CMP 170HX (probada, 64 GB, 200 W), A100 80 GB, H100, RTX 6000 Ada; no se documenta soporte en GPUs consumer de 24 GB.
- Cabe en consumer GPU: no confirmado; el tamano del fichero (15,9 GB) mas KV cache y overhead deja poco margen en tarjetas de 24 GB, y el tooling (TensorFold) esta orientado a CUDA profesional.
- Opciones de despliegue: TensorFold 1.3.7 con los parches de receta de Morrowmake (0001-0013) y, opcionalmente, los parches 0014 (vision) y 0015 (prefill disperso); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ver tabla de benchmarks; ~228 tok/s en prosa y ~165 tok/s en instrucciones en un CMP 170HX.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini-OpenUncensored-FITQ-4.70bpw (este) | no disponible | 262.144 | FITQ 4,70 bpw | Apache-2.0 | Sin rechazos, vision, drafter DFlash2 |
| Morrowmake/Inkling-2-Mini-FITQ-4.70bpw-Morrowmake | no disponible | 262.144 | FITQ 4,70 bpw | Apache-2.0 | Version censurada del mismo layout; 58 KB mayor |
| OpenUncensored/Inkling-2-Mini-Uncensored | no disponible | no disponible | BF16 / NVFP4 / MXFP8 | Apache-2.0 | Modelo fuente sin cuantizar, sin rechazos |
| thinkingmachines/Inkling-2-Mini | no disponible | no disponible | BF16 | Apache-2.0 | Modelo original de Thinking Machines |

## Limitaciones y advertencias

- Modelo abliterated: la eliminacion de rechazos puede producir contenido danino, ilegal o sexualmente explicito; el uso comercial exige evaluacion legal y de politica de contenido propia.
- Riesgo de alucinacion: no se ejecuto ninguna suite de KL ni de evaluacion de calidad; la fidelidad respecto al modelo original solo se comprobo en un test de comportamiento de 40 peticiones.
- Idiomas: la informacion disponible solo cita pruebas en ingles y coreano; el coreano tiende a respuestas suavizadas. No hay datos sobre castellano.
- Formato propietario: los pesos estan en `model.fitq`, legible solo por la herramienta fitq/TensorFold; no hay GGUF ni safetensors completos, lo que limita la portabilidad a otros runtimes.
- Dependencia de parches: el serving en CUDA requiere los parches 0001-0013 (y opcionalmente 0014 y 0015) de Morrowmake; el soporte de vision no esta en TensorFold stock.
- MTP omitido: la decodificacion especulativa depende de un drafter DFlash2 externo de 6,00 bpw, que debe descargarse por separado.
- Sin datos de benchmarks publicos: no es posible comparar su calidad con alternativas de forma objetiva.
- Licencia Apache-2.0: permite uso comercial, pero la responsabilidad sobre el contenido generado recae en el desplegador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/heavyrisem/Inkling-2-Mini-OpenUncensored-FITQ-4.70bpw
- Modelo base (sin cuantizar): https://huggingface.co/OpenUncensored/Inkling-2-Mini-Uncensored
- Modelo original: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Herramienta fitq: https://github.com/Morrowmake/fitq
- Archivo de referencia de Morrowmake: https://huggingface.co/Morrowmake/Inkling-2-Mini-FITQ-4.70bpw-Morrowmake
- Drafter DFlash2: https://huggingface.co/Morrowmake/Inkling-2-Mini-DFlash2-FITQ-6.00bpw-Morrowmake
- Parches de receta TensorFold: https://github.com/Morrowmake/Inkling-2-Mini-CMP-170HX-TensorFold
