# changh95/Raon-1-mini-p150

## Resumen

Raon-1-mini-p150 es un paquete de despliegue de terceros que empaqueta el modelo Raon-1-mini de KRAFTON AI para ejecutarlo en una unica tarjeta Tenstorrent Blackhole p150. El modelo base es un transformer hibrido Mixture-of-Experts de 28.800 millones de parametros totales con 4.300 millones activos por token, entrenado desde cero por KRAFTON con foco en coreano, multilingue, razonamiento y tool calling agentico. Su contexto nativo es de 262.144 tokens.

La relevancia de este paquete reside en que demuestra inferencia bare-metal sobre hardware no-GPU: un binario C++20 con firmware RISC-V embebido para las tiles Tensix del Blackhole, sin Python, PyTorch, tt-metal ni Docker en tiempo de ejecucion. Incluye decodificacion especulativa opcional con DFlash2, decodificacion restringida por gramatica JSON Schema 2020-12 y cache de prefijos en dispositivo, lo que lo convierte en una alternativa interesante para despliegues locales y offline fuera del ecosistema CUDA.

Es importante senalar que se trata de un port no oficial, sin afiliacion ni respaldo de KRAFTON, y que los pesos no se redistribuyen en este repositorio: se descargan del repositorio original en el primer arranque.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido MoE: 18 capas Raon Delta Attention (RDA, atencion lineal) + 7 capas NoPE Gated Multi-head Latent Attention (MLA), con residual Raon-mHC de 4 streams |
| Parametros totales | 28.800 millones (28.8B) |
| Parametros activos | 4.300 millones (4.3B) por token |
| Longitud de contexto | 262.144 tokens (nativo) |
| Tipos de cuantizacion | Perfiles de pesos en dispositivo: `default` (27,91 GiB) y `fast` (15,96 GiB); no se detalla el esquema numerico exacto |
| Idiomas soportados | Coreano y multilingue (lista de idiomas no disponible) |
| Licencia | Apache-2.0 |
| Formato de pesos | Checkpoint original de 30,5 GiB descargado de KRAFTON/Raon-1-mini; imagenes de pesos para dispositivo convertidas localmente en CPU |

Detalles adicionales de la arquitectura declarados en la model card: capa 0 con MLP denso SiTU-GLU de 12.032 unidades; capas 1-24 con MoE de 128 expertos, top-6 con activacion sigmoide y 1 experto compartido de 1.088 unidades; 5 capas de vectores de steering para seis niveles de `reasoning_effort` por peticion.

## Arquitectura y entrenamiento

El modelo base combina atencion lineal (RDA) en la mayoria de capas con atencion MLA sin codificacion posicional (NoPE) en 7 capas, sobre un residual de hyper-conexiones con restriccion de variedad (Raon-mHC) de 4 streams. Esta mezcla busca mantener el coste de atencion acotado en contextos muy largos (262.144 tokens) sin renunciar a la calidad de recuperacion de las capas MLA. El bloque MoE utiliza enrutamiento top-6 sobre 128 expertos con funcion sigmoide mas un experto compartido, lo que explica la relacion de 28,8B parametros totales frente a 4,3B activos.

El paquete p150 no entrena ni modifica pesos: descarga el checkpoint original de KRAFTON en el commit `cbb5887d` y convierte localmente las imagenes de pesos para el dispositivo (proceso determinista, sin calibracion, de unos 4-5 minutos, reanudable). La model card remite al repositorio original para detalles de entrenamiento y benchmarks base; en la informacion disponible no se especifican el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO.

Innovaciones tecnicas del paquete de despliegue: cache KV MLA absorbido en BF16 exacto (1,97 GiB a 256K), Prefill Engine v2, cache de prefijos en dispositivo (31-64 slots de snapshot RDA) y en host (hasta 6 GiB), decodificacion especulativa DFlash2 opcional en dispositivo y decodificacion con gramatica JSON Schema 2020-12.

## Capacidades

- Generacion de texto y chat multilingue, con especial enfasis en coreano.
- Razonamiento con control dinamico de esfuerzo mediante `reasoning_effort` (seis niveles por peticion, implementados con vectores de steering).
- Tool calling y function calling para flujos agenticos.
- Razonamiento multi-paso y uso en agentes.
- Generacion estructurada con restriccion de gramatica JSON Schema 2020-12.
- Analisis de documentos largos hasta 262.144 tokens.
- Decodificacion especulativa opcional con el modelo DFlash2 de KRAFTON (hasta 132,4 tok/s en codigo Python segun la model card).
- Compatibilidad con clientes OpenAI y Anthropic mediante API HTTP local.

## Casos de uso

