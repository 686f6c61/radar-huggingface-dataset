# kingjones777/Muse-Glimmer-30B-ROCmFPX-Q8_0-GGUF

## Resumen

Muse-Glimmer-30B-ROCmFPX-Q8_0-GGUF es una cuantización de 8 bits del modelo multimodal Muse-Glimmer-30B (desarrollado por meta-models), publicada por el usuario kingjones777 para hardware AMD Strix Halo. No se trata de un modelo original sino de un artefacto de despliegue: un archivo GGUF de 26,85 GiB (28.826.594.688 bytes) con un factor de 8,28 bits por peso, generado directamente desde el GGUF en BF16 del modelo base (55.725.514.112 bytes), no como recuantización de un archivo menor.

El interés de esta ficha es doble. Por un lado, documenta un modelo de 27.854.794.240 parámetros con capacidades de visión y tool calling, orientado a tareas de imagen-a-texto. Por otro, expone un caso poco habitual: el formato de tensor ROCmFPX solo existe en un fork de llama.cpp (charlie12345/ROCmFPX), y la arquitectura muse-glimmer tampoco forma parte de llama.cpp upstream, de modo que el autor mantiene un fork propio (kingjones30/ROCmFPX) que combina ambas piezas y publica el port completo como parche aplicable.

El destino declarado es el AMD Ryzen AI Max+ 395 (Strix Halo) con 128 GB de memoria unificada y GPU Radeon 8060S (gfx1151). El modelo emplea decodificación especulativa mediante un cabezal DFlash (no MTP), y el autor advierte que el rendimiento depende fuertemente de la carga de trabajo: la longitud media aceptada por el borrador oscila entre 2,5 y 7,1 tokens según el tipo de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | muse-glimmer (no disponible en detalle; requiere fork de llama.cpp con soporte de arquitectura y tipos ROCmFP4) |
| Parametros totales | 27.854.794.240 (27,85 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el ejemplo de arranque usa `-c 4096`) |
| Tipos de cuantizacion | Q8_0_ROCMFPX (ggml ftype 111), 8,28 BPW efectivos; variante AGENT (ftype 115, 8,39 BPW); en la familia existen ROCmFP4-FAST (ftype 103, 4,25 BPW) y ROCmFP4-STRIX (ftype 105, 4,39 BPW) |
| Idiomas soportados | en (inglés, según metadatos de Hugging Face) |
| Licencia | other (no especificada en detalle) |
| Formato de pesos | GGUF (llama.cpp); proyector multimodal mmproj en BF16 |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base. Los metadatos indican que se trata de un modelo multimodal de tipo imagen-a-texto con capacidad de tool calling, y el repositorio de cuantización incluye tres componentes diferenciados en el port: el grafo de texto, el proyector de visión y el parser de chat. El parche publicado (`patches/muse-glimmer-complete.patch`, 20 archivos, 81.968 bytes) cubre los tres, lo que confirma que la arquitectura no está integrada en llama.cpp upstream.

No se dispone de datos sobre volumen de tokens de entrenamiento, composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La innovación técnica relevante en este artefacto es la decodificación especulativa con cabezal DFlash, que el autor distingue explícitamente de MTP: en este modelo, el enrutamiento AGENT no aporta ventaja porque está pensado para MTP, mientras que DFlash propone secuencias largas en texto repetitivo y código y muy cortas en prosa libre.

## Capacidades

- Generación de texto conversacional multi-turno (pipeline declarado como conversacional).
- Procesamiento de imagen a texto: el proyector de visión funciona en gfx1151 con `-fa off`; verificado con una prueba de posicionamiento a 256×256.
- Tool calling / function calling, según las etiquetas del repositorio.
- Razonamiento multi-paso orientado a agentes (etiqueta `tool-calling` y variante AGENT del archivo).
- Decodificación especulativa con cabezal DFlash para acelerar la generación.
- Parser de chat integrado que produce `content` limpio, sin fuga de tokens de control.
- Capacidades multilingües: no disponibles más allá del inglés declarado.

