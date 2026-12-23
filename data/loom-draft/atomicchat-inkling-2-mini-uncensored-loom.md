# loom-draft/AtomicChat-Inkling-2-Mini-Uncensored-loom

## Resumen

AtomicChat-Inkling-2-Mini-Uncensored-loom es un paquete de despliegue para el runtime Loom de AMD, publicado por el usuario loom-draft, que empaqueta el checkpoint GGUF sin modificar `Inkling-2-Mini-Uncensored-Q8_0.gguf` del modelo AtomicChat/Inkling-2-Mini-Uncensored-GGUF en forma de programas `.loom` y una tarjeta `model.json`. No es un modelo nuevo ni un fine-tune propio: es una conversión de formato generada automáticamente con la herramienta loom-port, orientada a ejecutar el modelo en GPUs AMD Strix Halo mediante el servidor `loom-serve` y el ecosistema Lemonade.

El interés del paquete es de infraestructura más que de modelado: permite servir el GGUF en cuantización Q8_0 con una API compatible con OpenAI (`/v1/chat/completions`), una ventana de contexto de 40.960 tokens por petición y un límite de 4.096 tokens de salida. El autor publica mediciones de rendimiento frente a llama.cpp ROCm en runners AMD DevLab Dispatch con un límite de potencia de 85 W, con velocidades de decodificación de 19,1 a 29,9 tok/s según el contexto y de prefill de 59,6 a 312,1 tok/s según la longitud del documento.

Se trata, además, de un paquete en estado de borrador (draft runtime): requiere compilar `loom-serve` desde un commit concreto de loom-port, ya que las versiones publicadas de hrx-loom 0.3.0 y Lemonade todavía no pueden servirlo. El repositorio tiene 80 descargas, 0 likes y un tamaño reportado de 0,0 GB, lo que sugiere que los pesos no están alojados en este repositorio sino resueltos por `loom-fetch` desde el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (heredada del GGUF base; no se especifica en la informacion proporcionada) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por peticion (preset de Loom) |
| Tipos de cuantizacion | Q8_0 (unica incluida en el paquete) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (empaquetado como programas `.loom` y `model.json`) |
| Modelo base | AtomicChat/Inkling-2-Mini-Uncensored-GGUF |
| Tokens maximos de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| API | OpenAI-style `/v1/chat/completions` en `127.0.0.1:8080` |
| Hardware objetivo | AMD Strix Halo (ROCm / hrx-system) |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo base: no se indica si es un transformer denso, un MoE o un modelo hibrido, ni el numero de parametros, capas o cabezas de atencion. Tampoco se documentan los datos de entrenamiento, el numero de tokens, la composicion del dataset ni si hubo fases de RLHF o DPO. El sufijo "Uncensored" del nombre del checkpoint base sugiere un ajuste orientado a eliminar rechazos, pero no se aporta ninguna descripcion del procedimiento.

Lo que si se detalla es la capa de despliegue. El paquete se genera con loom-port (commit `85a695125d`), compilado contra ROCm/hrx-system (`cffb8e5e85`) con backports de runtime propios, y sin intervencion de un LLM en el bucle de generacion. El GGUF se sirve sin modificar. En las pruebas comparativas no se emplea decodificacion especulativa: el GGUF no incluye cabeza MTP y no hay drafter publicado para este modelo exacto. El preset de Loom usa `--pool_backing=fixed`, que reserva el pool de memoria por adelantado en lugar de crecer de forma elastica, y `completion_spin_ns=4294967295`, que activa espera activa de las finalizaciones de GPU consumiendo CPU mientras hay trabajo en vuelo.

## Capacidades

- Generacion de texto conversacional a traves de una API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de 40.960 tokens por peticion, con un maximo de 4.096 tokens generados por respuesta.
- Concurrencia limitada a 1 peticion simultanea en el preset publicado.
- Tool calling / function calling: no determinado en la informacion disponible.
- Modo de razonamiento o thinking: no aplicable segun la tabla de caracteristicas del paquete; el esfuerzo de razonamiento figura como no determinado.
- Decodificacion especulativa: no aplicable (sin cabeza MTP ni drafter).
- Entrada de imagen: no soportada por Loom, aunque el modelo upstream si la tiene segun la model card.
- Entrada o salida de audio: no aplicable.
- Capacidades multilingues: no disponibles.
- Muestreo: no determinado.

## Casos de uso