- Atencion al cliente en coreano y multilingue: el modelo puede gestionar conversaciones multi-turno con contexto largo gracias a sus 262.144 tokens nativos y a la cache de prefijos en dispositivo, que evita recalcular el historial en cada turno.
- Asistentes agenticos con tool calling: su soporte de function calling y razonamiento multi-paso permite integrarlo en bucles de agente que consultan APIs externas, con el nivel de `reasoning_effort` ajustable segun la complejidad de la tarea.
- Generacion de codigo asistida: la decodificacion especulativa DFlash2 acelera la generacion de codigo Python hasta 132,4 tok/s, adecuada para autocompletado interactivo en entornos locales.
- Salidas estructuradas para pipelines de datos: la decodificacion restringida por JSON Schema 2020-12 garantiza respuestas validas contra un esquema, util para extraccion de informacion y alimentacion de sistemas downstream.
- Analisis de documentos extensos offline: con 262.144 tokens de contexto y despliegue bare-metal sin dependencias cloud, encaja en escenarios con requisitos de confidencialidad o conectividad limitada.
- Prototipado e investigacion en hardware no-GPU: permite evaluar modelos MoE grandes sobre una tarjeta Tenstorrent Blackhole p150, util para equipos que exploran alternativas a CUDA.
- Servidores compatibles con OpenAI/Anthropic en local: cualquier cliente existente puede apuntar a `http://127.0.0.1:20000` sin cambios de codigo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a la del modelo original (KRAFTON/Raon-1-mini) para los benchmarks base.

Datos de rendimiento del paquete de despliegue declarados por el autor:

| Metrica | Valor |
|---|---|
| Prefill (HTTP en frio, 8K) | 1.921-2.074 tok/s |
| Decodificacion con DFlash2 (codigo Python) | hasta 132,4 tok/s |
| Tiempo de arranque en frio (`fast`, 15,96 GiB) | ~32 s |
| Tiempo de arranque en frio (`default`, 27,91 GiB) | ~57 s |
| Tiempo de arranque con cache de pagina caliente | ~11 s |
| Conversion inicial de pesos | ~4-5 min |

## Requisitos de hardware

- Hardware obligatorio: una tarjeta Tenstorrent Blackhole p150 con las 120 tiles Tensix utilizables y el driver tt-kmd 2.10 o superior.
- Memoria del dispositivo: imagenes de pesos de 27,91 GiB (`default`) o 15,96 GiB (`fast`) transmitidas a GDDR6; cache KV MLA de 1,97 GiB a 256K.
- Memoria host: 16 GB minimo, 32 GB recomendado; paginas huge de 1 GiB (al menos una libre) para el buffer DMA.
- Disco: unos 59 GiB para el perfil `default` (47 GiB para `fast`), incluyendo el checkpoint de 30,5 GiB y las imagenes convertidas; 1,26 GiB adicionales si se activa `--dflash`.
- CPU y sistema: Linux x86-64 con AVX2 y glibc 2.35 o superior (Ubuntu 22.04 o posterior).
- No es compatible con GPU consumer (RTX 4090, etc.) ni con CUDA: el binario es especifico para Blackhole.
- Despliegue: `tt-model pull/serve/check/stop` de tt-model-manager v6, o bash con `install.sh` y `run.sh`; servidor HTTP en el puerto 20000 con API compatible OpenAI/Anthropic.

## Comparativa con modelos similares

No se dispone de datos suficientes en la informacion proporcionada para comparar con modelos de la misma categoria (MoE de ~28B con contexto de 256K) en parametros, contexto, rendimiento y licencia. El unico comparable directo identificable es el propio modelo base KRAFTON/Raon-1-mini, del que este paquete es una cuantizacion/port para hardware Tenstorrent con pesos sin modificar.

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| KRAFTON/Raon-1-mini | 28,8B totales / 4,3B activos | 262.144 | Apache-2.0 (segun este paquete) | Modelo base original, ejecucion en GPU |
| changh95/Raon-1-mini-p150 | 28,8B totales / 4,3B activos | 262.144 | Apache-2.0 | Port no oficial para Tenstorrent Blackhole p150 |

## Limitaciones y advertencias

- Port de terceros no afiliado ni respaldado por KRAFTON; la calidad y el soporte dependen del autor del paquete.
- Requiere hardware muy especifico (Tenstorrent Blackhole p150); no es ejecutable en GPU ni en CPU.
- Los pesos no se incluyen en el repositorio (tamano de repo 0,0 GB): la primera ejecucion descarga 30,5 GiB y convierte localmente, con un consumo de disco de hasta ~59 GiB.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia publica de validacion por terceros.
- La lista de idiomas soportados no esta disponible; el foco declarado es coreano y multilingue, sin detalle de cobertura.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se han publicado evaluaciones de fiabilidad en la informacion disponible.
- El esquema exacto de cuantizacion de los perfiles `default` y `fast` no se detalla, por lo que no se puede evaluar la perdida de precision frente al modelo base.
- La decodificacion especulativa DFlash2 requiere un modelo adicional (1,26 GiB) y es opcional.
- La licencia Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base original y de los componentes de firmware incluidos.

## Enlaces

- Repositorio del paquete: https://huggingface.co/changh95/Raon-1-mini-p150
- Modelo base: https://huggingface.co/KRAFTON/Raon-1-mini
- Modelo de decodificacion especulativa: https://huggingface.co/KRAFTON/Raon-1-mini-dflash2
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- Guia de operador: SERVING.md (incluida en el repositorio del paquete)
- Codigo fuente incluido: `extra_code/tt_lab_raon/` (dentro del repositorio del paquete)
