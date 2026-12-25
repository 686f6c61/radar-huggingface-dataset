# doth4580/Qwen3.8-Flash-Next-DotH-MTP-EXL3-1.66bpw

## Resumen

`Qwen3.8-Flash-Next-DotH-MTP-EXL3-1.66bpw` es una cabeza MTP (multi-token prediction) reentrenada para el modelo Qwen3.8-Flash-Next, publicada por el usuario doth4580. Se trata de un drafter (modelo borrador) que la decodificacion especulativa emplea para proponer los siguientes tokens, que luego el modelo completo verifica. El repositorio contiene unicamente la parte reentrenada de la cabeza, cuantizada en EXL3 a 6-8 bits (107 MB), pensada para acoplarse al pack `Qwen3.8-Flash-Next-EXL3-1.66bpw` sobre veloGB10.

La relevancia de esta pieza es acotada pero importante en despliegues de inferencia: el drafter determina cuantos tokens propuestos son aceptados y, por tanto, la velocidad de decodificacion. Su entrenamiento se hizo sobre salidas del propio Flash-Next y solo afecta a las capas densas reentrenadas; los 512 expertos enrutados son los originales del pack. No modifica el texto servido, ya que la verificacion del modelo completo hace que la decodificacion especulativa sea sin perdida.

Conviene senalar desde el principio que este archivo concreto **no ha sido benchmarkeado** en GB10 ni en ningun otro motor, y que sus anchos de bits (6 y 8) no coinciden con los de la cabeza que ya viene dentro del pack de 1.66 bpw. Es, por tanto, una variante experimental publicada para pruebas de integracion, no una pieza con metricas propias verificadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cabeza MTP (multi-token prediction) sobre arquitectura MoE; mismo esquema de tensores, nombres y formas que la cabeza stock, con capas densas reentrenadas |
| Parametros totales | No disponible (la parte reentrenada ocupa 107 MB en EXL3; la cabeza completa en bf16 pesa 5,2 GB, de los cuales 5,0 GB son los 512 expertos enrutados no reentrenados) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | EXL3 a 6-8 bits: 6 bits para las dos proyecciones de entrada, 8 bits para la atencion y el experto compartido; normas, mezcladores de hiper-conexion y router sin cuantizar. El pack destino usa EXL3 a 1,66 bpw y expertos enrutados en EXL3 |
| Idiomas soportados | No disponible |
| Licencia | qwen-community-1.0 (campo `license: other` con `license_name: qwen-community-1.0`) |
| Formato de pesos | safetensors (`zz_doth_mtp_head.safetensors`, 53 tensores, 9 capas lineales en EXL3), mas `quantization_report.json`, `head_manifest.json`, `apply_head.py` y `SHA256SUMS` |

## Arquitectura y entrenamiento

El modelo es una cabeza de prediccion multi-token (MTP) que actua como borrador en decodificacion especulativa sobre Qwen3.8-Flash-Next. Mantiene exactamente la misma arquitectura, nombres de tensores y formas que la cabeza original del modelo: 53 tensores en total, con 9 capas lineales cuantizadas en EXL3 y el resto de componentes (normas, mezcladores de hiper-conexion y router) en precision sin cuantizar. Los 512 expertos enrutados no se incluyen en este repositorio, porque la cabeza reutiliza los que ya estan en el pack de destino (EN EXL3 en los packs EXL3, NVFP4 en FP4-Local), y la proyeccion del indexer tampoco esta presente.

El entrenamiento consistio en reentrenar unicamente las capas densas de la cabeza sobre salidas del propio Flash-Next, partiendo de la cabeza bf16 (`doth4580/Qwen3.8-Flash-Next-DotH-MTP-BF16`). Los 512 expertos enrutados conservan los pesos originales, por lo que el efecto tecnico del reentrenamiento se limita a aumentar la tasa de aceptacion de tokens borrador y, con ello, la velocidad de decodificacion. No se dispone de informacion sobre volumen de tokens, composicion del dataset ni uso de tecnicas de alineacion como RLHF o DPO.

La integracion se realiza mediante el script `apply_head.py`, que construye una copia del directorio del pack (sin tocar el original) y reescribe las 53 entradas del indice para que apunten a `zz_doth_mtp_head.safetensors`; al estar listado en el indice, los nodos con paralelismo tensorial reciben el archivo. El despliegue previsto es veloGB10 con `--model-dir`.

## Capacidades