- **Servicio local de chat en GPU AMD Strix Halo**: desplegar el paquete con `loom-serve` o Lemonade para exponer un endpoint compatible con OpenAI en `127.0.0.1:8080` y consumirlo desde aplicaciones cliente existentes sin adaptar el codigo, aprovechando que el preset ya fija contexto y maximo de salida.
- **Evaluacion comparativa de runtimes en ROCm**: usar el paquete como banco de pruebas reproducible frente a llama.cpp ROCm con el mismo GGUF y las mismas peticiones, ya que el autor publica metodologia, argumentos del servidor (`-ngl 99 -cram 0 -c 65536 -np 1`) y resultados por contexto.
- **Prototipado de asistentes conversacionales de contexto largo**: con 40.960 tokens de ventana se pueden mantener conversaciones multi-turno o adjuntar documentos extensos en un unico prompt, siempre que se acepte el limite de 4.096 tokens de respuesta.
- **Procesamiento de documentos de hasta 32k tokens en local**: la tabla de prefill muestra 59,6 tok/s con documentos de 32k y 115,4 tok/s con 16k, suficiente para resumen o extraccion por lotes en entornos de un solo usuario.
- **Integracion en pipelines de investigacion sobre modelos sin censura**: el checkpoint base esta orientado a reducir rechazos, por lo que encaja en estudios sobre comportamiento de modelos y evaluaciones de seguridad controladas, con la advertencia de que las tasas de alucinacion no estan documentadas.
- **Desarrollo y validacion de kernels y tooling de Loom**: el paquete sirve como caso de prueba real para quienes compilan `loom-serve` desde el commit de loom-port y quieren verificar la ruta de ejecucion antes de que exista una release estable.
- **Despliegue en estaciones de trabajo con memoria unificada**: al ser un paquete Q8_0 pensado para Strix Halo, permite ejecutar el modelo sin GPU discreta, a costa de un throughput de decodificacion cercano a 20-30 tok/s en un solo flujo.

## Benchmarks y rendimiento

El autor publica mediciones del runtime Loom frente a llama.cpp ROCm `llamacpp-rocm/b1412` con el mismo GGUF, el mismo runner AMD DevLab Dispatch Strix Halo a 85 W y las mismas peticiones. Valores medianos de 3 sesiones.

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decodificacion tok/s, prompt corto | 29,9 | -3 % |
| Decodificacion tok/s, contexto 2k | 27,1 | +0 % |
| Decodificacion tok/s, contexto 32k | 19,1 | +3 % |
| Prefill tok/s, documento 1k | 312,1 | -51 % |
| Prefill tok/s, documento 2k | 266,0 | -61 % |
| Prefill tok/s, documento 8k | 188,1 | -73 % |
| Prefill tok/s, documento 16k | 115,4 | -82 % |
| Prefill tok/s, documento 32k | 59,6 | -89 % |
| 4 streams, decodificacion agregada | no medido | no medido |
| Decodificacion especulativa, tokens aceptados | no aplicable | no aplicable |

Notas de metodologia relevantes: un margen dentro de +-3 % se considera empate por ruido del mismo runner; Loom se mide en el cliente y llama.cpp en su servidor; no se hizo barrido de ajuste en ninguno de los dos motores; la decodificacion de 2k es la mediana de 4 muestras y el resto de una sola muestra; los runners varian entre sesiones. El techo roofline no se calculo. Las mediciones se tomaron el 2026-12-19 en un runner AMD Strix Halo (DevLab Dispatch X2-LA03-S03-D04) con Linux.

No se han publicado resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

En cuanto a correccion, la model card lista cuatro puertas de verificacion (`kernel_tests`, `golden`, `compare`, `kl`) y las cuatro figuran como "no evidence" en el fragmento disponible. Es decir, no hay evidencia publicada de que los kernels generados coincidan con las implementaciones de referencia ni de que la salida greedy coincida token a token con llama.cpp.

## Requisitos de hardware

