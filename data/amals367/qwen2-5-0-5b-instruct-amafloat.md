# AmaLS367/Qwen2.5-0.5B-Instruct-AmaFloat

## Resumen

Qwen2.5-0.5B-Instruct-AmaFloat es una distribucion del checkpoint Qwen2.5-0.5B-Instruct de Alibaba Qwen, reempaquetado por AmaLS367 en el formato de compresion sin perdida AmaFloat. No es un ajuste fino ni una cuantizacion: los pesos BF16 se almacenan codificados con Huffman sobre el byte alto y el byte bajo en crudo, y se decodifican en registros dentro del kernel GEMV, de modo que los logits resultantes son identicos bit a bit a los del modelo original. El problema que resuelve es el coste de memoria y de ancho de banda en inferencia sobre GPU de gama baja: reduce el peso en disco de 988,1 MB a 664,6 MB (67,3 % del BF16) y la VRAM total de 1062 MiB a 806 MiB.

El modelo subyacente es un transformer decoder-only Qwen2 de 0,5 mil millones de parametros, con 896 dimensiones ocultas y capacidad conversacional mediante plantilla ChatML. Su relevancia es doble: por un lado demuestra una tecnica de compresion sin perdida aplicable a pesos BF16 ya entrenados; por otro, el repositorio solo es utilizable con el runtime propio AmaFloat escrito en Rust, no con transformers ni vLLM.

