# chibifire/motion-bricks.cpp

## Resumen

motion-bricks.cpp es un port a C++23 y GGML de NVIDIA MotionBricks, el componente de generacion de movimiento humano del proyecto GR00T-WholeBodyControl de NVIDIA. Lo desarrolla el usuario chibifire y su objetivo es permitir la inferencia del modelo en CPU y en Vulkan sin depender del stack original de Python y CUDA, exponiendo una ABI C estable pensada para su consumo desde PureGo. El repositorio incluye el codigo C++, una cabecera C, un wrapper C++, el binding de Go, una demo Go/Three.js, scripts de conversion y tests de paridad.

No se trata de un modelo de lenguaje, sino de un modelo de animacion esqueletica: implementa de extremo a extremo la ruta de inferencia G1 con batch uno, que abarca la carga estricta de GGUF, la planificacion de raiz y duracion, la prediccion de tokens de pose, la decodificacion VQ, la conversion de features, la alineacion de estilo y la salida de animacion esqueletica. CPU y Vulkan comparten la misma API publica y toman las mismas decisiones de duracion y tokens de pose en la suite de referencia.

Su relevancia actual es de nicho pero concreta: permite ejecutar MotionBricks en entornos sin GPU NVIDIA, integrarlo en aplicaciones Go con CGO desactivado y verificar la paridad numerica frente a la implementacion upstream fijada en una revision concreta. El bundle loader valida la revision upstream, la identidad de los checkpoints, el numero de tensores y parametros y la topologia de articulaciones antes de aceptar un modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de generacion de movimiento esqueletico con prediccion de tokens de pose y decodificacion VQ; port C++23/GGML) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible; el build por defecto descarga el GGUF F32 del modelo G1 |
| Idiomas soportados | no disponible (no es un modelo linguistico) |
| Licencia | codigo fuente Apache 2.0; pesos y distribuciones GGUF y de estilo bajo NVIDIA Open Model License |
| Formato de pesos | GGUF (modelo G1) y assets de estilo `.mbstyle` |

## Arquitectura y entrenamiento

El repositorio no entrena ningun modelo: es una reimplementacion de inferencia. La tuberia implementada cubre la carga de un GGUF estricto, la planificacion de raiz y duracion, la prediccion de tokens de pose, la decodificacion VQ, la conversion de features, la alineacion de estilo y la emision de animacion esqueletica. La ABI C usa exclusivamente escalares de ancho fijo, punteros y handles opacos en heap, y ninguna excepcion de C++ cruza la frontera de la ABI. En tiempo de ejecucion el llamante carga un modelo y uno o varios assets `.mbstyle`, crea un agente, fija movimiento, orientacion y estilo, y llama a `mb_agent_plan` y `mb_agent_advance`.

Los pesos proceden de NVIDIA MotionBricks dentro de NVlabs/GR00T-WholeBodyControl, en la revision `a0732b642c0333077e127a2f56ab0014c196bca4`, y la conversion a GGUF y los primitivos de estilo provienen de LocalAI-io/MotionBricks-G1-GGML, con el commit de Hugging Face `cc2a47603dbc203a4f18f35dd06ed3611833f506` fijado por defecto. El proceso de build descarga y verifica con SHA-256 el GGUF F32 de G1 y los bundles de estilo en `generated/`, y admite compilacion offline con `-DMOTIONBRICKS_DOWNLOAD_MODELS=OFF`. La validacion de integridad del bundle comprueba revision upstream, identidades de checkpoint, recuentos de tensores y parametros y topologia de articulaciones. No se documentan en la informacion disponible datos de entrenamiento, numero de tokens ni uso de RLHF o DPO, ya que corresponden al modelo original de NVIDIA y no a este port.

## Capacidades

- Generacion de movimiento esqueletico para el robot humanoide G1, con planificacion de trayectoria de raiz y duracion.
- Prediccion de tokens de pose y decodificacion VQ para reconstruir poses articulares.
- Alineacion de estilo mediante assets `.mbstyle`, permitiendo modificar el caracter del movimiento sin cambiar el modelo base.
- Control en tiempo de ejecucion de movimiento, orientacion y estilo a traves de la API de agente.
- Inferencia en CPU y en Vulkan con la misma API publica y decisiones identicas en la suite de referencia.
- ABI C estable con escalares de ancho fijo, punteros y handles opacos, consumible desde PureGo con `CGO_ENABLED=0`.
- Validacion estricta de bundles: revision upstream, checkpoints, tensores, parametros y topologia de articulaciones.
- No soporta generacion de texto, codigo, matematicas, vision, tool calling ni razonamiento multi-paso; no es un modelo de lenguaje.
- No se documentan capacidades multilingues ni modos especiales de pensamiento en la informacion disponible.

## Casos de uso

