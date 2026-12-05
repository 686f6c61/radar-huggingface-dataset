# fraQtl/Qwen3-4B-Instruct-2507-Hi-Fi-GGUF

## Resumen

Qwen3-4B-Instruct-2507-Hi-Fi-GGUF es una cuantizacion GGUF del modelo Qwen3-4B-Instruct-2507 de Alibaba Qwen, publicada por el usuario fraQtl bajo una metodologia propia denominada "calibration-aware quantization". El modelo base es un transformer denso de 4.022.468.096 parametros (aproximadamente 4B), ajustado para instrucciones en la variante 2507, con una ventana de contexto nativa de 262.144 tokens. Esta publicacion no entrena un modelo nuevo, sino que produce pesos cuantizados a 4 bits con el objetivo de preservar la fidelidad al modelo original mejor que las cuantizaciones comunitarias de referencia.

La relevancia de esta ficha reside en su enfoque metodologico: el autor compara su Q4_K_M contra las cuantizaciones de MaziyarPanahi y unsloth usando divergencia KL (KLD) simetrica top-20 contra un profesor Q8_0, y reporta reducciones de KLD del 55,9% en codigo/matematicas y del 46,4% en texto general frente a la cuantizacion canonica de la comunidad, con un tamano de archivo practicamente identico (2.496.879.712 bytes frente a 2.497.280.448). Ademas incluye una edicion Q4_0 orientada a runtimes NPU y un paquete de "receipts" reproducible con llama.cpp.

El modelo esta pensado para despliegue en entornos con recursos limitados: cabe en GPUs de consumo, en telefonos de gama alta y en aceleradores NPU, manteniendo recuperacion de informacion en contexto largo segun las pruebas del autor. La licencia Apache-2.0 del modelo base se mantiene, lo que facilita el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen3-4B-Instruct-2507); cuantizacion GGUF |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens (contexto nativo del modelo base) |
| Tipos de cuantizacion | Q4_K_M (2.496.879.712 bytes) y Q4_0 (2.375.771.232 bytes) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (con imatrix incluida, sha256 21b3655ecad1f09f2bd841bcbb48c9ac00693a0d48e296e1fb5263103d4a6b3a) |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3-4B-Instruct-2507, un transformer denso de aproximadamente 4B parametros publicado por Alibaba Qwen. Sobre el no se realiza ningun entrenamiento adicional: fraQtl aplica una cuantizacion por tensor consciente de la calibracion ("calibration-aware per-tensor quantization"), calibrada con una imatrix propia y ajustada byte a byte para igualar el tamano de la cuantizacion Q4_K_M lider de la comunidad. El proceso se ejecuto con llama.cpp en el commit 4df29be4f4c3673f428170fda944a5b19f743bb8, incluyendo conversion, cuantizacion y todas las evaluaciones.

La innovacion tecnica declarada es la seleccion de calibracion por tensor, que segun el autor reduce la divergencia KL frente al profesor Q8_0 sin aumentar el tamano del archivo. La edicion Q4_0 se presenta como formato nativo para NPU y sirve para aislar el efecto de la calibracion: frente a un Q4_0 ingenuo sin imatrix, el autor reporta -14,9% en KLD de codigo/matematicas y -9,2% en general. El repositorio incluye el paquete `receipts_pack/` con el runner, las definiciones de slices, la especificacion de la rejilla needle y los volcados de logits del profesor para reproducir los calculos de KLD con llama.cpp estandar.

## Capacidades

- Generacion de texto conversacional y ajuste a instrucciones, heredado de Qwen3-4B-Instruct-2507.
- Razonamiento y resolucion de problemas de codigo y matematicas, medido indirectamente mediante KLD frente al profesor en esos dominios.
- Recuperacion de informacion en contexto largo: segun el autor, 9/9 aciertos needle en la ventana nativa completa de 262.144 tokens, y 18/18 en 8K y 32K.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling y function calling: no confirmado en la informacion proporcionada para esta cuantizacion.
- Capacidades de agente y razonamiento multi-paso: no confirmadas en la informacion proporcionada.
- Modo thinking: no disponible en la informacion proporcionada.
- Vision y audio: no disponibles.

