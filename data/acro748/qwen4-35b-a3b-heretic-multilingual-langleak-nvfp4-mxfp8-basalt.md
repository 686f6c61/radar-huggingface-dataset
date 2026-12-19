# Acro748/Qwen4-35B-A3B-Heretic-Multilingual-Langleak-NVFP4-MXFP8-Basalt

## Resumen
Este repositorio contiene cuatro variantes empaquetadas en formato Basalt del modelo Qwen4-35B-A3B, una arquitectura mixta de tipo MoE con 35.000 millones de parametros totales y 3.000 millones activos, derivada de la base abliterada `synthetic0x/Qwen4-35B-A3B-Heretic`. El autor, Acro748, aplica una cadena de fusion de dos LoRA (una correccion multilingue sobre `lm_head` y una correccion de atencion lineal denominada langleak-fix sobre 190 modulos de atencion) y reempaqueta los pesos con cuantizacion NVFP4 en los expertos enrutados y MXFP8 en las capas de borde.

El paquete esta disenado para inferencia multimodal imagen-texto a texto con un presupuesto de VRAM ajustado: los pesos calientes (atencion, proyecciones densas, cabeza de salida, hyper-connections y capas MTP) ocupan unos 3,1 GiB y permanecen en GPU, mientras que la tabla n-gram (`per_layer_token_embd`, 21,76 GB en Q8_0) se transmite por streaming desde disco. Incluye capas borrador MTP oficiales de `Qwen/Qwen4-35B-A3B` y el drafter DFlash2 para decodificacion especulativa.

La relevancia actual reside en que ofrece una ruta de despliegue de un MoE de 35B en tarjetas de 16 GiB con calidad medida frente al modelo oficial en BF16 (KLD medio de 0,1546 y 89,93 % de coincidencia top-1 en la variante de mayor calidad), a costa de una licencia Apache 2.0 y de una cadena de fusiones que conviene auditar antes de usarlo en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido con atencion lineal indexada, hyper-connections y capas MTP (multi-token prediction); empaquetado Basalt |
| Parametros totales | 35B (32,21B en parametros de expertos enrutados: 40 capas x 256 expertos) |
| Parametros activos | 3B (según la nomenclatura A3B del modelo base) |
| Longitud de contexto | 65.536 tokens en la suite de evaluacion (max_context=65536); soporte de KV en NVFP4 hasta 256k segun la configuracion citada |
| Tipos de cuantizacion | NVFP4 (E2M1 con escala UE4M3 por grupo de 16) en expertos de capas 4-35; MXFP8 (tipo 46 con escala UE8M0 por grupo de 32) en capas 0-3 y 36-39; Q8_0 en proyecciones densas y tabla n-gram; int8 en la cabeza; E4M3 en hyper-connections; variantes uniformes NVFP4 en las 40 capas |
| Idiomas soportados | No disponible (etiqueta multilingual en los tags; el autor reporta 0 % de fuga a otros idiomas en pruebas) |
| Licencia | Apache 2.0 |
| Formato de pesos | Basalt (20 secciones por pack); el modelo base dispone de GGUF y safetensors |
| Bits por peso efectivos | 5,25 bpw de media en la variante MXFP8-edge (4,5 bpw NVFP4 + 8,25 bpw MXFP8 en bordes); ~4,5 bpw uniforme en las variantes NVFP4 |
| Tamano del repo | 232,6 GB (cuatro packs mas checksums) |

## Arquitectura y entrenamiento
El modelo base es un transformer MoE de 40 capas con 256 expertos por capa y 35B de parametros totales, del que se activan 3B por token. Incorpora atencion lineal indexada (modulos `in_proj_qkv/z/a/b/out_proj` mas q/k/v/o indexados), hyper-connections en precision E4M3 y capas MTP oficiales tomadas de los shards 31-33 de `Qwen/Qwen4-35B-A3B`, lo que habilita decodificacion especulativa junto con el drafter DFlash2.

No se dispone de datos sobre el numero de tokens de preentrenamiento ni sobre el proceso de RLHF/DPO del modelo original. La cadena de fusion aplicada por el autor es: base abliterada `synthetic0x/Qwen4-35B-A3B-Heretic`; LoRA `LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA` solo sobre `lm_head` con escala 1,0; LoRA `Qwen4-35B-A3B-Heretic-V2-DenseOnly.gguf` sobre capas 8-33 con rango 3 y escala 1,5; correccion por proyeccion ortogonal de `ssm_out` a 1,25x o 1,5x para eliminar el artefacto de permutacion de columnas; y LoRA `Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA` (r=16, alpha=16) sobre 190 modulos de atencion. El reempaquetado cuantiza los expertos enrutados en NVFP4 y re-redondea a MXFP8 las capas de borde 0-3 y 36-39, lo que segun el autor mejora todas las metricas frente a la cuantizacion uniforme.

