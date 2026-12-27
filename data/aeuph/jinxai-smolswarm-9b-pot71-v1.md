# AEUPH/jinxai-smolswarm-9b-pot71-v1

## Resumen

`AEUPH/jinxai-smolswarm-9b-pot71-v1` es una version cuantizada a 3 bits por peso del modelo `HuggingFaceSwarms/SmolSwarm-9B`, publicada por el usuario AEUPH bajo la familia de builds "JINXAI EISEN-NC7". No se trata de un modelo entrenado desde cero, sino de un reempaquetado del base con un esquema propietario de cuantizacion llamado PoT 7+1 (power-of-two de 7 niveles mas un escape FP16), que reduce el peso de 17,53 GB en FP16 a 6,66 GB (factor 2,63x, unos 3,323 bits por peso en las capas lineales).

El problema que resuelve es el despliegue de un modelo de 9 mil millones de parametros en hardware con VRAM limitada, manteniendo una similitud coseno media de 0,979954 respecto al original y una perplejidad muy cercana a la del baseline FP16 segun la medicion del propio autor. Es relevante para desarrolladores que quieran servir un LLM conversacional de tamano medio en una unica GPU, o en CPU con memoria acotada, a cambio de una tasa de aciertos top-1 del 77,2 % frente al modelo sin cuantizar.

El modelo se distribuye en formato safetensors con tensores empaquetados y requiere un cargador especifico (`pot71_loader.py`) y el fichero `telemetry.json` para reconstruir los shapes. La ficha no dispone de informacion sobre arquitectura interna, datos de entrenamiento ni idiomas, que se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en la informacion proporcionada (tag `qwen3_5` en el repo; el base es un transformer de 9B, detalle no confirmado en la card) |
| Parametros totales | 9B (segun el nombre del modelo base `SmolSwarm-9B`) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | PoT 7+1 personalizado: codebook power-of-two por fila `{0, ±s, ±2s, ±4s}` con `s = 2^e` (exponente int8 por fila) mas 2 % de valores de escape en FP16 sin recortar; ~3,323 bits por peso |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetado (`model.pot71.safetensors`) con cargador externo `pot71_loader.py` |
| Tamano del repo | 7,2 GB |
| Capas cuantizadas | 310 lineales; 450 tensores de frontera (embeddings, norms, `lm_head`, biases) intactos |
| SHA-256 | `452e429bdf334c5d02b24374432f9f4a9ea9393e54358b5540d3732b6730f2fa` |
| Descargas / likes | 0 / 0 (a fecha de consulta) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura del modelo base ni datos de entrenamiento. La informacion disponible se refiere exclusivamente al proceso de cuantizacion post-entrenamiento aplicado sobre `HuggingFaceSwarms/SmolSwarm-9B`: cuantizacion RTN (round-to-nearest) zero-shot, con seleccion de un 2 % de valores extremos ponderada por la L2 de activacion durante la medicion y empaquetado final segun el criterio `|w|` exclusivamente. El codebook PoT 7+1 representa cada peso con un exponente de fila en int8 y un indicador de 3 bits que selecciona entre cero y ±s, ±2s, ±4s; los valores extremos se escapan a FP16 sin recortar.

El `lm_head` no se cuantiza. No hay evidencia de una fase de reentrenamiento posterior a la cuantizacion (QAT) ni de destilacion: todo el procedimiento descrito es de post-procesamiento de pesos. La reduccion de tamano pasa de 17,53 GB en FP16 a 6,66 GB empaquetados, lo que la card cifra en 2,63x. Las metricas de fidelidad reportadas son similitud coseno media de 0,979954 y retencion de outliers de 1,0.

## Capacidades

- Generacion de texto conversacional (pipeline declarado: `text-generation`).
- Razonamiento y codigo: capacidades inherentes al modelo base, no verificadas en la informacion proporcionada.
- Tool calling y MCP: el repo incluye el tag `mcp` y enlaces a un "Live MCP 2.0 Gateway" y a un "Interactive Agent Studio Space", aunque la card no documenta el protocolo de invocacion ni el esquema de herramientas.
- Uso en agentes: existe una Space de demostracion orientada a agentes (`jinxai-nc5-ue-pro-agent-studio`) asociada a la familia, no al modelo en si.
- Multilingue: no disponible; la lista de idiomas del repo esta vacia.
- Capacidades especiales (vision, audio, modos de pensamiento): no disponible.

## Casos de uso

- Despliegue en una unica GPU de 8-12 GB: con 6,66 GB de pesos empaquetados el modelo cabe junto con la cache KV en tarjetas como RTX 4070/4080 o A10G, lo que permite servir un LLM de 9B sin infraestructura de multiples GPUs.
- Prototipado de agentes con MCP: los enlaces a un gateway MCP 2.0 y a una studio Space sugieren que el forward se ha preparado para integrarse en flujos de agentes con herramientas; el modelo puede usarse como backend de un orquestador MCP en desarrollo.
- Evaluacion de tecnicas de cuantizacion extrema: es un caso perfecto para investigadores que comparan esquemas sub-4 bits (GPTQ, AWQ, NF4) frente a codebooks power-of-two, midiendo el coste de fidelidad (top-1 del 77,2 %, KL de 0,200).
- Inferencia en CPU con memoria acotada: 6,66 GB permite ejecutar el modelo en servidores sin GPU con 16 GB de RAM, siempre que se implemente el desempaquetado con `pot71_loader.py` en NumPy o PyTorch CPU.
- Generacion conversacional de bajo coste: por su naturaleza text-generation y su tamano reducido, encaja en chatbots internos con requisitos de coste por token bajos.
- Banco de pruebas para pipelines de CI/CD de cuantizacion: el repo proporciona SHA-256, `telemetry.json` y una funcion de desempaquetado, lo que permite automatizar tests de integridad y de fidelidad de pesos tras cada build de la familia AEUPH.

