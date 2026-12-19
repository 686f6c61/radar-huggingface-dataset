# loom-draft/tripolskypetr-Qwen3.5-Uncensored-Aggressive-loom

## Resumen

`loom-draft/tripolskypetr-Qwen3.5-Uncensored-Aggressive-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado por la herramienta `loom-port` a partir del checkpoint GGUF sin modificar `tripolskypetr/Qwen3.5-Uncensored-Aggressive-GGUF`, en concreto el archivo `Qwen3.5-2B-Uncensored-HauhauCS-Aggressive-Q4_K_M.gguf`. No es un modelo entrenado desde cero ni un fine-tune nuevo: es un artefacto de portabilidad que empaqueta un GGUF Q4_K_M de un modelo de la familia Qwen3.5 de aproximadamente 2.000 millones de parametros para ejecutarse sobre el runtime Loom en GPUs AMD (orientado a Strix Halo).

Su relevancia es de infraestructura mas que de modelado: demuestra el flujo de portado automatico de un GGUF a un runtime alternativo a llama.cpp, con un servidor compatible con la API de OpenAI y mediciones de rendimiento comparativas. El autor publica cifras de decode y prefill frente a llama.cpp ROCm en el mismo hardware, con mejoras de entre el 4 % y el 61 % segun la metrica.

El paquete se distribuye bajo licencia MIT, tiene 46 descargas y 0 likes en el momento de la consulta, y se etiqueta explicitamente como runtime en borrador: las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade todavia no pueden servirlo sin compilar `loom-serve` desde un commit concreto de `loom-port`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (heredada del GGUF base; familia Qwen3.5, transformer decoder-only segun el nombre del checkpoint) |
| Parametros totales | aproximadamente 2B (inferido del nombre del archivo `Qwen3.5-2B-...`; no confirmado en la model card) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | 40.960 tokens por peticion (limite del preset Loom); el GGUF base se sirvio en llama.cpp con `-c 65536` |
| Tipos de cuantizacion | Q4_K_M (unica incluida en el paquete) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (empaquetado como programas `.loom` y `model.json`) |

## Arquitectura y entrenamiento

La model card no documenta la arquitectura interna del modelo base, los datos de entrenamiento, el numero de tokens vistos ni si hubo fases de RLHF o DPO. Lo unico verificable es que el checkpoint de origen pertenece a la familia Qwen3.5, tiene un tamano nominal de 2B y se distribuye cuantizado en Q4_K_M; el sufijo "Uncensored-Aggressive" indica un ajuste orientado a reducir rechazos y adoptar un tono mas directo, pero no se aporta informacion sobre el dataset o el metodo de ese ajuste.

La innovacion tecnica del paquete no esta en el modelo sino en el runtime: `loom-port` (commit `c78994a957`) genera programas `.loom` a partir del GGUF sin intervencion de un LLM en el bucle, compilados contra `ROCm/hrx-system` (`4804a0259e`) con backports de runtime. El preset expone un servidor OpenAI-style en `/v1/chat/completions`, con un maximo de 4.096 tokens de salida y una unica peticion concurrente. No hay cabeza MTP en el GGUF ni drafter publicado para este modelo, por lo que la decodificacion especulativa queda marcada como no aplicable.

## Capacidades

- Generacion de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de 40.960 tokens por peticion, suficiente para documentos largos y conversaciones multi-turno extensas.
- Salida limitada a 4.096 tokens por respuesta (parametro `max_tokens` del preset).
- Concurrencia de 1 peticion simultanea.
- Tool calling: no determinado en la model card.
- Razonamiento / modo thinking: no determinado.
- Razonamiento con esfuerzo configurable: no aplica en este runtime.
- Decodificacion especulativa: no aplica (sin cabeza MTP ni drafter).
- Entrada de imagen: no soportada por Loom, aunque el modelo upstream si la soporta.
- Entrada o salida de audio: no determinado.
- Muestreo: no determinado.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Asistente conversacional local en estaciones de trabajo AMD Strix Halo: el paquete se sirve con `loom-serve` o Lemonade y expone un endpoint compatible con OpenAI, por lo que cualquier cliente que hable ese protocolo puede conectarse sin adaptadores. Es adecuado porque el preset ya viene preajustado para ese hardware y evita la configuracion manual de llama.cpp.
- Procesamiento de documentos largos en local: con 40.960 tokens de contexto por peticion se pueden resumir, extraer datos o responder preguntas sobre informes extensos sin trocear el texto, manteniendo los datos en la maquina.
- Evaluacion comparativa de runtimes de inferencia: las cifras publicadas de decode y prefill frente a llama.cpp ROCm permiten usar este paquete como referencia para medir el rendimiento de Loom en un entorno concreto.
- Generacion de texto sin filtros editoriales en entornos controlados: el ajuste "Uncensored-Aggressive" reduce los rechazos, lo que resulta util en tareas de redaccion tecnica o creativa donde los filtros por defecto estorban, siempre con revision humana.
- Integracion en pipelines de desarrollo con API local: al exponer un endpoint HTTP en `127.0.0.1:8080`, se puede insertar en scripts de generacion de documentacion, resumenes de commits o borradores de respuestas sin depender de servicios en la nube.
- Prototipado de aplicaciones sobre hardware AMD: el paquete sirve como ejemplo reproducible de como portar un GGUF a un runtime ROCm alternativo, incluida la configuracion de espera activa (`completion_spin_ns`) y el pool de memoria fijo (`--pool_backing=fixed`).

## Benchmarks y rendimiento

Mediciones del autor en AMD DevLab Dispatch Strix Halo (runner X2-LA05-S01-D02), limite de potencia de 85 W, Loom frente a llama.cpp ROCm `llamacpp-rocm/b1411` con el mismo GGUF, mismo hardware y mismos prompts. Valores medianos de 6 sesiones:

| Metrica | Loom | Margen frente al mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 137,8 | +9 % |
| Decode tok/s, contexto 2k | 132,6 | +5 % |
| Decode tok/s, contexto 32k | 106,4 | +4 % |
| Prefill tok/s, documento 1k | 6.622,6 | +50 % |
| Prefill tok/s, documento 2k | 6.771,0 | +61 % |
| Prefill tok/s, documento 8k | 6.387,5 | +54 % |
| Prefill tok/s, documento 16k | 5.291,4 | +36 % |
| Prefill tok/s, documento 32k | 4.155,2 | +19 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificacion especulativa, tokens aceptados | no aplica | no aplica |

Notas de metodologia aportadas por el autor: llama.cpp se ejecuto con `-ngl 99 -cram 0 -c 65536 -np 1`; Loom se sirvio con espera activa; no hubo barrido de ajustes en ninguno de los dos motores; la roofline no se calculo. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; un GGUF Q4_K_M de 2B suele ocupar del orden de 1,5-2 GB de pesos, aunque la card no da cifras.
- GPU objetivo: AMD Strix Halo (APU con memoria unificada), probada en runners AMD DevLab Dispatch.
- GPU recomendadas: no se indica compatibilidad con NVIDIA ni con GPUs AMD discretas; el runtime es ROCm y el paquete esta etiquetado `strix-halo`.
- Cabe en GPU de consumo: no confirmado; el paquete esta pensado para APUs Strix Halo, no para tarjetas de escritorio.
- Despliegue: `loom-serve` (via `pipx install "hrx-loom[hf]==0.3.0"` y `loom-fetch`) o Lemonade (`lemonade pull`), con la salvedad de que las versiones publicadas actuales no sirven estos programas y hay que compilar `loom-serve` desde el commit `c78994a957` de `loom-port` con Bazel.
- Latencia y throughput: 137,8 tok/s de decode en prompt corto y 6.622,6 tok/s de prefill con documento de 1k en Strix Halo a 85 W, segun las mediciones del autor.
- Parametros de ejecucion recomendados: `--device=amdgpu://?completion_spin_ns=4294967295` (espera activa, consume CPU mientras la GPU trabaja) y `--pool_backing=fixed` (reserva el pool de memoria por adelantado).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tripolskypetr-Qwen3.5-Uncensored-Aggressive-loom (este) | ~2B (Q4_K_M) | 40.960 tokens por peticion | 137,8 tok/s decode, 6.622,6 tok/s prefill en Strix Halo | MIT | Paquete Loom en HF, runtime en borrador |
| tripolskypetr/Qwen3.5-Uncensored-Aggressive-GGUF | ~2B | 65.536 tokens en la configuracion de llama.cpp | Referencia de comparacion: entre 4 % y 61 % por debajo de Loom en las metricas medidas | no disponible en la informacion | GGUF en HF, ejecutable con llama.cpp |
| llama.cpp ROCm `llamacpp-rocm/b1411` sirviendo el mismo GGUF | ~2B | 65.536 tokens (`-c 65536`) | Base de comparacion del benchmark | no disponible | Runtime generico, ampliamente disponible |

