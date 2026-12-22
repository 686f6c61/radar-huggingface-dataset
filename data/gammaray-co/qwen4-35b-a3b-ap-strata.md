# gammaray-co/Qwen4-35B-A3B-AP-Strata

## Resumen

Qwen4-35B-A3B-AP-Strata es un paquete de artefactos precompilados para ejecutar el modelo Qwen4-35B-A3B (en cuantizacion Q8_0) sobre el motor de inferencia Strata. Lo publica el usuario gammaray-co y deriva del repositorio agentionai/Qwen4-35B-A3B-AP-GGUF (revision f5d8ab2fb633755a7531d3236b68cac5ac26e4fd), del que copia sin modificar los pesos PLE y el tower de vision. El nombre indica una arquitectura MoE con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token, aunque el autor no detalla la arquitectura en la model card.

El interes practico del repositorio no es el modelo en si, sino el empaquetado: incluye una vista "trunk" del GGUF Q8_0, un pack iq_pack v3, un drafter MTP para decodificacion especulativa, un perfil de expertos STRP y la configuracion de servidor lista para Docker. El autor valida el despliegue en una unica RTX A6000 de 48 GB con 262.144 tokens de contexto, KV en int8, modo thinking activado por defecto y vision habilitada, reportando 141-155 tok/s en decodificacion. Es relevante porque demuestra como servir un MoE grande con contexto muy largo en hardware de gama profesional de 48 GB, algo que con un despliegue convencional requeriria mas VRAM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (segun la nomenclatura A3B; detalles no disponibles) |
| Parametros totales | 35.000 millones (segun nomenclatura del nombre) |
| Parametros activos | ~3.000 millones (segun nomenclatura del nombre) |
| Longitud de contexto | 262.144 tokens (validado en la configuracion Strata) |
| Tipos de cuantizacion | Q8_0 (pesos); KV cache en int8; vision tower en F16 (mmproj) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (Q8_0), pack iq_pack v3, drafter MTP, mmproj F16 |
| Tamano del repo | 2,6 GB (el conjunto completo de artefactos requiere >= 120 GB en disco) |
| Motor de inferencia | Strata 0.1.89 (imagen ghcr.io/niko1221/strata:0.2.37-cuda13) |
| API | Compatible con OpenAI en /v1 |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna ni el proceso de entrenamiento del modelo base; solo indica que se trata de Qwen4-35B-A3B, un MoE con 35B totales y ~3B activos segun la nomenclatura. Los artefactos de este repositorio reorganizan los pesos para el motor Strata: un "trunk" de 37.305.294.272 bytes extraido del GGUF Q8_0, un pack iq_pack v3 con indice y tokenizador, un runtime MTP (multi-token prediction) que actua como drafter para decodificacion especulativa, un perfil de expertos STRP de 40x256 entradas (81.944 bytes) para la cache de expertos y un vocabulario de draft de 425.196 bytes. El tower de vision (mmproj-F16.gguf, 899.283.392 bytes) y la tabla PLE (21.760.490.368 bytes) son copias sin modificar del repositorio original.

La innovacion tecnica destacable es el propio empaquetado: el perfil de expertos STRP y los 10.240 slots de cache de expertos permiten mantener el MoE en 48 GB de VRAM con 262.144 tokens de contexto y KV en int8, apoyandose en decodificacion especulativa MTP. No se dispone de datos sobre tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento en modo thinking activado por defecto (se puede desactivar por peticion con `enable_thinking: false`).
- Capacidad de vision: el tower mmproj-F16 esta habilitado (`images: true` en el estado estacionario del servidor).
- Razonamiento matematico: 195/200 en GSM8K (97,5%) segun la validacion del autor.
- Generacion de codigo: 317/328 en HumanEval (96,65%).
- Decodificacion especulativa mediante drafter MTP integrado.
- API compatible con OpenAI en `/v1`, lo que facilita el uso de clientes existentes.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling y agentes: no documentado en la model card.

## Casos de uso

