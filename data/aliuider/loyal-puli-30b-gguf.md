# aliuider/Loyal-Puli-30B-GGUF

## Resumen

Loyal Puli 30B GGUF es una conversion cuantizada en formato GGUF del modelo ternario LoyalAI/Loyal-Puli-30B, realizada por aliuider. El modelo original tiene 27.861.592.576 parametros (etiquetado comercialmente como 30B), 52 capas y una ventana de contexto de 131K tokens, y esta orientado exclusivamente a generacion de texto. El empaquetado reduce los pesos ternarios a aproximadamente 1,8 bits por peso sin requerir re-cuantizacion destructiva, de modo que el checkpoint completo de 27,86B parametros cabe en tarjetas graficas de 8 GB de VRAM.

La relevancia de este lanzamiento radica en que permite ejecutar localmente un modelo de ~28B parametros en hardware de consumo (el autor lo probo en una portatil RTX 5050 de 8 GB) manteniendo fidelidad numerica respecto a la implementacion de referencia del checkpoint original. Para leer los tensores ternarios `PULI_T1` es necesario un fork de llama.cpp (github.com/aliuider/llama.cpp, rama puli-ternary): llama.cpp estandar no puede cargar el archivo. Se distribuye bajo la No Anthropic License v1.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de 52 capas con proyecciones ternarias empaquetadas (`PULI_T1`) y matriz Hadamard compartida de 512x512; tipo heredado de Muse Glimmer 1.5 30B |
| Parametros totales | 27.861.592.576 (etiquetado comercialmente como 30B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 131K tokens |
| Tipos de cuantizacion | `PULI_T1` (1.8125 bpw: 29 bytes por 128 pesos), `Q4_1` (k_proj, v_proj de 4 bits, head, embeddings repackados a 3 bits), `Q8_0` (v_proj de 8 bits); KV cache `q8_0` por defecto, opcionalmente `q4_0` |
| Idiomas soportados | no disponible |
| Licencia | No Anthropic License v1.0 (NAL); modelo base Muse Glimmer 1.5 30B bajo Apache 2.0 |
| Formato de pesos | GGUF de 7,5 GB con 1462 tensores (requiere fork de llama.cpp) |

## Arquitectura y entrenamiento

El modelo base, Muse Glimmer 1.5 30B de Meta (bajo Apache 2.0), se ha convertido a un formato ternario propietario a nivel de matriz: cada matriz de proyeccion ocupa 29 bytes por cada 128 pesos (26 bytes de trits en base 3 con 5 por byte, 2 bytes de ganancias empaquetadas y un `uint8` de log-scale). Cada matriz incluye tensores auxiliares `<name>.ref` (escala por fila en F16) y `<name>.d` (signo por canal de entrada en F16), y el modelo comparte una matriz `puli.hadamard` de 512x512 en F16. Las proyecciones `k_proj` y `v_proj` de 4 bits usan `Q4_1`, `v_proj` de 8 bits usa `Q8_0`, la cabeza usa `Q4_1` y los embeddings de 3 bits se reempaquetan a `Q4_1`.

No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens consumidos ni de tecnicas de RLHF o DPO aplicadas por el autor del modelo base. La model card del GGUF solo documenta la conversion y la validacion: la salida coincide con el runner de referencia en Python dentro del error numerico (coseno de logits 0.999928 y 0.999962; argmax y top-5 identicos; diferencia absoluta maxima 0,32 sobre logits de hasta 15,8). No es bit-identico por el redondeo en bf16 y las reducciones atomicas split-K.

## Capacidades

- Generacion de texto en modo conversacional (pipeline `text-generation`).
- Modo de razonamiento configurable mediante el parametro `reasoning_strength` en la plantilla de chat (`high` por defecto en el fork de llama.cpp, `low` para igualar el runner de referencia); la plantilla usa etiquetas think.
- Ventana de contexto de 131K tokens, con atencion de ventana deslizante segun la validacion de la model card ("past the sliding window").
- Soporte de plantilla de chat mediante `chat_template.jinja` que aplica automaticamente la CLI del fork.
- Inferencia en servidor HTTP con `llama-server` y cache KV cuantizado (`-ctk q8_0 -ctv q8_0`, opcionalmente `q4_0`).
- No es multimodal: el modelo es solo texto.
- No se documenta soporte de tool calling, function calling ni uso como agente multi-paso.

## Casos de uso

- Ejecucion local en portatiles con GPU de 8 GB: el checkpoint completo ocupa 7,5 GB y deja ~955 MiB libres con 50K de contexto y KV en `q8_0` en una RTX 5050 Laptop, permitiendo tener un modelo de ~28B en hardware de consumo sin recurrir a cuantizaciones agresivas adicionales.
- Servidores de inferencia con contexto largo: `llama-server` con `-c 50000 -fa on -ctk q8_0 -ctv q8_0` da acceso a hasta 131K tokens de contexto, adecuado para resumenes de documentos extensos o analisis de trazas largas.
- Prototipado y evaluacion de modelos ternarios: investigadores pueden reproducir el comportamiento del checkpoint original (coseno de logits > 0.9999 frente al runner de referencia) sin escribir codigo de cuantizacion propio.
- Inferencia por lotes en un solo equipo: con un pico de prefill de ~280-300 t/s (pp128) y ~23,5 t/s de generacion en la RTX 5050, es viable procesar prompts de distinta longitud de forma interactiva pero no como servicio de alta concurrencia.
- Despliegue en estaciones de trabajo sin H100 ni A100: el formato puede moverse a GPUs CUDA con arquitecturas sm_80, sm_86, sm_89 y sm_120a para las que el autor publica binario precompilado con cuBLAS incluido.
- Experimentacion con cuantizacion de cache KV: con KV `q4_0` se ahorran ~184 MiB a 50K de contexto a cambio de +1,7 % de perplejidad, lo que sirve para caracterizar el compromiso memoria/calidad en modelos ternarios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible (MMLU, HumanEval, GSM8K u otros no constan en la model card). Si se documentan mediciones de velocidad y memoria en una RTX 5050 Laptop con 8 GB y CUDA 13.3:

| Metrica | Valor |
|---|---|
| Generacion `tg64` | ~23,5 t/s |
| Prefill `pp128` | ~280-300 t/s |
| Contexto de 50K con KV `q8_0` | ~7,0 GB de VRAM, ~955 MiB libres |
| KV `q4_0` a 50K | -184 MiB de VRAM, +1,7 % de perplejidad |

Estas cifras varian entre un 10 % y un 20 % por termica de la GPU portatil.

## Requisitos de hardware

- VRAM: el archivo GGUF pesa 7,5 GB; con 50K de contexto y KV `q8_0` el uso medido es ~7,0 GB, dejando libre ~955 MiB. Con KV `q4_0` se ahorran ~184 MiB adicionales.
- GPU recomendadas: el autor proporciona binario CUDA precompilado para sm_80 (A100), sm_86 (RTX 3090/3080), sm_89 (RTX 4090/L40S) y sm_120a (RTX 50xx). Cabe en GPU de consumo como RTX 5050 Laptop de 8 GB.
- Opciones de despliegue: `llama-cli` y `llama-server` del fork github.com/aliuider/llama.cpp (rama puli-ternary), o compilacion desde fuentes de ese fork. No es compatible con llama.cpp estandar, Ollama, vLLM ni TGI.
- Latencia y throughput estimados: ~280-300 t/s de prefill (pp128) y ~23,5 t/s de generacion (tg64) en RTX 5050 Laptop de 8 GB con CUDA 13.3; no hay datos para otras GPUs.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Loyal-Puli-30B-GGUF (este) | 27,86B | 131K | No Anthropic License v1.0 | GGUF en Hugging Face, fork de llama.cpp | Ternario, 7,5 GB, solo texto |
| LoyalAI/Loyal-Puli-30B | 27,86B | 131K | no disponible en esta ficha | Checkpoint original en Hugging Face | Base de esta conversion; runner de referencia en Python |
| Muse Glimmer 1.5 30B (Meta) | ~30B | no disponible | Apache 2.0 | no disponible en esta ficha | Modelo base del que deriva Puli |
| Otros modelos ternarios de ~30B | no disponible | no disponible | no disponible | no disponible | No consta informacion en la fuente proporcionada |

## Limitaciones y advertencias

- Requiere un fork especifico de llama.cpp; llama.cpp estandar falla al cargar el archivo. El `type id` 43 asignado a `GGML_TYPE_PULI_T1` puede colisionar con tipos futuros del upstream.
- Las reducciones split-K usan atomos: los ultimos bits no son deterministas y puede haber diferencias de 1 ULP incluso con temperatura 0.
- Solo texto: sin capacidades de vision, audio ni multimodalidad.
- No se documentan idiomas soportados ni datos de entrenamiento, por lo que el comportamiento multilingue no puede garantizarse.
- Riesgo de alucinacion y sesgos propios del modelo base no cuantificados en la informacion disponible.
- Licencia No Anthropic License v1.0: la seccion 11 prohibe el uso por parte de Anthropic y de sus productos, y la seccion 10 impone requisitos de atribucion; el uso comercial esta sujeto a los terminos de `LICENSE-NAL.txt`, `NOTICE` y `USAGE_POLICY.md` incluidos en el repo.
- El modelo base es Apache 2.0 (Meta), pero la conversion anade una licencia adicional; no hay aval implicito de Loyal ni de Meta.
- La cuantizacion de cache KV a `q4_0` reduce calidad (+1,7 % de perplejidad); `q8_0` es el ajuste por defecto recomendado.
- No se documenta soporte de tool calling ni de agentes multi-paso; no asumir estas capacidades en produccion.
- El rendimiento medido proviene de una unica GPU portatil con termica variable; las cifras pueden oscilar un 10-20 %.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/aliuider/Loyal-Puli-30B-GGUF
- Modelo base: https://huggingface.co/LoyalAI/Loyal-Puli-30B
- Fork de llama.cpp: https://github.com/aliuider/llama.cpp
- Documentacion del formato Puli: https://github.com/aliuider/llama.cpp/blob/puli-ternary/docs/puli.md
- Binario precompilado Windows (CUDA): https://github.com/aliuider/llama.cpp/releases/tag/puli-v1.5.0
- Licencia: https://huggingface.co/aliuider/Loyal-Puli-30B-GGUF/blob/main/LICENSE-NAL.txt
- Web del autor del modelo base: https://loyal.ai
