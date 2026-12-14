# ajgazin/Qwen4-35B-A3B-Unbound-v1.4-Q8_0-Basalt

## Resumen

Qwen4-35B-A3B-Unbound-v1.4-Q8_0-Basalt es un empaquetado cuantizado en formato `.basalt` del modelo Qwen4-35B-A3B-Unbound v1.4 de nokeep, un modelo MoE (mixture of experts) multimodal de 35.000 millones de parámetros totales y 3.000 millones activos por token. Lo publica el usuario ajgazin como conversión no oficial para el motor de inferencia Basalt, con expertos enrutados en cuantización Q8_0 (8 bits) en lugar del NVFP4 de 4 bits usado en los packs oficiales de nokeep.

La propuesta del pack es maximizar la fidelidad respecto al modelo en precisión completa manteniendo los pesos de los expertos en 8 bits, a cambio de un mayor tamaño (57,48 GiB) y de una velocidad de decodificación inferior, ya que en una GPU de 32 GB aproximadamente un cuarto de los expertos debe ejecutarse desde la RAM del sistema. Incluye la torre de visión en BF16 y el drafter DFlash 2 para decodificación especulativa.

Es relevante porque muestra el estado del arte en cuantización de modelos MoE de gran tamaño para GPUs Blackwell de consumo (sm_120), con atención a la tabla de n-gramas (engram) de 20,3 GiB que se mantiene en Q8_0, un componente clave de la arquitectura.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) multimodal, transformer con tabla de n-gramas (engram) y hyper-connections |
| Parámetros totales | 35B (según nombre del modelo) |
| Parámetros activos | 3B (según nombre del modelo) |
| Longitud de contexto | Hasta 81.920 tokens en la configuración de ejemplo (`--max-context 81920`); probado con prompt de 68k tokens |
| Tipos de cuantización | Q8_0 (expertos enrutados, proyecciones densas, tabla n-gram, proyecciones DFlash 2), BF16 (torre de visión y proyecciones hyper-connection) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.basalt` (motor Basalt), derivado de GGUF Q8_0 |

## Arquitectura y entrenamiento

El modelo base es Qwen4-35B-A3B-Unbound v1.4 de nokeep, un MoE multimodal con 35B de parámetros totales y 3B activos. La arquitectura incorpora una tabla de n-gramas (engram) de 20,3 GiB, proyecciones de hyper-connection (303 tensores) y una torre de visión en BF16 que habilita el pipeline image-text-to-text. El empaquetado incluye además el drafter DFlash 2 para decodificación especulativa; no incluye capa MTP porque el conversor GGUF de Basalt omite la capa next-n del GGUF original.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO, más allá de la etiqueta `uncensored` que indica que el modelo ha sido ajustado para reducir rechazos de contenido. La conversión a `.basalt` verificó 1.022 tensores con 0 diferencias respecto al GGUF de origen, usando Basalt v0.7.2. Las proyecciones de hyper-connection se ensancharon de Q8_0 a BF16 con `--compat-bf16`.

## Capacidades

- Generación de texto en inglés con razonamiento y capacidades generales de lenguaje.
- Entrada de imagen (pipeline image-text-to-text) mediante la torre de visión incluida en BF16.
- Decodificación especulativa con el drafter DFlash 2 (drafter por defecto de Basalt en una sola GPU).
- Cuantización KV cache a int8 (`--kv int8`).
- Modo de visión dinámico (`--vision dynamic`).
- Gestión de contexto largo: hasta 81.920 tokens configurados, probado con 68k tokens.
- Modelo sin censura (`uncensored`), pensado para responder a peticiones que modelos alineados rechazarían.
- Soporte de tool calling: no probado según la model card.

## Casos de uso

- Procesamiento de documentos largos con contexto de hasta 81.920 tokens: el modelo puede ingerir prompts de decenas de miles de tokens (se probó con 68k), adecuado para análisis de contratos, informes técnicos o expedientes completos en una sola pasada.
- Análisis de imágenes con texto asociado: gracias a la torre de visión en BF16 y el pipeline image-text-to-text, sirve para describir capturas, extraer información de diagramas o responder preguntas sobre imágenes en inglés.
- Experimentación en investigación sobre modelos MoE de gran tamaño: el pack permite estudiar el comportamiento de expertos enrutados en Q8_0 frente a NVFP4 en una GPU Blackwell de 32 GB, con la tabla n-gram accesible desde fichero o RAM.
- Generación de texto en inglés sin filtros editoriales: el ajuste `uncensored` lo hace útil para exploración creativa, redacción técnica o evaluación de sesgos de modelos alineados, siempre con moderación externa.
- Evaluación de decodificación especulativa: al incluir DFlash 2 y no MTP, es un banco de pruebas para medir el impacto del drafter en latencia con expertos parcialmente en CPU.
- Inferencia local en estación de trabajo con RTX 5090 y 64 GB de RAM: el pack está verificado en Windows 11 con una RTX 5090, lo que permite ejecutar un MoE de 35B en hardware de consumo con expertos repartidos entre GPU y RAM.
- Prototipado de asistentes multimodales en inglés: combinando visión y contexto largo se pueden construir demos de Q&A sobre documentos escaneados o capturas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta verificación funcional: hashes de sección correctos, generación de texto, entrada de imagen y un prompt de 68k tokens en una RTX 5090 con 64 GB de RAM. También advierte que la salida greedy no se repite exactamente entre peticiones cuando algunos expertos se ejecutan en CPU.

## Requisitos de hardware

- Tamaño del pack: 61.719.010.851 bytes (57,48 GiB).
- GPU: NVIDIA Blackwell con `sm_120` (probado en RTX 5090 de 32 GB). No se han probado otras GPUs.
- RAM del sistema: 64 GB recomendados; con `--ple-io ram` la tabla n-gram de 20,3 GiB se carga entera en RAM y deja poco espacio libre en una máquina de 64 GB. El valor por defecto (`--ple-io`) lee filas del fichero bajo demanda.
- En una RTX 5090 (32 GB, con escritorio en la misma tarjeta) caben aproximadamente el 75 % de los expertos; el resto se ejecuta en CPU desde RAM page-locked.
- No se ha probado con más de una GPU.
- Motor de inferencia: Basalt 0.7.2 o superior (`basalt serve`). No se mencionan soporte en vLLM, llama.cpp, Ollama ni TGI para este formato.
- Comando de ejemplo: `basalt serve --model Qwen4-35B-A3B-Unbound-v1.4-Q8_0.basalt --max-context 81920 --kv int8 --vision dynamic`.
- Latencia y throughput: no disponibles; la model card indica únicamente que decodifica más lento que los packs NVFP4 por el mayor tamaño.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Unbound-v1.4-Q8_0-Basalt (este) | 35B totales / 3B activos | hasta 81.920 | Q8_0 expertos, BF16 visión | Apache 2.0 | Hugging Face, formato `.basalt` |
| Qwen4-35B-A3B-Unbound v1.4 (nokeep, packs oficiales NVFP4) | 35B totales / 3B activos | no disponible | NVFP4 (4 bits) expertos, Q8_0 tabla n-gram en variante PLE | Apache 2.0 | Hugging Face, formato Basalt |
| Qwen4-35B-A3B-Unbound-Q8_0-Basalt (v1.2, ajgazin) | 35B totales / 3B activos | no disponible | Q8_0 | Apache 2.0 | Hugging Face, formato `.basalt` |
| Qwen4-35B-A3B (Qwen) | 35B totales / 3B activos | no disponible | no disponible | Apache 2.0 (según la model card) | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- El modelo base es `uncensored`: según el aviso de seguridad de nokeep, puede responder a peticiones dañinas. Requiere moderación independiente y aprobación explícita para efectos secundarios fuera del modelo.
- Solo soporta inglés (`language: en`).
- Decodificación más lenta que los packs NVFP4 oficiales debido al mayor tamaño (57,48 GiB) y a que parte de los expertos se ejecuta en CPU.
- La salida greedy no es determinista entre peticiones cuando algunos expertos corren en CPU, porque el motor mueve expertos entre tarjeta y RAM y los kernels de CPU redondean de forma distinta.
- No incluye drafter MTP: `--drafter mtp` no está disponible; solo DFlash 2.
- No probado con tool calls, con más de una GPU ni con GPUs distintas de la RTX 5090.
- Requiere Basalt 0.7.2 o superior y una GPU NVIDIA Blackwell (`sm_120`); no hay soporte documentado en otros motores.
- El pack debe pasarse por su ruta real, no mediante un symlink (la caché de Hugging Face almacena los ficheros como symlinks).
- Conversión no oficial, no afiliada a nokeep ni a Qwen.
- Con `--ple-io ram` la tabla n-gram de 20,3 GiB consume gran parte de la RAM en una máquina de 64 GB.
- Licencia Apache 2.0 con el `NOTICE` de nokeep incluido sin cambios; conviene revisarlo antes de uso comercial.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ajgazin/Qwen4-35B-A3B-Unbound-v1.4-Q8_0-Basalt
- Modelo base: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- GGUF de origen: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-GGUF
- Pack v1.2: https://huggingface.co/ajgazin/Qwen4-35B-A3B-Unbound-Q8_0-Basalt
- Motor Basalt: https://github.com/jesdga95/basalt
- Sitio de nokeep: https://nokeep.ai
- Drafter DFlash 2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
