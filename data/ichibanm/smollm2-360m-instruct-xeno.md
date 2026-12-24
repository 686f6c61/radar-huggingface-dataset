# ichibanm/SmolLM2-360M-Instruct-XENO

## Resumen

SmolLM2-360M-Instruct-XENO es una redistribucion del modelo HuggingFaceTB/SmolLM2-360M-Instruct en la que los pesos BF16 originales se han almacenado mediante el codec de compresion sin perdida XENO, dentro de un contenedor propio con extension `.safetensors.xnt`. No es una cuantizacion: cada tensor BF16 se reconstruye bit a bit identico al original, y el header del contenedor incluye el SHA-256 de los bytes originales de cada tensor para verificarlo en la carga. El autor es el usuario de Hugging Face `ichibanm`, y el codec procede del proyecto `bahira/xeno`.

El modelo subyacente es un transformer decoder-only de 360 millones de parametros con fine-tuning de instrucciones, pensado para generacion de texto en entornos con recursos limitados. La relevancia de esta variante es de infraestructura mas que de modelado: reduce el shard de 0,72 GB a 0,48 GB (ratio del 66,96 %) manteniendo exactitud numerica, lo que resulta util para distribucion de pesos, almacenamiento en repositorios y despliegues con presupuesto de disco ajustado.