## Casos de uso

- Despliegue en GPU de consumo: con 2,5 GB de pesos Q4_K_M, el modelo cabe en tarjetas de 6-8 GB de VRAM y permite servir una ventana de contexto amplia en portatiles con GPU dedicada, algo util para asistentes locales sin dependencia de la nube.
- Inferencia en telefonos y dispositivos de borde: la edicion Q4_0 (2,38 GB) esta pensada como formato nativo de NPU y encaja en runtimes de movil; el autor advierte que no ha verificado la aceleracion de K-quants en Hexagon NPU por falta de dispositivo.
- Procesamiento de documentos largos: la ventana de 262.144 tokens y los resultados de recuperacion needle a esa longitud permiten resumir contratos, informes o expedientes completos en una sola pasada, con menor riesgo de perder informacion en el centro del contexto.
- Asistencia de codigo en local: el autor reporta la mayor ganancia de fidelidad en el dominio codigo/matematicas (KLD 0,025317), lo que hace esta cuantizacion adecuada para autocompletado y revision de codigo en entornos de desarrollo sin conexion.
- Pipelines de CI/CD con llama.cpp: al ser GGUF estandar y funcionar con llama.cpp sin runtime personalizado, puede integrarse en scripts de validacion, generacion de documentacion o revision automatizada de parches dentro de un flujo de integracion.
- Reproducibilidad de evaluaciones de cuantizacion: el paquete `receipts_pack/` permite reejecutar KLD, PPL y la rejilla needle, lo que sirve a equipos de investigacion que necesiten auditar el efecto de la calibracion en sus propias cargas de trabajo.
- Prototipado de agentes con contexto largo en hardware modesto: la combinacion de tamano reducido y contexto extendido permite experimentar con flujos multi-turno y recuperacion sobre corpus grandes antes de escalar a modelos mayores.

## Benchmarks y rendimiento

Datos reportados por el autor. KLD simetrica top-20 contra un profesor Q8_0, tres ejecuciones por brazo, llama.cpp 4df29be4.

| Brazo | Bytes | KLD codigo/matematicas | KLD general | top-1 codigo/general |
|---|---:|---:|---:|---:|
| fraQtl Hi-Fi Q4_K_M (este repo) | 2.496.879.712 | 0,025317 | 0,033753 | 0,9604 / 0,9357 |
| MaziyarPanahi Q4_K_M (canonica) | 2.497.280.448 | 0,057372 | 0,063008 | 0,9466 / 0,9186 |
| unsloth Q4_K_M | 2.497.281.120 | 0,030018 | 0,042626 | 0,9557 / 0,9276 |

| Brazo Q4_0 | Bytes | KLD codigo/matematicas | KLD general |
|---|---:|---:|---:|
| fraQtl Q4_0 (imatrix propia) | 2.375.771.232 | 0,059665 | 0,080458 |
| Q4_0 ingenuo (sin imatrix) | 2.369.545.024 | 0,070135 | 0,088598 |
| unsloth Q4_0 (build estandar) | 2.375.773.280 | 0,060996 | 0,077572 |

| Metrica adicional | fraQtl | Canonica | unsloth |
|---|---:|---:|---:|
| Perplejidad Wikitext-2 (ctx 512) | 10,478 | 10,565 | 10,616 |
| Needle 8K/32K (3 ejecuciones) | 18/18 x3 | 18/18 x3 | 18/18 x3 |
| Needle 262.144 tokens (2 ejecuciones) | 9/9 x2 | 9/9 x2 | 8/9 x2 |

El autor indica explicitamente que no incluye filas de benchmarks de tareas (MMLU, HumanEval, GSM8K) porque ejecuciones de clase n=200 no separan estadisticamente los brazos a esta distancia, y remite a la auditoria por item de su ficha de Qwen3.8-27B.

## Requisitos de hardware

