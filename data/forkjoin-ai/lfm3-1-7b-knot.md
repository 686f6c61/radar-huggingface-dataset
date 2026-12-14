# forkjoin-ai/lfm3-1.7b-knot

## Resumen

LFM3-1.7B-knot es un reempaquetado del modelo base LiquidAI/LFM3-1.7B en el contenedor propietario KNOT, desarrollado por forkjoin-ai para su kernel de inferencia en Rust llamado `distributed-inference`. No se trata de un fine-tune ni de una modificacion de los pesos: es la misma red neuronal del modelo de LiquidAI, convertida de BF16 a F16 y serializada en un formato binario propio que solo puede cargar su runtime. El repositorio incluye tanto el archivo de pesos (3,46 GB) como el tokenizer en formato GGUF (`tok.gguf`, 8,2 MB), ya que el kernel necesita ambos para funcionar.

La relevancia de esta publicacion es fundamentalmente de nicho: sirve a un pipeline interno de demostracion de teoremas en Lean4 donde el componente que valida las pruebas esta escrito en Rust y no puede depender de `transformers` ni de Python. Para el desarrollador o investigador externo, el interes es limitado, ya que el formato KNOT no es un estandar abierto y el unico consumidor conocido es el kernel del propio autor.

El modelo subyacente, LFM3-1.7B, es un transformer de 1.700 millones de parametros de LiquidAI con licencia LFM Open License. Esta ficha describe el artefacto empaquetado tal como se publica, indicando explicitamente que la mayoria de las especificaciones funcionales (idiomas, benchmarks, capacidades) dependen del modelo base y no estan documentadas en el repositorio de forkjoin-ai.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de LiquidAI/LFM3-1.7B); contenedor KNOT sobre kernel Rust `distributed-inference` |
| Parametros totales | 1.700 millones (modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16 (codec `fp16`); existe una variante Q8_0 mencionada en la model card |
| Idiomas soportados | no disponible |
| Licencia | LFM Open License (`license: other`) |
| Formato de pesos | KNOT (contenedor binario propietario); tokenizer en GGUF |
| Tamano del payload | 3.457.603.072 bytes |
| Tamano del archivo | 3.457.630.225 bytes |
| Numero de tensores | 286 |
| Tokenizer | `tok.gguf`, 8.228.000 bytes |
| Dtype original | BF16 (convertido a F16) |

## Arquitectura y entrenamiento

La arquitectura del modelo subyacente es la de LiquidAI/LFM3-1.7B, un transformer de 1.700 millones de parametros. El repositorio de forkjoin-ai no documenta la arquitectura interna, los datos de entrenamiento, el numero de tokens procesados ni si hubo fases de RLHF o DPO; toda esa informacion reside en la model card del modelo base, que no se incluye en la informacion disponible.

Lo que si documenta el autor es el proceso de conversion: los pesos originales en safetensors (3.457.635.448 bytes) se reempaquetaron en Rust mediante la herramienta `ken-knot-pack`, sin Python ni dependencia de `transformers`. El contenedor KNOT tiene una estructura definida: magic, version, metadata JSON alineada a 4 bytes, byte de codec y payload. El offset del payload se calcula como `((10 + metadata_length + 3) & ~3) + 1`. La conversion renombra tensores segun el contrato del kernel (`model_lfm3.rs`): `feed_forward.w1` pasa a `ffn_gate`, `w3` a `ffn_up`, `w2` a `ffn_down`, `operator_norm` a `attn_norm`, `embedding_norm` a `output_norm`, con layout de convolucion channel-major y `attn_output` transpuesta. La diferencia de 32.376 bytes entre safetensors y KNOT corresponde a la cabecera del formato original.

El autor documenta tres defectos encontrados y corregidos durante el desarrollo del empaquetador, todos ellos capaces de producir archivos que se parseaban correctamente pero eran invalidos: escrituras duplicadas de tensores (salida de 6,6 GB), un payload con buffer que requeria 2x disco, y un mapeo de nombres adivinado que solo cubria 178 de 286 tensores y generaba un archivo silenciosamente corrupto de 1,19 GB. Esta seccion de verificacion es el principal valor tecnico del repositorio.

## Capacidades

- Generacion de texto autoregresiva, heredada del modelo base LFM3-1.7B.
- Razonamiento y demostracion de teoremas en Lean4: el caso de uso declarado por el autor es servir como runtime de validacion de pruebas.
- Inferencia local en Rust sin dependencias de Python ni de `transformers`.
- Carga mediante el binario `lfm3-probe`, que acepta el archivo KNOT y el tokenizer GGUF como entradas separadas.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Validacion de pruebas en Lean4: el escenario declarado por el autor. El kernel Rust que juzga las demostraciones consume directamente el archivo KNOT, evitando la capa Python que no puede integrarse en ese pipeline.
- Inferencia embebida en servicios Rust: al no depender de `transformers` ni de un interprete Python, el modelo puede enlazarse en un binario o servicio Rust ya existente.
- Pruebas de humo de kernels de inferencia: el comando `lfm3-probe` con el prompt "The capital of France is" y `--top-k 3` sirve como verificacion de que un kernel carga correctamente los pesos y produce logits coherentes.
- Reproduccion de conversiones de formato: el repositorio documenta el mapeo exacto de nombres de tensores y el layout, util para quien necesite replicar el empaquetado o auditar la correccion de una conversion.
- Despliegue en entornos con restricciones de dependencias: al eliminar la cadena Python/transformers, reduce la superficie de dependencias en produccion.
- Archivo y distribucion de pesos en un contenedor unico: el formato KNOT agrupa metadata y payload en un solo archivo de 3,46 GB, simplificando la distribucion en flotas internas.
- Comparacion de niveles de cuantizacion: la model card menciona una variante Q8_0 con logit 15.856 frente al 16.129 del F16, lo que permite contrastar el efecto de la cuantizacion sobre la distribucion de salida.

## Benchmarks y rendimiento

El autor publica una unica prueba de verificacion, no un benchmark comparativo. Los datos disponibles son:

| Metrica | Valor |
|---|---|
| Prefill | 5 tokens en 4,13 s |
| Top-1 tras "The capital of France is" | token 4741, logit 16.129 (" Paris") |
| Top-2 | token 278, logit 13.576 (" the") |
| Top-3 | token 41176, logit 12.120 ("Paris") |
| Generacion | " Paris.\n\nThe capital of Japan is Tokyo" |
| Logit top-1 en variante Q8_0 | 15.856 |

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El prefill de 4,13 s para 5 tokens sugiere un rendimiento muy bajo en esa medicion concreta, aunque el autor no especifica el hardware utilizado ni si la cifra incluye la carga del modelo.

## Requisitos de hardware

- VRAM estimada para inferencia en F16: aproximadamente 3,46 GB solo para el payload de pesos, mas el tokenizer (8,2 MB) y las activaciones y cache KV, que dependen de la longitud de contexto (no documentada).
- GPU recomendadas: no disponible. El autor no especifica hardware de referencia para la prueba de prefill.
- Cabe en GPU de consumo: con ~3,5 GB de pesos en F16, es compatible con GPUs consumer de 8 GB o mas (RTX 3060 Ti, RTX 4060, RTX 4070), siempre que el kernel Rust soporte el backend correspondiente, extremo no documentado.
- Opciones de despliegue: exclusivamente el kernel `distributed-inference` del autor, mediante el binario `lfm3-probe`. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, ya que el formato KNOT es propietario. El tokenizer en GGUF no implica compatibilidad con llama.cpp.
- Latencia y throughput: solo se conoce el dato de prefill de 5 tokens en 4,13 s. No se documenta throughput de decodificacion ni latencia por token.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| forkjoin-ai/lfm3-1.7b-knot | 1,7 B | no disponible | KNOT (propietario) | LFM Open License | Solo kernel Rust del autor |
| LiquidAI/LFM3-1.7B | 1,7 B | no disponible | safetensors (BF16) | LFM Open License | Hugging Face, ecosistema transformers |
| Modelos de ~1,7 B en GGUF (genericos) | ~1,7 B | variable | GGUF | variable | llama.cpp, Ollama y derivados |

La comparacion directa mas relevante es con el modelo base LiquidAI/LFM3-1.7B: mismos pesos, misma licencia, pero en safetensors y compatible con el ecosistema estandar. Cualquier uso que no sea el kernel Rust del autor deberia hacerse sobre el modelo base. No se dispone de datos de benchmarks para comparar rendimiento con alternativas de la misma categoria.

## Limitaciones y advertencias

- Formato propietario: KNOT no es un estandar abierto y el unico consumidor documentado es el kernel `distributed-inference` de forkjoin-ai. No hay interoperabilidad con vLLM, llama.cpp, Ollama ni TGI.
- Dependencia de un unico binario: el uso requiere `lfm3-probe` y el tokenizer `tok.gguf` por separado; no se documenta una API de servidor ni integracion con frameworks.
- Herramienta de empaquetado con historial de defectos: el autor reporta tres fallos que producian archivos parseables pero invalidos, incluido un mapeo de nombres que solo cubria 178 de 286 tensores. Aunque se corrigieron, conviene auditar cualquier conversion propia.
- Licencia: los pesos heredan la LFM Open License del modelo base. Es una licencia "other", no aprobada por OSI; las condiciones exactas para uso comercial deben consultarse en la model card de LiquidAI/LFM3-1.7B, no en este repositorio.
- Sin datos funcionales: no se documentan idiomas, longitud de contexto, capacidades de tool calling, sesgos ni tasas de alucinacion. Toda evaluacion funcional debe hacerse sobre el modelo base.
- Rendimiento de referencia pobre: el unico dato publicado es un prefill de 5 tokens en 4,13 s, sin especificar hardware, lo que impide extraer conclusiones sobre viabilidad en produccion.
- Conversion BF16 a F16: la reduccion de precision puede alterar la distribucion de logits respecto al original, como evidencia la diferencia entre las variantes F16 y Q8_0.
- Adopcion practicamente nula: 413 descargas y 0 likes en el momento de la consulta, sin senales de uso comunitario ni mantenimiento externo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/forkjoin-ai/lfm3-1.7b-knot
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Repositorio del kernel `distributed-inference`: https://github.com/forkjoin-ai
- Paper: no disponible
- Blog o demo: no disponible
