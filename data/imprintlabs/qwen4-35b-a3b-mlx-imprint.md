# imprintlabs/Qwen4-35B-A3B-MLX-Imprint

## Resumen

Qwen4-35B-A3B-MLX-Imprint es una cuantizacion mixta calibrada del modelo Qwen/Qwen4-35B-A3B, publicada por imprintlabs. Su objetivo es hacer viable la inferencia de un modelo MoE de gran tamano en Macs de 32 GB de RAM unificada, manteniendo una calidad cercana a la cuantizacion de 4 bits pero con velocidad y contexto propios de una cuantizacion de 3 bits. El repositorio ocupa 27,0 GB en disco, distribuidos en 10 shards, y emplea el formato MLX con safetensors.

La innovacion principal es la asignacion de precision por componente: los expertos enrutados usan 3 bits en las proyecciones gate y up, y 4 bits en down_proj, mientras que la atencion densa, el experto compartido, las proyecciones GDN y PLE se mantienen en 4 bits. Los routers, las compuertas de hiperconexion, el indexador QSA, las normas y la torre de vision permanecen en BF16 o FP32 sin cuantizar. La calibracion se realiza mediante weighted-MSE en GPU con imatrix-OPT.

El modelo esta pensado para ejecutarse con Splash 1.8.0 sobre Apple Silicon (M3 o superior, macOS 26.4+). Segun la model card, alcanza 83,7 tok/s de media en un MacBook Air M4 de 32 GB sin ventilador, con 548K de contexto en RAM en modo solo texto y 434K con vision activada. La licencia es Apache 2.0 y el pipeline declarado es image-text-to-text, lo que confirma soporte multimodal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (qwen4_moe) con atencion densa, GDN y componentes QSA; cuantizacion mixta MLX |
| Parametros totales | 55.964.573.296 (55,96 mil millones) |
| Parametros activos | 35B segun el nombre del modelo base; no disponible el desglose exacto en la informacion proporcionada |
| Longitud de contexto | 548K en RAM en modo solo texto; 434K con vision (en Mac de 32 GB con Splash 1.8.0) |
| Tipos de cuantizacion | Mixta: af3g64 (3 bits, grupo 64) en gate_proj y up_proj de expertos; af4g64 (4 bits, grupo 64) en down_proj, atencion densa, GDN, experto compartido y PLE; af4g32 en lm_head; BF16/FP32 sin cuantizar en routers, compuertas, indexador QSA, normas y torre de vision |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 10 shards, 27,0 GB en disco (25,1 GiB) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con mezcla de expertos (MoE) que combina atencion densa, capas GDN (gated delta network) y un indexador QSA, ademas de un experto compartido y proyecciones PLE. Esta build no entrena el modelo: parte de los pesos del modelo base y aplica una cuantizacion mixta calibrada. La asignacion de precision sigue un criterio de sensibilidad: las proyecciones de los expertos enrutados que admiten mas compresion se llevan a 3 bits, mientras que down_proj y todos los componentes densos o criticos se mantienen en 4 bits o en BF16/FP32 sin perdida.

La calibracion se realiza con weighted-MSE en GPU mediante imatrix-OPT para las capas cuantizadas de forma adaptativa, mientras que lm_head y embed_tokens usan cuantizacion RTN con grupo mas fino en el caso de lm_head. Segun la model card, esta estrategia reduce la deriva de logits a 0,0280 de divergencia KL frente a la referencia UD-IQ4_XS, frente a 0,3479 de una cuantizacion de 3 bits sin calibrar (12 veces peor). No se dispone de informacion sobre el dataset de entrenamiento del modelo base ni sobre procesos de RLHF o DPO en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento, incluyendo modo de razonamiento extendido (effort=high) segun los benchmarks de thinking de la model card.
- Generacion de codigo, con pruebas especificas en el benchmark estandar de 6 prompts (Code, Prose/Math, Agentic, 4K Context).
- Razonamiento matematico, evaluado en el mismo conjunto de prompts.
- Capacidades agenticas y de tool calling, segun la categoria Agentic del benchmark.
- Procesamiento de imagenes: el pipeline es image-text-to-text y la torre de vision se conserva sin cuantizar; el contexto en RAM con vision es de 434K.
- Conversacion multi-turno con cache persistente: la model card reporta turnos de codigo de 20K un 19,5 veces mas rapidos con cached-states exact.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Desarrollo asistido en Mac de 32 GB: el modelo cabe residente con 27,0 GB en disco y permite sesiones de codigo con contexto de hasta 548K tokens en RAM, adecuado para trabajar sobre repositorios medianos sin fragmentar el contexto.
- Razonamiento extendido en local: con effort=high y 76 tok/s de media en modo thinking, sirve para tareas de analisis y resolucion de problemas que requieren cadenas de razonamiento largas sin depender de la nube.
- Agentes multi-paso con tool calling: la categoria Agentic del benchmark y el soporte de contexto largo permiten mantener el estado de un agente con muchas llamadas a herramientas en una sola sesion.
- Analisis de documentos e imagenes: con vision activada y 434K de contexto en RAM, puede procesar capturas, diagramas o documentos escaneados junto a texto extenso en un mismo prompt.
- Sesiones de codigo iterativas: la cache persistente con cached-states exact reduce turnos repetidos de 20K de 261 s a 13,4 s con salidas identicas a nivel de bit, util en refactorizaciones y revisiones sucesivas.
- Prototipado e investigacion en Apple Silicon: al ser una cuantizacion MLX con licencia Apache 2.0, permite experimentar con un MoE de 56B parametros en hardware de consumo sin GPU dedicada.
- Despliegue de servicio local con concurrencia: la configuracion de Splash admite hasta 4 peticiones concurrentes con contexto maximo de 512K, adecuada para un servidor personal o de equipo pequeno.

