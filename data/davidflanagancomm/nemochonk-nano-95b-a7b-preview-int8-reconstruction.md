# davidflanagancomm/NemoChonk-Nano-95B-A7B-Preview-int8-reconstruction

## Resumen

NemoChonk-Nano-95B-A7B-Preview-int8-reconstruction es un artefacto auxiliar de cuantizacion INT8 publicado por el usuario davidflanagancomm dentro del proyecto PCC (Private Context COW). No es un modelo completo: contiene unicamente la proyeccion de salida (`output.weight`) del modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview cuantizada a INT8, pensada para acelerar las propuestas del decodificador especulativo exacto de PCC. El modelo base es un MoE de 95.000 millones de parametros totales con aproximadamente 7.000 millones activos (A7B), segun la nomenclatura del identificador.

El archivo pesa 806.355.184 bytes (unos 769 MiB) y encapsula dos tensores: los codigos INT8 de la matriz de salida (262.144 x 3.072) y sus escalas por fila en FP32. Requiere obligatoriamente el modelo base original y el companero de reconstruccion de PCC; por si solo no puede ejecutarse. Su relevancia es practica: demuestra que una cabecera de borrador cuantizada a INT8 permite aumentar la tasa de decodificacion de 142,73 a 172,26 tokens/s en una RTX PRO 6000 Blackwell, y hasta 185,01 tokens/s con una compilacion posterior de PCC, manteniendo coincidencia exacta de logits con la referencia BF16 en los casos medidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (modelo base); el artefacto contiene solo la proyeccion de salida cuantizada |
| Parametros totales | 95B en el modelo base (según nomenclatura); el artefacto pesa 806.355.184 bytes |
| Parametros activos | ~7B (A7B) en el modelo base |
| Longitud de contexto | Hasta 400.000 tokens verificados en las pruebas de capacidad de PCC |
| Tipos de cuantizacion | INT8 con escalas FP32 por fila (formato `pcc-nano-draft-int8-v1`); el modelo base usa expertos enrutados en MXFP4 |
| Idiomas soportados | No disponible |
| Licencia | mistral-5-ecosystem-open-weight-license |
| Formato de pesos | safetensors (`draft-int8.safetensors`, SHA256 a329d137d29fec539f7caba6b2a70c95c70842d6e8b8eee76c79d2ff688be1738) |

## Arquitectura y entrenamiento

El artefacto no es un modelo entrenado, sino una derivacion determinista del modelo base. El exportador de PCC (`pack_int8_draft.py`) toma `output.weight` del cuarto shard original del checkpoint de Mistral y lo cuantiza por filas: cada escala es el pico absoluto de la fila multiplicado por el reciproco FP32 de 127, con escala 1 para filas nulas. La decuantizacion divide por la escala y redondea al par mas cercano en el rango [-127, 127]; el kernel convierte los codigos a BF16, acumula en FP32 y aplica la escala al resultado de la fila. Se trata de una cuantizacion con perdida por diseno, pero el modelo objetivo conserva su propia aritmetica BF16 para la verificacion exacta de cada token propuesto.

El modelo base NemoChonk-Nano-95B-A7B-Preview es un MoE de Mistral con expertos enrutados almacenados en MXFP4, que este artefacto no modifica. No se dispone de datos sobre el numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO. La innovacion tecnica del artefacto reside en su integracion con el decodificador especulativo exacto de PCC: el borrador propone tokens con la cabecera INT8 y el modelo objetivo verifica cada propuesta con su vocabulario completo de 262.144 entradas y su proyeccion de salida BF16 original.

## Capacidades

- Generacion de texto con decodificacion especulativa exacta: el borrador INT8 propone tokens y el objetivo los verifica sin cambiar la distribucion de salida.
- Coincidencia verificada de decisiones: 5.760 elecciones de siguiente token y digests de logits completos iguales a la referencia en prefijos comunes con los mismos limites de entrada.
- Soporte de contextos largos: capacidad comprobada hasta 400.000 tokens, con interrupcion, rollback y reanudacion con el mismo perfil.
- Modo borrador opcional de bajo coste: la cabecera INT8 puede generarse en memoria al arrancar en lugar de descargarse, sin ventaja de velocidad demostrada frente a la version empaquetada.
- Perfil de investigacion con tablas de busqueda: una compilacion posterior de PCC lee las primeras 65.536 filas de salida del archivo y crea tablas adicionales desde los pesos BF16 originales para ventanas cortas de verificacion.
- Capacidades del modelo base (razonamiento, codigo, tool calling, multilingue) no documentadas en la informacion disponible; el artefacto no las altera ni las anade.

## Casos de uso

