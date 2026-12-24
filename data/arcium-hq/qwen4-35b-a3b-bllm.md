# arcium-hq/qwen4-35b-a3b-bllm

## Resumen

`qwen4-35b-a3b-bllm` es un checkpoint de pesos publicado por arcium-hq (Arcium) en formato propietario BLW2, correspondiente al modelo Qwen4-35B-A3B en variante abliterated (sin rechazos) y cuantizada en FP8. Se trata de la copia exacta de pesos que el motor de Arcium Blackthorn carga en GPU, publicada para que cualquier tercero pueda recalcular de forma independiente el digest de pesos que fija el esquema de attestation de Blackthorn.

El modelo subyacente es un Mixture of Experts de 35.000 millones de parametros totales con 3.000 millones activos por token, con arquitectura hibrida Gated DeltaNet mas atencion dispersa, una tabla PLE de n-gramas y una cabeza MTP de draft de una capa para decodificacion especulativa. El checkpoint deriva de `Qwen/Qwen4-35B-A3B-FP8` a traves de `Jaython/Qwen4-35B-A3B-FP8-Uncensored`, donde se abliteraron 52 proyecciones residuales de salida en las capas L10 a L39 (Heretic Trial #100, KL=0.0572).

Su relevancia es acotada pero especifica: no es un checkpoint distribuido en safetensors o GGUF listo para vLLM, sino un artefacto de integridad para el ecosistema de computacion confidencial de Arcium. El repo ocupa 116,2 GB y el fichero de pesos BLW2 pesa exactamente 56.902.578.532 bytes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrida Gated DeltaNet + atencion dispersa, con tabla PLE de n-gramas y cabeza MTP de 1 capa |
| Parametros totales | 35B (nominal, sufijo A3B) |
| Parametros activos | 3B (nominal, sufijo A3B) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP8 (128x128 block-FP8 en expertos enrutados, proyecciones densas y tabla PLE); BF16 en normas, embeddings, `lm_head` y cabeza MTP |
| Idiomas soportados | No disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | BLW2 (propietario de Arcium Blackthorn), 56.902.578.532 bytes; no se publican safetensors ni GGUF |

## Arquitectura y entrenamiento

La arquitectura combina dos mecanismos de atencion en un diseno hibrido: Gated DeltaNet y atencion dispersa (sparse attention), sobre un esquema MoE con 35B de parametros totales y 3B activos por token. Ademas incorpora una tabla PLE de n-gramas y una cabeza MTP (multi-token prediction) de una sola capa destinada a servir como draft head en decodificacion especulativa.

El checkpoint parte de `Qwen/Qwen4-35B-A3B-FP8` y pasa por el derivado `Jaython/Qwen4-35B-A3B-FP8-Uncensored` (revision `48d7937b3545e93f8289e683b8aca0e83b1a2456`), donde se aplico una abliteration sobre 52 proyecciones residuales de salida situadas entre las capas L10 y L39. El proceso se identifica como Heretic Trial #100 con una divergencia KL de 0.0572 frente al modelo original. El reparto de precision es mixto: 128x128 block-FP8 en los expertos enrutados, las proyecciones densas y la tabla PLE, mientras que las normas, los embeddings, `lm_head` y la cabeza MTP permanecen en BF16.

No se dispone de informacion publicada sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base recibio RLHF, DPO u otras fases de alineamiento. El script `export_weights.py` del repositorio indica el procedimiento para exportar el checkpoint upstream en safetensors al formato BLW2.

## Capacidades

- Generacion de texto y razonamiento autoregresivo, con capacidad de decodificacion especulativa mediante la cabeza MTP de una capa.
- Razonamiento multi-paso y cadenas de pensamiento extensas dependientes de la ventana de contexto, aunque la longitud de contexto no esta documentada en la informacion disponible.
- Capacidad multilingue: no documentada en la model card.
- Abliteration: el checkpoint tiene eliminados los mecanismos de rechazo mediante la intervencion sobre 52 proyecciones residuales de salida.
- Tool calling, function calling, agentes, vision, audio y codigo: no documentados en la informacion disponible. La model card no incluye seccion de capacidades funcionales.

## Casos de uso

- Verificacion de integridad de despliegues en computacion confidencial: recalcular el digest del fichero BLW2 con `weights_digest.py` y compararlo con el valor 3692f52c... fijado en la attestation de Blackthorn, garantizando que los pesos cargados en enclave GPU no han sido manipulados.
- Auditoria reproducible por terceros: el repositorio permite a investigadores y operadores reproducir la exportacion desde el checkpoint upstream con `export_weights.py` y comprobar la correspondencia byte a byte del artefacto.
- Integracion en el motor de Arcium Blackthorn: el artefacto es el unico formato que el engine lee directamente en GPU, por lo que su uso previsto es el despliegue dentro de esa plataforma y no en runtimes genericos.
- Generacion de texto en entornos con requisitos altos de confidencialidad: al ejecutarse dentro de la arquitectura de computacion confidencial de Blackthorn, el checkpoints sirve para cargas de sintesis de texto donde el operador no debe acceder en claro a los pesos ni a las entradas.
- Investigacion sobre abliteration y alineamiento: el par de checkpoints (original y abliterated con KL reportado de 0.0572) permite estudiar el efecto de eliminar los mecanismos de rechazo en 52 proyecciones concretas de L10 a L39.
- Evaluacion de arquitecturas hibridas MoE con atencion lineal y MTP: la combinacion Gated DeltaNet + atencion dispersa + PLE + MTP constituye un banco de pruebas para medir la ganancia de la decodificacion especulativa con 3B de parametros activos.
- Base para reprocesos de cuantizacion o conversion: al documentarse la precision por bloque (block-FP8 de 128x128 frente a BF16 en normas y embeddings), el checkpoint sirve de referencia para validar pipelines de cuantizacion mixta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K nimetricas comparativas frente a modelos similares.

## Requisitos de hardware

- VRAM estimada: el fichero de pesos BLW2 ocupa 56,90 GB, compatible con FP8 en los tensores principales y BF16 en normas, embeddings, `lm_head` y cabeza MTP. El requisito de memoria de inferencia sera igual o superior al tamano del fichero, mas los buffers de activaciones y de KV, que no estan documentados.
- El repositorio completo ocupa 116,2 GB, por lo que el espacio en disco debe contemplarse al margen de la VRAM.
- GPU recomendadas: no documentadas en la information disponible. Con 56,90 GB de pesos, el despliegue requiere un acelerador con capacidad de memoria sustancialmente superior a 60 GB; el perfil de precision y el consumo real dependen del motor Blackthorn, no de runtimes genericos.
- Cabeza MTP con draft de una capa, orientada a decodificacion especulativa; el factor de aceleracion no esta cuantificado en la informacion disponible.
- Opciones de despliegue: el formato BLW2 solo es legible por el motor GPU de Arcium Blackthorn. No hay publicacion de variantes GGUF para llama.cpp u Ollama, ni configuracion documentada para vLLM o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `arcium-hq/qwen4-35b-a3b-bllm` | 35B / 3B | No disponible | BLW2 (propietario) | apache-2.0 | Hugging Face, solo para Blackthorn |
| `Jaython/Qwen4-35B-A3B-FP8-Uncensored` | 35B / 3B | No disponible | Safetensors | segun su repositorio | Hugging Face |
| `Qwen/Qwen4-35B-A3B-FP8` | 35B / 3B | No disponible | FP8 | segun su repositorio | Hugging Face |

Los tres modelos comparten base arquitectonica (Qwen4-35B-A3B con 35B totales y 3B activos); las diferencias estan en la abliteration aplicada en el derivado Jaython, la recodificacion a BLW2 en el checkpoint de arcium-hq y el encaje en el motor de Blackthorn. No se dispone de datos de contexto, rendimiento ni benchmark para establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- Formato propietario BLW2: no es compatible con vLLM, llama.cpp, Ollama, TGI ni con la carga estandar de safetensors. Su uso practico queda limitado al motor GPU de Arcium Blackthorn.
- La abliteration elimina los mecanismos de rechazo del modelo base, con una divergencia KL de 0.0572 respecto al original; esto implica una reduccion deliberada de las salvaguardas de contenido y una desviacion medible del comportamiento original.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; el modelo no tiene documentada ninguna fase de alineamiento ni evaluacion de fidelidad.
- Sesgos conocidos: no documentados. Idiomas soportados: no documentados, por lo que el rendimiento multilingue no esta garantizado.
- Longitud de contexto no documentada: imposible evaluar el soporte real para tareas de contexto largo a partir de la informacion publicada.
- Licencia apache-2.0 en el repositorio, con modelos base cuyas condiciones propias deben verificarse (`Qwen/Qwen4-35B-A3B-FP8` y `Jaython/Qwen4-35B-A3B-FP8-Uncensored`).
- El repositorio presenta 0 descargas y 0 likes, con pipeline no disponible, lo que indica un artefacto de publicacion reciente y sin validacion de la comunidad.
- Requisito de memoria proximo a 57 GB solo para los pesos en FP8/BF16 mixto: no cabe en GPU de consumo habitual y obliga a hardware de clase servidor.
- El digest publicado por SHA-256 del fichero es a7b835a0...fa18a; cualquier corrupcion o reexportacion invalida la attestation y debe comprobarse con `weights_digest.py`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/arcium-hq/qwen4-35b-a3b-bllm
- Discusion, ficheros y metricas del repo: https://huggingface.co/arcium-hq/qwen4-35b-a3b-bllm/tree/main
- Documentacion de Arcium Blackthorn: https://docs.arcium.com/blackthorn
- Modelo base intermedio: https://huggingface.co/Jaython/Qwen4-35B-A3B-FP8-Uncensored
- Modelo base original: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Revision citada del checkpoint intermedio: 48d7937b3545e93f8289e683b8aca0e83b1a2456
