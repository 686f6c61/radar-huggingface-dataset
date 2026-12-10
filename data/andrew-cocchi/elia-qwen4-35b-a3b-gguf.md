# Andrew-Cocchi/Elia-Qwen4-35B-A3B-GGUF

## Resumen

Elia-Qwen4-35B-A3B es un adaptador LoRA en formato GGUF publicado por Andrew-Cocchi para el modelo Qwen4-35B-A3B, un transformer de tipo mezcla de expertos (MoE) desarrollado por Alibaba Qwen. El adaptador parte del trabajo de colesmcintosh (Qwen4-35B-A3B-Decision) y lo aplica a una intensidad de 0,6 para obtener respuestas mas cortas y llamadas a herramientas mas precisas, manteniendo la precision del modelo base dentro del margen de error estadistico. Es relevante porque reduce el consumo de tokens en produccion (estimado en un 37-40% menos) sin degradar la calidad medible en las pruebas del autor.

El repositorio no contiene el modelo base, sino unicamente el adaptador en GGUF (0,30 GB) y un script de conversion. Esta pensado para fusionarse sobre GGUFs que unifican la proyeccion de entrada de Gated DeltaNet en un unico tensor `attn_qkv_gate`, como los derivados de BF16 de ISTA-DASLab. La ficha tecnica del repositorio declara 150.405.120 parametros en safetensors, cifra que corresponde al propio adaptador y no al modelo completo.

La licencia es Apache 2.0 y el pipeline declarado es text-generation. El modelo esta orientado a despliegues en llama.cpp con soporte para la arquitectura `qwen4exp`, tool calling y vision mediante el proyector multimodal del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador) sobre transformer MoE Qwen4-35B-A3B con capas Gated DeltaNet |
| Parametros totales | 150.405.120 (adaptador en safetensors); el modelo base Qwen4-35B-A3B no se incluye en el repo |
| Parametros activos | no disponible (corresponde al modelo base, no declarado en la informacion) |
| Longitud de contexto | no disponible como spec del adaptador; el ejemplo de uso emplea `-c 24576` |
| Tipos de cuantizacion | adaptador en f16 (GGUF); el base de referencia se usa en IQ3_XXS con tabla n-gram Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (LoRA para llama.cpp); script `fuse_split_lora.py` incluido |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 96 y alpha 192 aplicado sobre las proyecciones de atencion, las proyecciones de Gated DeltaNet y el experto compartido del modelo Qwen4-35B-A3B. No se realiza entrenamiento ni ajuste fino propio: el autor unicamente convierte los pesos PEFT del adaptador Decision de colesmcintosh a GGUF LoRA mediante `convert_lora_to_gguf.py` (build b13099 de llama.cpp) y reorganiza el layout de tensores.

La innovacion tecnica principal es la fusion exacta de los tensores separados `attn_qkv` y `attn_gate` en un unico `attn_qkv_gate` en las 30 capas Gated DeltaNet, con filas concatenadas `[attn_qkv | attn_gate]`. La conversion aplica `A_f = [A_qkv ; A_gate]` y `B_f = blockdiag(B_qkv * (r1+r2)/r1, B_gate * (r1+r2)/r2)`, rescalando B porque llama.cpp escala el adaptador por alpha/rango y el rango fusionado es la suma de ambos. El autor valida el metodo contra un adaptador publicado con ambos layouts, con una diferencia maxima relativa de 2,8e-6. La intensidad de 0,6 replica el esquema `W = W_base + 0,6 · ΔW` de Elia-Qwen3.8-27B. No se documentan datos de entrenamiento, tokens ni procesos de RLHF/DPO, ya que el adaptador hereda el comportamiento del modelo base.

## Capacidades

- Generacion de texto y razonamiento conversacional multi-turno, heredados del modelo base Qwen4-35B-A3B.
- Tool calling y function calling: el autor reporta una mejora en BFCL de 78,8 a 87,6 de media sobre seis categorias, sin system prompt.
- Respuestas mas concisas: estimacion de 37-40% menos tokens generados respecto al base.
- Vision: funciona con el proyector multimodal (`--mmproj`) del repositorio GGUF del modelo base.
- Capacidad de decision en un solo paso cuando el adaptador se aplica a intensidad completa (comportamiento original del adaptador Decision).
- Soporte de modo de razonamiento controlable mediante `--reasoning off` en llama.cpp.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Atencion al cliente automatizada: el adaptador reduce la longitud de las respuestas un 37-40% estimado, lo que abarata el coste por conversacion en despliegues de alto volumen manteniendo la precision del base.
- Agentes con tool calling: la mejora en BFCL (78,8 a 87,6) lo hace adecuado para pipelines donde el modelo debe invocar APIs o funciones con argumentos tipados y pocos errores.
- Despliegue en hardware modesto: con `-ngl 99 --n-cpu-moe 99` los expertos residen en RAM del sistema, permitiendo ejecutar el modelo base cuantizado en IQ3_XXS sobre una GPU de 8 GB como la RTX A1000.
- Asistentes de codigo con contexto largo: la ventana configurable (24.576 tokens en el ejemplo) permite mantener conversaciones tecnicas con historial extenso y salidas concisas.
- Procesamiento de documentos con imagenes: mediante el proyector de vision del base, se puede usar para extraer informacion de capturas, diagramas o formularios en flujos de automatizacion.
- Clasificacion y toma de decisiones estructuradas: a intensidad completa el adaptador original esta disenado para decisiones tipadas de un solo paso, util en enrutamiento de tickets o triaje.
- Evaluacion y benchmarking reproducible: el script de fusion y la receta de llama.cpp permiten replicar el setup en pipelines de evaluacion continua.