- Aceleracion de inferencia con decodificacion especulativa: integrar el archivo como `PCC_NANO_INT8_RECONSTRUCTION` en el backend de PCC para elevar la tasa de decodificacion de 142,73 a 172,26 tokens/s en una RTX PRO 6000 Blackwell, con verificacion exacta por parte del modelo objetivo.
- Servicio de generacion de texto en produccion con requisitos de fidelidad: usar el borrador INT8 en despliegues donde no se tolera desviacion de la distribucion BF16, ya que el objetivo valida cada token propuesto con su vocabulario completo de 262.144 entradas.
- Procesamiento de documentos largos: explotar la capacidad verificada de 400.000 tokens para tareas de resumen, extraccion o analisis sobre corpus extensos, con rollback y reanudacion de sesiones interrumpidas.
- Reproducibilidad de despliegues: fijar el SHA256 del safetensors y el perfil de ejecucion (`PCC_NANO_MATH=exact`, `PCC_NANO_DRAFT_HEAD=int8`, `PCC_NANO_MIN_TOP1=100`) para garantizar bytes identicos entre entornos y evitar mezclar almacenes antiguos con perfiles nuevos.
- Evaluacion de tecnicas de cuantizacion en investigacion: comparar la cabecera INT8 con la referencia BF16 en tareas de decodificacion especulativa, midiendo coincidencia de logits y ganancia de throughput con el panel de cinco ensayos sobre seis prompts de 192 tokens.
- Prototipado de perfil de investigacion con tablas de busqueda: activar el perfil opt-in que alcanza 185,01 tokens/s con un minimo de 23,46 GiB de VRAM libre muestreada, para experimentar con ventanas cortas de verificacion sin descargar modelos adicionales.
- Generacion de la cabecera en el arranque: en entornos sin acceso a Hugging Face, PCC puede derivar la proyeccion INT8 en memoria desde los shards originales, obteniendo el mismo resultado funcional que el archivo empaquetado.

## Benchmarks y rendimiento

| Metrica | Valor | Entorno |
|---|---|---|
| Tasa de decodificacion con borrador INT8 empaquetado | 172,26 tokens/s | RTX PRO 6000 Blackwell, ruta SM120 de PCC, decodificacion greedy de secuencia unica, 5 ensayos sobre 6 prompts de 192 tokens |
| Tasa de decodificacion de referencia (reconstruccion) | 142,73 tokens/s | Mismo entorno y panel de medicion |
| Tasa de decodificacion con compilacion posterior y tablas de busqueda | 185,01 tokens/s | Mismo panel de secuencia unica |
| Coincidencia de elecciones de siguiente token | 5.760 / 5.760 | Prefijos comunes con los mismos limites de entrada |
| VRAM libre minima muestreada (perfil de tablas de busqueda) | 23,46 GiB | GPU de pruebas |
| Capacidad de contexto verificada | Hasta 400.000 tokens | Pruebas separadas de interrupcion, rollback y reanudacion |

Los tiempos excluyen setup, prefill y latencia de red. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- El artefacto anade 769 MiB de pesos (806.355.184 bytes) sobre el modelo base; no puede ejecutarse de forma independiente.
- Con el perfil de tablas de busqueda de PCC, la VRAM libre minima muestreada fue de 23,46 GiB en una RTX PRO 6000 Blackwell; el perfil mantiene pesos densos y empaquetados en memoria.
- GPU de referencia en las mediciones: RTX PRO 6000 Blackwell con ruta de reconstruccion SM120 de PCC. No se han publicado mediciones en A100, H100 ni RTX 4090.
- Compatibilidad con GPU de consumo: no disponible; el minimo de 23,46 GiB libres sugiere que las tarjetas de 24 GB quedan al limite y las de 16 GB o menos no son viables con el perfil medido.
- Opciones de despliegue: backend nativo de PCC (repositorio Private_Context_COW), con variables de entorno `PCC_NANO_MATH=exact`, `PCC_NANO_DRAFT_HEAD=int8`, `PCC_NANO_MIN_TOP1=100` y `PCC_NANO_INT8_RECONSTRUCTION`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 172,26 tokens/s con el archivo empaquetado y 185,01 tokens/s con la compilacion posterior, en decodificacion greedy de secuencia unica sobre RTX PRO 6000 Blackwell.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-int8-reconstruction (este artefacto) | 95B totales / ~7B activos (base); cabecera INT8 de 806 MB | Hasta 400.000 tokens verificados | 172,26 tokens/s (185,01 con tablas de busqueda) en RTX PRO 6000 Blackwell | mistral-5-ecosystem-open-weight-license | Hugging Face, requiere modelo base y PCC |
| NemoChonk-Nano-95B-A7B-Preview-reconstruction | 95B totales / ~7B activos (base) | No disponible | 142,73 tokens/s de referencia en el mismo panel | mistral-5-ecosystem-open-weight-license | Hugging Face, proyecto PCC |
| NemoChonk-Nano-95B-A7B-Preview-FP8 | 95B totales / ~7B activos (base) | No disponible | No disponible | mistral-5-ecosystem-open-weight-license | Hugging Face; cambia el almacenamiento de expertos y sirve a otro proposito |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (base) | 95B totales / ~7B activos | No disponible | No disponible | mistral-5-ecosystem-open-weight-license | Hugging Face, cuatro shards originales con configuracion, indice y tokenizer |