La ficha se centra en lo que el autor documenta. Cualquier dato no publicado se marca como no disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2), pesos BF16 comprimidos con Huffman canonico sobre el byte alto |
| Parametros totales | 0,5 mil millones (modelo base Qwen2.5-0.5B-Instruct) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No aplica: compresion sin perdida sobre BF16 (no es cuantizacion). El contenedor `.amaf` usa tamano de bloque 4096 |
| Idiomas soportados | Ingles (segun la model card; el modelo base Qwen2.5 soporta mas idiomas, pero esta ficha no lo documenta) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.amaf` (contenedor AmaFloat); los `model.safetensors` originales no se incluyen y deben reconstruirse con `amafloat decompress` |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only de la familia Qwen2 con 896 dimensiones ocultas y 0,5 mil millones de parametros, ajustado por instrucciones por Alibaba Qwen. Esta distribucion no modifica ni reentrena ningun peso: aplica compresion sin perdida sobre los tensores BF16. Un valor BF16 se descompone en byte alto (signo, exponente y bit superior de mantisa, con baja entropia en redes entrenadas, en torno a 2,6 bits) y byte bajo (casi uniforme). AmaFloat codifica el byte alto con un codigo Huffman canonico limitado en longitud y deja el byte bajo en crudo, con offsets de slice y tabla LUT en el contenedor.

La innovacion tecnica esta en la decodificacion: el kernel GEMV decodifica en registros con el mismo orden de evaluacion FMA que el kernel BF16 plano, lo que garantiza identidad bit a bit. El binario `amafloat verify` decodifica los 290 tensores y comprueba la coincidencia con los bytes originales. El megakernel persistente (`amafloat-run --hz`) mantiene los pesos codificados en VRAM y ejecuta el paso completo de decodificacion de Qwen2 en un unico lanzamiento CUDA, con batch 1. No se documenta en la informacion disponible el volumen de tokens de entrenamiento ni la composicion del dataset del modelo base.

## Capacidades

- Generacion de texto y conversacion multi-turno mediante plantilla ChatML (`--chat`).
- Razonamiento basico y respuesta a instrucciones heredados del ajuste de Qwen2.5-0.5B-Instruct.
- Generacion de codigo y matematicas a nivel de modelo pequeno (sin cifras de benchmark publicadas en esta ficha).
- Soporte de tool calling y function calling: no documentado en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no documentadas.
- Capacidades multilingues: la model card declara solo ingles.
- Capacidades especiales: ninguna adicional (sin vision, sin audio, sin modo thinking documentado). El valor diferencial es el almacenamiento comprimido sin perdida y la decodificacion en el megakernel.

## Casos de uso

- Inferencia en GPU de portatil con poca VRAM: el modelo completo ocupa 806 MiB en el megakernel, lo que permite ejecutarlo en una RTX 3050 Laptop de 4 GB con margen para el contexto y el estado del decodificador.
- Despliegue en entornos con almacenamiento limitado: el contenedor `.amaf` ocupa 664,6 MB frente a 988,1 MB del BF16, util para distribuir el modelo en imagenes de contenedor o dispositivos embebidos con disco reducido.
- Pruebas de paridad numerica: al ser bit-exacto, sirve para validar que una implementacion de inferencia reproduce exactamente los logits del checkpoint original, con `max |diff| = 0` en la ultima posicion.
- Reconstruccion del checkpoint original: `amafloat decompress` regenera `model.safetensors` byte a byte para usarlo en transformers, vLLM o cualquier otro runtime.
- Prototipado de asistentes conversacionales ligeros: con `--chat` y plantilla ChatML se puede montar un chatbot de bajo coste en local para pruebas de integracion.
- Investigacion sobre compresion de pesos: el repositorio y el paper tecnico del proyecto permiten evaluar la tecnica Huffman sobre otros checkpoints BF16 de la familia Qwen2.5 (el autor publica benchmarks de seis modelos).
- Evaluacion de rendimiento en hardware modesto: con 163,2 tok/s de decodificacion en una RTX 3050 Laptop a 40 W, es adecuado para medir latencia en escenarios de borde.

## Benchmarks y rendimiento

Datos publicados por el autor, medidos en NVIDIA GeForce RTX 3050 Laptop GPU (4 GB, sm_86, ~172 GB/s de pico medido, limite de 40 W).

| Metrica | BF16 `.safetensors` | AmaFloat `.amaf` + `--hz` | Delta |
|---|---|---|---|
| Decodificacion (400 tok, 3 ejecuciones intercaladas, GPU a 55 °C) | 152,9 tok/s | 163,2 tok/s (161,5–164,5) | +6,7 % |
| VRAM total | 1062 MiB | 806 MiB | −256 MiB |
| Pesos GEMV en VRAM | 942 MiB | 664 MiB | −30 % |
| Perplejidad WikiText-2 (1023 tokens) | 8,2040 | 8,2040 | identica |
| Logits en ultima posicion | — | identicos bit a bit | max \|diff\| = 0 |
| Tamano en disco | 988,1 MB | 664,6 MB | 67,3 % |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 806 MiB en el megakernel con `--hz`; 1062 MiB si se decodifica el `.amaf` a BF16 en carga (mismo consumo que el checkpoint original).
- GPU recomendadas: cualquier NVIDIA con compute capability sm_86 o superior (serie RTX 30, RTX 40, A100, H100). El autor valida en RTX 3050 Laptop de 4 GB.
- Cabe en GPU de consumo: si, en cualquier GPU NVIDIA sm_86+ con al menos 1 GB de VRAM libre para el modo comprimido.
- Opciones de despliegue: exclusivamente el runtime AmaFloat (Rust, `amafloat-run` y `amafloat`). No es compatible con transformers, vLLM, llama.cpp, Ollama ni TGI sin reconstruir antes el `.safetensors` con `amafloat decompress`.
- Latencia y throughput: 163,2 tok/s de decodificacion con batch 1 en RTX 3050 Laptop a 40 W; el autor no publica cifras de prefill ni de otros hardware.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato y runtime | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-0.5B-Instruct-AmaFloat | 0,5 B | no disponible | `.amaf`, solo runtime AmaFloat | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen2.5-0.5B-Instruct (original) | 0,5 B | no disponible en esta ficha | safetensors, transformers/vLLM/llama.cpp | Apache 2.0 | Hugging Face, ampliamente adoptado |
| Otros modelos de ~0,5 B con cuantizacion GGUF | 0,5 B | variable | GGUF, llama.cpp/Ollama | variable | amplia |

La comparativa de rendimiento frente a alternativas no esta disponible: el autor solo compara contra el propio checkpoint BF16 del mismo modelo, no contra otros modelos.

## Limitaciones y advertencias

- El formato `.amaf` no lo leen transformers ni vLLM; requiere compilar el runtime Rust de AmaFloat.
- El megakernel exige GPU NVIDIA sm_86+ y decodifica con batch 1, por lo que no sirve para servir cargas concurrentes.
- La model card esta truncada en el apartado de caveats; pueden existir restricciones adicionales no recogidas aqui.
- El modelo base es de 0,5 B: capacidad de razonamiento y conocimiento limitada, con riesgo alto de alucinacion en dominios especializados.
- Idioma declarado: solo ingles; el uso en castellano no esta validado por el autor.
- Sesgos: no documentados en la informacion disponible; hereda los del checkpoint Qwen2.5-0.5B-Instruct.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base y del runtime AmaFloat por separado.
- Repositorio con 0 descargas y 0 likes: madurez y soporte de la comunidad no demostrados.
- El checkpoint original `model.safetensors` no se incluye; hay que reconstruirlo para usarlo fuera del runtime AmaFloat.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AmaLS367/Qwen2.5-0.5B-Instruct-AmaFloat
- Repositorio del runtime AmaFloat: https://github.com/AmaLS367/AmaFloat
- Benchmarks de los seis modelos: https://github.com/AmaLS367/AmaFloat/blob/master/docs/model-benchmarks.md
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct/blob/main/LICENSE
