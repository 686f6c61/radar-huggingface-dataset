# andrepato/ACE-Step-1.5-turbo-dit-4bit-decoder

## Resumen

ACE-Step 1.5 turbo DiT 4-bit decoder es una de las dos mitades en que se ha dividido el bundle cuantizado a 4 bits del modelo de generacion de audio ACE-Step 1.5 turbo, en formato MLX. Lo publica el usuario andrepato como parte del trabajo de integracion de ACE-Step en la aplicacion SongSpike (tier de telefono, Build 29). El modelo original es un sistema text-to-audio basado en un DiT (Diffusion Transformer) que genera audio a partir de descripciones textuales; esta publicacion concreta no es un modelo nuevo, sino un subconjunto de pesos byte a byte identico al bundle fuente, separado para cumplir con el contrato de carga del motor de inferencia.

La motivacion de la particion es de memoria: el bundle completo de 2.617 MB permanecia residente durante la etapa de carga del DiT, alcanzando picos de 2,85-2,95 GB frente al limite de aproximadamente 2.462 MB por aplicacion de un iPhone de 4 GB. Al dividirlo en dos mitades que nunca coexisten en memoria (primero se cargan las condiciones, se evaluan y se liberan; despues se carga el decoder y se ejecuta el denoising), los picos esperados bajan a 1,66-1,78 GB para la mitad de condiciones y 1,2-1,35 GB para la de decoder.

Esta mitad contiene el decoder de difusion: los tensores `decoder.*` (el DiT, con 264 capas Linear cuantizadas en affine 4-bit con grupo 64) y `null_condition_emb`, una clave requerida por el contrato aunque no la use el forward del modelo turbo. El repo ocupa 1,0 GB y usa la libreria MLX, orientada a inferencia en silicio de Apple.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (Diffusion Transformer), mitad decoder de un bundle dividido |
| Parametros totales | no disponible (el recuento de parametros del repo no esta verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit affine, group size 64 (264 capas Linear del DiT) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX), `model.safetensors` de 980.483.999 bytes |

## Arquitectura y entrenamiento

El modelo subyacente es ACE-Step 1.5 turbo, un sistema text-to-audio cuya columna vertebral es un Diffusion Transformer (DiT). Esta publicacion no entrena ni modifica el modelo: cada uno de los 1.005 tensores del bundle fuente fue verificado como byte a byte identico en el momento de la particion. La cuantizacion a 4 bits (affine, grupo 64) ya venia aplicada en el bundle fuente `andrepato/ACE-Step-1.5-turbo-dit-4bit`, y el bloque de cuantizacion de `config.json` es el que lee el loader de esta mitad para construir las capas `QuantizedLinear` antes de cargar los pesos.

