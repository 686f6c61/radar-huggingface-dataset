# AEUPH/jinxai-nanbeige4.3-3b-pot71-v1

## Resumen

AEUPH/jinxai-nanbeige4.3-3b-pot71-v1 es un checkpoint cuantizado del modelo Nanbeige4.3-3B publicado por el usuario AEUPH bajo el formato propietario JINXAI EISEN-NC7 "PoT 7+1" (power-of-two). Se trata de un fine-tune cuantizado de un modelo base de 3.000 millones de parametros orientado a generacion de texto y conversacion, empaquetado con un codebook por fila de 3 bits de desplazamiento con valores `{0, ±s, ±2s, ±4s}` y exponente `s = 2^e` por fila, mas un 2 % de valores de escape FP16 sin recortar, lo que da aproximadamente 3,32 bits por peso.

La relevancia de este checkpoint es el ahorro de almacenamiento: reduce los pesos lineales de 7,77 GB a 3,12 GB (factor 2,49x), manteniendo 47 tensores de frontera (embeddings, normas, lm_head y biases) sin cuantizar y con una similitud coseno media de 0,982364 respecto al modelo original. El repo pesa 3,4 GB y requiere un cargador personalizado (`pot71_loader.py`) para reconstruir las matrices lineales antes de la inferencia.