## Capacidades
- Generacion de texto y razonamiento multi-turno con ventana de hasta 65.536 tokens en la suite de evaluacion.
- Procesamiento de imagen y texto (`image-text-to-text` como pipeline declarado).
- Razonamiento de multiples pasos y decodificacion especulativa mediante capas MTP y drafter DFlash2.
- Capacidades multilingues reforzadas por la LoRA Multilingual-Fix, con pureza de idioma reportada del 0 % de fuga en pruebas del autor.
- Atencion lineal indexada en las capas que la incorporan, orientada a eficiencia en contextos largos.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Modo de razonamiento con etiquetas think: no disponible en la informacion proporcionada.
- Soporte de audio: no disponible.

## Casos de uso
- Asistente multimodal en tarjeta de 16 GiB: el reparto de pesos (3,1 GiB calientes en GPU, expertos divididos entre RAM y GPU, tabla n-gram en streaming) permite servir un MoE de 35B con pico de generacion medido de 14,8/16 GiB en una RTX 4090 o similar.
- Atencion al cliente multilingue: la fusion de la LoRA Multilingual-Fix y la pureza de idioma reportada lo hacen adecuado para conversaciones multi-turno con contexto de hasta 65.536 tokens sin derivas de idioma.
- Procesamiento de documentos con imagen y texto: el pipeline image-text-to-text permite extraer y razonar sobre contenido de capturas, formularios o paginas escaneadas en una sola pasada.
- Generacion asistida con decodificacion especulativa: las capas MTP y el drafter DFlash2 reducen la latencia de generacion en despliegues interactivos donde el throughput por usuario es critico.
- Evaluacion comparativa de cuantizaciones: los cuatro packs (MXFP8-edge frente a NVFP4 uniforme, 1,25x frente a 1,5x) permiten medir el compromiso entre 2,8 GiB de ahorro y perdida de fidelidad (KLD medio 0,1546 frente a 0,1571 en la variante 1,25x).
- Despliegue en entornos con RAM limitada: las variantes uniformes NVFP4 reducen la seccion de expertos de 19,688 GiB a 16,875 GiB, lo que rebaja el objetivo de copia en RAM en tarjetas pequenas.
- Investigacion sobre fusion de LoRA y estabilidad de cola: la suite de 417 conversaciones y 205.459 filas con KLD p99.9 y max permite estudiar el efecto de la correccion langleak en la cola extrema (p99.9 de 4,99 frente a 5,36 al subir la correccion de 1,25x a 1,5x).

## Benchmarks y rendimiento
Suite del autor: referencia Qwen4 BF16 oficial, role=assistant, top=256, max_context=65536, boot=2000, KV en NVFP4 256k; 417 conversaciones y 205.459 filas.

