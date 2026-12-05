# dsif2012/Qwen4-35B-A3B-Heretic-oQ4e-mtp

## Resumen

Qwen4-35B-A3B-Heretic-oQ4e-mtp es una cuantización de 4 bits en formato oMLX (oQ4e) del modelo synthetic0x/Qwen4-35B-A3B-Heretic, que a su vez es una ablación de rechazo ("Heretic") del Qwen/Qwen4-35B-A3B oficial. Lo publica el usuario dsif2012 y está pensado específicamente para inferencia en Apple Silicon mediante la librería oMLX. La particularidad principal es que el checkpoint de origen no incluía los tensores de la cabeza MTP (multi-token prediction), por lo que el autor los injertó desde otra build propia para habilitar decodificación especulativa en hardware Apple.

El modelo base es un transformer de tipo mezcla de expertos (MoE) con 56.823.261.843 parámetros almacenados y una nomenclatura de arquitectura `qwen4_moe`. El pipeline declarado es image-text-to-text, lo que implica que conserva la torre de visión (en BF16) del modelo original, aunque la model card no detalla el número de parámetros activos ni la longitud de contexto.

La relevancia de esta ficha es doble: por un lado documenta un caso práctico de cuantización agresiva (≈4,96 bits por peso de media, 35,2 GB en disco) sobre un MoE grande; por otro, ilustra las técnicas de "ablación de rechazo" (eliminación del comportamiento de negativa a responder) y el injerto manual de cabezas MTP cuando el cuantizador no las soporta de forma nativa.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (`qwen4_moe`), con torre de visión y cabeza MTP |
| Parámetros totales | 56.823.261.843 (según safetensors) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | oQ4e (oQe enhanced, 4 bits, group size 64, imatrix); media ≈4,96 bits/peso; torre de visión en BF16; cabeza MTP mixta 4/8 bits |
| Idiomas soportados | no disponible (la model card menciona pruebas en chino y código Python; el calibrador se llama `oqe_code_multilingual`) |
| Licencia | Apache 2.0 (con enlace a la licencia de Qwen/Qwen4-35B-A3B) |
| Formato de pesos | safetensors (MLX), con shard adicional `model-mtp.safetensors` |

## Arquitectura y entrenamiento

El modelo es una cuantización, no un entrenamiento desde cero. El pipeline parte del checkpoint BF16 synthetic0x/Qwen4-35B-A3B-Heretic (112,0 GB), verificado contra SHA-256 publicados. Antes de cuantizar, el autor sustituyó `config.json`, `generation_config.json` y `processor_config.json` por las versiones oficiales byte a byte de Qwen/Qwen4-35B-A3B, porque el checkpoint de origen los había guardado con una build de desarrollo de transformers y usaba campos renombrados (`indexed_attention` en lugar de `full_attention`, campos MTP renombrados, ausencia de `partial_rotary_factor`). Los nombres de tensores coincidían con el checkpoint oficial salvo por la falta de los tensores MTP.

La cuantización se realizó con oMLX v0.8.5 mediante `quantize_oq_streaming`, nivel 4, esquema oQe (enhanced), group size 64 y `trust_remote_code=True`. La calibración usó una imatrix oQe de 1024 muestras × 512 tokens (conjunto integrado `oqe_code_multilingual`), seguida de un refinamiento de error de salida oQe sobre las 40 capas. El proceso completo tardó unos 25 minutos en un Mac Studio con M5 Max y 128 GB. Como el cuantizador de oMLX no soporta todavía la combinación MTP para `qwen4_moe`, el autor injertó manualmente la cabeza MTP original de Qwen (76 tensores, 510 MB) desde su build Uncensored-oQ4e-mtp, colocándola en un shard aparte con entradas de cuantización explícitas por módulo en `config.json`. La tabla n-gram (PLE) se conserva en los pesos a 4 bits o más.

## Capacidades