- Atencion al cliente automatizada: con 262.144 tokens de contexto validados, el modelo puede mantener conversaciones multi-turno con historial extenso y documentos adjuntos sin truncar, usando la API compatible con OpenAI para integrarse en backends existentes.
- Analisis de documentos largos con vision: al tener el tower de vision habilitado y contexto de 262K, es adecuado para extraer informacion de informes, facturas o capturas combinando imagen y texto en una misma peticion.
- Generacion de codigo en produccion: el 96,65% en HumanEval y la API OpenAI-compatible permiten integrarlo en pipelines de CI/CD o asistentes de IDE, con thinking desactivable por peticion para reducir latencia en tareas simples.
- Razonamiento matematico asistido: el 97,5% en GSM8K lo hace util para tutoria o resolucion de problemas paso a paso con el modo thinking activado.
- Servicio de inferencia self-hosted en un unico servidor: el paquete Docker con digest fijado y configuracion lista permite desplegar un endpoint de 262K de contexto en una A6000 de 48 GB sin ajustar manualmente el motor.
- Procesamiento por lotes de alto rendimiento: con 141-155 tok/s en decodificacion y ~2.780 tok/s de prefill a 43,6K tokens, es viable para tareas batch de resumen o clasificacion sobre corpus grandes.
- Evaluacion de motores de inferencia: el repositorio sirve como referencia reproducible (build.sh, manifest.json con sha256) para comparar Strata frente a vLLM o llama.cpp en cargas MoE con contexto largo.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| GSM8K | 195/200 (97,5%) | Validado en A6000, 2026-12-21/22 |
| HumanEval | 317/328 (96,65%) | Validado en A6000 |
| Decodificacion | 141-155 tok/s | MTP, thinking off |
| Prefill | ~2.780 tok/s | A 43,6K tokens |
| Soak test | 3.080/3.080 peticiones, 0 errores | 120 minutos, VRAM estable |

No se han publicado resultados de benchmarks comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM: >= 48 GB (validado en RTX A6000, sm_86); estado estacionario ~42,8 GiB.
- RAM del sistema: 64 GiB.
- Disco: >= 120 GB para los artefactos completos.
- GPU recomendadas: RTX A6000 48 GB (validada); GPUs con >= 48 GB como A100 80 GB o H100 son compatibles por VRAM, aunque no estan validadas en la model card.
- No cabe en GPUs de consumo (RTX 4090 24 GB, 3090 24 GB) con esta configuracion de 262K de contexto y Q8_0.
- Despliegue: Docker + NVIDIA container toolkit con la imagen ghcr.io/niko1221/strata:0.2.37-cuda13 (digest fijado); no se documentan opciones para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 141-155 tok/s de decodificacion y ~2.780 tok/s de prefill a 43,6K tokens; arranque saludable en ~2 minutos (~5 tras reinicio en frio).
- Variables de entorno obligatorias: `STRATA_PLE_COMPACT=0` en versiones 0.2.x con engine >= 0.1.84.

## Comparativa con modelos similares

No se dispone de datos suficientes para una comparativa rigurosa: la model card no incluye benchmarks de modelos alternativos y la licencia del modelo base no esta indicada. Como referencia estructural, el propio autor enlaza agentionai/Qwen4-35B-A3B-AP-GGUF, que es la fuente de los pesos; este repositorio anade el empaquetado para Strata y no modifica el modelo.

| Aspecto | Qwen4-35B-A3B-AP-Strata | agentionai/Qwen4-35B-A3B-AP-GGUF |
|---|---|---|
| Contenido | Artefactos Strata + copias de pesos | Pesos GGUF originales |
| Contexto validado | 262.144 tokens | no disponible |
| Motor | Strata 0.1.89 | Generico (GGUF) |
| Licencia | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; hay que consultar el repositorio original antes de desplegar en produccion.
- El paquete esta verificado unicamente contra el engine 0.1.89; actualizar la imagen Docker puede romper el formato del pack, segun advierte el autor.
- Requiere >= 48 GB de VRAM y >= 120 GB de disco, lo que excluye GPUs de consumo.
- La variable `STRATA_PLE_COMPACT=0` es obligatoria para evitar una regresion de prefill en engines >= 0.1.84.
- `/health` y `/metrics` no estan autenticados; hay que mantener el bind en loopback o aplicar firewall.
- La clave API es el unico secreto del despliegue y no debe registrarse en logs.
- Los benchmarks reportados (GSM8K, HumanEval) provienen de una unica validacion del autor, no de una evaluacion independiente.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible.
- Idiomas soportados: no disponibles; no se puede asumir cobertura multilingue sin verificar el modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/gammaray-co/Qwen4-35B-A3B-AP-Strata
- Modelo original (pesos GGUF): https://huggingface.co/agentionai/Qwen4-35B-A3B-AP-GGUF
- Revision de origen: f5d8ab2fb633755a7531d3236b68cac5ac26e4fd
- Imagen Docker: ghcr.io/niko1221/strata:0.2.37-cuda13 (digest sha256:ad71fd6c40d177e0b6bc4c84bdc5bfe47e0689c33fdce7f6b810ac4fe2c7ecb7)