| Variante | KLD medio | Mediana | p99.9 | Max | Same top-1 | Ratio PPL |
|---|---|---|---|---|---|---|
| A — 1,25x + langleak, bordes MXFP8 | 0,1546 ± 0,0071 | 0,00199 | 4,99 | 11,65 | 89,93 % | 1,1473 |
| B — 1,5x + langleak, bordes MXFP8 | 0,1654 ± 0,0077 | 0,00209 | 5,36 | 12,32 | 89,65 % | 1,1593 |
| 1,25x, NVFP4 uniforme | 0,1571 ± 0,0073 | 0,00203 | 5,06 | 12,65 | 89,85 % | 1,1507 |
| 1,5x, NVFP4 uniforme | 0,1673 ± 0,0078 | 0,00212 | 5,41 | 13,56 | 89,59 % | 1,1618 |
| Referencia V3.2 NVFP4 uniforme (sin langleak) | 0,1292 | no disponible | no disponible | no disponible | 91,31 % | no disponible |
| Referencia V3.2 bordes MXFP8 0-3, 36-39 (sin langleak) | 0,1271 | no disponible | no disponible | no disponible | 91,34 % | no disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware
- VRAM: pesos calientes (atencion, densas, cabeza, hyper-connections, MTP) ~3,1 GiB en GPU; expertos divididos ~11,4 GiB en copia RAM y ~8 GiB en GPU sobre una tarjeta de 16 GiB; pico de generacion medido de 14,8/16 GiB.
- Almacenamiento: pack MXFP8-edge de 44,441 GiB; la tabla n-gram (`per_layer_token_embd`) ocupa 21,76 GB (45,6 % del pack) y se transmite por streaming con cache de filas de 4 MiB, nunca residente en VRAM.
- GPU recomendadas: RTX 4090 o cualquier GPU de 16 GiB con el esquema de reparto descrito; para despliegue sin reparto a RAM se requiere VRAM suficiente para los expertos completos (seccion de 19,688 GiB en MXFP8-edge o 16,875 GiB en NVFP4 uniforme) mas los pesos calientes, lo que apunta a A100 40/80 GB o H100.
- Cabe en GPU de consumo: si, en tarjetas de 16 GiB con el esquema de streaming de la tabla n-gram y reparto de expertos entre RAM y GPU.
- Opciones de despliegue: runtime Basalt (libreria declarada en el repo); el modelo base dispone de GGUF, por lo que llama.cpp/Ollama son viables sobre la base, no sobre los packs Basalt. vLLM y TGI: no disponible.
- Latencia y throughput: no disponibles; el autor solo reporta el pico de memoria de generacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Acro748/Qwen4-35B-A3B-Heretic-Multilingual-Langleak (este) | 35B totales / 3B activos | 65.536 (suite); KV NVFP4 hasta 256k | KLD 0,1546; top-1 89,93 % frente a BF16 oficial | Apache 2.0 | Hugging Face, formato Basalt |
| synthetic0x/Qwen4-35B-A3B-Heretic | 35B / 3B | no disponible | no disponible | no disponible | Hugging Face, safetensors y GGUF |
| Qwen/Qwen4-35B-A3B (oficial) | 35B / 3B | no disponible | Referencia BF16 de la suite | no disponible | Hugging Face |
| Packs V3.2 (mismo pipeline, sin langleak) | 35B / 3B | 65.536 (misma suite) | KLD 0,1271-0,1292; top-1 91,31-91,34 % | no disponible | Repo companero citado por el autor |

## Limitaciones y advertencias
- El modelo base es una version abliterada: la supresion de mecanismos de rechazo puede aumentar la probabilidad de respuestas inapropiadas o inseguras, lo que exige filtros y politicas de uso adicionales en produccion.
- La adicion de la LoRA langleak-fix multiplica por ~2,4 la KLD mediana respecto a los packs sin ella, sacrificando fidelidad en filas tipicas a cambio de robustez en la cola extrema; el KLD medio empeora de 0,1271-0,1292 a 0,1546.
- La variante B (correccion 1,5x) es peor que la A en todas las metricas (KLD medio 0,1654 frente a 0,1546; top-1 89,65 % frente a 89,93 %), por lo que no es la opcion de calidad.
- Las variantes NVFP4 uniformes ahorran ~2,8 GiB pero pierden en todas las metricas frente a los bordes MXFP8; el propio autor las describe como opciones de tamano, no de calidad.
- El despliegue depende de la tabla n-gram en streaming desde disco (21,76 GB): el rendimiento queda condicionado por el ancho de banda de almacenamiento y por la cache de filas de 4 MiB.
- El formato Basalt y la libreria asociada son poco extendidos; no hay constancia de soporte en vLLM, TGI ni llama.cpp para estos packs concretos.
- La cadena de fusion combina dos LoRA de terceros y una correccion ortogonal manual; la reproducibilidad depende de los repositorios enlazados y de sus versiones.
- El modelo es multimodal pero no se documentan evaluaciones especificas de vision en la informacion disponible.
- No hay datos de sesgos conocidos, idiomas soportados oficiales ni evaluaciones de alucinacion en la informacion proporcionada.
- Riesgo de alucinacion: no cuantificado en la informacion disponible.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/Acro748/Qwen4-35B-A3B-Heretic-Multilingual-Langleak-NVFP4-MXFP8-Basalt
- Modelo base: https://huggingface.co/synthetic0x/Qwen4-35B-A3B-Heretic
- LoRA Multilingual-Fix: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- GGUF del modelo base: https://huggingface.co/synthetic0x/Qwen4-35B-A3B-Heretic-GGUF
- LoRA langleak-fix: https://huggingface.co/Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA
- Espejo GGUF de la LoRA langleak-fix: https://huggingface.co/Baguvics/Qwen4-35B-A3B-langleak-fix-GGUF
- Modelo oficial Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Drafter DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
