# loom-draft/ggml-org-TML-d24-varloop-research-loom

## Resumen

`loom-draft/ggml-org-TML-d24-varloop-research-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado a partir del checkpoint GGUF sin modificar `ggml-org/TML-d24-varloop-research-GGUF`, en su variante cuantizada Q8_0. Lo publica el usuario `loom-draft` y se distribuye bajo licencia MIT. No es un modelo entrenado desde cero, sino un artefacto de portabilidad: traduce el GGUF original a un formato ejecutable por el runtime Loom sobre GPUs AMD (en concreto, Strix Halo).

El interés del paquete es de infraestructura más que de modelado: permite servir el modelo con una API compatible con OpenAI (`/v1/chat/completions`) a través de `loom-serve` o de Lemonade, y publica una comparativa de rendimiento frente a llama.cpp ROCm en el mismo hardware. El modelo subyacente pertenece a la familia TML-d24-varloop-research de ggml-org, de la que esta ficha no dispone de especificaciones de arquitectura, parámetros ni datos de entrenamiento.

La versión publicada es un borrador de runtime: los programas se generaron con `loom-port` contra una revisión concreta de ROCm/hrx-system y no son servibles con hrx-loom 0.3.0 ni con Lemonade tal cual, por lo que requiere compilar `loom-serve` desde el mismo commit de `loom-port`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: ggml-org/TML-d24-varloop-research-GGUF) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por peticion (limite del preset Loom) |
| Tipos de cuantizacion | Q8_0 (unica variante empaquetada en este repo) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (Q8_0) empaquetado como programas `.loom` + `model.json` |
| Tamano del repo | 0,0 GB (segun metadatos de Hugging Face) |
| Salida maxima | 4.096 tokens (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| API | OpenAI-style `/v1/chat/completions` |

## Arquitectura y entrenamiento

No hay informacion disponible sobre la arquitectura del modelo subyacente (tipo de transformer, atencion, posible mezcla de expertos, capas, dimensiones) ni sobre el proceso de entrenamiento: numero de tokens, composicion del corpus, tecnicas de alineacion como RLHF o DPO. La model card del paquete Loom no describe el modelo, solo el proceso de empaquetado.

Lo que si documenta el paquete es la cadena de herramientas: `loom-port` (commit `85a695125d`) genera los programas `.loom` a partir del GGUF sin intervencion de un LLM en el bucle, compilando contra ROCm/hrx-system (commit `cffb8e5e85`) con backports de runtime propios. El paquete incluye un preset con `completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU, que consume CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed` (reserva fija del pool de memoria en lugar de crecimiento elastico). Los benchmarks publicados se midieron con esa configuracion.

## Capacidades

- Generacion de texto conversacional a traves de una API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por peticion y hasta 4.096 tokens de salida.
- Soporte de tool calling: no determinado.
- Razonamiento o modo thinking: no aplicable segun la tabla de caracteristicas del paquete.
- Esfuerzo de razonamiento: no determinado.
- Decodificacion especulativa: no aplicable (el GGUF no incluye cabeza MTP y no hay drafter publicado para este modelo exacto).
- Entrada de imagen: no soportada por Loom, aunque el modelo original si la soporta.
- Entrada o salida de audio: no aplicable.
- Capacidades multilingues: no disponible.
- Muestreo: no determinado.

## Casos de uso

- Servicio local de chat sobre GPU AMD Strix Halo: el paquete esta pensado para ejecutarse con `loom-serve` o Lemonade en equipos con APU Strix Halo, ofreciendo un endpoint compatible con OpenAI al que apuntar clientes existentes sin cambios de codigo.
- Evaluacion de runtime alternativo a llama.cpp: util para equipos que quieran medir Loom frente a llama.cpp ROCm con el mismo GGUF y las mismas peticiones; la model card publica la metodologia y los resultados de esa comparacion.
- Procesamiento de documentos largos de hasta 40k tokens: el preset admite ventanas de 32k y mas, adecuado para resumir o consultar documentos extensos en una sola peticion, aunque el prefill a 32k cae a 60,3 tok/s.
- Integracion en prototipos de agentes o herramientas: la API OpenAI-style permite conectar el modelo a frameworks que esperan ese contrato; no obstante, el soporte de tool calling no esta determinado, por lo que habria que verificarlo antes de depender de el.
- Pruebas de cuantizacion Q8_0 en hardware de consumo: al ser una cuantizacion de 8 bits, es un punto de partida razonable para comparar calidad y velocidad frente a otras cuantizaciones del mismo modelo base.
- Banco de pruebas de portabilidad GGUF a Loom: investigadores que trabajen en el ecosistema Loom pueden usar este paquete como caso de estudio del generador `loom-port` y de los backports de runtime.

## Benchmarks y rendimiento

La model card publica una comparativa de Loom frente a llama.cpp ROCm `llamacpp-rocm/b1412` con el mismo GGUF, en runners AMD DevLab Dispatch Strix Halo a 85 W de limite de potencia. Valores medianos de 3 sesiones; margen dentro de +-3 % se considera empate.

| Metrica | Loom (tok/s) | Margen vs mejor llama.cpp |
|---|---|---|
| Decode, prompt corto | 30,0 | -3 % |
| Decode, contexto 2k | 27,2 | +0 % |
| Decode, contexto 32k | 19,2 | +4 % |
| Prefill, documento 1k | 308,5 | -50 % |
| Prefill, documento 2k | 262,9 | -61 % |
| Prefill, documento 8k | 185,3 | -72 % |
| Prefill, documento 16k | 116,1 | -81 % |
| Prefill, documento 32k | 60,3 | -89 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificacion especulativa | no aplicable | no aplicable |

Conclusiones de los datos: el decode es competitivo con llama.cpp (empate o ligera ventaja en contextos largos), pero el prefill es entre 2 y 9 veces mas lento segun el tamano del documento, con un deterioro creciente a medida que crece el contexto. No se calcularon techos roofline. La medicion se realizo el 2026-12-20 en un runner X2-LA03-S04-D06 con Linux y `loom-serve` compilado desde `loom-port 85a695125d`.

No se han publicado resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; depende del tamano del modelo base, que no se especifica. La cuantizacion es Q8_0, la mas exigente en memoria de las cuantizaciones GGUF habituales.
- GPU objetivo: AMD Strix Halo (APU con memoria unificada), segun los tags `strix-halo` y los runners usados en las mediciones.
- Compatibilidad con GPU de consumo: no confirmada; el runtime Loom documentado usa el backend `amdgpu://` y no se mencionan otros backends.
- Opciones de despliegue: `loom-serve` (hrx-loom) y Lemonade (`lemonade pull loom-draft/ggml-org-TML-d24-varloop-research-loom`), con la salvedad de que la version publicada de hrx-loom 0.3.0 y Lemonade no pueden servir estos programas todavia; hay que compilar `loom-serve` desde el commit de `loom-port` indicado.
- Throughput medido: 30,0 tok/s de decode en prompt corto y 27,2 tok/s a 2k de contexto; prefill de 308,5 tok/s para 1k y 60,3 tok/s para 32k, todo en Strix Halo a 85 W.
- Latencia: no disponible de forma explicita; puede inferirse a partir del throughput de prefill y decode.
- Concurrencia: 1 peticion concurrente en el preset publicado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| loom-draft/ggml-org-TML-d24-varloop-research-loom | no disponible | 40.960 tokens | decode 30,0 tok/s; prefill 308,5 tok/s (1k) en Strix Halo | MIT | Hugging Face, runtime Loom (borrador) |
| ggml-org/TML-d24-varloop-research-GGUF | no disponible | no disponible | referencia de llama.cpp en la misma comparativa | no disponible | Hugging Face |
| llama.cpp ROCm b1412 sirviendo el mismo GGUF | no disponible | 65.536 tokens configurados en el benchmark | base de comparacion; supera a Loom en prefill | no aplica (runtime) | GitHub |