- Decodificacion especulativa: propone los siguientes tokens como drafter y el modelo completo verifica cada propuesta, lo que garantiza salida sin perdida.
- Compatibilidad arquitectonica total con la cabeza MTP original de Qwen3.8-Flash-Next: mismos nombres, formas y esquema de indexado.
- Reutilizacion de expertos: emplea los 512 expertos enrutados ya presentes en el pack destino, sin duplicarlos.
- Orientado a entornos con paralelismo tensorial: el archivo se lista en el indice y se distribuye a los nodos.
- No incluido: generacion de texto independiente, atencion a imagenes, audio, tool calling, agentes, capacidades multilingues propias o modo razonamiento (etiquetas think), todas ellas responsabilidad del modelo completo y no de esta cabeza.
- No verificado: no hay pruebas de velocidad, tasa de aceptacion ni latencia para este archivo.

## Casos de uso

- Aceleracion de decodificacion en veloGB10 con el pack EXL3 de 1,66 bpw: instalar la cabeza con `apply_head.py` y servir el directorio resultante con veloGB10 `--model-dir`, de modo que el drafter proponga tokens que el modelo completo verifica.
- Experimentacion comparativa de drafters: sustituir la cabeza que trae el pack por esta variante reentrenada y medir la tasa de aceptacion resultante. En el pack de 4,05 bpw, la cabeza analoga fue un 2,4 % mas rapida que la propia del pack en 7 de 8 secciones de un benchmark corto (8 secciones, una peticion cada una).
- Integracion en despliegues con paralelismo tensorial: al estar la cabeza listada en el indice del pack, los nodos TP la reciben automaticamente sin copias manuales de shards.
- Pruebas de calidad de cuantizacion: el `quantization_report.json` incluye ancho de bits y error de cuantizacion por capa, util para estudiar el impacto de 6-8 bits en el drafter frente a alternativas MXFP8 o bf16.
- Escenarios de memoria muy ajustada: la cabeza ocupa 107 MB y conserva los expertos del pack, frente a los 5,2 GB de la version bf16 completa y los 4,9 GB del shard FP4-Local de reemplazo.
- Validacion de invariantes de salida: comprobar en produccion que la salida greedy es identica byte a byte con distintas cabezas instaladas, como se verifico con FP4-Local en GB10.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible para este archivo concreto.

La model card indica explicitamente que este archivo no ha sido probado en velocidad en GB10 ni en ningun otro motor, y que sus anchos de bits (6 y 8) no coinciden con los de la cabeza que se incluye en el propio pack de 1,66 bpw. Los datos existentes corresponden a otras versiones de la cabeza (bf16, MXFP8, EXL3 3.05 y 4.05 bpw) y a la cabeza propia del pack de 1,66 bpw: en el pack de 4,05 bpw, esta familia de cabezas fue un 2,4 % mas rapida que la del pack en 7 de 8 secciones, con un benchmark corto de 8 secciones y una peticion por seccion. Adicionalmente, en GB10 con FP4-Local, la salida greedy fue identica byte a byte con todas las cabezas probadas.

## Requisitos de hardware

- VRAM estimada para la cabeza: 107 MB para el archivo safetensors EXL3, sin contar el pack completo de 1,66 bpw, que es el que domina el consumo de memoria.
- Comparativa de versiones de la misma cabeza: 178 MB de parte reentrenada en bf16 (5,2 GB el repositorio completo con expertos), 114 MB en MXFP8, 107 MB en EXL3 1.66 bpw, 92 MB en EXL3 4.05 bpw y 83 MB en EXL3 3.05 bpw.
- Hardware previsto: GB10, con el engine veloGB10 y el pack `Qwen3.8-Flash-Next-EXL3-1.66bpw`. No hay datos de despliegue en A100, H100, RTX 4090 ni otras GPU consumer.
- Opciones de despliegue: veloGB10 con `--model-dir` sobre el directorio generado por `apply_head.py`. La model card no documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI para esta variante EXL3 (la ruta vLLM se probo con el shard FP4-Local de la version bf16).
- Latencia y throughput: no disponibles para este archivo. Como referencia indirecta, en el pack de 4,05 bpw la cabeza analoga mejoro la velocidad en un 2,4 % respecto a la cabeza del pack.
- Requisito de compatibilidad: el archivo solo coincide con el pack de 1,66 bpw; para los packs de 3,05 y 4,05 bpw existen versiones separadas.

