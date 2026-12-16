# infboras/Qwen4-35B-A3B-UD-Q6_K_XL-Basalt

## Resumen

Qwen4-35B-A3B-UD-Q6_K_XL-Basalt es un paquete de inferencia en formato Basalt (un unico fichero) del modelo Qwen4-35B-A3B, un Mixture-of-Experts de 35.000 millones de parametros totales con unos 3.000 millones activos por token, publicado por el usuario infboras sobre el checkpoint oficial de Qwen con licencia Apache-2.0. El paquete se construye a partir de la cuantizacion GGUF `UD-Q6_K_XL` de Unsloth y se completa con el drafter DFlash 2 y la torre de vision tomados del paquete Basalt `NVFP4` oficial.

El objetivo declarado es ocupar un hueco intermedio que ningun paquete oficial cubre: mas precision que el `NVFP4` oficial (expertos enrutados en `Q6_K`, ~6,6 bits por peso, frente a ~4,25 bpw) y menos peso que el `MXFP8` oficial (50,26 GiB frente a ~57,6 GiB), con una tabla de n-gramas ("engram") en `Q8_0` en lugar de `IQ4_NL`. El autor lo marca explicitamente como experimental y advierte de que no se han realizado mediciones fiables de rendimiento ni de calidad sobre el paquete.

El modelo esta dimensionado para saturar una maquina con 16 GB de VRAM y 32 GB de RAM, donde los expertos `Q6_K` que no caben en la GPU se evaluan en CPU y la tabla de n-gramas de 20,27 GiB se transmite desde SSD fila a fila mediante `--ple-io direct`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (transformer con expertos enrutados, hyper-connections y capas SSM con splits `ssm_alpha/beta`; inferida de la descripcion del paquete y del censo de tensores) |
| Parametros totales | 35 B (modelo base Qwen4-35B-A3B) |
| Parametros activos | ~3 B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | `Q6_K` (~6,6 bpw) en expertos enrutados; `Q8_0` en proyecciones de atencion, hyper-connections, splits SSM y tabla de n-gramas; `BF16` en indexers y `ple_key`/`ple_value`; `F32` y `F16` en el resto |
| Idiomas soportados | Multilingue (etiqueta generica del repo; sin listado de idiomas) |
| Licencia | Apache-2.0 (heredada del modelo base) |
| Formato de pesos | Basalt (fichero unico, 54,0 GB en el repo; 50,26 GiB en disco), construido desde GGUF `UD-Q6_K_XL` |

## Arquitectura y entrenamiento

El modelo base es un Mixture-of-Experts de 35 B parametros con aproximadamente 3 B activos por token. El censo de tensores del GGUF de origen registra 912 tensores en total: 431 en `Q8_0`, 335 en `F32`, 120 en `Q6_K`, 24 en `BF16` y 1 en `F16`. Las proyecciones de atencion (`attn_k/v`, `attn_q`, `attn_output`) estan en `Q8_0`; los expertos enrutados en `Q6_K`; las hyper-connections y los splits `ssm_alpha/beta` en `Q8_0`; los indexers y `ple_key`/`ple_value` en `BF16`. La presencia de splits SSM y hyper-connections indica una arquitectura hibrida con componentes de tipo state-space.

El paquete no entrena nada: es una conversion y ensamblado. Los pesos provienen de `unsloth/Qwen4-35B-A3B-GGUF` variante `UD-Q6_K_XL` (dos shards: 30.450.999.392 B y 21.760.487.616 B, siendo el segundo la tabla de n-gramas `per_layer_token_embd.weight` en `Q8_0`). Mediante `--sections-from` se copian byte a byte tres secciones del paquete `NVFP4` oficial: `dflash2` (drafter DFlash 2), `vision/mmproj` (torre de vision CLIP) y `mtp/draft_vocab`; la seccion `vision/text_vocab` se regenera desde el tokenizador del propio GGUF. La capa `blk.40` de draft next-n del GGUF (30 tensores) se descarta por diseno (`drop_nextn`). El conversor es Basalt `tools/convert/convert.py` v0.8.0. No se dispone de datos sobre tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO.

