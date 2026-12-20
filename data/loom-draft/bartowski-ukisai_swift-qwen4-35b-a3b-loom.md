# loom-draft/bartowski-ukisai_Swift-Qwen4-35B-A3B-loom

## Resumen

`loom-draft/bartowski-ukisai_Swift-Qwen4-35B-A3B-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) que empaqueta el checkpoint GGUF sin modificar `ukisai_Swift-Qwen4-35B-A3B-Q4_K_M.gguf`, publicado originalmente por bartowski. El autor del paquete es `loom-draft`, y su proposito no es entrenar ni afinar un modelo nuevo, sino portar una cuantizacion GGUF concreta al runtime Loom de AMD (ROCm/hrx-system) para su ejecucion sobre GPUs Strix Halo.

El modelo de partida es un Qwen4 de 35B totales en arquitectura MoE con 3B de parametros activos, cuantizado en Q4_K_M. La relevancia de este paquete es de infraestructura: permite servir ese checkpoint con el motor Loom en lugar de llama.cpp, con mejoras medidas de hasta un 12 % en decodificacion a 32k de contexto, a costa de un prefill notablemente mas lento. Es un artefacto de borrador (draft runtime) orientado a pruebas de rendimiento en hardware AMD, no un modelo listo para produccion general.

La licencia declarada es MIT. El paquete se publico a mediados de diciembre de 2026 y acumula 502 descargas y 1 like en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE basada en transformer (heredada del checkpoint Qwen4 subyacente; detalles finos no disponibles) |
| Parametros totales | 35B |
| Parametros activos | 3B |
| Longitud de contexto | 40.960 tokens por peticion (limite del preset Loom) |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (empaquetado como programa Loom `.loom` + `model.json`) |

## Arquitectura y entrenamiento

El checkpoint subyacente es un modelo Qwen4 de tipo Mixture-of-Experts con 35.000 millones de parametros totales y 3.000 millones activos por token, lo que explica su perfil de inferencia: coste de decodificacion cercano al de un modelo de 3B, con la capacidad de representacion de uno de 35B. El paquete Loom no modifica los pesos; genera programas `.loom` a partir del GGUF Q4_K_M mediante la herramienta `loom-port` (commit `85a695125d`), compilada contra ROCm/hrx-system (`cffb8e5e85`). No hay informacion disponible sobre el dataset de entrenamiento, el numero de tokens vistos, ni sobre si el modelo base recibio RLHF, DPO u otro tipo de alineamiento.

La innovacion tecnica relevante no esta en el modelo sino en el runtime: Loom compila kernels especificos para el hardware AMD objetivo y expone una API compatible con OpenAI (`/v1/chat/completions`). El preset incluido fija un pool de memoria estatico (`--pool_backing=fixed`) y espera activa de finalizaciones en GPU (`completion_spin_ns=4294967295`), ajuste con el que se midieron las cifras de rendimiento publicadas. No se emplea decodificacion especulativa: el GGUF no incluye cabeza MTP y no hay drafter publicado para este modelo exacto.

## Capacidades

- Generacion de texto conversacional a traves de una API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por peticion, con una unica peticion concurrente.
- Limite de salida de 4.096 tokens por respuesta (preset `max_tokens`).
- Tool calling / function calling: estado "no determinado" en la model card.
- Modo de razonamiento o thinking: estado "no determinado" en la model card.
- Esfuerzo de razonamiento configurable: estado "no determinado".
- Entrada de imagen: no soportada en Loom, aunque el modelo upstream si la soporta.
- Entrada o salida de audio: no aplicable.
- Muestreo (sampling): estado "no determinado".
- Concurrencia: 1 peticion simultanea.

## Casos de uso

- Evaluacion de rendimiento en hardware AMD Strix Halo: el paquete existe para comparar Loom frente a llama.cpp ROCm con el mismo GGUF y los mismos prompts; es el escenario principal para el que se publico.
- Pruebas de integracion de la API compatible con OpenAI en local: permite levantar un endpoint `/v1/chat/completions` en 127.0.0.1:8080 y validar clientes HTTP o SDKs antes de migrar a un backend en produccion.
- Decodificacion de contextos largos en local: con 46,0 tok/s a 32k de contexto, es adecuado para tareas de generacion sobre documentos extensos en una estacion de trabajo con GPU integrada de gran ancho de banda.
- Experimentacion con arquitecturas MoE en entornos de investigacion: el ratio 35B/3B activos permite estudiar el comportamiento de modelos grandes en memoria con coste de calculo reducido, siempre que el prefill lento no sea critico.
- Generacion de codigo asistida en local: el modelo base es un Qwen4, familia orientada a codigo, y puede usarse como autocompletado o chat en un editor, aunque las capacidades de tool calling no estan verificadas en este paquete.
- Prototipado de agentes conversacionales de un solo hilo: la limitacion a una peticion concurrente lo restringe a demos y pruebas de concepto, no a servidores multiusuario.
- Banco de pruebas de kernels: util para desarrolladores que quieran validar los kernels generados por `loom-port` frente a implementaciones de referencia, aunque las puertas de correctitud publicadas no muestran evidencia todavia.

## Benchmarks y rendimiento

Mediciones publicadas en la model card sobre AMD DevLab Dispatch Strix Halo a 85 W, comparando Loom frente a llama.cpp ROCm `llamacpp-rocm/b1412` con el mismo GGUF:

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 47,8 | +9 % |
| Decode tok/s, contexto 2k | 47,1 | +9 % |
| Decode tok/s, contexto 32k | 46,0 | +12 % |
| Prefill tok/s, documento 1k | 255,6 | -76 % |
| Prefill tok/s, documento 2k | 257,0 | -77 % |
| Prefill tok/s, documento 8k | 254,4 | -79 % |
| Prefill tok/s, documento 16k | 260,0 | -77 % |
| Prefill tok/s, documento 32k | 260,0 | -77 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificacion especulativa | no aplicable | no aplicable |

Metodologia: mediana de 3 sesiones, con 4 muestras para `decode_2k` y una muestra para el resto; Loom cronometrado por el cliente y llama.cpp por su servidor; sin barrido de ajuste en ninguno de los dos motores; llama.cpp con `-ngl 99 -cram 0 -c 65536 -np 1`. Medicion del 19 de diciembre de 2026 en runner X2-LA03-S04-D04. El roofline no se calculo.

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el checkpoint es Q4_K_M de un modelo de 35B, por lo que el peso ronda los 20 GB y el pool de memoria del preset se reserva de forma fija al arrancar.
- GPU objetivo: AMD Strix Halo (APU con memoria unificada), unica plataforma medida en la model card.
- GPU recomendadas: no disponibles para NVIDIA; el runtime Loom esta construido sobre ROCm/hrx-system y se invoca con `--device=amdgpu://`.
- Compatibilidad con GPU de consumo: no confirmada; el paquete esta disenado para Strix Halo a 85 W, no para tarjetas discretas convencionales.
- Despliegue: `loom-serve` (instalado con `pipx install "hrx-loom[hf]==0.3.0"`) y Lemonade (`lemonade pull`). La model card advierte que las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servir estos programas todavia y que hay que compilar `loom-serve` desde el commit `85a695125d` de loom-port.
- Latencia y throughput: 47,8 tok/s de decodificacion en prompt corto, 46,0 tok/s a 32k de contexto y 255-260 tok/s de prefill; una unica peticion concurrente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este paquete (Loom, Q4_K_M) | 35B totales / 3B activos | 40.960 tokens | 47,8 tok/s decode; 255-260 tok/s prefill en Strix Halo | MIT | Hugging Face, runtime Loom en borrador |
| Mismo GGUF en llama.cpp ROCm | 35B totales / 3B activos | 65.536 tokens (segun argumento `-c 65536`) | Inferior en decode (hasta -12 %), muy superior en prefill (hasta +79 %) | MIT | Ampliamente disponible |
| Checkpoint original `bartowski/ukisai_Swift-Qwen4-35B-A3B-GGUF` | 35B totales / 3B activos | no disponible | No disponible | MIT | Hugging Face |

