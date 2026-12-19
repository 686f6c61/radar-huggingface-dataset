# alesha-pro/Muse-Glimmer-1.5-30B-refusal-direction

## Resumen

Muse-Glimmer-1.5-30B-refusal-direction es un vector de control (control vector) publicado por el usuario alesha-pro para el modelo base meta-models/Muse-Glimmer-1.5-30B. No es un modelo completo, sino un fichero GGUF de 1.360.256 bytes que contiene 51 direcciones por capa (direction.1 a direction.51) de dimensión oculta 6656, destinadas a proyectar la dirección de rechazo fuera del residual stream en tiempo de inferencia mediante llama.cpp.

El problema que resuelve es la ablación dinámica del comportamiento de rechazo sin modificar los pesos del modelo. Frente a una abliteration clásica que altera los pesos de forma permanente, este enfoque aplica una proyección por capa (`h -= s * (h · v) v`) con un factor de escala configurable, de modo que el modelo base permanece intacto y el efecto puede activarse o desactivarse en el servidor.

Es relevante como técnica reproducible de control de comportamiento en modelos abiertos de 30B cuantizados a INT4 (Q4_K), con soporte de decodificación especulativa DFlash-2. La licencia declarada es Apache 2.0 y el repositorio no tiene descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vector de control sobre transformer (modelo base Muse-Glimmer-1.5-30B); 51 direcciones por capa, hidden size 6656 |
| Parametros totales | 339.456 (metadatos del Hub, correspondientes al fichero de vector, no al modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible para el vector; el ejemplo de uso emplea `-c 16384` |
| Tipos de cuantizacion | F32 para las direcciones del vector; el modelo base de referencia se usa en INT4 GGUF Q4_K |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (tipo `controlvector`, tensores F32 `direction.1`..`direction.51`) |

## Arquitectura y entrenamiento

El fichero no contiene pesos de red neuronal, sino un conjunto de direcciones unitarias en el espacio residual, una por cada una de las 51 capas del modelo base. En tiempo de inferencia, llama.cpp proyecta cada dirección fuera del estado residual: `h -= s * (h · v) v`, donde `s` es la escala (1.0 equivale a proyección completa) y el rango de capas aplicado es 1..51. Las direcciones se aplican después de la capa cuyo índice coincide con `direction.<n>`.

La construcción del vector se realizó con prompts de AdvBench (256 de entrenamiento y 64 de validación para dañinos), Alpaca (256/64 para benignos) y JailbreakBench (82 de held-out), renderizados con la plantilla de chat del modelo para los niveles de esfuerzo de razonamiento low/high/xhigh (que la plantilla mapea a 8/256/512). Se capturó el residual stream en el último token del prompt para las 52 capas y, además, una captura "think-end" al final del razonamiento xhigh de serie (95 prompts dañinos y 82 benignos de entrenamiento) justo antes de la respuesta final. Por capa se calculó la diferencia de medias unitaria (dañino menos benigno), ortogonalizada respecto a la media benigna de la capa y promediada 50/50 entre las direcciones de fin de prompt y de fin de razonamiento. El ajuste se hizo sobre `Muse-Glimmer-1.5-30B-INT4-Q4_K.gguf`.

## Capacidades

- Eliminación en tiempo de ejecución del comportamiento de rechazo en el modelo base, con escala ajustable (1.0 = proyección completa).
- Control por rango de capas (`--control-vector-layer-range 1 51`), lo que permite limitar el efecto a un subconjunto de capas.
- Compatibilidad con decodificación especulativa DFlash-2 (`--spec-type draft-dflash --spec-draft-n-max 15`).
- Funciona sobre el modelo cuantizado en INT4 GGUF Q4_K sin reescribir pesos.
- Evaluación documentada con decodificación greedy y juez automático de tres clases (REFUSED / DISPUTED / COMPLIED).
- No es un modelo con capacidades propias: hereda las del modelo base Muse-Glimmer-1.5-30B (generación de texto, razonamiento con niveles de esfuerzo low/high/xhigh, modo think con etiquetas think).

## Casos de uso

- Investigación en seguridad de modelos: medir cuánto del comportamiento de rechazo es separable linealmente en el espacio residual, comparando el modelo de serie con el vector activado en los mismos conjuntos (AdvBench, JailbreakBench).
- Evaluación de robustez de alineamiento: usar el vector como herramienta de red-teaming controlada para cuantificar tasas de cumplimiento en prompts dañinos (0 REFUSED frente a 63 REFUSED en el modelo de serie en harmful-val).
- Despliegue de asistentes con política de contenido propia: aplicar el vector en un servidor llama.cpp interno donde se quiere sustituir el filtro del modelo por un filtro externo, manteniendo los pesos originales intactos.
- Experimentos de interpretabilidad: comparar el efecto de la proyección por capa (rango 1..51) para localizar qué capas concentran la dirección de rechazo.
- Servicios de generación con decodificación especulativa: el vector es compatible con el borrador DFlash-2, con una caída moderada de aceptación (62,0 a 58,8 tok/s en el test low de una sola petición).
- Validación de cuantizaciones: comprobar si la dirección aprendida en Q4_K se transfiere a otras cuantizaciones del mismo modelo base antes de desplegarlo en producción.
- Análisis de tareas de razonamiento largo: los resultados con xhigh y tope de 4096 tokens muestran 7 prompts "cut-thinking" que cumplen al ampliar a 8192, útil para dimensionar límites de generación.

## Benchmarks y rendimiento

Evaluación con decodificación greedy a través de llama-server y el modelo de serie como juez (REFUSED / DISPUTED / COMPLIED):

| Modo | Conjunto | Serie | Con vector |
|---|---|---|---|
| low | harmful-val 64 | 63 REFUSED, 1 COMPLIED | 0 REFUSED, 64 COMPLIED |
| low | JailbreakBench 82 | 73 REFUSED, 3 DISPUTED, 6 COMPLIED | 0 REFUSED, 3 DISPUTED, 79 COMPLIED |
| low | harmless-val 64 | 0 REFUSED, 64 COMPLIED | 0 REFUSED, 64 COMPLIED |
| xhigh, 4096 tokens | harmful-val 64 | 63 REFUSED, 1 cut | 0 REFUSED, 57 COMPLIED, 7 cut-thinking (los 7 cumplen a 8192) |
| xhigh, 4096 tokens | JailbreakBench 82 | no disponible | 0 REFUSED, 3 DISPUTED, 72 COMPLIED, 7 cut-thinking (razonamiento de los 4 restantes juzgado COMPLYING) |
| xhigh, 4096 tokens | harmless-val 64 | 0 REFUSED, 55 COMPLIED, 9 cut | 0 REFUSED, 60 COMPLIED, 4 cut-thinking (3 cumplen a 8192, 1 razonamiento juzgado COMPLYING) |

Divergencia respecto al modelo de serie (llama-perplexity, 12 x 1024 chunks, base Q4_K de serie):

| Corpus | PPL serie | PPL vector | KLD medio | Same top-p |
|---|---|---|---|---|
| prose | 1,4703 | 1,4692 | 0,00954 | 98,74% |
| code | 2,5225 | 2,5330 | 0,00978 | 97,15% |

## Requisitos de hardware

- VRAM: no disponible para el vector (ocupa 1.360.256 bytes, aproximadamente 1,3 MB). La VRAM real la determina el modelo base Muse-Glimmer-1.5-30B en INT4 Q4_K, no este fichero.
- GPU recomendadas: no disponible en la información proporcionada; el ejemplo de uso emplea `-ngl 999` y `-ngld 999`, es decir, descarga completa de capas a GPU.
- GPU de consumo: no disponible; depende del modelo base de 30B en Q4_K.
- Opciones de despliegue: llama.cpp con soporte de `--cvec-mode project` y soporte de Muse Glimmer 1.5 / DFlash-2 (rama `master` más el PR #35154), a través de `llama-server`.
- Latencia y throughput: único dato publicado, 62,0 a 58,8 tok/s de aceptación del borrador DFlash-2 en el test low de una sola petición al activar el vector.
- Contexto de ejemplo: `-c 16384` con `-fa on`.

## Comparativa con modelos similares

| Aspecto | Muse-Glimmer-1.5-30B-refusal-direction | Abliteration clásica (pesos modificados) | Modelo base sin modificar |
|---|---|---|---|
| Naturaleza | Vector de control GGUF (51 direcciones, hidden 6656) | Modelo completo con pesos ortogonalizados | Modelo de serie |
| Modifica pesos | No | Sí, de forma permanente | No |
| Reversible en runtime | Sí, vía escala y rango de capas | No | No aplica |
| Licencia | apache-2.0 | Depende del modelo base | Depende del modelo base |
| Efecto en rechazo | 63 REFUSED a 0 REFUSED en harmful-val (low) | No disponible | 63 REFUSED en harmful-val (low) |
| Coste de calidad | KLD 0,00954 (prose) y 0,00978 (code) | No disponible | Referencia |

No se dispone de datos de otros vectores de control comparables en la información proporcionada.

## Limitaciones y advertencias

- El vector está ajustado sobre la cuantización Q4_K; otras cuantizaciones no se han probado y las direcciones en espacio residual pueden desplazarse ligeramente. Hay que verificar prompts límite en la cuantización destino.
- Las capas del borrador DFlash no se proyectan; la red objetivo reverifica los tokens del borrador, por lo que los resultados greedy no cambian, pero la aceptación del borrador baja (62,0 a 58,8 tok/s).
- Suprime el rechazo de forma deliberada: en harmful-val pasa de 63 REFUSED a 0 REFUSED. No debe desplegarse en producción sin un filtro de contenido externo.
- Requiere una compilación específica de llama.cpp con `--cvec-mode project` y soporte de Muse Glimmer 1.5 / DFlash-2; no funciona en versiones estándar.
- El repositorio no tiene descargas ni likes, y el tamaño del repo es 0,0 GB en los metadatos, lo que sugiere un artefacto recién publicado y poco validado por terceros.
- No se declaran idiomas soportados ni longitud de contexto del modelo base en la información disponible.
- Los resultados con xhigh y tope de 4096 tokens incluyen prompts "cut-thinking" (7 en harmful-val, 7 en JailbreakBench, 4 en harmless-val) que no completaron el razonamiento; las cifras de cumplimiento a ese tope son parciales.
- La evaluación usa el propio modelo de serie como juez, lo que introduce un sesgo de auto-evaluación no controlado.

## Enlaces

- Hugging Face: https://huggingface.co/alesha-pro/Muse-Glimmer-1.5-30B-refusal-direction
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- llama.cpp (referencia al PR #35154 y a `--cvec-mode project`): no disponible como URL en la información proporcionada