## Casos de uso

- Asistente de código en local sobre Strix Halo: el modelo alcanza 39,35 tok/s en transformaciones de código con la variante ROCmFP4-FAST y 37,55 tok/s con ROCmFP4-STRIX, lo que lo hace utilizable para refactorizaciones y generación de parches en un equipo de escritorio con GPU integrada.
- Descripción y análisis de imágenes en flujos documentales: con el proyector BF16 y `-fa off`, el modelo puede procesar imágenes y generar texto asociado, adecuado para etiquetado o extracción de información de capturas y figuras.
- Agente con tool calling en pipelines internos: las etiquetas y la variante AGENT indican soporte de llamadas a funciones, útil para orquestar consultas a APIs o ejecución de comandos en un entorno controlado.
- Prototipado de aplicaciones multimodales sin conexión: al ejecutarse íntegramente en memoria unificada de 128 GB, permite desarrollar y probar flujos imagen-texto sin depender de servicios externos.
- Servidor local compatible con la API de endpoints: el arranque con `llama-server` en `127.0.0.1:8080` y `--jinja` permite integrarlo con clientes que hablan el protocolo de llama.cpp.
- Evaluación de cuantizaciones y del stack ROCmFPX: el repositorio incluye métricas de BPW, tamaño y throughput, lo que lo convierte en un banco de pruebas para comparar ftype 103, 105, 111 y 115 sobre el mismo modelo.
- Generación de texto repetitivo o estructurado con decodificación especulativa: en texto con patrones predecibles, la longitud media aceptada por DFlash sube hasta 7,1 tokens, lo que mejora el throughput frente a prosa libre.

## Benchmarks y rendimiento

Los datos disponibles son mediciones del propio autor sobre AMD Ryzen AI Max+ 395 / Radeon 8060S (gfx1151), no benchmarks estándar de la comunidad.

| Metrica | Resultado |
|---|---:|
| Tamano del archivo Q8_0_ROCMFPX | 26,85 GiB (28.826.594.688 bytes) |
| BPW efectivos | 8,28 (medidos) |
| Decodificacion sin cabezal borrador | 7,48 tok/s (mediana de 3: 7,54 / 7,48 / 7,35) |
| Decodificacion con DFlash, prosa | 11,31 tok/s |
| Correccion (3 pruebas) | 3/3 (391 / Tokyo / 366) |
| Vision (posicionamiento 256×256) | superada, requiere `-fa off` |
| Parser de chat | correcto, sin fuga de tokens de control |
| Prosa, ROCmFP4-FAST | 15,07 tok/s |
| Transformacion de codigo, ROCmFP4-FAST | 39,35 tok/s |
| Prosa, ROCmFP4-STRIX | 14,96 tok/s |
| Transformacion de codigo, ROCmFP4-STRIX | 37,55 tok/s |
| Prosa, Q8_0_ROCMFPX | 11,31 tok/s |
| Longitud media aceptada (codigo), Q8_0 | 2,65 |
| Longitud media aceptada (codigo), ROCmFP4-FAST | 7,12 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni benchmarks equivalentes en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria: el archivo Q8_0 ocupa 26,85 GiB; la variante AGENT, 27,23 GiB. En memoria unificada debe sumarse el proyector BF16 y, opcionalmente, el borrador DFlash.
- Hardware validado: AMD Ryzen AI Max+ 395 (Strix Halo) con 128 GB de memoria unificada y GPU Radeon 8060S, gfx1151. Compilación verificada el 2026-08-27 con 0 errores.
- GPU dedicadas: no hay datos de funcionamiento en A100, H100 o RTX 4090; el formato ROCmFPX está orientado a AMD y el build documentado usa `-DGGML_HIP=ON -DGPU_TARGETS=gfx1151`.
- GPU de consumo: no disponible; el artefacto está pensado para GPU integrada de gama alta con memoria unificada, no para tarjetas discretas de consumo.
- Despliegue: exclusivamente llama.cpp mediante el fork kingjones30/ROCmFPX. No funciona con llama.cpp upstream ni con Ollama, vLLM o TGI según la información disponible.
- Banderas críticas: `--model-draft` (sin borrador, el rendimiento cae de 11,62 a 7,65 tok/s, un −34 %), `-fa off` para visión en gfx1151 y `-fit off` porque el autofit lee `MemAvailable` en GPU integradas.
- Throughput: 7,48 tok/s sin borrador y 11,31 tok/s con DFlash en prosa; 39,35 tok/s en transformación de código con la variante de 4 bits.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Throughput (codigo) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Muse-Glimmer-30B Q8_0 ROCmFPX (este) | 27,85 B | no disponible | 8,28 BPW | no medido en esta variante | other | GGUF en HF |
| Muse-Glimmer-30B ROCmFP4-FAST | 27,85 B | no disponible | 4,25 BPW | 39,35 tok/s | other | GGUF en HF |
| Muse-Glimmer-30B ROCmFP4-STRIX | 27,85 B | no disponible | 4,39 BPW | 37,55 tok/s | other | GGUF en HF |
| Muse-Glimmer-30B Q8_0 ROCmFPX AGENT | 27,85 B | no disponible | 8,39 BPW | no medido | other | GGUF en HF |

