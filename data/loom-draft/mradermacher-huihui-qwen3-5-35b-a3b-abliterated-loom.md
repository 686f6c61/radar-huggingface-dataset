# loom-draft/mradermacher-Huihui-Qwen3.5-35B-A3B-abliterated-loom

## Resumen

`loom-draft/mradermacher-Huihui-Qwen3.5-35B-A3B-abliterated-loom` es un paquete de inferencia distribuido en formato Loom (`.loom` y `model.json`), generado por la herramienta `loom-port` a partir del checkpoint GGUF `Huihui-Qwen3.5-35B-A3B-abliterated.Q4_K_M.gguf` de `mradermacher/Huihui-Qwen3.5-35B-A3B-abliterated-GGUF`. Se trata, por tanto, de un artefacto de despliegue y no de un entrenamiento nuevo: los pesos son exactamente los del GGUF original, empaquetados para el runtime hrx-loom sobre ROCm, con etiquetas especificas para Strix Halo (gfx1151).

El modelo subyacente es Qwen3.5-35B-A3B, un modelo de arquitectura Mixture of Experts con 35 mil millones de parametros totales y aproximadamente 3 mil millones activos por token, en una variante «abliterated» (eliminacion de direcciones de rechazo en pesos) preparada por Huihui-ai y cuantizada en Q4_K_M por mradermacher. El paquete lo publica `loom-draft` en el marco del ecosistema Loom (ROCm/hrx-system) y esta orientado a ejecutar el modelo localmente en hardware AMD.

Su relevancia es operativa mas que algoritmica: demuestra como se distribuyen checkpoints GGUF existentes a traves de Loom como programas de kernels generados, con verificacion sha256, una API compatible con OpenAI y una tarjeta de rendimiento y correccion. En la fecha de publicacion (25 de diciembre de 2026) el repositorio tiene 0 descargas, 0 likes y un tamano de 0,0 GB, y la propia model card califica el runtime como borrador: las mediciones y las pruebas de correccion aun no se han vuelto a realizar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) heredada del checkpoint Qwen3.5-35B-A3B; el paquete Loom contiene programas de kernels generados, no una arquitectura propia |
| Parametros totales | 35B (segun el identificador del modelo base) |
| Parametros activos | A3B, aproximadamente 3B activos por token (segun el identificador del modelo base) |
| Longitud de contexto | 40.960 tokens por peticion (limite del preset Loom) |
| Tipos de cuantizacion | Q4_K_M (unico incluido en el paquete; procede del GGUF de origen) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | Programa Loom (`program/*.loom` y `weights.loom`) mas `model.json`; derivado de GGUF |

Capacidades declaradas en la tarjeta del paquete:

| Capacidad | Estado | Detalle |
|---|---|---|
| API compatible OpenAI (`/v1/chat/completions`) | Si | Ruta estandar de chat completions |
| Tool calling | No determinado | Sin declarar |
| Razonamiento / modo think | No determinado | Sin declarar |
| Esfuerzo de razonamiento | No aplica | — |
| Decodificacion especulativa | No aplica | — |
| Entrada de imagen | No | El modelo de origen la tiene; Loom no la soporta |
| Entrada y salida de audio | No aplica | — |
| Muestreo | No determinado | Sin declarar |
| Contexto por peticion | Si | 40.960 tokens |
| Concurrencia | Si | 1 peticion concurrente |
| Tokens maximos de salida | Si | 4.096 (`max_tokens` del preset) |

## Arquitectura y entrenamiento

El modelo de origen es un Mixture of Experts con 35B de parametros totales y unos 3B activos por token, lo que reduce el coste computacional por token frente a un modelo denso de tamano comparable. La variante «abliterated» de Huihui-ai modifica los pesos para suprimir las direcciones de activacion asociadas al rechazo, de modo que el modelo responde sin las negativas habituales del checkpoint original; el GGUF distribuido por mradermacher aplica la cuantizacion Q4_K_M sobre ese resultado.