No se dispone de datos de calidad (benchmarks de razonamiento o codigo) que permitan comparar el modelo con alternativas de la misma categoria mas alla del rendimiento bruto de inferencia.

## Limitaciones y advertencias

- Runtime en borrador: las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade no pueden servir estos programas; es necesario compilar `loom-serve` desde el commit `c78994a957` de `loom-port`, lo que anade friccion y riesgo de incompatibilidad.
- Correctitud sin evidencia: las puertas `kernel_tests`, `golden` y `compare` aparecen como "sin evidencia" en la model card, por lo que no hay garantia publicada de que la salida coincida token a token con la referencia de llama.cpp.
- El ajuste "Uncensored-Aggressive" reduce los rechazos del modelo, lo que aumenta el riesgo de contenido inapropiado o sesgado en produccion; requiere filtros y revision humana.
- Riesgo de alucinacion no cuantificado: no hay benchmarks de calidad publicados para este checkpoint.
- Concurrencia limitada a 1 peticion simultanea y salida maxima de 4.096 tokens, lo que restringe escenarios de alto trafico o respuestas muy largas.
- La entrada de imagen del modelo upstream no esta soportada por Loom.
- Idiomas soportados no documentados; no se puede asumir un buen rendimiento multilingue sin evaluacion previa.
- El paquete esta orientado a AMD Strix Halo; no hay evidencia de funcionamiento en otras GPUs.
- La licencia MIT del paquete no aclara necesariamente los terminos del checkpoint base, cuya licencia no se detalla en la informacion disponible.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/loom-draft/tripolskypetr-Qwen3.5-Uncensored-Aggressive-loom
- Checkpoint base en Hugging Face: https://huggingface.co/tripolskypetr/Qwen3.5-Uncensored-Aggressive-GGUF
- Repositorio loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Sistema ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecucion de referencia del benchmark: https://github.com/loom-fun/loom-port/actions/runs/50277705433