## Benchmarks y rendimiento

Datos medidos por el autor sobre 6 textos fijos (2.837 bytes UTF-8), 426 tokens, fp16, sin plantilla de chat, en una NVIDIA A16:

| Regimen | bpw | PPL | BPB | Top-1 vs FP16 | Top-5 vs FP16 | KL vs FP16 |
|---|---:|---:|---:|---:|---:|---:|
| FP16 baseline | 16,00 | 30,65 | 1,323 | 100,0 % | 100,0 % | 0,000 |
| PoT71_2pctEsc_3.26b | 3,26 | 31,69 | 1,336 | 77,2 % | 97,0 % | 0,200 |

Metricas adicionales reportadas: similitud coseno media de 0,979954 y retencion de outliers de 1,0. Caveat explicito del autor: el experimento de PPL selecciono el 2 % de valores extremos por `|w| * activation_L2`, mientras que el release final empaqueta esos valores por `|w|` unicamente, por lo que los pesos publicados pueden diferir ligeramente de los usados en la medicion.

No se han publicado resultados de benchmarks tipo MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 6,7 GB para los pesos en PoT 7+1, mas cache KV y activaciones; con contexto de 4-8k tokens se puede situar en el rango de 8-10 GB, aunque no se especifica la longitud de contexto real.
- GPU recomendadas: NVIDIA A16 (usada para la medicion de PPL), A10G, L4, RTX 4070/4080. No se han publicado pruebas en A100, H100 o RTX 4090.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas de VRAM (RTX 3070, 4060 Ti 8 GB, 4070, etc.) siempre que el runtime soporte el cargador PoT 7+1.
- Opciones de despliegue: no hay soporte publicado para vLLM, llama.cpp, Ollama ni TGI, ya que el formato es propietario; el unico camino documentado es cargar los tensores con `safetensors` y reconstruirlos con `pot71_loader.unpack_pot71`. Para servirlo habria que escribir un adaptador propio.
- Latencia y throughput: no disponibles. Solo se indica hardware (NVIDIA A16) y longitud del test (426 tokens).
- Tamano en disco: 7,2 GB de repo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Formato |
|---|---:|---:|---|---|---|
| AEUPH/jinxai-smolswarm-9b-pot71-v1 | 9B | No disponible | PPL 31,69 (vs 30,65 FP16), top-1 77,2 % | Apache 2.0 | safetensors PoT 7+1 + loader propio |
| HuggingFaceSwarms/SmolSwarm-9B | 9B | No disponible | No disponible en la informacion proporcionada | No disponible en la informacion proporcionada | safetensors FP16 (~17,53 GB segun la card) |
| Otras variantes 4-bit del mismo base | 9B | No disponible | No disponible | Apache 2.0 tipico | GGUF/AWQ/GPTQ, no aplicables a este release |

No hay datos publicados de modelos comparables de terceros en la informacion proporcionada. La unica comparacion directa solida es contra su propio base en FP16, que ocupa 2,63x mas espacio y obtiene 30,65 de PPL frente a 31,69.

## Limitaciones y advertencias

- Formato propietario: no es compatible de forma directa con vLLM, llama.cpp, Ollama, TGI ni transformers; requiere un conversor/adapter propio basado en `pot71_loader.py`, que es codigo del autor no auditado.
- Discrepancia de criterio entre medicion y release: la PPL reportada se obtuvo con seleccion de outliers por `|w| * activation_L2`, pero los pesos publicados usan `|w|`; el rendimiento real de este checkpoint puede ser ligeramente inferior al tabla publicado.
- Perdida de fidelidad notable: top-1 vs FP16 del 77,2 %, es decir, casi uno de cada cuatro tokens predichos difiere del modelo original; KL de 0,200. Para tareas de codigo o razonamiento, ese 23 % de divergencia puede amplificarse.
- Corpus de evaluacion muy reducido: 6 textos, 426 tokens, sin plantilla de chat. Es una medicion anecdótica, no un benchmark representativo.
- Sin datos de idioma: la ficha no indica que idiomas cubre el base ni si el castellano esta bien soportado.
- Sin datos de seguridad ni de sesgos: no hay evaluaciones de alucinacion, toxicidad o sesgos.
- Repo con 0 descargas y 0 likes: no existe comunidad que haya validado el checkpoint; el riesgo de que el empaquetado tenga bugs de desempaquetado (escalas, dimensiones, escape FP16) es realista.
- Licencia Apache 2.0 en el repo, pero no se documenta la licencia del modelo base `HuggingFaceSwarms/SmolSwarm-9B`, lo que deja una zona gris para uso comercial.
- Sin version cuantizada para 4 bits ni GGUF: si el hardware no soporta el cargador PoT, el modelo es inutilizable hasta escribir un adaptador.

## Enlaces

- Hugging Face: https://huggingface.co/AEUPH/jinxai-smolswarm-9b-pot71-v1
- Modelo base: https://huggingface.co/HuggingFaceSwarms/SmolSwarm-9B
- Space de agentes de la familia: https://huggingface.co/spaces/AEUPH/jinxai-nc5-ue-pro-agent-studio
- Benchmarks GPU verificados: https://mcp.dubwarz.live/benchmarks
- Gateway MCP 2.0: https://mcp.dubwarz.live/MCP
