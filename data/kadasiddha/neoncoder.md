# Kadasiddha/neoncoder

## Resumen

neoncoder no es un modelo de lenguaje, sino un motor de inferencia escrito en C11 (unas 8.300 líneas, binario de 0,3 MB y sin dependencias más allá de libc) con kernels ARM NEON escritos a mano para macOS sobre Apple Silicon y Linux AArch64. El repositorio de Hugging Face `Kadasiddha/neoncoder` actúa como escaparate de benchmarks: no contiene pesos, solo documentación comparativa sobre cómo ejecuta GGUF de terceros (Qwen2.5-Coder-Instruct, Qwen3-0.6B/1.7B/4B, DeepSeek-Coder-1.3B-Instruct y GLM-4-9B-0414) frente a llama.cpp en la misma máquina.

El problema que aborda es el consumo de memoria y el tiempo de arranque en inferencia CPU sobre ARM: según las mediciones publicadas en un MacBook Air M1 de 16 GB, el pico de RSS es del 43-57 % del de llama.cpp (4,15 GB frente a 8,72 GB para un 7B en Q4_0) y la carga del 7B tarda 0,69 s frente a 1,64 s, gracias a que los pesos se mapean en memoria y se reempaquetan in situ.

Su relevancia es de nicho pero concreta: para desarrolladores que quieran ejecutar modelos de código en portátiles Apple Silicon o servidores ARM64 sin GPU, con un modo `--precise` que reduce el error frente a una referencia float64 a unos 5e-12 de KL, decodificación especulativa con un draft de 0,5B (1,7-1,8x más rápido en código con el 7B) y una API compatible con OpenAI en el puerto 8080.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica: es un motor de inferencia en C11 con kernels ARM NEON; soporta arquitecturas de modelo `qwen2`, `qwen3` (con query/key norm por cabeza y head size explícito), DeepSeek-Coder y GLM-4 |
| Parametros totales | No aplica (los modelos ejecutables van de 0,5B a 9B) |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | GGUF Q4_0, Q8_0 y Q4_K_M (con kernels nuevos Q4_K/Q6_K); soporte más amplio delegado en llama.cpp |
| Idiomas soportados | No disponible |
| Licencia | MIT (cubre únicamente el código de neoncoder; cada modelo conserva su propia licencia) |
| Formato de pesos | GGUF (los pesos no se distribuyen en este repositorio) |

## Arquitectura y entrenamiento

neoncoder es un motor de inferencia sin dependencias externas: C11 puro, compilación con `make` en unos 3 s, binario de 0,3 MB y enlazado solo contra libc. Implementa kernels NEON a mano para las operaciones de cuantización y matmul, mapea los pesos GGUF en memoria y los reempaqueta en el sitio, lo que explica el menor RSS. Incluye dos modos de precisión: el modo por defecto y `--precise`, que según el autor se aproxima a una referencia float64 unas 10.000 veces más que el camino por defecto de cualquiera de los dos motores (KL ~1e-12 en Qwen2.5-Coder). También implementa decodificación especulativa con un draft de 0,5B, que acelera el 7B entre 1,7 y 1,8x en prompts de código.

No hay entrenamiento ni dataset asociado: el repositorio no publica pesos. Las cifras de rendimiento se obtuvieron en un MacBook Air (M1, 2020) con 16 GB de RAM y SSD de 512 GB, macOS 27.2.1, modo de bajo consumo desactivado y 4 hilos para ambos motores, comparando contra llama.cpp b12845 con backend CPU. El propio autor advierte que llama.cpp sigue siendo mejor opción para aceleración por GPU, mayor cobertura de modelos y cuantizaciones, y el procesamiento de prompt más rápido en Q4_0.

## Capacidades

