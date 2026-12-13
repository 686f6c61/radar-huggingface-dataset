# Andrew-Cocchi/Elia-Qwen4-35B-A3B-GGUF

## Resumen

Elia-Qwen4-35B-A3B es una variante optimizada de Qwen4-35B-A3B (un modelo MoE de Qwen) que aplica la receta de Elia-Qwen3.8-27B: fusionar el adaptador LoRA "Decision" de colesmcintosh a una fuerza de 0,6 sobre el modelo base. El objetivo es reducir la verbosidad de las respuestas (aproximadamente un 40% menos de tokens generados, segun el autor) sin perdida medible de precision, y mejorar el rendimiento en tool calling (BFCL de 78,8 a 87,3 en la version fusionada). El autor es Andrew-Cocchi, un particular que publica merges y conversiones GGUF.

El repositorio distribuye principalmente un GGUF listo para ejecutar (IQ3_XXS, 16,1 GB) construido sobre la build GSQ-RCO de ISTA-DASLab, ademas del adaptador LoRA en GGUF (f16, 0,30 GB) para aplicarlo en tiempo de ejecucion sobre cualquier base Qwen4-35B-A3B en formato GGUF. La arquitectura subyacente es un transformer MoE con capas Gated DeltaNet (hibrido atencion/SSM), disenado para inferencia eficiente en llama.cpp.

Es relevante ahora porque demuestra un patron practico de ajuste ligero: un adaptador de rango 96 aplicado a escala parcial mejora concision y tool calling con coste computacional nulo en entrenamiento, y el autor documenta en detalle el proceso de fusion de tensores (attn_qkv_gate) necesario para que el adaptador cargue en los GGUF derivados de BF16. La licencia Apache 2.0 facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido con capas Gated DeltaNet (atencion + proyecciones con compuerta) |
| Parametros totales | 35B nominales (dato safetensors del repo: 150.405.120 tensores; el campo de parametros del repo no refleja el total del modelo base) |
| Parametros activos | A3B (aproximadamente 3B activos por token, segun nomenclatura del modelo base) |
| Longitud de contexto | 24.576 tokens en la configuracion de ejemplo del autor (`-c 24576`); contexto nativo del modelo base no disponible |
| Tipos de cuantizacion | IQ3_XXS (GGUF publicado); el adaptador en f16; tablas n-gram en Q8_0 o BF16 |
| Idiomas soportados | No disponible (el autor menciona pruebas de escritura en italiano, pero sin listado oficial) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp, arquitectura `qwen4exp`); LoRA en GGUF f16 |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con mezcla de expertos (MoE) que incorpora capas Gated DeltaNet: proyecciones de atencion con compuerta que en los GGUF derivados de BF16 se fusionan en un unico tensor `attn_qkv_gate` con filas `[attn_qkv | attn_gate]`. El modelo requiere ademas una tabla de embeddings n-gram como segundo fichero GGUF, un componente propio del layout de llama.cpp para esta familia.

No hay entrenamiento ni fine-tuning por parte del autor. El proceso consiste en: (1) convertir el adaptador PEFT de colesmcintosh (LoRA de rango 96, alpha 192, aplicado a atencion, proyecciones Gated DeltaNet y el experto compartido) a GGUF LoRA con `convert_lora_to_gguf.py` de llama.cpp (build b13099); (2) fusionar los tensores separados `attn_qkv` y `attn_gate` en el layout `attn_qkv_gate` mediante una transformacion exacta con reescalado de B por el rango fusionado (`B_f = blockdiag(B_qkv * (r1+r2)/r1, B_gate * (r1+r2)/r2)`); (3) opcionalmente, fusionar el adaptador en los pesos del GGUF IQ3_XXS de ISTA-DASLab a escala 0,6. El autor verifico el metodo de fusion contra un adaptador publicado en ambos layouts.

## Capacidades

- Generacion de texto con respuestas mas concisas que el modelo base (aproximadamente 40% menos tokens, estimacion del autor).
- Tool calling / function calling: mejora medida en BFCL (media de seis categorias de 78,8 a 87,3 en la version fusionada, sin system prompt).
- Razonamiento de un solo paso orientado a decisiones tipadas (herencia del adaptador Decision original, pensado para decisiones de una pasada).
- Vision: funciona con el proyector visual de Qwen4 (`--mmproj` del repositorio de ISTA-DASLab).
- Capacidades multilingues del modelo base (no documentadas en detalle; el autor reporta pruebas de escritura en italiano).
- Soporte de etiquetas think y modo de razonamiento desactivable (`--reasoning off` en los ejemplos).
- Compatible con llama.cpp (`llama-server`) y con despliegue via LoRA en tiempo de ejecucion.

## Casos de uso