En lo que respecta a este repositorio concreto, no hay entrenamiento adicional: `loom-port` (commit `85a695125d`, compilado contra ROCm/hrx-system `cffb8e5e85`) genera los programas `.loom` y el `model.json` a partir del checkpoint, sin intervencion de un LLM en el bucle. No se dispone de datos sobre volumen de tokens de preentrenamiento, composicion del dataset, ni si hubo RLHF, DPO u otras etapas de alineacion en el modelo base; esa informacion no aparece en la model card proporcionada. Tampoco hay innovaciones tecnicas documentadas del lado de Loom mas alla de la generacion automatica de kernels, el dragon de decodificacion especulativa (declarado no aplicable en este paquete) y un mecanismo de espera activa por finalizacion de GPU (`completion_spin_ns=4294967295`) y un pool de memoria de asignacion fija (`--pool_backing=fixed`).

## Capacidades

- Generacion de texto conversacional a traves de la ruta `/v1/chat/completions` con esquema estilo OpenAI.
- Inferencia de chat multi-turno, limitada a 40.960 tokens por peticion y 4.096 tokens de salida.
- Capacidad de vision heredada del modelo base: la tarjeta indica que el modelo de origen tiene entrada de imagen, pero Loom no la soporta.
- Razonamiento y tool calling: presentes en el modelo base previsiblemente, pero marcados como «no determinado» en la tarjeta del paquete, por lo que no hay evidencia documentada en este runtime.
- Idiomas: no disponible (no se especifican en la informacion proporcionada).
- Muestreo: no determinado; las puertas de `sampling` no muestran ejecucion registrada.

## Casos de uso

- Prototipado y evaluacion de modelos abiertos de 35B en estaciones AMD: el paquete permite servir el GGUF Q4_K_M desde `loom-serve` o Leafonade con una unica descarga verificada por sha256, lo que simplifica la puesta en marcha frente a compilar llama.cpp con ROCm.
- Asistentes de chat local en GPU integrada AMD con 1 peticion concurrente: el preset admite conversaciones de hasta 40.960 tokens y respuestas de hasta 4.096, adecuado para flujos de un solo usuario en escritorio.
- Investigacion sobre alineacion y comportamiento seguro: la variante abliterated permite estudiar empíricamente las diferencias de rechazo y sesgo respecto al checkpoint Qwen3.5 original en condiciones controladas.
- Entornos de desarrollo con interfaz compatible con OpenAI: cualquier cliente que apunte a `http://127.0.0.1:8080/v1/chat/completions` funciona sin adaptaciones especificas, lo que facilita integrar el modelo en herramientas ya existentes.
- Evaluacion de herramientas de inferencia: el paquete se disena como banco de pruebas para `loom-port`, con puertas de correccion (`golden`, `compare`, `kl`, `consistency`, `sampling`, `logits`, `decision`) comparadas token a token contra una referencia de llama.cpp sobre el mismo GGUF.
- Pruebas de portado y reproducibilidad de kernels: util para ingenieros que validan la paridad numerica entre los kernels generados y las implementaciones de referencia en hardware Strix Halo (gfx1151).
- Escenarios sin restricciones de contenido en chat, teniendo en cuenta los riesgos de uso apropiado indicados abajo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La tarjeta indica explicitamente que las mediciones de rendimiento para Strix Halo (gfx1151) aun no se han vuelto a realizar, y no hay cifras de MMLU, HumanEval, GSM8K ni de otra prueba en la documentacion proporcionada.

Ademas, las puertas de correccion recogidas en la tarjeta se encuentran sin ejecucion registrada: `kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits` y `decision`.

## Requisitos de hardware