- Control de animacion de un humanoide G1 en simulacion: el agente recibe movimiento, orientacion y estilo, y `mb_agent_plan` junto con `mb_agent_advance` producen la secuencia de poses esqueleticas frame a frame, adecuado porque implementa la ruta de inferencia completa del modelo original.
- Integracion en aplicaciones Go sin CGO: el binding PureGo carga `libmotionbricks` en tiempo de ejecucion y permite compilar con `CGO_ENABLED=0`, util para desplegar en entornos con toolchains restringidos.
- Prototipado de estilos de locomocion: cargando distintos assets `.mbstyle` sobre el mismo modelo G1 se pueden comparar variantes de movimiento sin reentrenar, gracias a la etapa de alineacion de estilo.
- Ejecucion en hardware sin GPU NVIDIA: la ruta Vulkan y la ruta CPU cubren equipos donde el stack CUDA original no esta disponible, manteniendo paridad de decisiones con la referencia.
- Visualizacion web interactiva: la demo Go/Three.js sirve como base para previsualizar animaciones en navegador y validar la salida esqueletica antes de integrarla en un pipeline mayor.
- Verificacion de paridad en CI: los tests de paridad y la comprobacion de identidad de checkpoints y topologia permiten detectar regresiones numericas o bundles corruptos en integracion continua.
- Investigacion sobre ports de modelos de movimiento: el codigo, la documentacion de formatos (`docs/FORMATS.md`) y el diseño (`docs/IMPLEMENTATION.md`) sirven de referencia para portar otros modelos de GR00T a GGML.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente afirma que CPU y Vulkan toman las mismas decisiones de duracion y tokens de pose en la suite de referencia, sin cifras de latencia ni throughput.

## Requisitos de hardware

- VRAM estimada: no disponible; el build por defecto usa el GGUF F32 del modelo G1 y no se publican tamanos ni cuantizaciones alternativas.
- GPU recomendadas: no disponible; la ruta Vulkan es generica y no se enumeran modelos concretos (A100, H100, RTX 4090 u otros).
- Compatibilidad con GPU de consumo: no confirmada en la informacion disponible, aunque la existencia de una ruta Vulkan y una ruta CPU sugiere que no se requiere hardware NVIDIA de datacenter.
- Opciones de despliegue: CLI `motionbricks-cli`, biblioteca `libmotionbricks` cargada dinamicamente, binding PureGo y demo Go/Three.js. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.
- Notas de build: CMake con presets `debug`, tests mediante `ctest`, descarga y verificacion SHA-256 de pesos en `generated/`, y `nix develop` para NixOS.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| motion-bricks.cpp (este repo) | Port C++23/GGML de MotionBricks G1 para CPU y Vulkan | no disponible | no disponible | Codigo Apache 2.0; pesos NVIDIA Open Model License | Hugging Face (chibifire/motion-bricks.cpp) |
| NVIDIA MotionBricks (upstream) | Implementacion original en NVlabs/GR00T-WholeBodyControl | no disponible | no disponible | NVIDIA Open Model License | GitHub NVlabs |
| LocalAI-io/MotionBricks-G1-GGML | Pesos convertidos a GGUF y primitivos de estilo | no disponible | no disponible | NVIDIA Open Model License | Hugging Face |

No se dispone de datos de rendimiento comparables entre estas implementaciones en la informacion proporcionada.

## Limitaciones y advertencias

- Ambito restringido: solo implementa la ruta de inferencia G1 con batch uno; no cubre otros cuerpos, batch mayor que uno ni tareas ajenas a la animacion esqueletica.
- Sin datos publicados de rendimiento: no hay cifras de latencia, throughput ni comparativas numericas frente a la implementacion original.
- Dependencia de una revision upstream fijada: el loader rechaza bundles que no coincidan en revision, checkpoints, recuentos o topologia, lo que exige regenerar el bundle si se actualiza el modelo original.
- Licencia dividida: el codigo es Apache 2.0, pero los pesos y las distribuciones GGUF y de estilo quedan bajo NVIDIA Open Model License, con condiciones propias para uso comercial que deben revisarse antes de produccion.
- Componentes de terceros con licencias propias, incluidos los archivos vendorizados de Three.js en la demo.
- Estado del repositorio: 0 descargas y 0 likes en el momento de la consulta, sin senales de adopcion ni mantenimiento comunitario.
- No es un modelo de lenguaje: no admite prompts en lenguaje natural, tool calling ni razonamiento; cualquier expectativa en ese sentido es un error de categoria.
- Riesgo de alucinacion y sesgos: no aplica en el sentido habitual de modelos de lenguaje, pero la salida de movimiento puede ser fisicamente invalida o inestable y requiere validacion en simulacion antes de usarse en un robot real.
- Sin informacion sobre idiomas, cuantizaciones alternativas ni requisitos minimos de hardware.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/chibifire/motion-bricks.cpp
- Codigo upstream de NVIDIA MotionBricks: https://github.com/NVlabs/GR00T-WholeBodyControl/tree/a0732b642c0333077e127a2f56ab0014c196bca4/motionbricks
- Pesos convertidos y primitivos de estilo: https://huggingface.co/LocalAI-io/MotionBricks-G1-GGML
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Documentacion interna del repositorio (no enlazada en la model card): `docs/DEMO.md`, `docs/FORMATS.md`, `docs/IMPLEMENTATION.md`, `FORK_PROVENANCE.md`, `reference/README.md`