La innovacion tecnica relevante aqui es la estrategia de particion para entornos con memoria muy restringida: el loader del motor evalua todos los tensores de un bundle y su contrato de claves prohibe cargas parciales, de modo que la unica forma de reducir el pico de memoria fue separar el bundle en dos repositorios cuyos pesos nunca residen simultaneamente. La generacion se ejecuta como un proceso de difusion: primero se evalua la mitad de condiciones y se libera, y despues se carga esta mitad decoder para el denoising. No hay datos disponibles sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generacion de audio a partir de texto (pipeline text-to-audio), mediante denoising iterativo con un DiT.
- Inferencia en cuantizacion 4-bit sobre MLX, pensada para ejecucion en dispositivos Apple.
- Ejecucion en memoria muy limitada: el diseno de dos mitades permite picos de 1,2-1,35 GB en la etapa de denoise.
- No dispone de capacidades de vision, tool calling, agentes ni razonamiento multi-paso: es un componente de generacion de audio.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Generacion de audio en aplicaciones moviles iOS: la particion en dos mitades permite ejecutar el DiT de ACE-Step 1.5 turbo en un iPhone de 4 GB respetando el limite de aproximadamente 2.462 MB por aplicacion, con picos de 1,2-1,35 GB en la fase de denoising.
- Integracion en el tier de telefono de SongSpike (Build 29): este repo es la mitad decoder que el motor carga tras liberar las condiciones, dentro de un pipeline de dos etapas (conditions → release → decoder → denoise).
- Prototipado local en Mac con MLX: al estar en formato MLX y safetensors, se puede cargar directamente con la libreria MLX en Python para experimentar con generacion text-to-audio sin GPU dedicada.
- Investigacion sobre cuantizacion de DiT: el bundle conserva la configuracion exacta de cuantizacion (affine 4-bit, grupo 64) y los pesos byte a byte identicos al original, lo que permite estudiar el impacto de la cuantizacion sin ruido introducido por la particion.
- Despliegue con restricciones de memoria en general: el patron de dividir un modelo en mitades que no coexisten es reutilizable para otros modelos cuyo loader no admita cargas parciales.
- Evaluacion de reproducibilidad: los hashes sha256 de `model.safetensors`, `config.json` y el bundle fuente permiten verificar la integridad de la particion en pipelines de CI.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: pico de 1,2-1,35 GB en la etapa de denoise con esta mitad; la otra mitad (conditions) requiere 1,66-1,78 GB, pero nunca coexisten. El bundle completo sin dividir alcanzaba 2,85-2,95 GB.
- Dispositivos objetivo: iPhone de 4 GB (limite de aproximadamente 2.462 MB por aplicacion), segun el diseno del autor.
- GPU recomendadas: no disponible; el formato es MLX, orientado a silicio de Apple (CPU/GPU unificada).
- Cabe en consumer GPU: no disponible para GPU NVIDIA/AMD; el formato MLX no es directamente compatible con CUDA.
- Opciones de despliegue: libreria MLX en Python (el autor genero la particion con MLX en CPU mediante `split_bundle.py`); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ACE-Step 1.5 turbo DiT 4-bit decoder (este repo) | no disponible | no disponible | 4-bit affine, grupo 64 | MIT | MLX, safetensors |
| ACE-Step 1.5 turbo DiT 4-bit (bundle fuente) | no disponible | no disponible | 4-bit affine, grupo 64 | MIT | MLX, safetensors, 2.617 MB |
| ACE-Step 1.5 turbo DiT 4-bit conditions (otra mitad) | no disponible | no disponible | 4-bit affine, grupo 64 | MIT | MLX, safetensors |

No se dispone de datos de modelos comparables de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- Este repo no es un modelo autonomo: es solo la mitad decoder de un bundle dividido. Requiere la mitad `andrepato/ACE-Step-1.5-turbo-dit-4bit-conditions` y un motor que ejecute el flujo de dos etapas (cargar condiciones, evaluar, liberar, cargar decoder, denoise).
- El contrato de claves del motor prohibe cargas parciales; usar esta mitad de forma aislada con un loader generico fallara o producira resultados incorrectos.
- `null_condition_emb` se conserva por contrato aunque el forward del modelo turbo no lo usa.
- Formato MLX: no es portable directamente a CUDA ni a otros runtimes sin conversion.
- No hay informacion sobre sesgos, tasas de alucinacion, idiomas soportados ni calidad de audio generado.
- El recuento de parametros del repo no esta verificado y no debe inferirse el tamano del modelo a partir de el.
- Licencia MIT: permite uso comercial, pero el autor remite al NOTICE del bundle fuente para la procedencia.
- Repo con 0 descargas y 0 likes en el momento de la consulta; es una publicacion de soporte a una aplicacion concreta, no un modelo de proposito general.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/andrepato/ACE-Step-1.5-turbo-dit-4bit-decoder
- Bundle fuente: https://huggingface.co/andrepato/ACE-Step-1.5-turbo-dit-4bit
- Mitad de condiciones: https://huggingface.co/andrepato/ACE-Step-1.5-turbo-dit-4bit-conditions
