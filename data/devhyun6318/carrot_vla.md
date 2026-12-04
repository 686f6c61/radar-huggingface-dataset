# devhyun6318/Carrot_VLA

## Resumen

Carrot-VLA es un sistema de vision-language-action (VLA) para control de robots manipuladores, desarrollado por el usuario devhyun6318 y publicado bajo licencia Apache 2.0. No es un unico modelo monolítico, sino una arquitectura en dos piezas: un planificador construido como adaptador LoRA sobre el modelo multimodal allenai/Molmo2-ER, y una politica de accion compuesta por un codificador DINOv2-small y un experto de acciones basado en flow-matching. El sistema traduce una instruccion en lenguaje natural y una imagen de camara en una secuencia de comandos motores ejecutables por un brazo robotico.

El problema que resuelve es la descomposicion de tareas de manipulacion de horizonte largo en pasos atomicos. El planificador decide que tipo de accion toca (PICK_PLACE, OPEN, CLOSE, PUSH, TURN_ON o DONE) y localiza dos puntos sobre la imagen en una rejilla normalizada 0-1000. La politica recorre la trayectoria entre esos dos puntos y emite 50 objetivos de efector final, de los cuales se ejecutan los 8 primeros. Una cabeza de transicion decide cuando empieza y termina cada paso, disparando de nuevo al planificador.

La relevancia actual radica en su enfoque modular: reutiliza un VLM grande ya entrenado como cerebro de planificacion y delega el control fino a un experto de acciones ligero. El adaptador LoRA ocupa 229 MB y la politica 232 MB, lo que reduce el coste de almacenamiento y permite iterar sobre el planificador sin reentrenar la politica. Esta entrenado sobre las cuatro suites de LIBERO (Spatial, Object, Goal y LIBERO-10).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sistema VLA en dos modulos: planificador VLM (Molmo2-ER + LoRA) y politica (DINOv2-small + experto flow-matching) con cabeza de transicion |
| Parametros totales | 57.899.471 (suma de adaptador LoRA y politica segun safetensors; el modelo base Molmo2-ER se descarga aparte) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en bfloat16 para el planificador, segun el ejemplo de uso) |
| Idiomas soportados | no disponible (las instrucciones de LIBERO estan en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adapter_model.safetensors para LoRA, model.safetensors para la politica) |

## Arquitectura y entrenamiento

El planificador es un adaptador LoRA de rango 32 y alpha 64 aplicado sobre las proyecciones de atencion y MLP del modelo de lenguaje de allenai/Molmo2-ER, con el codificador de vision congelado. Se entreno durante 750 pasos de un calendario de 1.500. El adaptador consume la imagen de camara y la instruccion y emite el siguiente paso en formato estructurado: un tipo de accion y dos puntos sobre una rejilla 0-1000 de la imagen, o la marca DONE. La politica combina un codificador DINOv2-small con un experto de acciones basado en flow-matching, entrenado durante 100.000 pasos sobre las cuatro suites de LIBERO. La cabeza de transicion, un clasificador pequeno sobre las caracteristicas de la politica, se entreno 3.000 pasos con la politica congelada para decidir el inicio y fin de cada paso.

La innovacion principal es la separacion entre planificacion semantica y control motor. El VLM no genera comandos de bajo nivel, sino puntos de referencia sobre la imagen que la politica convierte en trayectorias densas mediante flow-matching. Este diseno permite reutilizar el conocimiento visual y linguistico de Molmo2-ER sin necesidad de reentrenar un modelo de control desde cero, y mantiene el adaptador en un tamano manejable. No se documentan el numero de tokens de entrenamiento ni la composicion exacta del dataset mas alla de las demostraciones de LIBERO.

## Capacidades

- Planificacion de tareas de manipulacion: dado un par imagen-instruccion, devuelve el siguiente paso atomico entre cinco tipos de accion mas la senal de finalizacion.
- Localizacion espacial: emite dos puntos sobre la imagen en una rejilla normalizada 0-1000 para definir el inicio y el destino de cada movimiento.
- Generacion de trayectorias: la politica produce 50 objetivos de efector final por paso, ejecutando los 8 primeros.
- Deteccion de transiciones: la cabeza de transicion identifica cuando un paso ha terminado para reactivar al planificador.
- Comprension de instrucciones en lenguaje natural mediante el VLM base.
- Razonamiento multimodal imagen-texto heredado de Molmo2-ER.
- Soporte de tool calling / function calling: no disponible (no documentado).
- Soporte de agentes y razonamiento multi-paso: si, mediante el bucle planificador-politica-transicion.
- Capacidades multilingues: no disponible.
- Capacidades especiales: modo de accion estructurado con etiquetas de puntos; no se documenta modo thinking, vision adicional ni audio.

