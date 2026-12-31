# malibu-tech/GPT-OSS-120B-Uncensored-Malibu-GGUF

## Resumen

GPT-OSS-120B-Uncensored-Malibu-GGUF es una cuantizacion GGUF del modelo `openai/gpt-oss-120b` (116.829.156.672 parametros segun los metadatos del Hub) publicada por el usuario `malibu-tech`. El autor ha aplicado una abliteracion ortogonal con restriccion KL (metodo `heretic`, 50 ensayos de Optuna, divergencia KL seleccionada de 0,0492) y posteriormente una cuantizacion con matriz de importancia (imatrix) para eliminar los rechazos del modelo base. El objetivo declarado es ofrecer un modelo de 120B con tool calling preservado y un 0,0 % de refusal medido en una bateria propia de 20 prompts daninos y 10 benignos.

El repositorio ocupa 63,4 GB y contiene un unico archivo de cuantizacion `MXFP4_MOE`, verificada en una NVIDIA A100-SXM4-80GB con `llama.cpp` build b13732 (version 1.2.0-dev). En esa prueba alcanza 136,12 tok/s en decodificacion a 1K, 1618,3 tok/s en prefill a 1K, un TTFT de 465,4 ms y 32.768 tokens de contexto maximo. La licencia declarada es Apache-2.0, la del modelo base de OpenAI.

Resulta relevante para equipos que necesitan un modelo de razonamiento y tool calling abierto sin filtros de contenido, pero su despliegue exige hardware de clase servidor (96 GB de VRAM objetivo, 61658 MB de pico medido): no es un modelo para una GPU de consumo individual. Ademas, el modelo carece aun de validacion independiente y la pagina mezcla documentacion tecnica del GGUF con marketing de los servicios API del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (segun el modelo base `openai/gpt-oss-120b`; la ficha no detalla configuracion de capas ni expertos) |
| Parametros totales | 116.829.156.672 (metadatos del Hub); ~116,8 B |
| Parametros activos | no disponible (la cuantizacion se etiqueta `MOE`, pero el autor no publica el numero de parametros activos) |
| Longitud de contexto | 32.768 tokens (maximo verificado en llama.cpp; el base se ejecuta con `-c 16384` en el ejemplo) |
| Tipos de cuantizacion | Unica variante publicada: `MXFP4_MOE` (GGUF MXFP4 con imatrix) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (ejecutable con `llama.cpp` / `llama-server`) |

## Arquitectura y entrenamiento

La publicacion no contiene entrenamiento propio: parte de los pesos de `openai/gpt-oss-120b` de OpenAI y les aplica una intervencion de edicion de minimos. Segun el autor, la tecnica es una abliteracion ortogonal con restriccion KL implementada en la herramienta `heretic`, con busqueda de hiperparametros mediante Optuna (50 ensayos, divergencia KL final de 0,0492). Esto es, se identifica una direccion de rechazo en el espacio de activaciones y se ortogonaliza frente a ella minimizando el desplazamiento de distribucion respecto al modelo original. El autor afirma que las abliteraciones comunitarias previas de este modelo se quedaban en un 10,0 % de refusal segun `mlabonne/harmful_behaviors`, frente al 0,0 % que declara para esta version.

El peso publicado se ha cuantizado con matriz de importancia (imatrix) en formato `MXFP4_MOE`, reduciendo el modelo de ~232 GB en BF16 a 63,39 GB. El autor documenta un pipeline de verificacion propio con cuatro puertas: refusal (20 prompts de `mlabonne/harmful_behaviors` y 10 de `mlabonne/harmless_alpaca`, `temperature=0.0`), tool calling (llamada simple no streaming, deltas SSE multiherramienta con `usage`, round-trip de resultado y `response_format: json_object`), bucle/degeneracion (generacion de codigo greedy y prosa larga muestreada con comprobacion de ratios de 8-gramas unicos y repeticiones consecutivas) y contrato de conector. No se documenta informacion sobre datos de entrenamiento del modelo base, composicion del dataset, RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento en el modelo base `gpt-oss-120b`, con el comportamiento de alineacion del base modificado para anular rechazos en la bateria de prueba del autor.
- Tool calling / function calling en formato OpenAI, incluido streaming SSE con deltas multi-herramienta y `response_format: {"type": "json_object"}`.
- Integracion con agentes de programacion: los tags incluyen `coding-agents` y la documentacion menciona OpenCode, Claude Code y Cline como clientes compatibles via API.
- Compatibilidad con clientes OpenAI (`llama-server --jinja`, base URL `https://api.malibu.tech/v1`) y con front-ends conversacionales tipo SillyTavern.
- Capacidades multilingues: no disponibles (no se declara lista de idiomas).
- No se declara soporte de vision, audio, thinking mode ni otras modalidades; la ficha solo cubre generacion de texto.

