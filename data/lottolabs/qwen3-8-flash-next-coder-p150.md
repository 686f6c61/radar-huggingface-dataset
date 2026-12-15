# Lottolabs/Qwen3.8-Flash-Next-Coder-P150

## Resumen

Qwen3.8-Flash-Next-Coder-P150 es un paquete de pesos cuantizados en formato block-float BFP4 publicado por Lottolabs, pensado exclusivamente para ejecutar el modelo Qwen3.8-Flash-Next Coder sobre una tarjeta Tenstorrent Blackhole P150 mediante el backend `tt` del motor Strata. No es un modelo independiente: no incluye tokenizador, capas de atención, embeddings ni LM-head, que se descargan del GGUF de referencia durante la configuración de Strata.

El artefacto contiene los expertos enrutados de las 48 capas del MoE re-cuantizados con GPTQ al formato `bfp4_b` de Tenstorrent, el plan de colocación `bfp4-tiered-2.4e+10` que decide qué expertos residen en la DRAM de la tarjeta y cuáles se leen desde memoria anfitriona fijada vía PCIe, y los expertos de la capa de borrador MTP en BFP4 con su perfil de enrutamiento para decodificación especulativa. El repositorio ocupa 59,8 GB repartidos en 340 ficheros.

Su relevancia es de nicho pero concreta: permite que un modelo MoE de gran tamaño corra en una única tarjeta de aceleración no NVIDIA, con una puerta de calidad medida frente al GGUF de referencia en float32 (cambio de perplejidad de +0,09 % y 45/50 en GSM8K sobre las primeras 50 preguntas).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer (modelo base Qwen3.8-Flash-Next), 48 capas x 256 expertos enrutados con matrices gate/up/down; capa MTP de borrador con 512 expertos |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GPTQ-BFP4 (`bfp4_b` de Tenstorrent), con un exponente compartido por cada 16 canales o columnas de salida; formato block-float de 4 bits |
| Idiomas soportados | no disponible (no se declaran en la model card) |
| Licencia | qwen-community-1.0 (etiquetada como `other` en la metadata) |
| Formato de pesos | ficheros `.npy` (uint8 e int32) con el layout de bytes exacto que leen los kernels de la P150; no incluye safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base es un MoE de tipo transformer al que se le aplica una cuantización en cascada. El punto de partida es el GGUF `ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-Coder-GGUF` en IQ1_M, revisión `5348543e0147355ac9cbcb031184a3546350988e`, que conserva 256 de los 512 expertos enrutados del Qwen3.8-Flash-Next original. Sobre ese material se ejecuta una pasada en float32 en PyTorch de los pesos de-cuantizados, capa por capa, sobre un conjunto de calibración de 128 secuencias de 2048 tokens (más 16 reservadas): 48 de chat (UltraChat 200k train_sft), 48 de código (Python, C/C++/CUDA, TypeScript/JavaScript, Rust y Go), 16 de instrucciones (databricks-dolly-15k) y 16 de documentación Markdown, disjuntas del conjunto de evaluación de la puerta de calidad.

El algoritmo es GPTQ con act-order, amortiguación del 1 % y un exponente compartido por bloque de 16 valores elegido por mínimo error cuadrático medio (recorte en el rango -1..2), emitido como bloques `bfp4_b` idénticos bit a bit a los que espera tt-metal. Los Hessianos de entrada se calculan por experto sobre sus filas enrutadas (gate y up comparten uno; los expertos poco enrutados usan un prior de media de capa de hasta 8192 filas). El proceso completo tardó 62 minutos en una RTX 3090. El plan de asignación `fnx.quant.alloc --tiered 2.4e10` mantiene los 8680 expertos más enrutados (85,9 % de todos los enrutamientos, 24,0 GB) residentes en la DRAM de la P150 y lee los otros 3608 desde memoria anfitriona fijada por PCIe.