## Casos de uso

- Manipulacion robotica en laboratorio: el sistema permite ejecutar tareas de pick-and-place sobre un brazo real o simulado siguiendo instrucciones en lenguaje natural, usando el planificador para descomponer la tarea y la politica para generar la trayectoria.
- Investigacion en aprendizaje por imitacion: sirve como linea base reproducible sobre las suites de LIBERO para comparar estrategias de planificacion jerarquica frente a politicas end-to-end.
- Automatizacion de tareas de recogida y colocacion en almacen: el planificador identifica el objeto y el destino sobre la imagen de camara, y la politica genera los movimientos de aproximacion y agarre.
- Control de apertura y cierre de contenedores: los tipos de accion OPEN y CLOSE permiten tareas como abrir cajones o puertas en entornos domesticos simulados.
- Activacion de interruptores y pulsadores: el tipo TURN_ON habilita tareas de interaccion con paneles de control en escenarios de robotica de servicio.
- Empuje de objetos: el tipo PUSH permite tareas de reubicacion sin agarre, util en escenarios donde el efector no puede sujetar el objeto.
- Evaluacion de adaptadores LoRA sobre VLM para robotica: el diseno permite sustituir o reentrenar solo el planificador manteniendo la politica, lo que facilita experimentos de transferencia entre dominios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el planificador requiere cargar allenai/Molmo2-ER (unos 10 GB en el repositorio base) en bfloat16, mas el adaptador LoRA de 229 MB; la politica anade 232 MB.
- GPU recomendadas: no disponible de forma explicita; por el tamano del VLM base se requiere una GPU con al menos 16-24 GB de VRAM para el planificador en bfloat16.
- Cabe en GPU de consumo: probablemente en RTX 4090 (24 GB) para el planificador en bfloat16; para GPUs con menos VRAM seria necesaria cuantizacion, no documentada.
- Opciones de despliegue: el autor proporciona codigo propio (repositorio Carrot-VLA) con `main.py`; el adaptador puede cargarse con `peft` y `transformers==4.57.3` usando `AutoModelForImageTextToText`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Carrot-VLA | 57,9 M (adaptador + politica; base Molmo2-ER aparte) | no disponible | VLA jerarquico (VLM + flow-matching) | Apache 2.0 | Hugging Face, 20 descargas |
| OpenVLA | no disponible en esta ficha | no disponible | VLA end-to-end | no disponible | no disponible |
| RT-2 | no disponible en esta ficha | no disponible | VLA basado en VLM | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada para establecer una comparacion cuantitativa con alternativas.

## Limitaciones y advertencias

- Entrenado exclusivamente sobre las suites de LIBERO; la generalizacion a entornos reales, objetos no vistos o camaras distintas no esta validada.
- El planificador depende de un adaptador LoRA parcial (750 de 1.500 pasos), lo que puede limitar la calidad de la planificacion frente a un entrenamiento completo.
- Las instrucciones de entrenamiento estan en ingles; el soporte multilingue no esta documentado.
- Riesgo de alucinacion en la seleccion de puntos y tipos de accion, especialmente con instrucciones ambiguas o imagenes fuera de distribucion.
- El sistema requiere `transformers==4.57.3` y `trust_remote_code=True` para cargar el modelo base, lo que implica ejecutar codigo remoto.
- La politica ejecuta solo los 8 primeros de 50 objetivos por paso, lo que puede introducir discontinuidades si la cabeza de transicion falla.
- No se documentan sesgos especificos, pero al heredar el VLM base puede arrastrar los sesgos de Molmo2-ER.
- Uso comercial permitido por Apache 2.0, aunque la responsabilidad sobre el modelo base Molmo2-ER y DINOv2 recae en sus respectivas licencias (ambas Apache 2.0 segun el autor).
- No hay resultados de benchmarks publicados, por lo que el rendimiento real no puede verificarse de forma independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/devhyun6318/Carrot_VLA
- Repositorio del codigo: https://github.com/devhyun6318/Carrot-VLA
- Modelo base del planificador: https://huggingface.co/allenai/Molmo2-ER