- VRAM estimada: aproximadamente 2,5 GB para Q4_K_M y 2,4 GB para Q4_0 en pesos; con cache KV para contexto largo la demanda crece de forma proporcional a la longitud, por lo que 262.144 tokens requieren planificacion de memoria adicional no cuantificada en la informacion disponible.
- GPU recomendadas: cualquier GPU con al menos 6 GB de VRAM para contexto moderado; A100 y H100 para servir contexto largo o multiples peticiones concurrentes.
- GPU de consumo: si cabe en RTX 3060, RTX 4060, RTX 4070 y superiores; tambien en telefonos y mini-PC con NPU mediante el artefacto Q4_0.
- Opciones de despliegue: llama.cpp (toolchain de referencia), llama-cpp-python 0.3.35, runtimes compatibles con GGUF; el autor no verifica aceleracion de K-quants en NPU Hexagon por falta de dispositivo.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| fraQtl Qwen3-4B-Instruct-2507 Hi-Fi (este repo) | 4,02B | 262.144 | GGUF Q4_K_M / Q4_0 | Apache-2.0 | KLD 0,0253 codigo/math y 0,0338 general |
| MaziyarPanahi Qwen3-4B-Instruct-2507-GGUF | 4,02B | 262.144 | GGUF Q4_K_M | Apache-2.0 | Cuantizacion canonica por descargas; KLD 0,0574 y 0,0630 |
| unsloth Qwen3-4B-Instruct-2507-GGUF | 4,02B | 262.144 | GGUF Q4_K_M / Q4_0 | Apache-2.0 | Segundo mas usado; KLD 0,0300 y 0,0426; mejor Q4_0 en dominio general |
| Qwen/Qwen3-4B-Instruct-2507 (original) | 4,02B | 262.144 | safetensors bf16 | Apache-2.0 | Modelo de referencia sin cuantizar |

## Limitaciones y advertencias

- Los benchmarks reportados son de fidelidad (KLD, PPL, needle) y no de capacidad de tarea; el autor no publica MMLU, HumanEval ni GSM8K y argumenta que las ejecuciones disponibles no separan los brazos estadisticamente.
- La PPL de Wikitext-2 con contexto 512 sobre un modelo ajustado a instrucciones es una comprobacion de cordura, no una medida de capacidad, segun el propio autor.
- En Q4_0, la cuantizacion de unsloth obtiene mejor KLD general (0,077572 frente a 0,080458); la ventaja de fraQtl en ese formato se limita al dominio codigo/matematicas.
- La aceleracion de K-quants en NPU Hexagon no esta verificada por el autor; el artefacto Q4_0 es la opcion de formato nativo para esos runtimes, pero sin validacion en dispositivo.
- Cada brazo embebe una plantilla de chat distinta; las evaluaciones se hicieron con la misma plantilla renderizada, lo que puede no reflejar el comportamiento con la plantilla nativa de cada artefacto.
- Riesgo de alucinacion inherente a un modelo de 4B ajustado a instrucciones; no se han publicado evaluaciones de sesgo ni de robustez para esta cuantizacion.
- Idiomas soportados no documentados en esta ficha; conviene validar el comportamiento multilingue antes de usarlo en produccion fuera del ingles.
- Licencia Apache-2.0 heredada del modelo base, que permite uso comercial; no obstante, el autor no ofrece garantias sobre la cuantizacion y la responsabilidad de validacion recae en el integrador.
- El repositorio tiene 393 descargas y 0 likes en el momento de la consulta, por lo que la validacion independiente de la comunidad es escasa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/fraQtl/Qwen3-4B-Instruct-2507-Hi-Fi-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Cuantizacion canonica de referencia (MaziyarPanahi): https://huggingface.co/MaziyarPanahi/Qwen3-4B-Instruct-2507-GGUF
- Cuantizacion de referencia (unsloth): https://huggingface.co/unsloth/Qwen3-4B-Instruct-2507-GGUF
- Paquete de receipts: https://huggingface.co/fraQtl/Qwen3-4B-Instruct-2507-Hi-Fi-GGUF/tree/main/receipts_pack
- Receipts JSON: https://huggingface.co/fraQtl/Qwen3-4B-Instruct-2507-Hi-Fi-GGUF/tree/main/receipts
- Ficha relacionada del autor (Gemma-4-E2B): https://huggingface.co/fraQtl/Gemma-4-E2B-it-Hi-Fi-GGUF