## Benchmarks y rendimiento

Los datos siguientes provienen de la model card y se midieron en un MacBook Air M4 de 32 GB sin ventilador, con Splash 1.8.0 y el modelo draft incoai/Qwen4-35B-A3B-DFlash2.

| Modelo | Decode geomean | tok/s ponderado | Contexto en RAM (solo texto) | PPL | KL vs UD-IQ4_XS | Tasa de exito |
|---|---:|---:|---:|---:|---:|---|
| unsloth/UD-IQ4_XS (GGUF, referencia) | 72,55 tok/s | 75,61 tok/s | 295K | 1,5529 | 0,0000 (ref) | 30/30 |
| mlx-community/Qwen4-35B-A3B-3bit (sin calibrar) | no disponible | no disponible | no disponible | 1,9881 | 0,3479 | no disponible |
| Qwen4-35B-A3B-MLX-Imprint (este repo) | 83,68 tok/s (+15,34%) | 85,89 tok/s | 548K (434K con vision) | 1,5507 | 0,0280 | 30/30 |

Otros datos reportados: en el benchmark de thinking (N=5, effort=high) alcanza 76,08 tok/s de geomean y 76,98 tok/s ponderado con 29/30 de exito, frente a 61,15 tok/s (n=1) de UD-IQ4_XS. En estabilidad de thinking con 55K de contexto (n=8) presenta 1/8 de no convergencia, igual que la referencia, con una mediana de 5.455 caracteres de thinking frente a 6.278. La comparacion con llama.cpp + UD-IQ4_XS se cita con 21,4 tok/s (n=1) y 16K de contexto en llama-server 1.1.1. No se han publicado resultados de benchmarks estandar como MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- RAM unificada: 32 GB es el objetivo de diseno; el modelo ocupa 27,0 GB en disco (25,1 GiB) y deja espacio para cache KV de hasta 548K tokens en modo solo texto.
- Chips compatibles: Apple Silicon M3 o superior con macOS 26.4+ para Splash 1.8.0; los Macs M1 y M2 no estan soportados por Splash segun la model card.
- GPU dedicadas: no se documenta soporte para A100, H100 o RTX 4090 en la informacion proporcionada; el formato es MLX, orientado a Apple Silicon.
- Despliegue: Splash 1.8.0 o superior con el modelo draft incoai/Qwen4-35B-A3B-DFlash2. La compatibilidad con mlx-lm u oMLX con tamanos de grupo mixtos no esta verificada de forma independiente segun la model card.
- Latencia y throughput: 83,7 tok/s de media en decodificacion estandar y 76,1 tok/s en modo thinking sobre un M4 de 32 GB; con cache persistente, los turnos repetidos de 20K pasan de 261 s a 13,4 s.
- Almacenamiento: 27,0 GB para los pesos mas hasta 8 GB de cache en disco si se activa la cache persistente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto en RAM | Velocidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-MLX-Imprint | 55,96B totales (MoE) | 548K (434K con vision) | 83,68 tok/s | Apache 2.0 | Hugging Face, formato MLX |
| unsloth/UD-IQ4_XS (GGUF) | mismo modelo base | 295K | 72,55 tok/s | Apache 2.0 (heredada) | Hugging Face, formato GGUF |
| mlx-community/Qwen4-35B-A3B-3bit | mismo modelo base | no disponible | no disponible | Apache 2.0 (heredada) | Hugging Face, formato MLX |
| Cuantizacion MLX oficial de 4 bits | mismo modelo base | no cabe completo con contexto largo en 32 GB (34,8-35,2 GB) | no disponible | Apache 2.0 (heredada) | Hugging Face, formato MLX |

## Limitaciones y advertencias

- El modelo solo se ha validado con Splash 1.8.0 sobre Apple Silicon M3 o superior; no hay verificacion independiente de su funcionamiento con mlx-lm u otras herramientas.
- Los Macs con M1 y M2 no estan soportados por Splash, por lo que esta build no es utilizable en ese hardware con el stack documentado.
- La calidad se evalua frente a UD-IQ4_XS como referencia, no frente al modelo en BF16; la divergencia KL de 0,0280 indica una perdida pequena pero no nula respecto a la cuantizacion de 4 bits.
- No se dispone de informacion sobre sesgos, idiomas soportados ni tasas de alucinacion en la informacion proporcionada.
- El rendimiento reportado procede de mediciones del propio autor con N=5 y un unico equipo; los resultados en M3, M4 Pro/Max o M5/M6 no estan publicados.
- La licencia Apache 2.0 permite uso comercial, pero se heredan las limitaciones y condiciones del modelo base Qwen4-35B-A3B, cuyo detalle no se incluye en la informacion disponible.
- El contexto maximo de 548K depende de la RAM disponible; en configuraciones con vision o con cache persistente el margen se reduce (434K con vision, hasta 8 GB de cache en disco).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/imprintlabs/Qwen4-35B-A3B-MLX-Imprint
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Build hermana con razonamiento conciso: https://huggingface.co/imprintlabs/Swift-Qwen4-35B-A3B-MLX-Imprint
- Modelo draft para decodificacion especulativa: https://huggingface.co/incoai/Qwen4-35B-A3B-DFlash2
- Referencia GGUF de 4 bits: https://huggingface.co/unsloth/UD-IQ4_XS
- Splash (runtime): https://github.com/incoai/splash
