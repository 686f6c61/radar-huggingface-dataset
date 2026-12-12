# agentionai/Qwen4-35B-A3B-DFlash2-GGUF

## Resumen

Qwen4-35B-A3B-DFlash2-GGUF es un modelo auxiliar de decodificacion especulativa (drafter) para el modelo Qwen4-35B-A3B, empaquetado en formato GGUF con cuantizacion Q8_0. Lo publica el usuario agentionai a partir de los pesos originales de RadixArk, y su funcion es generar varios tokens por adelantado para que el modelo grande los verifique en una sola pasada, acelerando la inferencia sin alterar la salida final. No es un modelo conversacional autonomo: requiere emparejarse con un GGUF del modelo objetivo Qwen4-35B-A3B.

El repositorio pesa aproximadamente 0,4 GB y contiene un unico archivo de 431 MB. La licencia es Apache-2.0, heredada del drafter original de RadixArk, y la conversion se realizo con el script `convert_hf_to_gguf.py` de llama.cpp. Es relevante para desarrolladores que despliegan Qwen4-35B-A3B en local y quieren reducir la latencia de decodificacion con runtimes que soporten DFlash2.

Las especificaciones de arquitectura, contexto y parametros del modelo objetivo no se detallan en la informacion disponible; la ficha se limita a los datos del drafter y su integracion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | drafter de decodificacion especulativa DFlash2 (modelo auxiliar, no generativo autonomo) |
| Parametros totales | 395.158.784 (dato de safetensors del repo) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el ejemplo de uso configura 32768 tokens en llama-server) |
| Tipos de cuantizacion | Q8_0 (unica publicada) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo es un drafter DFlash2, un componente de decodificacion especulativa que propone varios tokens candidatos por paso de generacion. El modelo objetivo verifica esos candidatos en una sola pasada, de modo que la decodificacion efectiva avanza varios tokens por ciclo cuando las propuestas son aceptadas. Segun la model card, en las pruebas del autor la salida con drafter fue identica a la decodificacion sin el, por lo que el efecto es exclusivamente de velocidad.

La conversion a GGUF se realizo con `convert_hf_to_gguf.py` de llama.cpp sobre la revision `162f0a55` del repositorio RadixArk/Qwen4-35B-A3B-Dflash2, sin modificar los pesos mas alla de la conversion. No se dispone de informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni tecnicas de alineacion (RLHF/DPO) del drafter.

## Capacidades

- Generacion de borradores de tokens (drafting) para acelerar la decodificacion del modelo objetivo Qwen4-35B-A3B.
- Integracion con runtimes que soportan DFlash2, como builds de llama.cpp b10658 o posteriores, mediante `--spec-type draft-dflash2`.
- Preservacion exacta de la salida del modelo objetivo: el drafting cambia la velocidad, no la respuesta.
- No es un modelo de chat ni de instrucciones por si mismo; no genera respuestas completas de forma autonoma.
- No se documentan capacidades de tool calling, agentes, vision, audio ni multilingues en la informacion disponible.

## Casos de uso

- Aceleracion de inferencia local de Qwen4-35B-A3B: emparejar el drafter con un GGUF del modelo objetivo en llama-server para reducir la latencia por token en entornos de escritorio o estacion de trabajo.
- Servicio de chat de baja latencia: con `llama-server -m ... -md ... --spec-type draft-dflash2 --jinja -ngl 999 -fa on -c 32768`, se obtiene una ventana de 32768 tokens y decodificacion especulativa para respuestas interactivas.
- Evaluacion comparativa de tecnicas de aceleracion: medir throughput con y sin drafter sobre el mismo modelo objetivo, aprovechando que la salida es identica.
- Despliegue en pipelines de generacion por lotes: reducir el coste por token en tareas de resumen o extraccion donde la latencia agregada importa.
- Prototipado de asistentes conversacionales sobre Qwen4-35B-A3B en hardware consumer, donde el ahorro de tiempo de decodificacion es critico.
- Pruebas de integracion de DFlash2 en herramientas propias: validar el soporte del runtime y el formato GGUF del drafter antes de adoptarlo en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo indica que la salida con drafter fue identica a la decodificacion sin el en las pruebas del autor sobre los archivos AP y Gyro de Qwen4, sin cifras de speedup.

## Requisitos de hardware

- VRAM del drafter: aproximadamente 0,43 GB en Q8_0, adicional a la del modelo objetivo.
- El requisito dominante es el del modelo objetivo Qwen4-35B-A3B, cuyas necesidades de VRAM no se detallan en la informacion disponible.
- GPU recomendadas: no disponibles para el modelo objetivo; el drafter en si es ligero y no condiciona la eleccion de GPU.
- Opciones de despliegue: llama.cpp (builds b10658 o posteriores) con soporte DFlash2; el ejemplo de la model card usa `llama-server` con `-ngl 999` y `-fa on`.
- Latencia y throughput: no disponibles; el beneficio depende del modelo objetivo, del hardware y de la tasa de aceptacion del drafter.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| agentionai/Qwen4-35B-A3B-DFlash2-GGUF | drafter DFlash2 (GGUF) | 395.158.784 | no disponible | apache-2.0 | GGUF Q8_0 |
| RadixArk/Qwen4-35B-A3B-Dflash2 | drafter DFlash2 (original) | no disponible | no disponible | apache-2.0 | safetensors |
| Qwen/Qwen4-35B-A3B | modelo objetivo | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre drafters alternativos en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo autonomo: sin un GGUF compatible de Qwen4-35B-A3B no produce respuestas utiles.
- Requiere un runtime con soporte DFlash2 (llama.cpp b10658 o posterior); en versiones anteriores no funcionara.
- Solo se publica cuantizacion Q8_0; no hay variantes de menor precision.
- No se documentan sesgos, riesgos de alucinacion ni limitaciones de idioma del drafter; estos dependen del modelo objetivo.
- La licencia Apache-2.0 permite uso comercial, pero debe conservarse el archivo `LICENSE` incluido y respetarse los terminos del modelo objetivo.
- El repositorio tiene 0 descargas y 0 likes, por lo que no hay validacion de la comunidad sobre su comportamiento en produccion.
- No se especifican los requisitos de hardware del modelo objetivo, lo que impide estimar el coste total del despliegue.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/agentionai/Qwen4-35B-A3B-DFlash2-GGUF
- Drafter original: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Revision del drafter usada: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2/tree/162f0a55c9d0649a91eaf7d4514df15f6c5c95c8
- Modelo objetivo: https://huggingface.co/Qwen/Qwen4-35B-A3B
- GGUF del modelo objetivo (AP): https://huggingface.co/agentionai/Qwen4-35B-A3B-AP-GGUF