- Inferencia de modelos de código y de propósito general en GGUF: Qwen2.5-Coder-Instruct (0.5B, 1.5B, 3B, 7B), Qwen3 (0.6B, 1.7B, 4B), DeepSeek-Coder-1.3B-Instruct y GLM-4-9B-0414.
- Modo chat interactivo (`--chat`) y modo servidor con API compatible con OpenAI en `127.0.0.1:8080`.
- Decodificación especulativa con modelo draft de 0,5B.
- Modo `--precise` de alta fidelidad numérica frente a referencia float64.
- Soporte de arquitecturas con detalles específicos: `qwen3` con normalización query/key por cabeza y head size explícito.
- Ejecución exclusivamente en CPU sobre ARM64: Apple Silicon (macOS) y AArch64 Linux con NEON.
- Sin soporte de visión, audio, tool calling propio ni agentes: esas capacidades dependerían del modelo GGUF cargado, no del motor.

## Casos de uso

- Ejecución local de asistentes de código en portátiles Apple Silicon: cargar `qwen2.5-coder-7b-instruct-q4_0.gguf` con 4,15 GB de pico de memoria permite trabajar en un M1 de 16 GB dejando RAM libre para el IDE, algo inviable con los 8,72 GB de llama.cpp en el mismo equipo.
- Servicio HTTP local para plugins de editor: `./neoncoder serve -m modelo.gguf` expone una API compatible con OpenAI en 127.0.0.1:8080, de modo que extensiones de VS Code o similares que ya hablan el protocolo OpenAI pueden apuntar a ella sin cambios.
- Autocompletado y generación de fragmentos en CI de proyectos pequeños: con 146,7 tok/s de generación en Qwen2.5-Coder-0.5B Q4_0 y 0,38 GB de RSS, se pueden lanzar tareas de generación de tests o resúmenes de diff en runners ARM64 sin GPU.
- Inferencia en servidores AArch64 Linux (por ejemplo, instancias ARM en cloud): el binario de 0,3 MB sin dependencias más allá de libc se despliega sin contenedores ni cadenas de librerías, con carga de 0,69 s para un 7B.
- Evaluación reproducible de cuantizaciones: el modo `--precise` con KL ~1e-12 frente a float64 sirve para medir el error real introducido por Q4_0, Q8_0 o Q4_K_M en un modelo dado, separando el error de cuantización del error del motor.
- Generación acelerada con decodificación especulativa en tareas de código: con un draft de 0,5B, el 7B rinde 1,7-1,8x más rápido en prompts de código, útil en bucles de refactorización o generación de documentación.
- Prototipado de motores de inferencia: 8.300 líneas de C11 con kernels NEON comentados y benchmarks frente a llama.cpp lo convierten en una base de estudio para quien quiera implementar su propio runtime.

## Benchmarks y rendimiento

Rendimiento medido en MacBook Air M1 (2020), 16 GB, 4 hilos, llama.cpp b12845 (CPU). Porcentajes: neoncoder como porcentaje de llama.cpp.

| Modelo | Quant | Fichero | Prompt pp512 (tok/s) neoncoder / llama.cpp | Generación tg128 (tok/s) neoncoder / llama.cpp | Carga neoncoder / llama.cpp | Pico de memoria neoncoder / llama.cpp |
|---|---|---|---|---|---|---|
| Qwen2.5-Coder-0.5B | Q4_0 | 0,43 GB | 900 / 1090 (83 %) | 146,7 / 152,2 (96 %) | 0,09 s / 0,28 s | 0,38 GB / 0,83 GB |
| Qwen2.5-Coder-1.5B | Q4_0 | 1,07 GB | 262 / 274 (96 %) | 53,8 / 58,2 (92 %) | 0,16 s / 0,45 s | 0,96 GB / 2,05 GB |
| Qwen2.5-Coder-3B | Q4_0 | 2,00 GB | 117 / 130 (90 %) | 29,7 / 30,7 (97 %) | 0,31 s / 0,84 s | 1,85 GB / 3,87 GB |
| Qwen2.5-Coder-7B | Q4_0 | 4,43 GB | 45 / 55 (81 %) | 13,3 / 13,9 (96 %) | 0,69 s / 1,64 s | 4,15 GB / 8,72 GB |
| DeepSeek-Coder-1.3B | Q8_0 | 1,43 GB | 282 / 249 (113 %) | 42,5 / 41,5 (102 %) | 0,25 s / 1,57 s | 1,38 GB / 3,14 GB |
| GLM-4-9B-0414 | Q4_0 | 5,48 GB | 30 / 38 (80 %) | 10,3 / 10,9 (94 %) | 2,04 s / 4,23 s | 5,14 GB / 8,96 GB |
| Qwen3-0.6B | Q8_0 | 0,64 GB | 739 / 771 (96 %) | 88,7 / 86,2 (103 %) | 0,11 s / 0,76 s | 0,67 GB / 1,57 GB |
| Qwen3-1.7B | Q8_0 | 1,83 GB | 283 / 290 (98 %) | 31,7 / 31,1 (102 %) | 0,38 s / 2,32 s | 1,86 GB / 3,78 GB |

