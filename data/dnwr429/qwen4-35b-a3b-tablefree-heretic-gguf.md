# dnwr429/Qwen4-35B-A3B-TableFree-Heretic-GGUF

## Resumen

`dnwr429/Qwen4-35B-A3B-TableFree-Heretic-GGUF` es una cuantizacion GGUF en `Q4_0` calibrada con matriz de importancia (`imatrix`) de un modelo MoE de 35.000 millones de parametros totales y 3.000 millones activos, derivado de `gr0010/Qwen4-35B-A3B-TableFree` y fusionado con el LoRA de abliteracion `nchapman/Qwen4-35B-A3B-Heretic-LoRA` (Heretic v2.1). El autor es `dnwr429` y la publicacion es de diciembre de 2026.

La aportacion principal es de empaquetado y despliegue, no de entrenamiento: la variante `TableFree` elimina una tabla de lookup de n-gramas de unos 41 GB presente en el modelo original, de modo que el conjunto cabe en portatiles con 32 GB de memoria unificada, y la cuantizacion `Q4_0` de aproximadamente 19,1 GB (4,57 bits por peso) permite que las builds recientes de `llama.cpp` reempaqueten los pesos en tiempo de carga a layouts SIMD de ARM NEON, `dotprod` e `i8mm` (`Q4_0_4_8` / `Q4_0_8_8`), orientados a ARM64 y Snapdragon X.

Es relevante porque combina tres cosas poco frecuentes en un mismo artefacto: un MoE grande con cabezas nativas de prediccion multi-token (MTP) para decodificacion especulativa, pesos ya fusionados sin necesidad de cargar un LoRA en tiempo de ejecucion, y una calibracion con `imatrix` sobre 630 tensores que busca preservar la precision del enrutado MoE y de la atencion a 4 bits. La licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), con cabezas nativas de prediccion multi-token (MTP) |
| Parametros totales | 35.016.578.176 (35B) |
| Parametros activos | 3B (denominacion A3B) |
| Longitud de contexto | No disponible en la informacion proporcionada; el ejemplo de uso de `llama.cpp` arranca con `-c 8192` |
| Tipos de cuantizacion | `Q4_0` (~19,1 GB, 4,57 BPW), calibrada con `imatrix`; reempaquetado automatico a `Q4_0_4_8` / `Q4_0_8_8` en ARM |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`Qwen4-35B-A3B-TableFree-Heretic-imatrix-Q4_0.gguf`), mas `imatrix.dat` (~372 MB) |

## Arquitectura y entrenamiento

El modelo es un transformer con mezcla de expertos: 35B parametros totales con 3B activos por token, lo que reduce el coste de inferencia frente a un denso del mismo tamano. Conserva cabezas nativas de prediccion multi-token (MTP), que en `llama.cpp` se explotan mediante decodificacion especulativa (`--spec-type draft-mtp --spec-draft-n-max 2`), es decir, el propio modelo propone tokens candidatos que luego se verifican. La variante `TableFree` retira del modelo base una tabla de lookup de n-gramas de aproximadamente 41 GB, lo que reduce el peso en disco y en memoria sin tocar los pesos del transformer.

El proceso de construccion es un pipeline de fusion y cuantizacion, no un entrenamiento nuevo: primero se fusiona el LoRA de abliteracion Heretic v2.1 (`nchapman/Qwen4-35B-A3B-Heretic-LoRA`) directamente sobre los pesos base en 16 bits, de modo que en tiempo de ejecucion no hace falta pasar `--lora`; despues se cuantiza a `Q4_0` con una matriz de importancia generada con `llama-imatrix` sobre WikiText-2 (`Salesforce/wikitext`), cubriendo 630 tensores. La calibracion con `imatrix` es la innovacion tecnica relevante aqui: a 4 bits, los tensores de atencion y los routers de los expertos son los mas sensibles a la degradacion, y la matriz de importancia permite asignar mas precision donde mas afecta. La abliteracion elimina direcciones de rechazo del espacio de activaciones, lo que cambia el comportamiento del modelo frente a contenido sensible.