No se dispone de datos para comparar con otros modelos MoE de tamano similar en la informacion proporcionada.

## Limitaciones y advertencias

- Runtime en borrador: las versiones publicadas de hrx-loom 0.3.0 y Lemonade no sirven estos programas; es necesario compilar `loom-serve` desde un commit concreto de loom-port.
- Sin evidencia de correctitud: las cuatro puertas publicadas (`kernel_tests`, `golden`, `compare`, `kl`) figuran como "no evidence", por lo que no hay garantia de que la salida coincida con la referencia de llama.cpp.
- Prefill mucho mas lento que llama.cpp (entre un 76 % y un 79 % por debajo), lo que penaliza cargas con prompts largos o documentos extensos.
- Concurrencia limitada a una peticion simultanea; no apto para servidores multiusuario.
- Capacidades clave sin determinar: tool calling, modo de razonamiento, esfuerzo de razonamiento y muestreo no estan verificados.
- Sin soporte de imagen en Loom, aunque el modelo upstream si la tiene.
- Sin decodificacion especulativa: el GGUF no trae cabeza MTP y no hay drafter publicado.
- Idioma y sesgos: no hay informacion disponible sobre idiomas soportados ni sesgos conocidos.
- Riesgo de alucinacion: no evaluado en la informacion disponible; al ser un modelo cuantizado a Q4_K_M, cabe esperar cierta degradacion respecto a precision completa, aunque no hay mediciones que lo cuantifiquen.
- Licencia MIT permisiva para uso comercial, pero el estado de borrador del runtime y la ausencia de pruebas de correctitud desaconsejan su uso en produccion sin validacion previa.
- El paquete solo se ha medido en Strix Halo a 85 W; el rendimiento en otra GPU AMD no esta documentado.

## Enlaces

- Hugging Face: https://huggingface.co/loom-draft/bartowski-ukisai_Swift-Qwen4-35B-A3B-loom
- Checkpoint GGUF base: https://huggingface.co/bartowski/ukisai_Swift-Qwen4-35B-A3B-GGUF
- Runtime ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port (commit usado): https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecucion de benchmark (DevLab Dispatch): https://github.com/loom-fun/loom-port/actions/runs/50541321578
