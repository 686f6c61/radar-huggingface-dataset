# Kai9987kai/SONAPSE-AXIOM-Motion

## Resumen

SONAPSE-AXIOM-Motion es un paquete de investigacion en CPU publicado por Kai William Piper (kai9987kai) dentro de la familia SONAPSE-AXIOM. No es un modelo de lenguaje generativo al uso: se trata de un conjunto de pequenos modelos especialistas de estado finito ("finite-state") que convierten caracteristicas de voz y digitos manuscritos en una orden de cuatro paradas, junto con planificadores que intentan completar esa orden sobre una rejilla con una barrera movil. El simulador mide si el agente regresa y si entrega el pedido solicitado.

La relevancia es experimental: el release demuestra inferencia nativa en CPU con pesos de apenas unos kilobytes por especialista (por ejemplo, `model.axf` de 4.976 bytes y `rank.exg` de 20 bytes para los modelos de compuerta 0-3 y 6-9), formatos propietarios y runtimes propios en C99, sin dependencia de Transformers. El repositorio ocupa 0,1 GB e incluye 15 paquetes especialistas, ocho runtimes, visores offline y una instantanea completa de investigacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelos especialistas de estado finito (finite-state), multimodal; no se especifica arquitectura transformer |
| Parametros totales | No disponible (pesos de inferencia de 1.353 a 4.996 bytes por especialista) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Cuantizado (tag `quantized`); formatos propietarios `.axf` y `.exg` |
| Idiomas soportados | No disponible |
| Licencia | `cc-by-4-0-models-and-mit-code` (modelos CC-BY-4.0, codigo MIT) |
| Formato de pesos | Propietario: `model.axf`, `rank.exg`; no compatible con carga automatica de Transformers |

## Arquitectura y entrenamiento

El release describe especialistas EXG1 de estado finito que reciben dos observaciones de voz agrupadas en posiciones conocidas y cuatro imagenes de digitos en orden desconocido. Un estado de un byte entre viajes ayuda a resolver ambiguedades. Cada especialista cubre un alfabeto concreto (por ejemplo, 0-3 o 6-9) y requiere mantener juntos el alfabeto, el estado y los ficheros de pesos.

El paquete reutiliza los pesos entrenados de los releases originales pilot, Lab y EXG1, y el autor declara explicitamente que no hay reentrenamiento ni nuevas observaciones de test en esta version. No se documentan en la informacion disponible el numero de tokens, la composicion del dataset ni el uso de RLHF o DPO. Los modelos se distribuyen con runtimes nativos en C99 para x64 y ARM64, comandos de Windows sin firmar y un kit portable en NumPy para Python 3.10 o superior.

## Capacidades

- Reconocimiento de digitos manuscritos (0-3 y 6-9 en los especialistas de compuerta) a partir de imagenes.
- Procesamiento de caracteristicas de voz agrupadas en posiciones conocidas.
- Conversion de esas entradas en una orden de cuatro paradas.
- Planificacion de rutas sobre una rejilla con una barrera movil, mediante ocho planificadores distintos.
- Seguimiento de estado entre viajes con un estado de un byte para desambiguar.
- Inferencia local en CPU con formatos propietarios y comandos nativos.
- Reproduccion de resultados mediante visores offline en HTML y JavaScript.
- Paquetes especialistas adicionales: NANO, GLYPH, PEN, VOICE, SENSORS, COURIER y FACES, cada uno con tareas distintas y no intercambiables.
- No se documentan capacidades de generacion de texto libre, tool calling, agentes generales ni modo de razonamiento.

## Casos de uso

- Investigacion en sistemas de estado finito: permite estudiar como un modelo minimo resuelve una tarea de decision secuencial con estado persistente entre episodios, usando los 40.960 episodios del estudio de despliegue.
- Simulacion de planificacion con obstaculos: los ocho planificadores permiten comparar estrategias de ruta en una rejilla con barrera movil y medir exito de retorno y entrega.
- Reconocimiento multimodal de bajo coste: los especialistas de compuerta combinan voz y digitos manuscritos con pesos de menos de 5 KB, adecuados para entornos con recursos minimos.
- Validacion reproducible de releases: el kit incluye checksums, verificador local e inventario por fichero, util para auditar artefactos de investigacion antes de usarlos.
- Educacion y demostraciones: el visor interactivo `SONAPSE-AXIOM-deliveries.html` permite explorar decisiones registradas, recuentos y comparativas sin conexion.
- Integracion en pipelines nativos: los comandos C99 para x64 y ARM64 permiten ejecutar inferencia en Windows sin Python ni dependencias de terceros.
- Replay de rutas registradas: el visor `route.html` reproduce predicciones y movimiento en JavaScript local para depurar decisiones concretas como el viaje 49, que predice 1021.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor reporta un estudio de despliegue que reprodujo dos modelos de semilla 211 sobre 40.960 misiones bajo dos calendarios; el texto disponible se corta antes de completar la cifra de decisiones correctas sobre 81.920 decisiones, por lo que no se incluye tabla numerica.