La innovacion destacable es la tabla de n-gramas en `Q8_0`, con un RMSE de 0,0053 frente a BF16, aproximadamente 14 veces mejor que la tabla `IQ4_NL` de los paquetes oficiales (RMSE 0,0758) y mejor tambien que `Q5_1` (0,0377). El drafter DFlash 2 habilita decodificacion especulativa por bloques.

## Capacidades

- Generacion de texto multilingue (etiqueta generica `multilingual`, sin listado de idiomas).
- Razonamiento y conocimiento general derivados del modelo base Qwen4-35B-A3B (sin evaluacion publicada en este paquete).
- Capacidad multimodal de vision: incluye torre de vision CLIP (`vision/mmproj`) copiada del paquete oficial.
- Decodificacion especulativa mediante el drafter DFlash 2 (`dflash2`) y vocabulario de draft (`mtp/draft_vocab`).
- Ejecucion con expertos repartidos entre GPU y CPU (shared-expert tier con swaps adaptativos) y lectura de la tabla de n-gramas desde SSD o RAM.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Modo de razonamiento con etiquetas think: no disponible en la informacion proporcionada.

## Casos de uso

- Experimentacion con cuantizaciones intermedias: el paquete sirve para comparar `Q6_K` frente a `NVFP4` y `MXFP8` en un mismo modelo, midiendo precision y velocidad en una maquina de 16 GB de VRAM y 32 GB de RAM. Es su proposito declarado.
- Evaluacion de decodificacion especulativa: al incluir el drafter DFlash 2, permite medir el impacto de la especulacion por bloques en el throughput del motor Basalt frente a otros paquetes del mismo modelo.
- Prototipado multimodal en local: la torre de vision CLIP incluida permite probar tareas de imagen a texto en hardware de consumo, siempre que se acepte el caracter experimental del paquete.
- Investigacion sobre tablas de n-gramas: la tabla `Q8_0` con RMSE 0,0053 frente a BF16 permite estudiar la sensibilidad del modelo a la precision de la tabla de engramas comparandola con la `IQ4_NL` oficial.
- Validacion de pipelines de conversion: sirve como caso de prueba para el conversor Basalt v0.8.0 y para el mecanismo `--sections-from`, verificando que las secciones copiadas byte a byte funcionan en el motor.
- Banco de pruebas de gestion de memoria heterogenea: con 24,61 GiB de expertos `Q6_K` y 20,27 GiB de tabla de n-gramas, es un escenario util para estudiar el reparto GPU/CPU y la lectura `--ple-io direct` desde SSD.
- Desarrollo de herramientas sobre Basalt (no produccion): util para quien mantiene o integra el motor y necesita un paquete de referencia con mezcla de tipos `Q6_K`, `Q8_0` y `BF16`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no se han ejecutado mediciones fiables de rendimiento ni de calidad sobre este paquete. El unico dato cuantitativo de calidad es el RMSE de la tabla de n-gramas frente a BF16: `Q8_0` 0,0053, `Q5_1` 0,0377, `IQ4_NL` 0,0758.

## Requisitos de hardware