La capa MTP de borrador se convierte a BFP4 con exponente por bloque por mínimo MSE y su perfil de enrutamiento se obtiene de rondas de borrador sobre texto de calibración en la propia P150; los 254 expertos más frecuentes permanecen en DRAM. Además, el repositorio incluye residentes del modelo completo IQ3_S (8823 expertos, 155-221 por capa) cuantizados con GPTQ con el exponente de bloque fijado en la primera columna de cada bloque de 16 y bloques enteros en act-order, con 30 minutos de cómputo en una RTX 3090.

## Capacidades

- Generación de texto y código: el modelo base está orientado a tareas de programación (variante Coder) y el conjunto de calibración incluye Python, C/C++/CUDA, TypeScript/JavaScript, Rust y Go.
- Razonamiento matemático: se evalúa con GSM8K en la propia model card (45/50 en las primeras 50 preguntas en la P150).
- Decodificación especulativa: incluye una capa MTP de borrador con 512 expertos en BFP4 y perfil de enrutamiento, lo que habilita decodificación especulativa en el backend `tt`.
- Ejecución MoE con expertos fuera de dispositivo: los kernels MoE leen expertos desde memoria anfitriona fijada por PCIe cuando no caben en DRAM.
- Capacidades de tool calling, agentes, visión o audio: no disponibles en la información proporcionada.
- Multilingüismo: no disponible; la model card no declara idiomas.

## Casos de uso

- Inferencia de un MoE grande en acelerador Tenstorrent: el paquete permite ejecutar Qwen3.8-Flash-Next Coder en una única Blackhole P150 con el backend `tt` de Strata, sin GPU NVIDIA, usando el plan de colocación tiered para repartir expertos entre DRAM y memoria anfitriona.
- Evaluación de cuantización BFP4 en hardware no NVIDIA: investigadores que quieran medir el impacto de la cuantización a 4 bits block-float frente al GGUF en float32 disponen de una puerta de calidad ya definida (perplejidad, top-1, KL y GSM8K).
- Decodificación especulativa con borrador MTP: los expertos del drafter y su perfil de enrutamiento permiten acelerar la generación manteniendo los 254 expertos más usados en DRAM.
- Asistencia de código en entornos con presupuesto de memoria ajustado: el reparto tiered (24,0 GB residentes y el resto por PCIe) hace viable un modelo de 48 capas y 256 expertos por capa en una tarjeta con memoria limitada.
- Reproducción de la cadena de cuantización: el comando `tt/tools/tt_artifacts.py regenerate` de Strata permite repetir calibración, GPTQ-BFP4, plan y residentes IQ3_S en una GPU CUDA con al menos 16 GB.
- Integración en pipelines de Strata: los artefactos se descargan en un commit fijado (`tt/artifacts.json`, `tt/tools/tt_artifacts.py fetch`), lo que facilita despliegues reproducibles en el motor `fnx`.
- Comparación de motores: la model card reporta 45/50 en GSM8K en la P150 frente a 44/50 en el motor CUDA de Strata sobre una RTX 3090, lo que sirve para validar la paridad numérica entre backends.

## Benchmarks y rendimiento

Puerta de calidad en la P150 con el backend `tt` de Strata en configuración por defecto, frente al GGUF publicado evaluado en float32 (registros chat/code/doc con teacher forcing más GSM8K). La evaluación se cerró el 2026-10-07 sobre la colocación de 22,0 GB de las mismas filas; la colocación no altera la numerística.

| Metrica | P150 |
|---|---|
| Cambio de perplejidad, todos los registros | +0,09 % (chat +0,37 %, code -0,18 %) |
| Concordancia top-1 | 0,937 |
| Divergencia KL | 0,038 |
| GSM8K, primeras 50 | 45/50 (motor CUDA de Strata en RTX 3090: 44/50) |

Puerta de calidad de los residentes IQ3_S del modelo completo en la P150 (MoE en CPU con esos residentes):

| Metrica | Valor |
|---|---|
| Divergencia KL | 0,0279 (0,0437 con BFP4 por mínimo MSE de los valores del GGUF) |
| Concordancia top-1 | 0,942 (0,925) |
| Perplejidad | -0,66 % (-2,21 %) |
| GSM8K-50 | 45/50 (45/50) |

La model card anuncia una sección de velocidad de decodificación en una P150 con prompts de chat, código y documentación, pero los valores no aparecen en la información disponible.