## Limitaciones y advertencias

- El artefacto no es autonomo: sin el modelo base y el companero de reconstruccion de PCC no puede ejecutarse.
- La cuantizacion INT8 de la cabecera es con perdida; la fidelidad se garantiza porque el modelo objetivo verifica cada propuesta con su proyeccion BF16 original y su vocabulario completo.
- Las verificaciones de coincidencia (5.760 elecciones y digests de logits) solo establecen acuerdo en los casos medidos; cambiar la forma de dividir un prompt puede alterar tambien la respuesta del modelo original.
- El perfil de tablas de busqueda es una compilacion de investigacion opt-in con su propio procedimiento de calificacion y rollback; las entradas mas largas pueden requerir la ruta original.
- Los almacenes antiguos deben permanecer con su perfil de ejecucion original; mezclarlos con perfiles nuevos invalida las garantias.
- No hay datos publicados sobre sesgos, tasas de alucinacion, idiomas soportados ni comportamiento cualitativo del modelo base.
- La licencia mistral-5-ecosystem-open-weight-license incluye terminos especificos para proveedores de servicios de modelos; debe revisarse antes de uso comercial. El proyecto PCC es independiente del autor del modelo base.
- No se documenta soporte en frameworks de inferencia habituales (vLLM, llama.cpp, Ollama, TGI), lo que limita su adopcion fuera del backend nativo de PCC.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/davidflanagancomm/NemoChonk-Nano-95B-A7B-Preview-int8-reconstruction
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Shards originales del modelo base (revision fijada): https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview/tree/8b1fcd46eae2d962c3ccdab0d1dc929990ac2a07
- Companero de reconstruccion de PCC: https://huggingface.co/davidflanagancomm/NemoChonk-Nano-95B-A7B-Preview-reconstruction/tree/0d39c4e811c79c884d4cb48c410aa2a4b0aeeb7d
- Conversion FP8 separada: https://huggingface.co/davidflanagancomm/NemoChonk-Nano-95B-A7B-Preview-FP8
- Repositorio PCC (Private_Context_COW): https://github.com/CC-David-CC/Private_Context_COW
- README de PCC para NemoChonk (reconstruccion Nano opcional): https://github.com/CC-David-CC/Private_Context_COW/blob/a1598373668af040ca2a64c0b45d6f512ed0a2b7/native/nemochonk/README.md#optional-nano-reconstruction-beta
- Instrucciones de calificacion y rollback: https://github.com/CC-David-CC/Private_Context_COW/blob/a1598373668af040ca2a64c0b45d6f512ed0a2b7/native/nemochonk/roofline/QUALIFICATION.md#prepacked-int8-draft
- Exportador `pack_int8_draft.py`: https://github.com/CC-David-CC/Private_Context_COW/blob/a1598373668af040ca2a64c0b45d6f512ed0a2b7/native/nemochonk/pack_int8_draft.py
- Resultados y reproduccion (EIGHT_BIT.md): https://github.com/CC-David-CC/Private_Context_COW/blob/a1598373668af040ca2a64c0b45d6f512ed0a2b7/native/nemochonk/roofline/EIGHT_BIT.md
- Datos de medicion (math267.json): https://github.com/CC-David-CC/Private_Context_COW/blob/a1598373668af040ca2a64c0b45d6f512ed0a2b7/native/nemochonk/roofline/math267.json
- Compilacion posterior y tabla comparativa (LOOKUP.md): https://github.com/CC-David-CC/Private_Context_COW/blob/0392228e35e612d897cace01acfed90d76d559ca/native/nemochonk/roofline/LOOKUP.md#full-model-comparison
- Procedimiento de calificacion para tablas de busqueda: https://github.com/CC-David-CC/Private_Context_COW/blob/0392228e35e612d897cace01acfed90d76d559ca/native/nemochonk/roofline/QUALIFICATION.md#direct-exponent-lookup
