# AegonInfer/granite-4.2-3b-aegon

## Resumen

AegonInfer/granite-4.2-3b-aegon es un empaquetado en formato propietario `.aegon` v1 del modelo base ibm-granite/granite-4.2-3b, publicado por AegonInfer para su motor de inferencia on-device Aegon, orientado a Android con aceleracion por Vulkan (GPU Adreno) y Hexagon v75 NPU. El fichero incluido, `Granite-4.2-3B-S.aegon` (2,06 GB), contiene una cuantizacion simetrica de 4 bits con grupos de 32 elementos (`Q4_G32`, 4,5 bits por peso) obtenida directamente de los safetensors BF16 oficiales del modelo original.

El modelo subyacente es un decoder denso de 40 capas con GQA (40 cabezas de query y 8 de KV), SwiGLU, tamano oculto 2560, tamano intermedio 8192 y vocabulario de 100.352 tokens. La relevancia de esta variante reside en su orientacion a despliegue movil: los archivos alinean cada tensor a 128 bytes con config y tokenizador embebidos para arranque por `mmap` sin copia, y permite seleccionar backend Vulkan, Hexagon o Hybrid (prefill Vulkan + decode Hexagon) en Snapdragon 8 Gen 3.

Se publica bajo licencia Apache 2.0, con SHA-256 y `manifest.json` verificables. No es un modelo nuevo: es una distribucion cuantizada del Granite 4.2 3B de IBM, por lo que sus capacidades y limitaciones linguisticas coinciden con las del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder denso, 40 capas, GQA (40 Q / 8 KV heads), SwiGLU, hidden size 2560, intermediate size 8192 |
| Parametros totales | 3.000 millones (modelo base Granite 4.2 3B; diametro exacto de parametros no disponible) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada (los benchmarks se miden con `--max-ctx 2048`) |
| Tipos de cuantizacion | Q4_G32: simetrica grupo-32 4 bits SoA, 4,5 bits/peso, escalas FP16 alineadas a 128 bytes; RMSNorm en FP32 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.aegon` v1 (archivo zero-copy con tensores alineados a 128 bytes; derivado de safetensors BF16) |
| Vocabulario | 100.352 tokens |
| Tamano del repo | 3,6 GB (archivo `Granite-4.2-3B-S.aegon`: 2,06 GB) |

## Arquitectura y entrenamiento

La arquitectura corresponde integramente al modelo upstream ibm-granite/granite-4.2-3b (revision `4e9c275e232f10211ec88644d106a1f6a1b60e06`): un decoder denso de 40 capas con Grouped-Query Attention de 40 cabezas de query y 8 de key/value, FFN con activacion SwiGLU de dimension intermedia 8192 y embedding de 100.352 tokens. AegonInfer no aporta entrenamiento adicional; el trabajo es de cuantizacion y empaquetado.

La cuantizacion `q4` aplica un esquema simetrico de grupo 32 en todas las proyecciones lineales del tronco, con nibbles de 4 bits empaquetados y escalas FP16 cada 32 elementos alineadas a 128 bytes para carga directa en HVX, NEON y Vulkan, lo que suma 4,5 bits por peso efectivos. Las capas RMSNorm se mantienen en FP32. El formato `.aegon` v1 incrusta configuracion y tokenizador y alinea cada tensor a 128 bytes para arranque por `mmap` sin copia. El motor incluye decodificacion especulativa por n-gramas (`AEGON_SPECULATIVE=1`) sin drafter neuronal, y no dispone de vision encoder.

## Capacidades

- Generacion de texto autoregresiva con el tokenizador y vocabulario de 100.352 tokens del modelo base Granite 4.2 3B.
- Ejecucion on-device en Android con tres backends seleccionables: Vulkan (GPU Adreno 750), Hexagon v75 NPU y Hybrid (prefill en Vulkan, decode en Hexagon).
- Decodificacion especulativa por n-gramas integrada para acelerar decode (hasta 45,5 tok/s en la prueba Needle sobre Vulkan).
- Funcionamiento sin SDK propietario del fabricante de SoC.
- Capacidad text-only: no hay soporte de vision, audio ni multimodalidad.
- Soporte de tool calling, agentes o modo de razonamiento: no disponible en la informacion proporcionada.
- Cobertura multilingue: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente de texto integrado en aplicaciones Android: el archivo `.aegon` se carga por `mmap` con verificacion SHA-256 y se ejecuta sobre Vulkan o Hexagon con un pico de RSS de 1,87-2,11 GB, adecuado para terminales Snapdragon 8 Gen 3 con 12 GB o mas de RAM.
- Procesado local de documentos largos con ventana de 2.048 tokens: los benchmarks Needle y Needle_long muestran decenas de tok/s en decode con contexto soportado, util para resumen y extraccion de informacion sin enviar datos a la nube.
- Generacion de codigo y autocompletado en editor movil o portatil con GPU integrada compatible: el modelo base Granite se orienta a tareas de texto y codigo, y la decodificacion especulativa por n-gramas reduce la latencia en completados repetitivos.
- Chat sin conexion en dispositivos aislados o en campo: el despliegue completo es local, sin dependencias de red ni SDK de fabricante.
- Herramientas internas de pruebas comparativas entre backends: el mismo archivo sirve en `aegon-cli` con `--backend vulkan`, `--backend hexagon` o hibrido, lo que permite medir rendimiento por subsistema en un terminal de referencia S24 Ultra.
- Prototipos de agentes de un solo paso en movil: aunque la ficha no documenta tool calling, el modelo puede usarse como generador de texto para plantillas, resumenes y reescritura, con un presupuesto de memoria de 2,06 GB para pesos.
- Ensayo de despliegue de LLM cuantizado en NPU Hexagon: comparando los 51 tok/s de prefill en Hexagon frente a los 146 tok/s de Vulkan, se puede decidir el backend en funcion de si el patron de uso es corto (decode) o de prompts largos (prefill).

## Benchmarks y rendimiento

Resultados medidos por el autor en Samsung Galaxy S24 Ultra (SM-S928U1, Snapdragon 8 Gen 3, `--temp 0`, 160 tokens nuevos, `--max-ctx 2048`). Las columnas Prose, Needle y Needle_long indican decode en tok/s en formato `sin especulacion / con especulacion n-gram`.

| Backend | Prose | Needle | Needle_long | Needle prefill tok/s | Pico RSS |
|---|---|---|---|---|---|
| Vulkan | 22,9 / 24,3 | 21,2 / 45,5 | 18,9 / 31,3 | 146 | 2,07 GB |
| Hexagon | 19,3 / 20,5 | 16,8 / 30,4 | 11,6 / 17,9 | 51 | 1,87 GB |
| Hybrid | 19,2 / 19,6 | 17,0 / 30,9 | 13,8 / 19,2 | 144 | 2,11 GB |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- Memoria: el archivo de pesos ocupa 2,06 GB (1,92 GiB); pico de RSS medido de 1,87 GB en Hexagon, 2,07 GB en Vulkan y 2,11 GB en Hybrid, mas el margen del runtime Android.
- Hardware validado: Samsung Galaxy S24 Ultra con Snapdragon 8 Gen 3 (Adreno 750 con Vulkan 1.3 y Hexagon v75 NPU). Otros SoC no se mencionan en la ficha.
- Encaje en GPU consumer de escritorio: no disponible; el motor Aegon esta orientado a Android y no documenta backend CUDA o x86.
- Despliegue: Aegon Bench (Android, con descarga verificada por SHA-256) y `aegon-cli` mediante backend Vulkan o Hexagon. No se documentan exportaciones a vLLM, llama.cpp, Ollama o TGI.
- Rendimiento: hasta 45,5 tok/s de decode en Needle con especulacion sobre Vulkan; prefill de 146 tok/s en Vulkan frente a 51 tok/s en Hexagon.
- No requiere SDK propietario del fabricante para el funcionamiento de los tres backends.

## Comparativa con modelos similares

| Modelo | Parametros | Arquitectura | Contexto | Formato / motor | Licencia |
|---|---|---|---|---|---|
| AegonInfer/granite-4.2-3b-aegon | 3.000 M (Q4_G32, 4,5 bits/peso) | Denso 40 capas GQA SwiGLU | no disponible | `.aegon` / Aegon (Android Vulkan y Hexagon) | Apache 2.0 |
| ibm-granite/granite-4.2-3b | 3.000 M | Denso 40 capas GQA SwiGLU | no disponible | safetensors BF16 / ecosistema habitual | Apache 2.0 |
| Otras 3B para movil | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa mas directa es con el modelo base del que deriva: misma arquitectura y licencia, pero el empaquetado Aegon lo cuantiza a unos 4,5 bits por peso y lo restringe a terminales Android con Snapdragon 8 Gen 3, mientras que el upstream en BF16 requiere el ecosistema de inferencia convencional. Alternativas concretas de terceros de la misma categoria no estan recogidas en la informacion proporcionada.

## Limitaciones y advertencias

- La model card no aporta informacion sobre sesgos, toxicidad ni evaluaciones de seguridad; se heredan los del modelo base Granite 4.2 3B.
- Riesgo de alucinacion propio de un modelo de 3.000 millones de parametros en tareas factueltas y de razonamiento largo; los benchmarks publicados solo miden velocidad, no calidad.
- Los resultados de rendimiento corresponden exclusivamente a un terminal concreto (Snapdragon 8 Gen 3, Adreno 750, Hexagon v75) y con `--max-ctx 2048`; otros dispositivos pueden diferir.
- Al ser una cuantizacion Q4_G32, puede haber perdida de precision frente a los pesos BF16 originales; no se publican mediciones de degradacion.
- La ventana de contexto no se documenta; no se asuma soporte de contextos largos (milisegundos de busqueda de aguja solo se declaran para 2.048 tokens).
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar la atribucion al modelo upstream ibm-granite/granite-4.2-3b y conservar el aviso de licencia incluido (`./LICENSE`).
- El formato `.aegon` v1 es propietario de Aegon; no es portable a otros motores sin conversion, y el autor no publica herramientas de conversion distintas del propio archivo.
- La model card enlaza en el ejemplo de CLI un repositorio con nombre distinto (`AegonInfer/Granite-4.2-3B-S-aegon`); debe comprobarse que los enlaces de descarga apuntan al identificador correcto.
- El modelo es solo texto: no soporta imagenes, audio ni entrada multimodal.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/AegonInfer/granite-4.2-3b-aegon
- Modelo base: https://huggingface.co/ibm-granite/granite-4.2-3b
- Motor Aegon: https://aegoninfer.dev
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Ficheros asociados en el repo: `LICENSE`, `manifest.json`, `BENCHMARKS.md` (seccion O1) y `Granite-4.2-3B-S.aegon`