## Requisitos de hardware

- VRAM: no aplica; la inferencia es en CPU y los pesos por especialista ocupan entre 1.353 y 4.996 bytes.
- GPU recomendadas: ninguna; el release esta orientado a CPU (`cpu`, `quantized`).
- Cabe en cualquier equipo consumer: el kit CPU completo ocupa 1.785.249 bytes y el ZIP de movimiento para Windows 243.491 bytes.
- Opciones de despliegue: runtimes nativos C99 para x64 y ARM64, kit portable NumPy para Python 3.10+, visores HTML/JavaScript offline. No se usa vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el ejemplo del viaje 49 menciona ticks del simulador (timeout del planificador original en el tick 108, banco empaquetado en 58, espera en 48), no tiempos de reloj.

## Comparativa con modelos similares

No disponible. No se identifican en la informacion proporcionada modelos comparables de la misma categoria (especialistas de estado finito multimodales con formatos propietarios y runtimes C99).

## Limitaciones y advertencias

- Los formatos `.axf` y `.exg` son propietarios: no deben cargarse con un loader automatico de Transformers; hay que usar los comandos suministrados.
- Cada especialista cubre un alfabeto concreto y no es intercambiable con los demas; hay que mantener juntos alfabeto, estado y ficheros.
- El release no incluye reentrenamiento ni nuevas observaciones de test; los resultados provienen de pesos reutilizados de releases anteriores.
- Los comandos de Windows se distribuyen sin firmar.
- La licencia es compuesta (`cc-by-4-0-models-and-mit-code`): los modelos son CC-BY-4.0 y el codigo MIT; conviene revisar el fichero LICENSE antes de uso comercial.
- No hay informacion sobre sesgos, idiomas soportados ni riesgo de alucinacion en el sentido de modelos generativos; el ambito es acotado a las tareas descritas.
- El texto de resultados disponible esta truncado, por lo que las cifras finales del estudio de despliegue deben consultarse en `research/ROUTE_RESULTS.md` del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/Kai9987kai/SONAPSE-AXIOM-Motion
- Kit CPU: https://huggingface.co/Kai9987kai/SONAPSE-AXIOM-Motion/resolve/main/SONAPSE-AXIOM-CPU-kit.zip?download=true
- Release Windows motion: https://huggingface.co/Kai9987kai/SONAPSE-AXIOM-Motion/resolve/main/releases/SONAPSE-AXIOM-motion-windows.zip?download=true
- Portable NumPy: https://huggingface.co/Kai9987kai/SONAPSE-AXIOM-Motion/resolve/main/releases/SONAPSE-AXIOM-gate-numpy.zip?download=true
- Visor interactivo: https://huggingface.co/Kai9987kai/SONAPSE-AXIOM-Motion/resolve/main/viewers/SONAPSE-AXIOM-deliveries.html?download=true
- Instantanea de investigacion: https://huggingface.co/Kai9987kai/SONAPSE-AXIOM-Motion/resolve/main/source/SONAPSE-AXIOM-85dc163f4cb1.zip?download=true
- GitHub: https://github.com/kai9987kai/SONAPSE-AXIOM
- Fuente fijada: https://github.com/kai9987kai/SONAPSE-AXIOM/tree/85dc163f4cb1f24a2747cece0e2d432d653a9e35
- Guia nativa: https://github.com/kai9987kai/SONAPSE-AXIOM/blob/85dc163f4cb1f24a2747cece0e2d432d653a9e35/docs/NATIVE_MOTION.md
- Resultados de ruta: https://github.com/kai9987kai/SONAPSE-AXIOM/blob/85dc163f4cb1f24a2747cece0e2d432d653a9e35/research/ROUTE_RESULTS.md
- Release original: https://huggingface.co/Kai9987kai/SONAPSE-AXIOM/tree/e2b09557583a6a4b92aa03e5ec6293658b9e6b69
- Release Lab: https://huggingface.co/Kai9987kai/SONAPSE-AXIOM-Lab/tree/dde6470cd7c414b8c7ab50fe11a7597e14591a79
- Release EXG1: https://huggingface.co/Kai9987kai/SONAPSE-AXIOM-EXG1/tree/4ee1d951bd3fcbbc0f7e03046b61f18f12f90899
