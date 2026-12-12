# chibifire/interactor-skintokens-viewer

## Resumen

SkinTokens viewer es una aplicacion de escritorio empaquetada y distribuida a traves de Hugging Face que integra el modelo SkinTokens de VAST-AI para realizar auto-rigging de mallas 3D. No se trata de un modelo de lenguaje, sino de un paquete de inferencia completo: incluye un visor basado en Godot, una biblioteca de sandbox RISC-V, los pesos del modelo en formato GGUF y programas invitados que ejecutan el rigging, la lectura de OpenUSD y la animacion. El usuario abre un archivo `.glb`, `.gltf`, `.vrm` o OpenUSD, pulsa la tecla R y obtiene un modelo riggeado en su propia GPU sin conexion a internet.

El paquete lo publica el usuario chibifire (K. S. Ernest Lee, vinculado a V-Sekai-fire) y esta pensado para artistas tecnicos y desarrolladores de pipelines 3D que necesitan rigging automatico local. La relevancia actual radica en que elimina la dependencia de servicios en la nube para una tarea tradicionalmente manual y costosa, y en que empaqueta todo el stack (visor, pesos, programas y licencias) en un unico artefacto reproducible por plataforma.

El repositorio ocupa 69,2 GB e incluye tres paquetes para macOS ARM64, Windows x86-64 y Linux x86-64. El modelo subyacente, SkinTokens, es un modelo de rigging de VAST-AI convertido a GGUF BF16; el paquete no es un modelo de lenguaje y no dispone de contexto, tokenizador ni capacidades de generacion de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de rigging 3D (SkinTokens de VAST-AI) convertido a GGUF; visor Godot con sandbox RISC-V |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | BF16 (pesos GGUF BF16) |
| Idiomas soportados | no disponible (interfaz en ingles) |
| Licencia | other (license_name: skintokens-viewer); componentes con licencias mixtas, ver seccion de limitaciones |
| Formato de pesos | GGUF (BF16) empaquetado dentro de los paquetes de escritorio |

## Arquitectura y entrenamiento

El paquete no expone la arquitectura interna del modelo SkinTokens mas alla de su procedencia (VAST-AI) y de su conversion a GGUF BF16 en el repositorio chibifire/SkinTokens-GGUF-BF16 en el commit `912d4d1`. El autor original del modelo es VAST-AI y el credito del modelo le corresponde. No se detallan en la informacion disponible el numero de parametros, la composicion del dataset de entrenamiento ni si hubo tecnicas de alineacion como RLHF o DPO.

La innovacion tecnica del paquete es el modo de ejecucion: un visor Godot carga un `.pck` que contiene programas invitados en formato ELF para una sandbox RISC-V (godot-sandbox sobre libriscv). Entre esos programas estan `skintokens.elf` (rigging), `usd.elf` (lectura de OpenUSD con oneTBB), `mm.elf` (walk mode), `headfit.elf` (shapes de cierre de ojos) y `motion.elf` (animacion). El paquete incluye 72 clips de walk mode: 51 generados con Kimodo y 21 capturas de movimiento del gem MotionMatching de O3DE. Tambien incluye 18 prompt embeddings para el programa de animacion, generados previamente con un encoder LLM2Vec basado en Meta Llama 3; el encoder no se distribuye.

## Capacidades

- Auto-rigging de mallas 3D en formato `.glb` y OpenUSD (`.usd`, `.usda`, `.usdc`, `.usdz`) con una sola pulsacion (tecla R).
- Conversion interna de OpenUSD a `.glb` en la carpeta de usuario antes del rigging.
- Visualizacion de modelos `.glb`, `.gltf`, `.vrm` y OpenUSD en un visor de escritorio.
- Modo walk (tecla M) con 72 clips de animacion, incluyendo 21 capturas de movimiento.
- Generacion de shapes de cierre de ojos mediante `headfit.elf`.
- Ejecucion completamente local y sin conexion a internet.
- Salida del rig como `<name>.rigged.glb` junto al archivo fuente, o en la carpeta de usuario si la carpeta es de solo lectura.
- No soporta generacion de texto, tool calling, agentes, vision, audio ni razonamiento multi-paso.

## Casos de uso

- Rigging automatico de personajes para pipelines de videojuegos: un artista tecnico abre un `.glb` de un personaje y obtiene el rig en uno o dos minutos en su propia GPU, sin subir el modelo a un servicio externo.
- Preparacion de assets para motores como Godot o Unity: el archivo `<name>.rigged.glb` resultante se importa directamente en el motor, reduciendo el tiempo de setup de esqueletos en produccion.
- Conversion y rigging de assets OpenUSD en estudios con pipelines USD: el paquete convierte el USD a `.glb` en la carpeta de usuario y aplica el rig, lo que permite procesar assets de DCC como Blender o Houdini sin salir del flujo USD.
- Prototipado rapido de personajes en VRM: los modelos `.vrm` se pueden visualizar y riggear para pruebas de avatares antes de invertir en rigging manual.
- Animacion de prueba con walk mode: tras el rigging, el modo walk permite validar el esqueleto con 72 clips de locomocion, incluidos 21 de captura de movimiento, antes de pasar a animacion final.
- Evaluacion offline en entornos con requisitos de confidencialidad: al no requerir internet, el paquete es apto para estudios con assets bajo NDA que no pueden enviarse a servicios cloud.
- Formacion y demostraciones: el visor y el rigging local permiten talleres practicos sin dependencia de infraestructura externa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor documenta pruebas funcionales de equivalencia, no metricas de calidad de rigging:

| Prueba | Plataforma | Resultado |
|---|---|---|
| Tres personajes de prueba riggeados | macOS, Apple M2 Pro (Metal) | Byte-identicos al rig de referencia |
| Rig desde `SkinTokens Viewer.app` frente a `.zip` de macOS | macOS, Apple M2 Pro | Identico al rig del `.zip` |
| Un personaje de prueba riggeado | Windows, NVIDIA RTX 4090 (Vulkan) | Mismas articulaciones que la referencia; pesos de skin con diferencia maxima de 0,000001 |
| Auto-rig y walk mode | Linux | No probado |

El tiempo de rigging documentado es de uno a dos minutos por modelo.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada; los pesos son GGUF BF16 y el paquete completo ocupa 69,2 GB, pero no se detalla el consumo en inferencia.
- GPU probadas por el autor: Apple M2 Pro (Metal) en macOS y NVIDIA RTX 4090 (Vulkan) en Windows.
- Cabe en GPU de consumo: si, segun las pruebas del autor en RTX 4090 y Apple M2 Pro; no se especifican otros modelos.
- Opciones de despliegue: aplicacion de escritorio empaquetada (`.dmg` para macOS ARM64, `.zip` para Windows x86-64, `.tar` para Linux x86-64); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia: uno a dos minutos por rigging segun la model card; throughput no disponible.
- Notas de instalacion: en macOS la app no esta notarizada y requiere `xattr -dr com.apple.quarantine "/Applications/SkinTokens Viewer.app"` antes del primer arranque; en Windows SmartScreen puede bloquear el primer inicio (seleccionar "More info" y "Run anyway").

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| chibifire/interactor-skintokens-viewer | Paquete de auto-rigging de escritorio con SkinTokens | no disponible | no aplica | other (mixta) | Paquetes macOS, Windows, Linux |
| VAST-AI/SkinTokens | Modelo de rigging original | no disponible | no aplica | MIT (segun el paquete) | Hugging Face |
| chibifire/SkinTokens-GGUF-BF16 | Conversion GGUF BF16 del modelo SkinTokens | no disponible | no aplica | MIT (segun el paquete) | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas opciones en la informacion proporcionada.

## Limitaciones y advertencias

- El paquete no es un modelo de lenguaje: no genera texto, no soporta tool calling ni agentes, y no tiene ventana de contexto.
- La licencia del paquete es "other" y los componentes tienen licencias distintas; el programa de rigging `skintokens.elf` es "all rights reserved" y esta licenciado solo a K. S. Ernest (iFire) Lee, por lo que los paquetes en conjunto no tienen una licencia libre y open source definida. El uso comercial requiere revisar `LICENSE.md` y `NOTICE`.
- La app de macOS no esta notarizada y requiere un comando manual de `xattr`; Windows puede mostrar advertencia de SmartScreen.
- Linux no ha sido probado por el autor ni para auto-rig ni para walk mode.
- El rigging tarda entre uno y dos minutos por modelo; no es apto para procesamiento masivo en tiempo real.
- Si la carpeta de origen es de solo lectura, la salida se redirige a la carpeta de usuario, lo que puede complicar la integracion en pipelines automatizados.
- Los 51 clips de walk mode son salida de Kimodo-SOMA-RP-v1.1 bajo NVIDIA Open Model License y no fueron escritos por personas; los pesos de Kimodo no se incluyen.
- Los 18 prompt embeddings de animacion son salida de un encoder LLM2Vec basado en Meta Llama 3, construido bajo Meta Llama 3 Community License; el encoder no se distribuye.
- Riesgo de alucinacion no aplica; el riesgo principal es la calidad del rig en mallas atipicas, no documentada.
- No se documentan sesgos, cobertura de idiomas ni limitaciones de contexto por no tratarse de un modelo linguistico.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/chibifire/interactor-skintokens-viewer
- Pesos GGUF BF16: https://huggingface.co/chibifire/SkinTokens-GGUF-BF16
- Modelo original de VAST-AI: https://huggingface.co/VAST-AI/SkinTokens
- Walk mode (Space): https://huggingface.co/spaces/chibifire/walk-mode
- Visor de movimiento Kimodo: https://huggingface.co/chibifire/interactor-kimodo-motion-viewer
- Repositorio del visor: https://github.com/V-Sekai-fire/entities-model-explorer
- Programa de rigging invitado: https://github.com/V-Sekai-fire/interactor-skintokens-guest