No se dispone de datos de modelos comparables de la misma categoria (mismo tamano o misma tarea) en la informacion proporcionada.

## Limitaciones y advertencias

- Borrador de runtime: los programas se generaron contra una revision concreta de ROCm/hrx-system y no funcionan con hrx-loom 0.3.0 ni con Lemonade publicados; es necesario compilar `loom-serve` desde el commit `85a695125d` de `loom-port`.
- Prefill muy lento en contextos largos: entre el 50 % y el 89 % por debajo de llama.cpp ROCm segun el tamano del documento, lo que penaliza cargas con prompts extensos.
- Concurrencia limitada a una peticion simultanea en el preset publicado, lo que descarta escenarios de alto trafico sin cambios en la configuracion.
- Sin evidencia de correccion: las puertas `kernel_tests`, `golden`, `compare` y `kl` figuran como "no evidence" en la model card, por lo que no hay garantia publicada de que las salidas coincidan con la referencia de llama.cpp.
- Sin soporte de imagen en Loom, aunque el modelo original si la soporta; las capacidades multimodales del modelo base no son utilizables a traves de este paquete.
- Tool calling y muestreo no determinados; no conviene asumir su funcionamiento en produccion sin verificacion previa.
- Idiomas soportados no disponibles; no hay informacion sobre cobertura multilingue.
- Riesgo de alucinacion y sesgos: no evaluados en la informacion disponible.
- Licencia MIT: permisiva para uso comercial, pero se aplica al paquete de empaquetado; la licencia del modelo base no se detalla en la informacion disponible.
- Tamano del repo de 0,0 GB en los metadatos, lo que sugiere que los pesos pueden no estar alojados en este repositorio o que los metadatos no reflejan el contenido real.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/ggml-org-TML-d24-varloop-research-loom
- Modelo base: https://huggingface.co/ggml-org/TML-d24-varloop-research-GGUF
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecucion de referencia del benchmark: https://github.com/loom-fun/loom-port/actions/runs/50561244953
- Resultado de busqueda web (sin relacion directa con el modelo): https://cohere.com/research