No se dispone de comparación con modelos de otras familias (Llama, Qwen, Mistral) en la información proporcionada.

## Limitaciones y advertencias

- Requiere un fork específico de llama.cpp: llama.cpp estándar no carga el archivo. Es necesario compilar kingjones30/ROCmFPX con soporte simultáneo de la arquitectura muse-glimmer y los tipos ROCmFP4.
- El formato ROCmFPX solo existe en ese fork; no hay soporte en vLLM, TGI, Ollama ni en el llama.cpp upstream, lo que limita la portabilidad y añade riesgo de mantenimiento.
- La licencia es "other" y no se detallan sus términos; debe verificarse antes de cualquier uso comercial.
- El rendimiento es fuertemente dependiente de la carga: el autor advierte explícitamente que una única cifra de tok/s es engañosa y que la longitud aceptada oscila entre 2,5 y 7,1 según el texto.
- La variante AGENT no aporta mejoras en este modelo porque está diseñada para MTP y Muse-Glimmer usa DFlash.
- La visión en gfx1151 exige `-fa off`; con atención flash activada la ruta de imagen no funciona.
- El autofit de llama.cpp no es fiable en GPU integradas, de ahí la necesidad de `-fit off`.
- Idiomas: solo inglés declarado; no hay evidencia de calidad en castellano.
- No se dispone de información sobre sesgos, tasa de alucinación ni evaluación de seguridad del modelo base.
- La descarga con `hf download` ignora silenciosamente `--include` cuando se pasan varios patrones; hay que hacer una llamada por archivo.
- El cabezal DFlash no se incluye en este repositorio y debe descargarse del repositorio de 4 bits.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kingjones777/Muse-Glimmer-30B-ROCmFPX-Q8_0-GGUF
- Variante AGENT: https://huggingface.co/kingjones777/Muse-Glimmer-30B-ROCmFPX-Q8_0-AGENT-GGUF
- Repositorio de 4 bits con borradores y proyector: https://huggingface.co/kingjones777/Muse-Glimmer-30B-ROCmFP4-Strix-Halo-DFlash-GGUF
- Fork de llama.cpp con soporte muse-glimmer y ROCmFP4: https://github.com/kingjones30/ROCmFPX
- Fork upstream de ROCmFPX: https://github.com/charlie12345/ROCmFPX
- Modelo base: meta-models/Muse-Glimmer-30B (no se proporciona URL directa)