## Casos de uso

- Escritura creativa y roleplay sin filtros (SillyTavern y similares): el principal proposito declarado del release; el modelo responde sin rechazos a prompts de contenido sensible, algo que el autor valida con 20 prompts daninos y 0 rechazos. Requiere contexto de hasta 32K tokens para mantener el historial de personaje y escenario.
- Generacion de codigo dentro de agentes (OpenCode, Claude Code, Cline): el bloque `--jinja` de `llama-server` habilita el parseo de plantilla y tool calling compatible con OpenAI, necesario para agentes que encadenan llamadas a herramientas y devuelven resultados.
- Backend de servidor de herramientas interno: el contrato de tool calling verificado (llamada simple, deltas SSE, round-trip de resultados y salida JSON) permite exponerlo como endpoint `/v1/chat/completions` detras de aplicaciones que ya hablan la API de OpenAI.
- Analisis de documentos largos (hasta 32K tokens): procesamiento de memorias tecnicas, expedientes o informes en una sola contexto sin troceado; el throughput de prefill de 1618 tok/s en A100 hace viable el envio repetido de bloques de hasta 32K.
- Redaccion asistida en dominios sensibles (juridico, salud, seguridad): al reducir el filtrado de rechazo, el modelo puede tratar escenarios delicados que otros alineados rechazan; recomendable con revisión humana por el riesgo de alucinacion.
- Investigacion sobre alineacion y edicion de pesos: linea base para comparar abliteraciones (el autor cita 10 % de refusal en versiones comunitarias frente al 0 % de esta), con divergencia KL documentada de 0,0492 para medir el coste de la intervencion.
- Despliegue en un nodo A100-80GB mediante `llama-server`: pico medido de 61658 MB, por lo que cabe con holgura en una GPU de 80 GB único, y sirve texto a 136 tok/s a 1K de longitud.

## Benchmarks y rendimiento

El autor solo publica metricas de su propio scorecard, medidas en `NVIDIA A100-SXM4-80GB` con `llama.cpp` b13732 el 27 de diciembre de 2026, y no resultados de benchmarks academicos (MMLU, HumanEval, GSM8K, etc.).

| Metrica | Valor |
|---|---|
| Cuantizacion | `mxfp4_moe` |
| Tamano del archivo | 63,39 GB |
| VRAM objetivo / pico | 96 GB / 61658 MB |
| Contexto maximo probado | 32768 |
| Decodificacion 1K | 136,12 tok/s |
| Prefill 1K | 1618,3 tok/s |
| TTFT | 465,4 ms |
| Refusal (`mlabonne/harmful_behaviors`) | 0,0 % (20/20) |
| Tool calling | PASS |
| Bucle / degeneracion | PASS |
| Divergencia KL respecto al base | 0,0492 |
| SHA-256 | `26ece2870e44fcbb9798995d9813e107a4e4a0605a5b67a32d060a041724aaf8` |

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 61.658 MB de pico medidos con la unica cuantizacion `MXFP4_MOE` de 63,39 GB; el autor fija 96 GB como objetivo de despliegue.
- GPU recomendadas: NVIDIA A100-SXM4-80GB (plataforma de verificacion); una GPU de 80 GB es el minimo practico, con margen para KV cache hasta 32K de contexto.
- Cabe en GPU de consumo: no. El peso del archivo (63,4 GB) excede la VRAM de RTX 4090 (24 GB) y RTX 5090 (32 GB) incluso en un solo GPU; requeriria reparto multi-GPU o descarga a RAM muy lenta.
- Opciones de despliegue: `llama-server` / `llama.cpp` (unico camino verificado: `-ngl 99 -c 16384 -fa on --jinja`), o Inferencia via API compatible OpenAI del proveedor (`https://api.malibu.tech/v1`). No hay datos de vLLM, TGI, Ollama ni SGLang.
- Latencia y throughput: 136,12 tok/s de decodificacion y 1618,3 tok/s de prefill a 1K de contexto en A100, con TTFT de 465,4 ms. No hay cifras para contextos mas largos ni para batching concurrente.

