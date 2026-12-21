# infosave/Qwen3.8-27B-NVG-0.55bpw-Experimental-cmf

## Resumen

Qwen3.8-27B-NVG-0.55bpw-Experimental-cmf es una cuantizacion experimental del modelo Qwen/Qwen3.8-27B de 27.000 millones de parametros, publicada por el usuario infosave. Utiliza un formato propietario denominado CMF (cortiq model format) y un metodo de compresion llamado NVG (binary low-rank con factores ±1 y escalas de fila, columna y rango en 16 bits), que reduce las proyecciones de las capas a 0,55 bits por peso. El archivo completo ocupa 4,89 GB, aproximadamente 5,6 veces menos que la version q8_2f del modelo base (27,38 GB), lo que permite ejecutar un modelo de 27B en GPU de consumo con 24 GB de VRAM.

El modelo se ha entrenado con 31 millones de tokens usando como profesor las propias salidas q8_2f del modelo base, y se distribuye bajo licencia Apache 2.0. Su relevancia radica en explorar los limites de la cuantizacion sub-1-bit en modelos grandes: demuestra que es posible comprimir agresivamente y mantener velocidades de decodificacion de 90-93 tok/s en una RTX PRO 6000 Blackwell con CUDA, aunque el autor advierte explicitamente de que se trata de un modelo experimental que no funciona de forma fiable en respuestas largas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen3.8-27B), cuantizado con NVG (binary low-rank) |
| Parametros totales | 27B (modelo base); pesos almacenados en 4,89 GB (1,43 bits por peso efectivos) |
| Parametros activos | no disponible (no se indica que el modelo base sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVG 0.55 bits por peso en las 397 proyecciones de capa; embedding y head en q8_2f; draft de decodificacion especulativa en q8_2f; 3 proyecciones en q8_2f; tensores pequenos en f16 |
| Idiomas soportados | en, ru, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | CMF (cortiq model format), archivo qwen38-27b-nvg055-31m.cmf |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.8-27B y aplica NVG, un esquema de cuantizacion binaria de bajo rango que conserva el layout de LittleBit (factores ±1 con escalas de fila, columna y rango en 16 bits). A diferencia de LittleBit, cuyos signos se derivan solo de los pesos mediante Dual-SVID y cuyas escalas requieren un ajuste de rango-1 seguido de un entrenamiento intensivo, NVG obtiene los signos a partir de las activaciones de la propia capa y resuelve las escalas de forma cerrada, seguido de un entrenamiento ligero. El autor reporta que, sin entrenamiento, NVG alcanza una perplejidad de 656 frente a 2.719.570 de LittleBit en Qwen3.5-0.8B a 1,0 bit (q8_2f de referencia: 24,27), una reduccion de 4.143 veces.

El entrenamiento de esta cuantizacion concreta se realizo con 31 millones de tokens usando las salidas q8_2f del propio modelo base como profesor, en una sola GPU. El archivo incluye ademas un draft de decodificacion especulativa en q8_2f (0,425 GB) que no ha sido entrenado. El desglose de bits por peso del archivo completo es de 1,43 bits: 0,547 bits en las 397 proyecciones NVG (1,648 GB), 8,00 bits en embedding y head sin atar (2,544 GB), 8,01 bits en el draft (0,425 GB), 8,00 bits en 3 proyecciones que el codificador rechazo (0,210 GB) y 0,067 GB en tensores f16 pequenos, tokenizador y directorio.

## Capacidades

- Generacion de texto en ingles, ruso y chino.
- Respuestas factuales cortas: el autor indica que "las respuestas factuales cortas pueden ser correctas" (por ejemplo, "The capital of France is Paris").
- Generacion de codigo con forma sintactica correcta: produce firmas tipadas y docstrings, aunque el autor senala que las respuestas largas repiten y contienen errores logicos.
- Capacidad multilingue limitada a en, ru, zh, con errores factuales frecuentes (el ejemplo de la model card muestra "Yerevan" como capital de Rusia en ingles y "Djakarta" en ruso).
- Modo think: el CLI de cortiq expone el flag `--no-think`, lo que indica que el modelo base soporta etiquetas think; en esta cuantizacion el autor recomienda ejecutar con `--no-think`.
- Decodificacion especulativa: el archivo incluye un draft en q8_2f no entrenado para acelerar la generacion.
- No se documentan capacidades de tool calling, function calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Evaluacion de tecnicas de cuantizacion sub-1-bit: el modelo sirve como banco de pruebas para comparar NVG frente a LittleBit, GPTQ q2tp y q8_2f en perplejidad y velocidad, con datos publicados de WikiText-2, C4 y codigo Rust.
- Entrenamiento adicional (fine-tuning) de cuantizaciones extremas: el autor lo ofrece explicitamente para "entrenar mas", ya que el checkpoint parte de solo 31 M tokens de entrenamiento y puede mejorarse con presupuestos mayores.
- Inferencia en GPU de consumo con 24 GB: con 4,89 GB de archivo y 55-58 tok/s en una RTX A5000, permite experimentar con un modelo de 27B en hardware que no podria cargar la version q8_2f de 27,38 GB.
- Comparacion de backends CUDA frente a Vulkan: el modelo incluye mediciones de decodificacion y prefill en ambos backends (90-93 tok/s CUDA frente a 62 tok/s Vulkan en RTX PRO 6000 Blackwell), util para validar kernels de inferencia.
- Investigacion sobre decodificacion especulativa en formatos comprimidos: el draft q8_2f incluido permite medir el impacto de la especulacion en un modelo con capas a 0,55 bits.
- Demostraciones de limites de compresion: para articulos o charlas tecnicas que ilustren el coste en calidad de la cuantizacion extrema, con ejemplos concretos de aciertos y fallos documentados por el autor.
- No es adecuado para atencion al cliente, generacion de codigo en produccion ni tareas que requieran respuestas largas fiables, segun la propia advertencia del autor.

## Benchmarks y rendimiento

Perplejidad en ventanas de 512 tokens (menor es mejor). El "chat test" son las propias respuestas de q8_2f a 118 prompts en ingles y ruso, por lo que q8_2f puntua muy bajo en esa prueba.

| Conjunto | q8_2f (27,38 GB) | GPTQ q2tp (11,41 GB) | Este archivo (4,89 GB) |
|---|---:|---:|---:|
| chat test (19 ventanas) | 3,18 | no medido | 12,33 |
| WikiText-2 (12 ventanas) | 8,48 | 9,57 | 23,38 |
| WikiText-2 (64 ventanas) | 8,37 | 9,51 | 24,98 |
| C4 validation (64 ventanas) | 12,51 | 14,06 | 42,60 |
| cortiq docs (32 ventanas) | 7,97 | 9,57 | 58,95 |
| cortiq Rust code (32 ventanas) | 4,11 | 4,63 | 15,05 |

Velocidad (cortiq bench, un stream):

| Hardware | Modo | CUDA | Vulkan |
|---|---|---:|---:|
| RTX PRO 6000 Blackwell 96 GB (cortiq 0.9.10) | decode | 90-93 tok/s | 62 tok/s |
| RTX PRO 6000 Blackwell 96 GB | prompt de 4096 tokens | 618 tok/s, primer token 6,6 s | 64 tok/s, 64,4 s |
| RTX A5000 24 GB (cortiq 0.8.98) | decode | 55-58 tok/s | 44 tok/s |
| RTX A5000 24 GB | prompt de 4096 tokens | 282 tok/s, primer token 14,5 s | 48 tok/s, 84,8 s |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo pesa 4,89 GB; el autor lo ejecuta en una RTX A5000 de 24 GB con CUDA y en una RTX PRO 6000 Blackwell de 96 GB. No se indica el minimo de VRAM necesario, pero el tamano del archivo sugiere que cabe en GPUs de 8-12 GB con overhead de contexto.
- GPU recomendadas: RTX PRO 6000 Blackwell (medida con CUDA y Vulkan) y RTX A5000 24 GB (medida con CUDA). Compatible con backends CUDA 12.x y Vulkan.
- GPU de consumo: el autor no confirma compatibilidad con GPUs de consumo concretas; el archivo de 4,89 GB cabe en tarjetas de 8 GB o superiores en teoria, pero no hay mediciones publicadas.
- Opciones de despliegue: cortiq-cli (Rust, crate cortiq-core), version 0.8.54 o superior; CUDA requiere 0.8.98 o superior y compilar con `--features cuda`, con `CMF_GPU=cuda`. Vulkan esta soportado. En Mac no hay kernel Metal para este formato y se ejecuta en CPU sin mediciones.
- Latencia y throughput: 90-93 tok/s en decodificacion y 618 tok/s en prefill de 4096 tokens con CUDA en RTX PRO 6000 Blackwell; 55-58 tok/s y 282 tok/s en RTX A5000.
- Formato no compatible con llama.cpp, vLLM, Ollama ni TGI en la informacion disponible: solo cortiq.

## Comparativa con modelos similares

| Modelo | Parametros | Tamano en disco | Bits por peso | Licencia | Formato | Rendimiento |
|---|---|---|---|---|---|---|
| Este archivo (NVG 0.55bpw) | 27B | 4,89 GB | 1,43 bits efectivos (0,55 en capas) | Apache 2.0 | CMF | PPL WikiText-2: 23,38-24,98 |
| Qwen3.8-27B q8_2f | 27B | 27,38 GB | 8 bits | Apache 2.0 | q8_2f | PPL WikiText-2: 8,37-8,48 |
| Qwen3.8-27B GPTQ q2tp | 27B | 11,41 GB | ~2-3 bits | Apache 2.0 | GPTQ | PPL WikiText-2: 9,51-9,57 |
| LittleBit (referencia metodologica) | 0,8B en la comparativa del autor | no disponible | 1,0 bit | no disponible | contenedor propio | PPL 2.719.570 sin entrenamiento |
| NVG sobre Qwen3.5-0.8B (comparativa del autor) | 0,8B | no disponible | 1,0 bit | no disponible | contenedor propio | PPL 656 sin entrenamiento |

La comparativa muestra que este archivo sacrifica calidad de forma sustancial frente a q8_2f y GPTQ q2tp (perplejidad 2,4-2,9 veces mayor que q2tp en WikiText-2) a cambio de un tamano 2,3 veces menor que q2tp y 5,6 veces menor que q8_2f.

## Limitaciones y advertencias

- El autor advierte explicitamente: "Experimental, not a working model". Las respuestas factuales cortas pueden ser correctas y el codigo tiene la forma adecuada, pero las respuestas largas repiten y contienen errores factuales y logicos.
- Ejemplos documentados de fallos: "The capital of Russia is Yerevan", "Столицей России является Джакарта", "2 + 2 = 3" en ingles (aunque acierta en ruso), y una funcion Fibonacci que no completa la recurrencia en 96 tokens.
- Riesgo alto de alucinacion: el autor documenta nombres inventados ("Blue Light (Blight)") y asociaciones erroneas ("Paris as the capital of the United Kingdom").
- Perplejidad muy superior a la del modelo base en todos los conjuntos medidos (hasta 7,4 veces mayor en cortiq docs: 58,95 frente a 7,97).
- El "0.55 bits" solo aplica a las capas comprimidas; el archivo completo es de 1,43 bits por peso.
- Idiomas limitados a en, ru, zh; no hay informacion sobre otros idiomas.
- Longitud de contexto no disponible; las pruebas del autor usan ventanas de 512 tokens y prompts de hasta 4096 tokens.
- La decodificacion especulativa incluida (draft q8_2f) no ha sido entrenada.
- Dependencia de un runtime propietario (cortiq-cli) y un formato no estandar (CMF); sin soporte en llama.cpp, vLLM, Ollama ni TGI segun la informacion disponible. En Mac no hay kernel Metal.
- Licencia Apache 2.0 permite uso comercial, pero la calidad del modelo lo desaconseja para produccion segun el propio autor.
- Solo 38 descargas y 1 like en el momento de la consulta; comunidad muy reducida.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/infosave/Qwen3.8-27B-NVG-0.55bpw-Experimental-cmf
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Repositorio cortiq/cmf: https://github.com/infosave2007/cmf
- Releases de cortiq: https://github.com/infosave2007/cmf/releases
- Crate cortiq-core: https://crates.io/crates/cortiq-core
- Perfil del autor: https://huggingface.co/infosave
- Paper LittleBit: https://arxiv.org/abs/2506.13771
- Paper NanoQuant: https://arxiv.org/abs/2602.06694