- **VRAM estimada**: no disponible de forma explicita. El paquete es Q8_0 y el contexto maximo es de 40.960 tokens, por lo que la memoria necesaria depende del tamano del modelo base (no publicado) mas la cache KV; el preset usa `--pool_backing=fixed`, que reserva el pool completo al arrancar.
- **GPU objetivo**: AMD Strix Halo (APU con memoria unificada), validada en runners AMD DevLab Dispatch con limite de potencia de 85 W.
- **GPU consumer**: no hay datos para GPUs NVIDIA consumer (RTX 4090, etc.); el paquete esta construido contra ROCm/hrx-system y no se documenta soporte para otras plataformas.
- **Opciones de despliegue**: `loom-serve` (instalado con `pipx install "hrx-loom[hf]==0.3.0"`, o compilado desde el commit `85a695125d` de loom-port con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`) y Lemonade mediante `lemonade pull loom-draft/AtomicChat-Inkling-2-Mini-Uncensored-loom`. Las releases publicadas de hrx-loom 0.3.0 y Lemonade no pueden servir este paquete todavia.
- **Latencia y throughput**: decodificacion de 19,1 a 29,9 tok/s en un flujo segun contexto; prefill de 59,6 a 312,1 tok/s segun longitud del documento; sin datos de latencia de extremo a extremo ni de throughput con 4 streams.
- **Concurrencia**: 1 peticion simultanea en el preset publicado.

## Comparativa con modelos similares

La informacion disponible no permite comparar el modelo en terminos de calidad o arquitectura, porque no se publican parametros, contexto del modelo base ni resultados de benchmarks de capacidad. La unica comparacion documentada es de runtime, no de modelo:

| Aspecto | Este paquete (Loom) | llama.cpp ROCm b1412 | Lemonade / hrx-loom 0.3.0 |
|---|---|---|---|
| Modelo servido | Mismo GGUF Q8_0 | Mismo GGUF Q8_0 | No puede servir el paquete |
| Decodificacion (prompt corto) | 29,9 tok/s | referencia (+3 % sobre Loom) | no disponible |
| Prefill 32k | 59,6 tok/s | referencia (-89 % para Loom) | no disponible |
| Contexto por peticion | 40.960 tokens | 65.536 configurado (`-c 65536`) | no disponible |
| Concurrencia | 1 | `-np 1` | no disponible |
| Decodificacion especulativa | no aplicable | no aplicable | no disponible |
| Licencia | MIT | MIT | MIT |

Como alternativas de modelo de la misma categoria (modelos pequenos sin censura en GGUF) no se dispone de datos en la informacion proporcionada: no disponible.

## Limitaciones y advertencias

- **Estado de borrador**: el paquete depende de un commit concreto de loom-port (`85a695125d`) y de backports de runtime; las versiones publicadas de hrx-loom 0.3.0 y Lemonade no lo sirven, por lo que en produccion obliga a compilar `loom-serve` desde fuente.
- **Sin evidencia de correccion**: las cuatro puertas de la model card (`kernel_tests`, `golden`, `compare`, `kl`) figuran como "no evidence". No hay garantia publicada de equivalencia numerica con llama.cpp ni con la implementacion de referencia en f32.
- **Rendimiento de prefill muy inferior**: entre un 51 % y un 89 % por debajo del mejor llama.cpp segun la longitud del documento, lo que penaliza cargas con prompts largos o procesamiento de documentos.
- **Concurrencia de 1 peticion**: no apto para servir a varios usuarios simultaneos sin cambiar el preset o el motor.
- **Sin decodificacion especulativa**: el GGUF carece de cabeza MTP y no hay drafter publicado, por lo que no se puede acelerar la decodificacion con ese mecanismo.
- **Sin soporte de imagen en Loom**: el modelo upstream tiene capacidad de vision, pero Loom no la soporta; no se puede usar como modelo multimodal en este paquete.
- **Modelo "Uncensored"**: el checkpoint base esta ajustado para reducir rechazos, lo que incrementa el riesgo de generar contenido inapropiado o inseguro; no se documentan evaluaciones de seguridad ni tasas de alucinacion.
- **Idiomas no documentados**: no se especifica que idiomas soporta el modelo, por lo que no se debe asumir calidad multilingue.
- **Licencia MIT**: permisiva para uso comercial, pero se aplica al paquete de despliegue; no se detallan condiciones adicionales del checkpoint base mas alla de la etiqueta MIT del repositorio.
- **Metadatos incompletos**: el pipeline figura como no disponible, los idiomas como no disponibles y el tamano del repositorio es de 0,0 GB, lo que indica que los pesos se resuelven en tiempo de ejecucion con `loom-fetch` y no estan incluidos.
- **Dependencia de hardware concreto**: las mediciones se limitan a AMD Strix Halo a 85 W en runners DevLab; no hay datos de rendimiento en otras GPUs ni en CPU.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/AtomicChat-Inkling-2-Mini-Uncensored-loom
- Modelo base en Hugging Face: https://huggingface.co/AtomicChat/Inkling-2-Mini-Uncensored-GGUF
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Runtime ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecucion de referencia DevLab Dispatch: https://github.com/loom-fun/loom-port/actions/runs/50515333415
- `info.json` con throughput bruto y fuentes de medicion: https://huggingface.co/loom-draft/AtomicChat-Inkling-2-Mini-Uncensored-loom/blob/main/info.json