- VRAM estimada: 16 GB, configuracion para la que el paquete esta dimensionado. Los 24,61 GiB de expertos `Q6_K` no caben completos en 16 GB, por lo que los expertos que no entran permanecen en RAM de host y se evaluan en CPU.
- RAM de host: 32 GB. La tabla de n-gramas de 20,27 GiB se transmite desde SSD con `--ple-io direct` (por defecto) y no consume RAM adicional. `--ple-io ram` no es viable en 32 GB: bloquear la tabla completa en RAM junto con los ~17 GiB de expertos residentes supera los 31 GiB y el arranque se rechaza.
- GPU recomendadas: no se especifican modelos concretos; el requisito es de 16 GB de VRAM. Con 24 GB o mas de VRAM el autor recomienda el paquete oficial `MXFP8`, que mantiene todos los expertos en la tarjeta.
- Configuraciones mas debiles: con menos de 16 GB de VRAM o menos de 32 GB de RAM, el autor remite a la escalera oficial `STQ` (`Qwen4-35B-A3B-STQ-3.000bpw-16GB`, `-2.750bpw-12GB`, `-2.500bpw-8GB`) o al paquete `NVFP4` oficial.
- Opciones de despliegue: motor Basalt v0.8.0 (unico soportado por el formato). Los kernels verificados incluyen `native_mmvq` (tipo 8, `Q8_0`) en GPU, kernels agrupados K-quant (tipo 14, `Q6_K`) en GPU y `ggml_vec_dot_q6_K_q8_K` en CPU.
- Latencia y throughput: no disponibles. No se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision de pesos | Tamano | Licencia | Estado |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-UD-Q6_K_XL-Basalt (este) | 35 B totales, ~3 B activos | no disponible | `Q6_K` (~6,6 bpw) en expertos, tabla de n-gramas `Q8_0` | 50,26 GiB | Apache-2.0 | Experimental, sin mediciones |
| Qwen4-35B-A3B-NVFP4 (Basalt oficial) | 35 B totales, ~3 B activos | no disponible | `NVFP4` (~4,25 bpw), tabla `IQ4_NL` | 32,02 GiB | Apache-2.0 | Oficial |
| Qwen4-35B-A3B-MXFP8 (Basalt oficial) | 35 B totales, ~3 B activos | no disponible | 8 bits (`MXFP8`) | ~57,6 GiB | Apache-2.0 | Oficial |
| Qwen4-35B-A3B-STQ (escalera oficial) | 35 B totales, ~3 B activos | no disponible | 2,5 a 3,0 bpw | no disponible | Apache-2.0 | Oficial |

Frente al `NVFP4` oficial, este paquete gana precision en expertos y en la tabla de n-gramas a cambio de 18,24 GiB adicionales. Frente al `MXFP8` oficial, es 7,3 GiB mas ligero pero no permite mantener todos los expertos en una GPU de 24 GB. Frente a la escalera `STQ`, es considerablemente mas grande pero con mayor precision.

## Limitaciones y advertencias

- Estado experimental declarado por el autor: no usar en produccion ni en trabajos serios. No hay mediciones fiables de calidad ni de rendimiento.
- Riesgo de alucinacion: no evaluado para este paquete; el modelo base puede alucinar y la cuantizacion `Q6_K` introduce error adicional no medido.
- Sesgos: no disponibles; no se ha publicado analisis de sesgos del modelo base ni del paquete.
- Limitaciones de contexto e idioma: la longitud de contexto no esta documentada y el soporte multilingue es una etiqueta generica sin listado de idiomas.
- Restricciones de licencia: Apache-2.0 heredada del modelo base, permite uso comercial; el autor no impone restricciones adicionales, pero el caracter experimental desaconseja su uso en produccion.
- Dependencia exclusiva del motor Basalt v0.8.0: no es un GGUF estandar y no se puede cargar directamente en llama.cpp, Ollama, vLLM o TGI.
- `--ple-io ram` no es viable con 32 GB de RAM; el arranque se rechaza si se intenta.
- El rendimiento depende del almacenamiento: la tabla de n-gramas se lee desde SSD fila a fila, por lo que un SSD lento degradara la inferencia.
- El drafter MTP no se pudo copiar del paquete `NVFP4` (sus matrices de hyper-connection solo existen en `hc_fp8`); el paquete usa el drafter DFlash 2 en su lugar.
- La capa `blk.40` de draft next-n del GGUF se descarta por diseno, lo que puede afectar a funcionalidades que dependan de ella.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/infboras/Qwen4-35B-A3B-UD-Q6_K_XL-Basalt
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- GGUF de origen (Unsloth): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Paquete Basalt NVFP4 oficial: https://huggingface.co/jesdga/Qwen4-35B-A3B-Basalt
- Drafter DFlash 2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Motor Basalt: https://github.com/jesdga95/basalt