## Comparativa con modelos similares

| Version de la cabeza MTP | Formato | Pensada para | Tamano de la parte reentrenada | Probada en GB10 (veloGB10) |
|---|---|---|---|---|
| DotH-MTP-BF16 (base) | bf16 | cualquier motor; shard FP4-Local de reemplazo para vLLM y veloGB10 | 178 MB (5,2 GB el repo completo con expertos) | velocidad medida |
| DotH-MTP-MXFP8 | capas lineales MXFP8 | FP4-Local de NVIDIA en veloGB10 | 114 MB | servida; velocidad no medida |
| DotH-MTP-EXL3-3.05bpw | EXL3, 4-5 bits | pack EXL3 de 3.05 bpw en veloGB10 | 83 MB | velocidad medida |
| DotH-MTP-EXL3-4.05bpw | EXL3, 5-6 bits | pack EXL3 de 4.05 bpw en veloGB10 | 92 MB | velocidad medida |
| DotH-MTP-EXL3-1.66bpw (este) | EXL3, 6-8 bits | pack EXL3 de 1.66 bpw en veloGB10 | 107 MB | no probada |

Frente a la cabeza stock que incluye el pack de 1,66 bpw, esta variante es una cuantizacion distinta de la misma cabeza reentrenada y no dispone de numeros propios; su comparacion con la cabeza del pack solo puede hacerse de forma indirecta por los resultados de la version de 4,05 bpw (2,4 % mas rapida en 7 de 8 secciones). No hay modelos comparables fuera de esta familia de cabezas MTP documentados en la informacion disponible.

## Limitaciones y advertencias

- No benchmarkeada: no existe ninguna medida de velocidad de decodificacion ni de tasa de aceptacion tomada con este archivo concreto; los numeros existentes son de otras versiones o de la cabeza propia del pack.
- Anchos de bits distintos: usa 6 y 8 bits, que no coinciden con los de la cabeza incluida en el pack de 1,66 bpw; no es un reemplazo directo de esa cabeza, sino una cuantizacion separada de la misma cabeza reentrenada.
- Compatibilidad estricta: solo coincide con el pack `Qwen3.8-Flash-Next-EXL3-1.66bpw`; usarlo con otros packs requiere las versiones 3.05 o 4.05 bpw.
- No altera las respuestas: la decodificacion especulativa es sin perdida porque el modelo completo verifica cada token; cualquier expectativa de cambio en la calidad del texto es incorrecta.
- Evidencia limitada: los resultados de mejora proceden de un benchmark corto (8 secciones, una peticion cada una) con otra version de la cabeza.
- Requiere script de integracion: es necesario ejecutar `apply_head.py` para generar un directorio nuevo; la model card no documenta el uso de un archivo pequeno junto al shard original.
- Licencia: qwen-community-1.0, un regimen comunitario especifico (no Apache 2.0 ni MIT); deben revisarse las condiciones de uso comercial y redistribucion en el archivo LICENSE del repositorio antes de llevarlo a produccion.
- Idiomas y contexto: no disponibles en la informacion proporcionada.
- Sesgos y alucinacion: no aplican de forma directa a una cabeza drafter, pero no hay datos sobre ellos en la informacion disponible.
- Ecosistema reducido: el despliegue documentado es veloGB10; no hay evidencia de funcionamiento en vLLM, llama.cpp, Ollama o TGI para esta variante concreta, y el repositorio registra 0 descargas y 0 likes en el momento de la consulta.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/doth4580/Qwen3.8-Flash-Next-DotH-MTP-EXL3-1.66bpw
- Modelo base (cabeza bf16): https://huggingface.co/doth4580/Qwen3.8-Flash-Next-DotH-MTP-BF16
- Modelo Qwen3.8-Flash-Next: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Pack EXL3 de 1.66 bpw (destino): https://huggingface.co/doth4580/Qwen3.8-Flash-Next-EXL3-1.66bpw
- Version MXFP8: https://huggingface.co/doth4580/Qwen3.8-Flash-Next-DotH-MTP-MXFP8
- Version EXL3 3.05 bpw: https://huggingface.co/doth4580/Qwen3.8-Flash-Next-DotH-MTP-EXL3-3.05bpw
- Version EXL3 4.05 bpw: https://huggingface.co/doth4580/Qwen3.8-Flash-Next-DotH-MTP-EXL3-4.05bpw
- Licencia: archivo LICENSE del repositorio en Hugging Face