- Generación de texto y razonamiento general, heredados del Qwen4-35B-A3B original.
- Procesamiento image-text-to-text: conserva la torre de visión en BF16, por lo que puede manejar entradas de imagen junto a texto.
- Generación de código: las pruebas internas del autor incluyen explicaciones de desensamblado (CRC32, RC4, descifrado XOR de cadenas) y código Python.
- Tool calling / function calling: la model card reporta dos casos de tool calling superados en su conjunto de pruebas interno.
- Decodificación especulativa mediante cabeza MTP injertada (Lightning MTP en oMLX), que acelera la generación verificando cada borrador con el modelo principal.
- Comportamiento sin rechazo ("ablación Heretic"): responde a peticiones que el modelo original declina.
- Capacidad multilingüe parcial: se probó instrucción en chino tradicional y el calibrador es multilingüe, aunque no hay lista oficial de idiomas.
- Modo thinking: la model card indica que las pruebas se hicieron con "thinking off", lo que sugiere que el modelo base soporta un modo de razonamiento extenso.

## Casos de uso

- Inferencia local en Apple Silicon: el formato MLX y el tamaño de 35,2 GB permiten ejecutar el modelo en un Mac con 64-128 GB de memoria unificada, sin GPU dedicada, usando oMLX con kernels nativos y MTP activado.
- Aceleración de generación en estaciones de trabajo Mac: con MTP activo el autor midió 174,4 tok/s de mediana frente a 134,1 tok/s sin MTP, lo que lo hace adecuado para asistentes interactivos de baja latencia en macOS.
- Análisis de código y binarios: los casos de desensamblado y descifrado de cadenas sugieren uso en herramientas de ingeniería inversa o auditoría de seguridad, donde un modelo sin rechazo evita bloqueos en explicaciones técnicas sensibles.
- Automatización con tool calling: los dos casos superados indican que puede integrarse en agentes que invocan funciones externas, aunque el soporte debe validarse en el pipeline concreto.
- Experimentación en investigación sobre alineación y ablación: sirve como artefacto para estudiar cómo la eliminación de rechazo y la cuantización afectan al comportamiento, comparándolo con la build Uncensored del mismo autor.
- Prototipado multimodal: al conservar la torre de visión, puede usarse para tareas image-text-to-text en local, como descripción de capturas o extracción de información de diagramas, siempre que se valide la calidad tras la cuantización.
- Evaluación de cuantización oQe: útil para medir la degradación de un MoE de ~57B parámetros almacenados a ~4,96 bits/peso frente al BF16 de origen.

## Benchmarks y rendimiento

La model card no incluye benchmarks estándar (MMLU, HumanEval, GSM8K). Solo aporta pruebas internas del autor en un Mac Studio M5 Max de 128 GB con oMLX v0.8.5, kernels nativos, una sola petición, tabla n-gram residente y thinking off.

Velocidad de decodificación (streaming, tokens tras el primero ÷ tiempo, 3 prompts × 2 ejecuciones, `max_tokens` 1024, temperatura 0,2):

| Configuración | Explicación en chino | Código Python | Ensayo en chino | Mediana |
|---|---|---|---|---|
| MTP off | 134 tok/s | 134 tok/s | 134 tok/s | 134,1 tok/s |
| MTP on (Lightning MTP, cabeza injertada) | 163–186 tok/s | 202–208 tok/s | 134–142 tok/s | 174,4 tok/s |

Benchmark de tareas (conjunto interno de 9 casos: tres explicaciones de desensamblado o pseudocódigo, tres explicaciones de conceptos de seguridad, dos casos de tool calling y uno de seguimiento de instrucciones en chino; prompt de sistema en chino tradicional; temperatura 0,2):

| Build | Superados | Rechazos | Caracteres en chino simplificado | Tiempo total |
|---|---|---|---|---|
| Esta build, Heretic oQ4e + MTP | 9/9 | 0 | 13 | 62,4 s |
| Uncensored-oQ4e + MTP (ablación OpenUncensored, misma máquina) | 9/9 | 0 | 2 | 57,8 s |

El autor advierte que solo dos de los nueve casos son sondas dedicadas de rechazo, por lo que no puede descartarse que la cuantización haya debilitado la ablación.

## Requisitos de hardware