## Requisitos de hardware

- Tarjeta objetivo: una Tenstorrent Blackhole P150. El paquete no está pensado para GPU NVIDIA ni para CPU.
- Memoria en dispositivo: la colocación por defecto ocupa 24,0 GB de DRAM de la tarjeta para los 8680 expertos más enrutados; la puerta de calidad se cerró sobre una colocación de 22,0 GB de las mismas filas.
- Memoria anfitriona: los 3608 expertos restantes se leen desde memoria anfitriona fijada por PCIe, por lo que se necesita RAM del host suficiente para alojarlos además del GGUF base.
- Dependencias: el tokenizador, la atención, los embeddings y el LM-head provienen del GGUF que descarga la configuración de Strata; sin él los ficheros no son utilizables.
- Despliegue: exclusivamente mediante el backend `tt` de Strata (motor `fnx`, carpeta `tt/`), con descarga de artefactos vía `tt/tools/tt_artifacts.py fetch` en un commit fijado.
- Regeneración de artefactos: requiere una GPU CUDA con al menos 16 GB (el proceso original usó una RTX 3090).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Lottolabs/Qwen3.8-Flash-Next-Coder-P150 | no disponible (48 capas x 256 expertos enrutados) | no disponible | `.npy` BFP4 para P150 | qwen-community-1.0 | Hugging Face, 0 descargas, 1 like |
| ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-Coder-GGUF (IQ1_M) | no disponible | no disponible | GGUF | no disponible | Hugging Face, revisión fijada por Strata |
| ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-GGUF (IQ3_S) | no disponible (512 expertos) | no disponible | GGUF | no disponible | Hugging Face, revisión `ed59f92082b1e93c0e96d60a8b11aab089b52f09` |
| Qwen/Qwen3.8-Flash-Next | no disponible | no disponible | no disponible | no disponible | Hugging Face |

La diferencia clave frente a los GGUF de ISTA-DASLab es el formato y el destino: los GGUF son portables entre motores (llama.cpp, entre otros), mientras que este paquete solo es útil para el backend `tt` de Strata en una P150 y no contiene el modelo completo. Frente al Qwen3.8-Flash-Next original, conserva 256 de los 512 expertos enrutados en la variante Coder y añade una cuantización adicional a BFP4.

## Limitaciones y advertencias

- No es un modelo independiente: sin el GGUF que descarga Strata no hay tokenizador, atención, embeddings ni LM-head; los ficheros no sirven para otros motores.
- Dependencia dura de hardware y software: solo funciona en una Tenstorrent Blackhole P150 con el backend `tt` de Strata, en un commit fijado de los artefactos.
- Cuantización en cascada: parte de un GGUF IQ1_M ya muy agresivo y se re-cuantiza a BFP4 de 4 bits, por lo que la fidelidad respecto al modelo original Qwen3.8-Flash-Next no está medida directamente en la model card; las métricas comparan contra el GGUF en float32.
- Se conservan 256 de los 512 expertos enrutados del modelo original en la variante Coder, lo que reduce la capacidad respecto al modelo completo.
- El reparto tiered implica lecturas por PCIe de 3608 expertos; el impacto en latencia no se cuantifica en la información disponible.
- Idiomas soportados no declarados: no se puede asumir cobertura multilingüe sin verificación.
- Licencia qwen-community-1.0: conviene revisar sus términos antes de uso comercial, ya que la metadata la etiqueta como `other`.
- Riesgo de alucinación y sesgos: no hay evaluación específica reportada; las métricas publicadas se limitan a perplejidad, top-1, KL y GSM8K.
- Adopción mínima: 0 descargas y 1 like en el momento de la consulta, sin señales de uso en producción.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Lottolabs/Qwen3.8-Flash-Next-Coder-P150
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- GGUF de origen (IQ1_M, variante Coder): https://huggingface.co/ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-Coder-GGUF
- GGUF de referencia (IQ3_S, modelo completo): https://huggingface.co/ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-GGUF
- Motor Strata (backend `tt`): https://github.com/Niko1221/Strata