- Agentes con tool calling: el modelo mejora el BFCL respecto al base y esta pensado para invocar funciones de forma fiable; su contexto de 24.576 tokens permite mantener el historial de herramientas y resultados en conversaciones multi-turno.
- Asistentes de atencion al cliente: la reduccion de verbosidad (aproximadamente 40% menos tokens) baja coste y latencia por respuesta, manteniendo la precision dentro de un error estandar del modelo base.
- Clasificacion y decisiones tipadas en pipelines: el adaptador Decision original convierte el modelo en un decisor de una sola pasada; a escala 0,6 conserva esa capacidad sin sacrificar el comportamiento conversacional.
- Despliegue en hardware modesto: con `-ngl 99 --n-cpu-moe 99` el autor lo ejecuto en una RTX A1000 de 8 GB a unos 26 tokens/s, lo que lo hace viable para prototipos en estaciones de trabajo consumer.
- Procesamiento de documentos con imagenes: con el proyector visual de Qwen4 puede extraer informacion de capturas o formularios dentro de flujos automatizados.
- Generacion de codigo asistida con herramientas: el soporte de tool calling y el formato GGUF permiten integrarlo en entornos de desarrollo locales (por ejemplo, plugins de llama.cpp) sin depender de APIs externas.
- Evaluacion e investigacion de merges: el repositorio incluye scripts (`merge_lora_into_gguf.py`, `fuse_split_lora.py`) utiles para estudiar la fusion de adaptadores en arquitecturas hibridas.

## Benchmarks y rendimiento

| Benchmark | Base Qwen4-35B-A3B | Elia (fusionado, escala 0,6) |
|---|---|---|
| BFCL (media de 6 categorias) | 78,8 | 87,3 |
| Precision general | Referencia | Dentro de un error estandar del base (segun el autor) |
| Tokens generados | Referencia | Aproximadamente 40% menos (estimacion) |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor indica que la tabla de resultados de tool calling se midio sin system prompt.

## Requisitos de hardware

- VRAM estimada: el GGUF IQ3_XXS pesa 16,1 GB; con la tabla n-gram Q8_0 (21,8 GB) el total ronda los 38 GB si se mantiene todo en memoria. Con `--n-cpu-moe` los expertos viven en RAM del sistema y solo una fraccion queda en VRAM.
- GPU recomendadas: A100 o H100 para inferencia totalmente en GPU; RTX 4090 (24 GB) puede alojar los pesos cuantizados pero probablemente necesite descargar parte de los expertos a RAM; el autor lo probo con exito en una RTX A1000 de 8 GB usando `-ngl 99 --n-cpu-moe 99`.
- Cabe en GPU consumer: si, con cuantizacion IQ3_XXS y descarga de expertos a RAM; en GPUs de 8 GB funciona a unos 26 tokens/s segun el autor.
- Opciones de despliegue: llama.cpp (`llama-server`, build b13099 o superior con soporte `qwen4exp`); el adaptador LoRA se aplica con `--lora-scaled FILE:0.6`. No se documentan otros runners (vLLM, TGI, Ollama) en la informacion disponible.
- Latencia y throughput: aproximadamente 26 tokens/s en RTX A1000 de 8 GB con expertos en RAM; sin datos para configuraciones totalmente en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tool calling (BFCL) | Licencia | Formato |
|---|---|---|---|---|---|
| Elia-Qwen4-35B-A3B | 35B (3B activos) | 24.576 en config. de ejemplo | 87,3 | Apache 2.0 | GGUF |
| Qwen4-35B-A3B (base) | 35B (3B activos) | No disponible | 78,8 | Apache 2.0 | safetensors, GGUF |
| Qwen4-35B-A3B-Decision (adaptador original) | 35B (3B activos) | No disponible | No disponible | Apache 2.0 | PEFT LoRA |
| Elia-Qwen3.8-27B | 27B | No disponible | No disponible | Apache 2.0 | GGUF |

La comparativa se limita a los modelos citados en la informacion disponible; no hay datos de benchmarks de terceros para contrastar.

## Limitaciones y advertencias

- El autor advierte que la version fusionada en el fichero GGUF comete aproximadamente tantos errores de idioma como el modelo base en una prueba de escritura en italiano, mientras que el adaptador en tiempo de ejecucion comete muchos menos; recomienda usar el adaptador en runtime cuando sea posible.
- La escala 0,6 es la unica medida por el autor; a fuerza completa el adaptador corresponde al modelo Decision original, disenado para decisiones tipadas de una pasada y no para chat.
- La mejora de tool calling se midio sin system prompt y en un subconjunto reducido de BFCL; no debe extrapolarse a todos los escenarios.
- La reduccion de tokens (aproximadamente 40%) es una estimacion del autor, no una medicion exhaustiva.
- El modelo requiere una build de llama.cpp con soporte `qwen4exp` y una tabla n-gram como segundo fichero; el manejo incorrecto del segundo fichero impide la carga.
- En Windows, `--lora-scaled` con rutas absolutas con letra de unidad rompe la sintaxis; hay que usar rutas relativas.
- No hay listado oficial de idiomas soportados ni datos de sesgos o alucinacion en la informacion disponible.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y del adaptador original por separado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Andrew-Cocchi/Elia-Qwen4-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Adaptador Decision: https://huggingface.co/colesmcintosh/Qwen4-35B-A3B-Decision
- Build GSQ-RCO con tabla n-gram: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Receta previa Elia-Qwen3.8-27B: https://huggingface.co/Andrew-Cocchi/Elia-Qwen3.8-27B-GGUF