Precisión numérica (logits de un prompt de código de 34 tokens, 57 para DeepSeek, GLM-4 y Qwen3, frente a un cálculo float64 exacto del mismo modelo cuantizado):

| Modelo | neoncoder por defecto: error / KL / top-1 | neoncoder `--precise`: error / KL | llama.cpp por defecto: error / KL / top-1 | Mismo siguiente token que llama.cpp |
|---|---|---|---|---|
| Qwen2.5-Coder-0.5B | 1,9 % / 1,5e-03 / 100 % | 0,00009 % / 5e-12 | 2,1 % / 2,8e-03 / 100 % | 100 % |
| Qwen2.5-Coder-1.5B | 1,3 % / 1,2e-03 / 100 % | 0,00007 % / 5e-12 | 1,6 % / 6,8e-04 / 100 % | 100 % |
| Qwen2.5-Coder-3B | 3,3 % / 2,1e-03 / 100 % | 0,00010 % / 3e-12 | 3,3 % / 1,7e-03 / 97 % | 97 % |
| Qwen2.5-Coder-7B | 1,1 % / 8,7e-05 / 100 % | 0,00006 % / 9e-13 | 1,6 % / 2,2e-04 / 100 % | 100 % |
| DeepSeek-Coder-1.3B | 1,7 % / 8,5e-05 / 100 % | 0,00010 % / 4e-13 | 2,4 % / 1,0e-04 / 100 % | 100 % |

Datos adicionales: Qwen3-4B en Q4_K_M presenta KL 3,2e-04 frente a 8,4e-03 de llama.cpp en modo por defecto, top-1 del 100 % frente al 98 %, generación 21,7 frente a 21,3 tok/s, memoria 2,53 frente a 5,34 GB y carga 0,03 frente a 2,89 s; su velocidad de procesamiento de prompt está pendiente de remedición tras los nuevos kernels Q4_K/Q6_K. En Qwen3, el autor atribuye el mayor error del modo por defecto (respecto a Qwen2.5) a las activaciones del modelo, no al motor.

## Requisitos de hardware

- Plataforma obligatoria: CPU ARM64 con NEON (Apple Silicon en macOS o AArch64 Linux). No hay backend GPU.
- VRAM: no aplica; el consumo es de RAM del sistema. Pico de RSS medido: 0,38 GB (0.5B Q4_0), 0,96 GB (1.5B Q4_0), 1,85 GB (3B Q4_0), 4,15 GB (7B Q4_0), 5,14 GB (GLM-4-9B Q4_0), 2,53 GB (Qwen3-4B Q4_K_M).
- GPU recomendadas: no aplica; el motor es solo CPU. Para GPU conviene llama.cpp u otro backend.
- Cabe en cualquier Apple Silicon con RAM suficiente: un M1 de 16 GB ejecuta con holgura modelos de hasta 7B en Q4_0 y GLM-4-9B en Q4_0; un equipo de 8 GB se limita a modelos de 0,5B-3B en Q4_0.
- Despliegue: binario único compilado con `make`; modo CLI (`--chat`, `-p`), modo servidor con API compatible con OpenAI en 127.0.0.1:8080. No hay integración con vLLM, TGI ni Ollama.
- Throughput medido (M1, 4 hilos): hasta 900 tok/s de prompt en 0.5B Q4_0 y 146,7 tok/s de generación; 45 tok/s de prompt y 13,3 tok/s de generación en 7B Q4_0; 30/10,3 tok/s en GLM-4-9B Q4_0.
- Latencia de arranque: 0,09 s (0.5B) a 2,04 s (GLM-4-9B).