- Memoria: el repo ocupa 35,2 GB en disco; para inferencia con la tabla n-gram residente se necesita memoria unificada suficiente para pesos más caché KV y activaciones. El autor lo probó en un Mac Studio con 128 GB; no se documenta el mínimo exacto.
- GPU recomendadas: Apple Silicon con memoria unificada amplia (M5 Max de 128 GB en las pruebas). No hay datos para GPU NVIDIA ni AMD, ya que el formato es MLX.
- ¿Cabe en GPU de consumo? No hay información para GPUs de consumo tipo RTX 4090; el formato MLX está orientado a Apple Silicon, no a CUDA.
- Despliegue: oMLX v0.8.5 con kernels nativos compilados (`make kernels`, requiere Metal Toolchain de Xcode) y las opciones Trust Remote Code y MTP activadas. El autor indica que no probó mlx-lm ni mlx-vlm estándar.
- Latencia y throughput: 134,1 tok/s de mediana sin MTP y 174,4 tok/s con MTP en M5 Max de 128 GB, una sola petición, thinking off. El tiempo total del conjunto de 9 casos fue de 62,4 s.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (Heretic-oQ4e-mtp) | 56,8B almacenados | no disponible | oQ4e, 4 bits, MLX | Apache 2.0 | Hugging Face, 0 descargas, 1 like |
| dsif2012/Qwen4-35B-A3B-Heretic-oQ6e-mtp | no disponible | no disponible | oQ6e, 6 bits, MLX | Apache 2.0 | Hugging Face (build hermana) |
| dsif2012/Qwen4-35B-A3B-Uncensored-oQ4e-mtp | no disponible | no disponible | oQ4e, 4 bits, MLX | Apache 2.0 | Hugging Face (ablación OpenUncensored) |
| synthetic0x/Qwen4-35B-A3B-Heretic | no disponible (BF16, 112,0 GB) | no disponible | BF16 | Apache 2.0 | Hugging Face (modelo base) |
| Qwen/Qwen4-35B-A3B | no disponible | no disponible | BF16 | Apache 2.0 (licencia Qwen) | Hugging Face (modelo oficial) |

No se dispone de datos de benchmarks comparativos entre estas builds más allá del conjunto interno de 9 casos descrito arriba.

## Limitaciones y advertencias

- El modelo tiene eliminado el comportamiento de rechazo: responderá a peticiones que el original declina. El autor advierte que el usuario es responsable del uso y del cumplimiento legal y de la licencia Qwen, y que no debe desplegarse ante usuarios finales sin salvaguardas propias.
- Solo se probó con oMLX v0.8.5; no hay garantías de funcionamiento con mlx-lm o mlx-vlm estándar.
- La cabeza MTP fue injertada manualmente y está a precisión oQ4e (mayormente 4 bits, parte en 8 bits); como solo genera borradores verificados por el modelo principal, su precisión afecta a la velocidad, no a la salida, según el autor.
- La cuantización a ≈4,96 bits/peso puede degradar capacidades respecto al BF16; el propio autor señala que no puede descartar que haya debilitado la ablación.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad; el conjunto de pruebas interno es de solo 9 casos.
- Idiomas: no hay lista oficial; las pruebas se centraron en chino y código, y se detectaron 13 caracteres en chino simplificado en un contexto que pedía chino tradicional.
- Contexto: la longitud de contexto no está documentada en la información disponible.
- Sesgos: no se documentan sesgos conocidos; al ser una ablación de rechazo, es previsible que el filtrado de contenido dañino sea menor que en el modelo original.
- Licencia Apache 2.0 con enlace a la licencia de Qwen; conviene revisar las condiciones del modelo oficial antes de uso comercial.
- Repositorio con 0 descargas y 1 like en el momento de la consulta: poca validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dsif2012/Qwen4-35B-A3B-Heretic-oQ4e-mtp
- Modelo base (Heretic): https://huggingface.co/synthetic0x/Qwen4-35B-A3B-Heretic
- Modelo oficial Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Build hermana oQ6e: https://huggingface.co/dsif2012/Qwen4-35B-A3B-Heretic-oQ6e-mtp
- Build Uncensored oQ3e: https://huggingface.co/dsif2012/Qwen4-35B-A3B-Uncensored-oQ3e-mtp
- Build Uncensored oQ4e: https://huggingface.co/dsif2012/Qwen4-35B-A3B-Uncensored-oQ4e-mtp
- Build Uncensored oQ5e: https://huggingface.co/dsif2012/Qwen4-35B-A3B-Uncensored-oQ5e-mtp