- VRAM estimada: el checkpoint Q4_K_M de un modelo de 35B ocupa del orden de 20 GB en pesos; la model card no publica una medicion propia y el tamano del repositorio figura como 0,0 GB.
- GPU objetivo: AMD Ryzen AI Max+ 395 «Strix Halo» (gfx1151), segun las etiquetas y los comandos de la tarjeta. El runtime utilizado es ROCm/hrx-system con `--device=amdgpu://`.
- Otras GPU: no se documentan requisitos ni compatibilidad con NVIDIA, A100 o H100 en la informacion proporcionada.
- Cabe en GPU de consumo: no disponible (no hay datos publicados; el paquete solo esta documentado para Strix Halo).
- Despliegue: `loom-serve` (instalado con `pipx install "hrx-loom[hf]==0.3.0"`), `loom-fetch` para descargar el paquete y Lemonade (`lemonade pull loom-draft/...`). La version publicada de hrx-loom 0.3.0 y Lemonade no pueden servir programas de este borrador: la tarjeta indica que hasta que una version incluya ese commit hay que compilar `loom-serve` desde el commit `85a695125d` de `loom-port` con Bazel.
- Latencia y throughput: no disponible. Las mediciones de rendimiento no se han recogido para el modelo; las pruebas de la tarjeta se llevaron a cabo con `completion_spin_ns=4294967295` (espera activa en CPU mientras hay trabajo de GPU en vuelo) y `--pool_backing=fixed` (pool de memoria reservado por adelantado).
- Restricciones de concurrencia y contexto: 1 peticion concurrente, 40.960 tokens de contexto, 4.096 tokens maximos de salida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este paquete (`mradermacher-Huihui-Qwen3.5-35B-A3B-abliterated-loom`) | 35B totales, ~3B activos | 40.960 tokens (preset Loom) | Sin mediciones registradas | MIT | Publicado en Hugging Face, 0 descargas, requiere runtime borrador |
| `mradermacher/Huihui-Qwen3.5-35B-A3B-abliterated-GGUF` | 35B totales, ~3B activos | No disponible en la informacion | No disponible | MIT (heredada) | GGUF estandar, ejecutable en llama.cpp |
| Qwen3.5-35B-A3B sin abliterar | 35B totales, ~3B activos | No disponible en la informacion | No disponible | No disponible en la informacion | No disponible en la informacion |
| Otras variantes de 35B MoE del catalogo | No disponible | No disponible | No disponible | No disponible | No disponible |

La busqueda web realizada devuelve resultados sobre la herramienta de grabacion de pantalla Loom, sin relacion con el runtime de inferencia que documenta este paquete. No hay datos comparativos adicionales.

## Limitaciones y advertencias

- Alucinacion: el modelo es un LM de 35B cuantizado en Q4_K_M; la cuantizacion puede degradar la fidelidad frente al modelo en precision completa. La tarjeta admite divergencias frente a la referencia de llama.cpp en casos muy cercanos, que se registran como notas y no como fallos.
- Variante abliterated: los pesos modificados eliminan direcciones de rechazo, lo que aumenta el riesgo de generar contenido que el modelo original evitaria. Antes de usar en produccion, revisar las politicas de contenido aplicables y considerar guardarrailes externos.
- Licencia: MIT. Se interpreta como permisiva para uso comercial, pero proviene de la cadena de derivados y se recomienda verificar la licencia del checkpoint Qwen subyacente antes de distribuir.
- Runtime en estado de borrador: la tarjeta advierte que los programas no pueden ejecutarse en hrx-loom 0.3.0 publicado ni en Lemonade, y que hay que compilar `loom-serve` desde un commit concreto de `loom-port`. El pull via Lemonade (`lemonade pull ...`) solo funcionara una vez que una version incluya ese commit.
- Sin evidencia de correccion: ninguna de las puertas de correccion ni de rendimiento tiene ejecucion registrada; «a gate without a recorded run shows no evidence». No se recomienda servir en produccion sin ejecutar `loom-benchmark` y las pruebas de `gates.sh`.
- Contexto efectivo limitado: 40.960 tokens en el preset Loom, inferior a ventanas extendidas de otros modelos de la misma familia; el numero de tokens de salida esta limitado a 4.096.
- Concurrencia: una unica peticion concurrente, lo que descarta escenarios de servidor multiusuario sin colas o instancias adicionales.
- Vision: el modelo de origen admite entrada de imagen, pero Loom no lo soporta; la puerta `vision` no tiene evidencias.
- Funciones no determinadas: tool calling, modo think y muestreo no estan confirmados en este paquete; cualquier flujo de agentes o tool calling debe validarse empiricamente antes de depender de el.
- Idiomas: la informacion disponible no especifica la cobertura idiomatica.
- Repositorio vacio y sin uso: 0 descargas, 0 likes, 0,0 GB de tamano en la fecha de la ficha; se trata de un borrador sin validacion comunitaria.