## Comparativa con modelos similares

| Motor | Plataformas | Backend GPU | Formatos y cuantizaciones | Memoria (7B Q4_0) | Carga (7B Q4_0) | Licencia |
|---|---|---|---|---|---|---|
| neoncoder | macOS Apple Silicon, AArch64 Linux | No | GGUF Q4_0, Q8_0, Q4_K_M (cobertura limitada) | 4,15 GB | 0,69 s | MIT |
| llama.cpp | Multiplataforma (x86, ARM, macOS, Linux, Windows) | Sí (CUDA, Metal, Vulkan y otros) | GGUF amplio, decenas de cuantizaciones | 8,72 GB | 1,64 s | MIT |
| MLX | Apple Silicon | Metal | Pesos MLX (no GGUF) | No disponible | No disponible | MIT |

Frente a llama.cpp, neoncoder gana en memoria (43-57 % del RSS), tiempo de carga (0,69 s frente a 1,64 s en el 7B) y precisión en modo `--precise`, y empata o supera en generación (96-103 %), pero pierde en procesamiento de prompt en Q4_0 (80-96 %) y carece de backend GPU y de cobertura amplia de cuantizaciones. No se dispone de datos de MLX en la información proporcionada.

## Limitaciones y advertencias

- El repositorio no contiene pesos: es documentación y benchmarks de un motor. Los modelos descargados se rigen por sus propias licencias (Qwen3 es Apache 2.0 según la model card; el resto debe consultarse en su página).
- Solo CPU ARM64 con NEON: no funciona en x86, ni en ARM sin NEON, ni con aceleración GPU.
- Cobertura de cuantizaciones limitada a Q4_0, Q8_0 y Q4_K_M (Q4_K/Q6_K en desarrollo); el autor recomienda llama.cpp para el resto de formatos.
- Procesamiento de prompt más lento que llama.cpp en todos los modelos Q4_0 medidos (80-96 %).
- Todas las cifras proceden de un único equipo (MacBook Air M1, 16 GB, 4 hilos) y de un solo autor; no hay verificación independiente publicada.
- El modo por defecto introduce error de cuantización mayor que `--precise` (KL 1e-3 a 1e-5 frente a ~1e-12); para tareas sensibles a la precisión numérica hay que usar `--precise`, con el coste de velocidad correspondiente.
- La divergencia de texto greedy frente a llama.cpp se produce en empates cercanos: 3 de 5 prompts idénticos en el 7B y 341 de 546 tokens iguales en el 0.5B.
- No hay datos sobre sesgos, alucinación o idiomas: dependen exclusivamente del modelo GGUF cargado.
- La API compatible con OpenAI se sirve en 127.0.0.1:8080; no se documentan autenticación ni opciones de exposición en red.
- Proyecto con 0 descargas y 0 likes en el momento de la consulta: madurez y soporte comunitario no verificables.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Kadasiddha/neoncoder
- Código fuente: https://github.com/Kadasiddha/neoncoder
- GGUF de Qwen2.5-Coder-7B-Instruct: https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct-GGUF
- Gráfica de tokens por modelo: https://raw.githubusercontent.com/Kadasiddha/neoncoder/main/docs/images/tokens_per_model_light.svg
- Gráfica de tokens frente a tamaño: https://raw.githubusercontent.com/Kadasiddha/neoncoder/main/docs/images/tokens_vs_size_light.svg