## Benchmarks y rendimiento

Todas las cifras fueron medidas por el autor con lm-evaluation-harness 0.4.13 a traves de la API de chat de llama.cpp, con razonamiento desactivado, temperatura 0 y sin system prompt. Las muestras son reducidas (MMLU-Pro con 70 ejemplos, GSM8K con 100).

| Modelo | MMLU-Pro (70) | GSM8K CoT 0-shot (100) | Tokens medios MMLU-Pro | Tokens medios GSM8K |
|---|---|---|---|---|
| Qwen4-35B-A3B (base) | 81,4 ± 4,7 | 85,0 ± 3,6 | 117 | 152 |
| Elia-Qwen4-35B-A3B | 80,0 ± 4,6 | 88,0 ± 3,3 | 74 | 91 |

El autor advierte que, con estos tamanos de muestra, las diferencias de pocos puntos no son significativas y la precision se mantiene dentro de un error estandar del base. Los recuentos de tokens se estiman como caracteres divididos entre 4. En tool calling, la media BFCL sobre seis categorias pasa de 78,8 a 87,6.

## Requisitos de hardware

- VRAM estimada: el adaptador ocupa 0,30 GB en f16; el modelo base en IQ3_XXS debe consultarse en el repositorio de ISTA-DASLab (no declarado aqui).
- Configuracion probada por el autor: Intel Core Ultra 9 285K, 32 GB de RAM y NVIDIA RTX A1000 de 8 GB, con expertos en CPU.
- En GPU de 8 GB se recomienda `-ngl 99 --n-cpu-moe 99` para mantener los expertos en RAM del sistema.
- GPU de gama alta (A100, H100) no han sido probadas por el autor en esta ficha; el rendimiento ahi no esta documentado.
- Opciones de despliegue: llama.cpp (build con soporte `qwen4exp`, probado en b13099) mediante `llama-server`; no se documentan vLLM, TGI ni Ollama para este adaptador.
- Parametros de inferencia recomendados: KV cache en q4_0 (`-ctk q4_0 -ctv q4_0`), `-fa on`, `--jinja`, `--reasoning off` y `--lora-scaled ARCHIVO:0,6`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Elia-Qwen4-35B-A3B | Adaptador sobre Qwen4-35B-A3B | no disponible (ejemplo con 24.576) | MMLU-Pro 80,0; GSM8K 88,0; BFCL 87,6 | Apache 2.0 | GGUF LoRA en HF |
| Qwen4-35B-A3B (base) | no disponible | no disponible | MMLU-Pro 81,4; GSM8K 85,0; BFCL 78,8 | segun modelo base | GGUF en ISTA-DASLab |
| Qwen4-35B-A3B-Decision (colesmcintosh) | LoRA rango 96 sobre el mismo base | no disponible | no disponible | no disponible | adaptador PEFT en HF |
| Elia-Qwen3.8-27B | adaptador sobre Qwen3.8-27B | no disponible | no disponible en esta ficha | Apache 2.0 | GGUF LoRA en HF |

## Limitaciones y advertencias

- El repositorio no incluye el modelo base: es imprescindible descargar un GGUF compatible (por ejemplo, ISTA-DASLab IQ3_XXS) y la tabla n-gram Q8_0 como segundo archivo.
- Solo funciona con GGUFs que fusionan `attn_qkv` y `attn_gate` en `attn_qkv_gate`; los GGUFs con layout separado no cargan el adaptador sin conversion previa.
- Requiere una build de llama.cpp con soporte para la arquitectura `qwen4exp`; versiones sin ese soporte fallaran.
- La intensidad 0,6 es la unica medida por el autor; a intensidad completa el comportamiento corresponde al adaptador Decision original, pensado para decisiones tipadas y no para chat.
- Los benchmarks usan muestras reducidas y el propio autor reconoce que las diferencias de pocos puntos no son estadisticamente significativas.
- Riesgo de alucinacion y sesgos: no documentados especificamente para el adaptador; se heredan del modelo base.
- Idiomas soportados no declarados en la informacion disponible.
- En Windows, rutas con letra de unidad (`C:\...`) rompen la sintaxis `--lora-scaled ARCHIVO:ESCALA`; usar rutas relativas.
- Uso comercial permitido por Apache 2.0, sujeto en cualquier caso a los terminos del modelo base Qwen4-35B-A3B.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Andrew-Cocchi/Elia-Qwen4-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Adaptador Decision original: https://huggingface.co/colesmcintosh/Qwen4-35B-A3B-Decision
- GGUF de referencia ISTA-DASLab: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Predecesor Elia-Qwen3.8-27B: https://huggingface.co/Andrew-Cocchi/Elia-Qwen3.8-27B-GGUF
