# AXERA-TECH/SmolVLM-256M-Instruct-AX650-llama.cpp

## Resumen
AXERA-TECH/SmolVLM-256M-Instruct-AX650-llama.cpp es una distribucion empaquetada de SmolVLM-256M-Instruct, un modelo de vision-lenguaje (VLM) ultra ligero de HuggingFaceTB, adaptada para ejecutarse integramente sobre NPU en las placas AX650/AX650N de Axelera/AXERA mediante el backend generico `ggml-axera` de llama.cpp. No es un modelo nuevo: la contribucion de AXERA-TECH es el empaquetado en formato GGUF (pesos Q8_0 y codificador visual F16), los binarios ARM64 precompilados y los scripts de arranque y benchmark que permiten ejecutarlo sin fallback a CPU.

Con 162,97 millones de parametros en los pesos principales (~167 MiB en Q8_0) y un codificador visual de ~181 MiB, el modelo ocupa solo 485,5 MiB de CMM en inferencia multimodal, lo que lo hace viable en placas empotradas con 4 GiB de CMM. Su relevancia actual radica en demostrar que un VLM conversacional puede correr 100 % en NPU con ventanas de contexto de hasta 8.192 tokens y tasas de decodificacion de ~76-87 tok/s, habilitando aplicaciones de vision por computador en el borde sin GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only multimodal con codificador visual (SmolVLM-256M) |
| Parametros totales | 162.974.016 (segun metadatos del Hub; pesos principales) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens (configuracion `-c 8192` usada en las pruebas) |
| Tipos de cuantizacion | Q8_0 (modelo principal, 167 MiB) y F16 (codificador visual, 181 MiB); el ViT admite INT8 en placa con `AX650_VIT_INT8=1` |
| Idiomas soportados | ingles (tag `language: en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); binarios ARM64 incluidos en `bin/` |

## Arquitectura y entrenamiento
SmolVLM-256M-Instruct es un modelo de la familia SmolVLM de HuggingFaceTB, de arquitectura transformer decoder-only pequena acoplada a un codificador visual que proyecta las imagenes al espacio de tokens del LM (pipeline `image-text-to-text`). El repositorio de AXERA-TECH no aporta detalles adicionales sobre la composicion del dataset, el numero de tokens de entrenamiento ni si hubo fases de RLHF o DPO: esa informacion debe consultarse en la model card del modelo base `HuggingFaceTB/SmolVLM-256M-Instruct`.

La adaptacion tecnica destacable es el soporte de `ggml-axera`, un backend generico de llava.cpp/llama.cpp para las NPU AX650/AX650N, que ejecuta tanto el decodificador de texto como el codificador visual en la NPU. Las pruebas reportadas indican ejecucion 100 % en NPU sin retorno a CPU, con la opcion `AX650_VIT_INT8=1` que reduce el consumo de CMM en 49,9 MiB manteniendo, segun el autor, descripciones visuales identicas a la version de 12 bits. La inferencia visual usa un esquema de 5 slices (357 tokens para la imagen `bus.jpg` de prueba).

## Capacidades
- Generacion de texto conversacional en ingles con ventana de 8K tokens.
- Comprension de imagen y texto a texto (image-text-to-text): descripcion de escenas, objetos, personas y entorno.
- Servicio compatible con la API de OpenAI mediante `llama-server` en el puerto 8080 (endpoint multimodal).
- Ejecucion en modo puro texto (`VISION=0`) o multimodal (por defecto).
- Inferencia por linea de comandos con `llama-mtmd-cli` para analisis de imagenes puntuales.
- Benchmark y medicion de perplejidad incluidos (`llama-bench`, `llama-perplexity`).
- No se documentan capacidades de tool calling, agentes, audio ni modo de razonamiento extendido en la informacion disponible.

## Casos de uso
- Inspeccion visual en placas empotradas: clasificacion y descripcion de escenas en camaras IP o robots con SoC AX650N, aprovechando los 485,5 MiB de CMM y 76 tok/s de decodificacion multimodal.
- Asistencia a personas con discapacidad visual en dispositivos portatiles: descripcion en tiempo real del entorno con TTFT de 1,4 s y bajo consumo de memoria.
- Control de calidad industrial: analisis de imagenes de linea de produccion para detectar anomalias o verificar etiquetado, ejecutando el modelo localmente sin enviar imagenes a la nube.
- Vigilancia y conteo de objetos: procesado en el borde de fotogramas para generar informes textuales de eventos, con latencia de primer token de ~1,4 s.
- Automatizacion de documentacion fotografica: generacion automatica de pies de foto y metadatos descriptivos en aplicaciones de inventario o archivo.
- Prototipado rapido de asistentes multimodales: gracias a la compatibilidad con la API de OpenAI de `llama-server`, se puede integrar el modelo en aplicaciones existentes sin reescribir el cliente.
- Evaluacion en investigacion de VLMs de borde: el repositorio incluye `bench.sh` y `llama-perplexity` para reproducir mediciones de rendimiento y calidad.

## Benchmarks y rendimiento
Mediciones publicadas por el autor en AX650N (4 GiB CMM), build `38fc17d0e`, `-c 8192`:

| Prueba | Resultado |
|---|---|
| `llama-bench` pp512 | 1.979,3 tok/s |
| `llama-bench` pp2048 | 1.598,9 tok/s |
| `llama-bench` pp4096 | 1.161,7 tok/s |
| `llama-bench` tg128 | 87,61 tok/s |
| Decodificacion a 8K (`tg64`, d7680) | 40,40 tok/s |
| Memoria en modo texto (`-c 8192`) | ΔCMM 352,2 MiB / VmHWM 185,5 MiB |
| Multimodal, `AX650_VIT_INT8=1` | TTFT 1.421,5 ms, decodificacion 76,29 tok/s, ΔCMM 485,5 MiB, VmHWM 256,3 MiB |
| Multimodal, 12 bits | TTFT 1.464,9 ms, decodificacion 75,91 tok/s, ΔCMM 535,4 MiB, VmHWM 255,9 MiB |

No se han publicado resultados de benchmarks de calidad (MMLU, GSM8K, etc.) en la informacion disponible. Para metricas del modelo base, consultar la model card de `HuggingFaceTB/SmolVLM-256M-Instruct`.

## Requisitos de hardware
- Plataforma objetivo: placa AX650 o AX650N con 4 GiB de CMM y 2 GiB de memoria de sistema (espacio reportado como ampliamente suficiente).
- Consumo de memoria: 485,5 MiB de CMM y 256,3 MiB de VmHWM en multimodal con `AX650_VIT_INT8=1`; 352,2 MiB de CMM en modo texto puro.
- Almacenamiento: alrededor de 460 MiB para pesos y binarios; se recomienda al menos 1 GiB libre.
- Aceleracion: NPU integrada en el SoC (no requiere GPU dedicada); no esta soportado en GPUs convencionales en este repositorio.
- Despliegue: binarios `llama-server`, `llama-cli`, `llama-completion`, `llama-mtmd-cli`, `llama-bench` y `llama-perplexity` incluidos en `bin/`, ejecutables mediante `sh run.sh -s 8080`, `sh run.sh -i foto.jpg "prompt" 256` y `sh bench.sh`.
- Dependencias: solo bibliotecas de sistema del propio SoC (`/soc/lib`); el script configura `LD_LIBRARY_PATH` automaticamente.
- Latencia y throughput: TTFT multimodal caliente de 1.421,5 ms y 76,29 tok/s de decodificacion; en texto puro, hasta 87,61 tok/s.
- Nota operativa: el servicio debe detenerse con `Ctrl+C` (SIGINT) para liberar correctamente el recurso NPU y la memoria CMM.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Ejecucion NPU AX650 | Licencia |
|---|---|---|---|---|
| AXERA-TECH/SmolVLM-256M-Instruct-AX650-llama.cpp | 162,97 M | 8.192 tokens (configurado) | Si, con `ggml-axera` | Apache-2.0 |
| HuggingFaceTB/SmolVLM-256M-Instruct (base) | ~256 M | no disponible en esta informacion | No; formato PyTorch segun el upstream | Apache-2.0 |
| Otros GGUF de llama.cpp para SmolVLM | no disponible | no disponible | No; ejecucion en CPU/GPU estandar | Apache-2.0 (heredada) |

La principal diferencia frente al modelo base es el formato GGUF y los binarios ARM64; frente a otros GGUF genericos de llama.cpp, este aporta el backend NPU especifico para AX650/AX650N.

## Limitaciones y advertencias
- Modelo pequeno (162,97 M de parametros): riesgo notable de alucinacion en descripciones visuales y respuestas de texto detalladas.
- Idiomas: solo ingles; el castellano no esta soportado oficialmente.
- Robustez visual limitada: los resultados se miden con una muestra reducida (imagen `bus.jpg`, 357 tokens); el rendimiento puede degradarse con imagenes complejas o muchas slices.
- Degradacion de throughput en contexto largo: de 88,88 tok/s al inicio a 40,40 tok/s cerca de 8K tokens.
- Dependencia del build `38fc17d0e` y de las bibliotecas `/soc/lib` de la placa; entornos sin NPU AX650 no pueden ejecutar estos binarios.
- Licencia Apache-2.0: permite uso comercial, pero deben conservarse los avisos de copyright y el archivo LICENSE.
- No se documentan capacidades de tool calling ni modo de razonamiento; no asumirlas en produccion.
- El repositorio tiene fecha de creacion y actualizacion de 2026-12-31, sin soporte ni mantenimiento demostrado aun; validar el build antes de adoptarlo.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/AXERA-TECH/SmolVLM-256M-Instruct-AX650-llama.cpp
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolVLM-256M-Instruct
- Proyecto llama.cpp: https://github.com/ggml-org/llama.cpp
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