El modelo se publica con licencia Apache 2.0, sin datos declarados de idiomas soportados ni de contexto, y con el modelo base Nanbeige/Nanbeige4.3-3B como referencia. Es relevante para quienes necesitan desplegar un modelo de 3B en entornos con VRAM o ancho de banda limitados usando un formato de cuantizacion no estandar, aunque la ausencia de documentacion de arquitectura y de evaluacion completa limita su uso en produccion sin validacion propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivada de Nanbeige4.3-3B (detalles de capas no disponibles) |
| Parametros totales | 3B (segun nombre del modelo y modelo base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | PoT 7+1 por fila (codebook 3 bits `{0, ±s, ±2s, ±4s}`, exponente int8 por fila, 2 % de escapes FP16), ~3,32 bits por peso |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (`model.pot71.safetensors`, con cargador `pot71_loader.py`) |

## Arquitectura y entrenamiento

El checkpoint deriva de Nanbeige/Nanbeige4.3-3B y conserva su topologia, pero sustituye los pesos de 154 capas lineales por una representacion PoT 7+1: cada fila se codifica con un exponente int8 `e` que define la escala `s = 2^e`, un codebook de 3 bits de desplazamiento (`0`, `±s`, `±2s`, `±4s`), y un 2 % de valores de escape almacenados en FP16 sin recortar. Los 47 tensores de frontera (embeddings, normas, `lm_head` y biases) se mantienen en su tipo original. La cuantizacion es zero-shot RTN sin reentrenamiento, segun el protocolo descrito en la model card.

No se documentan datos de entrenamiento, numero de tokens, composicion del dataset ni si hubo RLHF, DPO o cualquier fase de ajuste posterior al modelo base. Tampoco se describe ninguna innovacion arquitectonica adicional mas alla del esquema de cuantizacion, el cual exige usar el unpacker suministrado (`unpack_pot71(packed_u8, exp_i8, esc_fp16, shape)`) para reconstruir cada matriz antes de la inferencia.

## Capacidades

- Generacion de texto y conversacion en un modelo de 3B, segun el pipeline `text-generation`.
- Posible soporte de tool calling y agentes: la model card incluye las etiquetas `mcp` y enlaza un gateway MCP 2.0 y un Agent Studio, aunque el propio checkpoint no documenta explicitamente las capacidades de function calling.
- No se documentan capacidades de vision, audio, razonamiento multi-paso, modo thinking ni multilingue.
- Cualquier capacidad adicional heredada del modelo base Nanbeige4.3-3B no esta verificada en este repo.

## Casos de uso

- Despliegue en GPU de consumo: el checkpoint ocupa 3,4 GB en disco y aproximadamente 3,12 GB de pesos lineales, lo que permite cargarlo en GPUs de 8-12 GB tras desempaquetar a FP16 (unos 6 GB en memoria mas activaciones).
- Servidores con ancho de banda de memoria limitado: el formato PoT 7+1 reduce el peso de las matrices lineales 2,49x respecto al original de 7,77 GB, util en entornos edge o contenedores con cuotas de disco estrictas.
- Fine-tuning ligero o LoRA sobre el modelo desempaquetado: al ser una derivacion del modelo base con licencia Apache 2.0, puede servir de punto de partida para adaptaciones de dominio una vez reconstruido a FP16.
- Evaluacion comparativa de esquemas de cuantizacion: util para investigadores que miden la degradacion de PPL y similitud coseno de codebooks power-of-two frente a otros metodos (GPTQ, AWQ, GGUF Q4).
- Prototipos conversacionales internos: el pipeline `text-generation` y la etiqueta `conversational` permiten montar un chat basico con el chat template del modelo base.
- Integracion en pipelines MCP: la model card enlaza un gateway MCP y un Agent Studio, de modo que el modelo puede registrarse como backend en esos flujos si el desempaquetado se integra en el servidor.
- Almacenamiento de checkpoints en repositorios con limites de tamano: al reducir el repo a 3,4 GB se facilita su publicacion y descarga frente al formato FP16 original.

## Benchmarks y rendimiento

Los unicos datos disponibles provienen de la model card, medidos sobre un corpus de 6 textos fijos (2.837 bytes UTF-8), en FP16, zero-shot RTN, en una NVIDIA A16 con 447 tokens y sin aplicar chat template. Se advierte que la seleccion del 2 % de escapes en el run de PPL se hizo por `|w| * activation_L2`, mientras que el release los empaqueta solo por `|w|`, por lo que los pesos desplegados pueden diferir ligeramente.

| Regimen | bpw | PPL | BPB | Top-1 vs FP16 | Top-5 vs FP16 | KL vs FP16 |
|---|---:|---:|---:|---:|---:|---:|
| FP16 baseline | 16,00 | 102,82 | 1,879 | 100,0 % | 100,0 % | 0,000 |
| PoT71_2pctEsc_3.26b | 3,26 | 124,49 | 1,957 | 69,6 % | 90,8 % | 0,563 |

Metricas adicionales declaradas en la model card: similitud coseno media 0,982364; retencion de super-pesos atipicos 1,0; SHA-256 de los pesos `491a74c12eeeea4f9030584a067f5d493c0fd0cc2d7833a72f13d8a262d322fb`.

## Requisitos de hardware

- VRAM estimada en inferencia: los pesos PoT 7+1 ocupan unos 3,12 GB en disco; al desempaquetarlos a FP16 se requieren aproximadamente 6 GB de memoria para los pesos de un modelo de 3B, mas activaciones y cache KV, que no se pueden dimensionar sin conocer la longitud de contexto.
- GPU recomendadas: NVIDIA A16 es la GPU usada para las mediciones de PPL; para servicio en produccion se sugiere una GPU con al menos 8-12 GB (RTX 3060 12 GB, RTX 4070, L4, T4). No hay datos sobre A100 ni H100.
- GPU de consumo: cabe teoricamente en GPUs de 8-12 GB tras el desempaquetado, siempre que se integre el unpacker en el cargador; no se ofrecen scripts de despliegue.
- Opciones de despliegue: no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI. El unico mecanismo publicado es la carga capa a capa con `safe_open` y `unpack_pot71` desde `pot71_loader.py`, lo que impide usar directamente los runtimes estandar sin un puerto del loader.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Cuantizacion nativa | Disponibilidad |
|---|---|---|---|---|---|
| AEUPH/jinxai-nanbeige4.3-3b-pot71-v1 | 3B | no disponible | apache-2.0 | PoT 7+1 (~3,32 bpw) | repo HF con 0 descargas, 0 likes |
| Nanbeige/Nanbeige4.3-3B (modelo base) | 3B | no disponible | no disponible | pesos FP16/BF16 | HF oficial |
| Modelos 3B en formato GGUF (Q4_K_M) de la misma familia | 3B | no disponible | no disponible | 4 bits estandar | runtimes llama.cpp/Ollama |

Comparacion con modelos de la misma categoria (otros 2-3B cuantizados a 4 bits, como los GGUF Q4_K_M de Llama 3.2 3B o Qwen2.5 3B) no disponible en la informacion proporcionada, ya que no se han aportado datos de benchmarks comparativos.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; al ser un derivado de Nanbeige4.3-3B, heredaria los sesgos del modelo base, no evaluados.
- Riesgo de alucinacion: no se evalua; el checkpoint no ha sido ajustado por RLHF segun la informacion disponible.
- Contexto e idiomas: longitud de contexto y lista de idiomas no disponibles; no usar en produccion multilingue sin validacion previa.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero es responsabilidad del usuario cumplirla y verificar ademas la licencia del modelo base Nanbeige4.3-3B.
- Reconstruccion obligatoria: el formato PoT 7+1 no es compatible con runtimes estandar; hay que usar `pot71_loader.py` y `telemetry.json` para las formas de las 154 capas cuantizadas. Los 47 tensores de frontera no cuantizados se cargan con nombres y dts originales.
- Degradacion medida: en el corpus de 6 textos, la PPL pasa de 102,82 a 124,49 y el Top-1 respecto a FP16 cae al 69,6 %, con KL de 0,563; la degradacion en tareas reales y con prompts largos no se ha medido.
- Discrepancia entre seleccion de escapes: el run de PPL selecciona los escapes por `|w| * activation_L2` y el release por `|w|`; los pesos desplegados pueden no coincidir exactamente con las metricas publicadas.
- Riesgo de deriva del cargador: `custom_code` como tag indica que la carga depende de codigo del repo; auditar `pot71_loader.py` antes de ejecutarlo en produccion.
- Repo con 0 descargas y 0 likes: sin evidencia de validacion por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/AEUPH/jinxai-nanbeige4.3-3b-pot71-v1
- Agent Studio: https://huggingface.co/spaces/AEUPH/jinxai-nc5-ue-pro-agent-studio
- Benchmarks GPU: https://mcp.dubwarz.live/benchmarks
- Gateway MCP 2.0: https://mcp.dubwarz.live/MCP
- Modelo base: Nanbeige/Nanbeige4.3-3B (no se proporciona URL directa en la busqueda)
- Paper: no disponible
- Repositorio de codigo: no disponible (solo `pot71_loader.py` dentro del repo HF)