La licencia es Apache 2.0, heredada del modelo base, y el pipeline declarado es `text-generation` con la libreria `transformers`. El repositorio ocupa 0,5 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de SmolLM2-360M-Instruct) |
| Parametros totales | 360 millones (segun el modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No es cuantizacion; pesos BF16 comprimidos sin perdida con XENO (metodos `bf16` y `raw` en el contenedor) |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | Contenedor `XNT1` (`.safetensors.xnt`); requiere conversion a safetensors para cargar con transformers |

## Arquitectura y entrenamiento

La arquitectura corresponde integramente al modelo base SmolLM2-360M-Instruct: un transformer decoder-only de 360 millones de parametros afinado para seguir instrucciones. Esta variante no modifica pesos ni arquitectura; solo cambia la representacion en disco. El contenedor `XNT1` se estructura como una cabecera de 4 bytes (`XNT1`), un entero de 32 bits little-endian con la longitud del header, un header JSON y los blobs concatenados. Cada entrada JSON describe `name`, `dtype`, `shape`, `method` (`bf16` para tensores comprimidos con XENO, `raw` para los almacenados tal cual), longitudes, `offset` en bytes y el `sha256` de los bytes originales del tensor.

No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens, ni sobre si hubo RLHF o DPO en el modelo base dentro de la informacion proporcionada. La innovacion tecnica destacable de esta ficha es el propio esquema de compresion verificable: la carga con `iter_xnt_tensors(..., verify=True)` comprueba el hash de cada tensor, de modo que cualquier corrupcion o discrepancia se detecta antes de instanciar el modelo.

## Capacidades

- Generacion de texto autoregresiva y seguimiento de instrucciones, heredadas del fine-tuning de SmolLM2-360M-Instruct.
- Razonamiento basico y tareas de conocimiento general acotadas al tamano de 360 millones de parametros.
- Generacion de codigo y matematicas sencillas, con fiabilidad limitada por la escala del modelo.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades especiales (modo thinking, vision, audio): no disponibles en la informacion proporcionada.
- Verificacion de integridad de pesos mediante SHA-256 por tensor en la carga del contenedor `XNT1`.

## Casos de uso

- Distribucion de pesos en repositorios y artefactos: el contenedor reduce el shard de 0,72 GB a 0,48 GB (66,96 %) sin perdida, lo que abarata el almacenamiento y la transferencia en pipelines de CI/CD que empaquetan modelos.
- Despliegue en dispositivos con disco limitado: tras descomprimir a safetensors, el modelo de 360 millones de parametros en BF16 ocupa aproximadamente 0,72 GB, adecuado para edge, portatiles y contenedores pequenos.
- Verificacion de integridad en cadena de suministro de modelos: el hash SHA-256 por tensor permite auditar que los pesos cargados coinciden exactamente con los del modelo base publicado por HuggingFaceTB.
- Generacion de texto en aplicaciones de bajo coste: respuestas cortas, resumenes y clasificacion textual en entornos donde no es viable un modelo de mayor escala.
- Prototipado rapido de pipelines de `transformers`: al ser bit-identico al modelo base, sirve como sustituto directo en pruebas de integracion sin cambiar resultados numericos.
- Educacion e investigacion sobre formatos de compresion: el contenedor `XNT1` y el codec XENO son un caso practico para estudiar compresion sin perdida de tensores BF16 con verificacion criptografica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Al tratarse de una copia bit-exacta de SmolLM2-360M-Instruct, el rendimiento esperado coincide con el del modelo base, pero no se aportan cifras en la documentacion consultada.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 0,72 GB de pesos mas overhead de activaciones y KV cache; en la practica, alrededor de 1 a 1,5 GB para contextos moderados.
- Almacenamiento: 0,48 GB para el contenedor `.safetensors.xnt`; 0,72 GB tras descomprimir a safetensors.
- GPU recomendadas: cualquier GPU consumer con al menos 2 GB de VRAM es suficiente; el modelo cabe en GTX 1650, RTX 3050, RTX 4060 y superiores. En GPU de datacenter (A100, H100) el modelo queda infrautilizado.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna y tambien en CPU.
- Opciones de despliegue: carga nativa con `transformers` tras convertir el contenedor `XNT1` a safetensors mediante `iter_xnt_tensors` y `save_file`; tambien es posible la carga en streaming con `load_xnt_into_model(model, shard_dir=...)`. El uso de vLLM, llama.cpp, Ollama o TGI no esta documentado para este contenedor en la informacion disponible.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| SmolLM2-360M-Instruct-XENO | 360 M | No disponible | Apache 2.0 | XNT1 (`.safetensors.xnt`) | Copia bit-exacta comprimida sin perdida; requiere conversion |
| SmolLM2-360M-Instruct | 360 M | No disponible | Apache 2.0 | safetensors BF16 | Modelo base original; carga directa con transformers |
| Qwen2.5-0.5B-Instruct | 500 M | No disponible | Apache 2.0 | safetensors | Alternativa de escala similar, no evaluada en esta ficha |
| Llama-3.2-1B-Instruct | 1 B | No disponible | Llama 3.2 Community License | safetensors | Mayor escala y contexto, licencia con restricciones de uso |

## Limitaciones y advertencias

- No es un modelo nuevo: hereda todas las limitaciones de SmolLM2-360M-Instruct, incluida una capacidad de razonamiento y conocimiento limitada por sus 360 millones de parametros.
- Riesgo de alucinacion elevado en tareas de conocimiento factual y generacion de codigo complejo, propio de su escala.
- El contenedor `.safetensors.xnt` no se carga directamente con `transformers`: es obligatorio descomprimirlo con el codigo de `bahira/xeno` antes de instanciar el modelo.
- La dependencia de un codec externo (`bahira/xeno`) introduce un riesgo de mantenimiento y de cadena de suministro adicional respecto al modelo base.
- No hay informacion sobre sesgos conocidos, idiomas soportados ni comportamiento multilingue en la documentacion consultada.
- La licencia Apache 2.0 permite uso comercial, pero conviene conservar la atribucion a HuggingFaceTB y al codec XENO.
- El repositorio no registra descargas ni validacion de la comunidad en el momento de la consulta; el soporte y la evolucion del formato no estan garantizados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ichibanm/SmolLM2-360M-Instruct-XENO
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-360M-Instruct
- Codec XENO: https://github.com/bahira/xeno
- Apoyo al autor del codec: https://ko-fi.com/bahira