## Capacidades

- Generacion de texto autoregresiva con un MoE de 35B totales y 3B activos.
- Razonamiento y codigo: capacidades heredadas del modelo base Qwen4-35B-A3B, aunque no se documentan evaluaciones especificas en la informacion disponible.
- Decodificacion especulativa nativa mediante cabezas MTP, con ganancia de throughput en `llama.cpp`.
- Ejecucion en CPU ARM64 con aceleracion SIMD (NEON, `dotprod`, `i8mm`) y en Windows on ARM / Snapdragon X.
- Atencion con flash attention (`-fa on`) y cache KV cuantizada (`-ctk q8_0 -ctv q8_0`) segun el ejemplo del autor.
- Comportamiento "uncensored" por la fusion del LoRA de abliteracion Heretic v2.1: menor tasa de rechazos ante peticiones que el modelo base rechazaria.
- Soporte de tool calling / function calling y de agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Vision, audio o modo de razonamiento explicito: no disponible.

## Casos de uso

- Inferencia local en portatiles ARM de 32 GB de memoria unificada: el motivo explicito de la variante `TableFree` es eliminar la tabla de n-gramas de ~41 GB para que el modelo, ya cuantizado a ~19,1 GB en `Q4_0`, quepa en equipos Snapdragon X con 32 GB. Se usaria con `llama-server` en CPU y `-fa on` para atencion eficiente.
- Servidor local de chat con API compatible con OpenAI: `llama-server` expone un endpoint HTTP (`--host 127.0.0.1 --port 8080`) que el autor marca como compatible con endpoints, lo que permite integrarlo en clientes y frameworks existentes sin adaptadores.
- Aceleracion de generacion en CPU mediante MTP: en escenarios donde no hay GPU disponible, activar la decodificacion especulativa con las cabezas MTP (`--spec-type draft-mtp --spec-draft-n-max 2`) reduce el numero de pasos de decodificacion necesarios por token generado.
- Analisis de documentos largos con cache KV cuantizada: con `-c 8192` y `-ctk q8_0 -ctv q8_0` se puede mantener una ventana de 8K tokens ocupando menos memoria de cache, util para resumen y extraccion sobre textos tecnicos en equipos con memoria limitada.
- Prototipado de investigacion sobre abliteracion y alineacion: al estar los pesos Heretic ya fusionados, se puede comparar el comportamiento del modelo abliterado frente al base sin gestionar LoRAs, lo que simplifica experimentos reproducibles sobre rechazo y seguridad.
- Evaluacion de cuantizacion con `imatrix`: el repositorio incluye `imatrix.dat` (~372 MB), de modo que un investigador puede reproducir la cuantizacion, probar otros niveles (por ejemplo `Q5_K_M` o `Q6_K`) o recalibrar con otro corpus y comparar la degradacion de perplejidad.
- Despliegue en entornos sin GPU dedicada: al ser un MoE con 3B parametros activos, el coste computacional por token es mucho menor que el de un denso de 35B, lo que hace viable la inferencia en CPU con latencias utilizables para tareas por lotes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: el archivo `Q4_0` ocupa ~19,1 GB (4,57 BPW) para los 35B parametros; hay que sumar la cache KV, que con `-c 8192` y `-ctk q8_0 -ctv q8_0` es reducida pero no despreciable, y los buffers de `llama.cpp`. Presupuesto practico: ~20-22 GB de memoria total.
- Objetivo declarado: portatiles con 32 GB de memoria unificada (ARM64 / Snapdragon X), donde el modelo "cabe comodamente" segun el autor.
- GPU recomendadas: no disponible en la informacion proporcionada. Por tamano, encajaria en GPU con 24 GB o mas (por ejemplo RTX 4090) o en A100/H100, pero el autor no documenta configuraciones de GPU.
- GPU de consumo: si cabe en tarjetas con 24 GB de VRAM (RTX 3090, RTX 4090) al nivel `Q4_0`; no cabe en tarjetas de 8, 12 o 16 GB sin cuantizaciones mas agresivas, que no se ofrecen en este repositorio.
- Opciones de despliegue: `llama.cpp` (`llama-server`, `llama-cli`), Ollama y otros frontales que consuman GGUF; el autor solo documenta `llama.cpp` y el reempaquetado SIMD para ARM.
- Latencia y throughput: no disponible. El autor no publica cifras de tokens por segundo; solo indica que el reempaquetado a `Q4_0_4_8` / `Q4_0_8_8` y la decodificacion especulativa con MTP mejoran el rendimiento en ARM.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `dnwr429/Qwen4-35B-A3B-TableFree-Heretic-GGUF` | 35B totales / 3B activos (MoE) | No disponible (ejemplo con 8K) | Sin benchmarks publicados | Apache 2.0 | GGUF `Q4_0` en Hugging Face |
| `gr0010/Qwen4-35B-A3B-TableFree` (base) | 35B totales / 3B activos (MoE) | No disponible | No disponible | No disponible | Modelo base del que deriva |
| `nchapman/Qwen4-35B-A3B-Heretic-LoRA` | LoRA sobre 35B-A3B | No disponible | No disponible | No disponible | LoRA separado, requiere fusion o `--lora` |
| Qwen4-35B-A3B original (con tabla n-gramas) | 35B totales / 3B activos (MoE) | No disponible | No disponible | No disponible | Requiere ~41 GB adicionales por la tabla, no cabe en 32 GB |