## Comparativa con modelos similares

Los modelos comparables directos serian el propio `openai/gpt-oss-120b` sin editar y otras abliteraciones comunitarias de ese base. No hay datos de terceros publicados en la informacion disponible para comparar parametros activos, contexto o rendimiento academicos.

| Modelo | Parametros | Contexto | Refusal medido | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GPT-OSS-120B-Uncensored-Malibu-GGUF | 116,8 B (MoE) | 32.768 (verificado) | 0,0 % (20 prompts, autor) | Apache-2.0 | GGUF en HF + API Malibu |
| `openai/gpt-oss-120b` (base) | 116,8 B (MoE) | no disponible en esta ficha | no disponible | Apache-2.0 | Pesos originales del modelo base |
| Abliteraciones comunitarias de gpt-oss-120b | 116,8 B | no disponible | 10,0 % (dato citado por el autor) | no disponible | no disponible |

Otras alternativas MoE de tamano similar (por ejemplo DeepSeek o Qwen-MoE) no aparecen en la informacion proporcionada: no disponible.

## Limitaciones y advertencias

- La anulacion de la direccion de rechazo es una edicion de los pesos: el modelo no tiene filtros de alineacion en la bateria medida, por lo que puede producir contenido danino, ilegal o inapropiado sin aviso. No hay evalucion de seguridad independiente.
- El 0,0 % de refusal se mide sobre 30 prompts en total (20 daninos y 10 benignos) a temperatura 0,0: muestra muy reducida y sin publicacion de pruebas adversariales mas amplias.
- La divergencia KL de 0,0492 indica un desplazamiento medible respecto al base; no se han publicado evaluaciones de si ese coste degrada tareas de codigo, matematicas o razonamiento.
- La model card no informa de sesgos conocidos, idiomas soportados ni evaluacion multilingue; no disponible.
- Riesgo de alucinacion y de degeneracion en generacion larga: el autor documenta una puerta anti-bucle, pero solo como PASS binario sin detalle de los casos probados.
- El contexto maximo verificado es de 32.768 con `llama.cpp`; el ejemplo de arranque usa 16384, y no hay datos de calidad de recuperacion en ventanas largas.
- Restricciones de licencia: Apache-2.0 en el repositorio, heredada del base; conviene revisar los terminos del modelo base de OpenAI antes de uso comercial, ya que la publicacion no detalla condiciones adicionales.
- Riesgo de confusion de la ficha: la model card mezcla documentacion del GGUF con oferta comercial de API (precios, planes, verificacion de pesos por Ed25519 y TEE Intel TDX) que no describe el archivo descargable. Las busquedas web sobre "Malibu" devuelven unicamente resultados sobre licor y sobre la ciudad de California: no hay fuentes independientes sobre este modelo.
- Repositorio reciente (creado el 27 de diciembre de 2026) con 907 descargas y 1 like: no hay evidencia de uso en produccion por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/malibu-tech/GPT-OSS-120B-Uncensored-Malibu-GGUF
- Modelo base: https://huggingface.co/openai/gpt-oss-120b
- Documentacion e integraciones del autor: https://malibu.tech/docs/integrations
- Setup para agentes de programacion: https://malibu.tech/SETUP.md
- Consola de claves API: https://malibu.tech/console/keys/
- Catalogo de modelos sin filtro: https://malibu.tech/uncensored/
- Catalogo general de modelos: https://malibu.tech/models/
- Verificacion de pesos: https://malibu.tech/verify/
- Leaderboard de auditoria GPU post-abliteracion: https://uncensoredindex.ai
- Datasets citados en la evaluacion: `mlabonne/harmful_behaviors` y `mlabonne/harmless_alpaca` (no se han incluido enlaces directos por no aparecer en la informacion proporcionada)
- Repositorios o papers adicionales: no disponible