La comparativa se limita a los artefactos que aparecen en la informacion proporcionada; no hay datos de benchmarks ni de contexto para establecer una comparacion cuantitativa con alternativas de otros desarrolladores.

## Limitaciones y advertencias

- Sin benchmarks: no hay evaluaciones publicadas de MMLU, HumanEval, GSM8K ni perplejidad, por lo que no se puede cuantificar la degradacion introducida por la cuantizacion `Q4_0` frente a los pesos en 16 bits.
- Abliteracion: los pesos Heretic v2.1 eliminan direcciones de rechazo de forma deliberada. El modelo puede producir contenido que el modelo base rechazaria; para uso en produccion hay que anadir filtros y politicas propias, y la responsabilidad sobre las salidas recae en el desplegador.
- Riesgo de alucinacion: no se documenta ningun mecanismo de mitigacion (no hay datos de RLHF, DPO ni evaluaciones de fidelidad). Como cualquier modelo generativo, puede inventar hechos y citas.
- Contexto: no se declara la longitud de contexto maxima del modelo; el ejemplo del autor usa 8K tokens, pero eso es una configuracion de servidor, no necesariamente el limite arquitectonico.
- Idiomas: no se especifican los idiomas soportados, lo que impide garantizar calidad en castellano o en otros idiomas distintos del ingles.
- Licencia: Apache 2.0 permite uso comercial, pero los modelos base y el LoRA de los que deriva no declaran licencia en la informacion disponible; conviene verificar la cadena de licencias antes de un despliegue comercial.
- Repositorio con muy poca traccion: 0 descargas y 1 like en el momento de la consulta, sin pipeline declarado ni model card extendida; el soporte y la mantenibilidad son inciertos.
- Orientado a ARM: el autor optimiza explicitamente para ARM64 y Snapdragon X; en x86 el reempaquetado SIMD es distinto y las ganancias descritas no aplican necesariamente.
- Eliminacion de la tabla de n-gramas: la variante `TableFree` prescinde de un componente del modelo original; no se documenta si esa eliminacion afecta a la calidad en tareas donde la tabla aportaba valor.

## Enlaces

- Hugging Face: https://huggingface.co/dnwr429/Qwen4-35B-A3B-TableFree-Heretic-GGUF
- Modelo base: https://huggingface.co/gr0010/Qwen4-35B-A3B-TableFree
- LoRA de abliteracion: https://huggingface.co/nchapman/Qwen4-35B-A3B-Heretic-LoRA
- Dataset de calibracion: https://huggingface.co/datasets/Salesforce/wikitext
- Repositorio de `llama.cpp` (herramienta de inferencia y cuantizacion): no disponible en la informacion proporcionada.
