# funkyarab32/Director-demo

## Resumen

Director Studio es un sistema de orquestacion de video multi-plano construido sobre ComfyUI y el modelo de generacion de video MiniMax H3 Ref2VA. Lo desarrolla Walker Bechtol (publicado bajo la cuenta de Hugging Face `funkyarab32`) y resuelve un problema concreto de la produccion de video con IA: la deriva visual entre planos. Cuando se encadenan varias generaciones, los rostros, la ropa, la coreografia y las transiciones se degradan, y el enfoque habitual de reutilizar un fotograma generado como referencia del siguiente plano amplifica los defectos.

La idea central del proyecto, denominada Clean Chain, es que ningun fotograma generado se use nunca como condicionamiento visual de generaciones posteriores. Cada plano se genera a partir de las fotos originales de las personas y los lugares; el material generado solo se aprovecha como informacion, convertido a texto mediante un modelo de vision (Qwen3-VL 8B) que describe posiciones, acciones y continuidad. Ese texto alimenta la planificacion del siguiente plano.

El repositorio es una demo publica (bundle de aproximadamente 0,1 GB) pensada para ejecutarse en una GPU de 24 GB en una maquina alquilada de Vast.ai. No es un modelo de pesos en si mismo, sino un paquete de orquestacion (Director Studio, nodos auxiliares e instalador) que depende de los ficheros de MiniMax H3 de Comfy-Org. La fecha de creacion del repositorio es el 12 de noviembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sistema de orquestacion sobre ComfyUI; generacion con MiniMax H3 Ref2VA; analisis visual con Qwen3-VL 8B |
| Parametros totales | no disponible (el repo no contiene pesos de modelo) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Modelo H3 pruned w6a8 (16 GB), text encoder nvfp4 (15,7 GB), VAE de video int8 (2,8 GB); Qwen3-VL 8B |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | no disponible (el repo contiene un ZIP, un JSON de version y un script de provision) |

## Arquitectura y entrenamiento

Director Studio no es un modelo entrenado, sino un pipeline modular. La generacion de video la realiza MiniMax H3 Ref2VA, invocado en su formato oficial de prompt con etiquetas del tipo Subject y Picture, a partir exclusivamente de las referencias originales. El analisis visual corre en local con Qwen3-VL 8B, que observa cada toma y describe lo que ha ocurrido realmente. Con esa descripcion se construye una memoria de estado de escena en texto (posiciones, acciones y hechos de continuidad) que alimenta la planificacion del plano siguiente.

La planificacion de planos se escribe a partir de la historia y del estado de escena, incluyendo posiciones, entradas en cuadro y encuadre. La evaluacion mide cada toma (identidad facial mediante YuNet + SFace, colocacion, entradas y orientacion), la clasifica y evalua tambien los cortes entre planos desde un punto de vista editorial; las puertas de revision retienen cualquier caso incierto para aprobacion humana. El diseno del sistema, la restriccion Clean Chain y los criterios de exito son de Walker Bechtol, con implementacion desarrollada de forma iterativa con asistencia de IA (Claude, Anthropic). No se documenta entrenamiento con RLHF ni DPO, ni volumen de tokens, porque no aplica a un sistema de orquestacion.

## Capacidades

- Generacion de video multi-plano con continuidad narrativa entre tomas.
- Traduccion de descripciones en lenguaje natural al formato oficial de prompt de H3, con temporizacion, entradas, movimiento y dialogo.
- Consistencia de personajes: una referencia principal por actor (ropa, pelo, maquillaje) y fotos extra de cara y cuerpo como apoyo, con verificacion facial mediante YuNet + SFace.
- Colocacion controlada de personas en el encuadre y deteccion de deriva o intercambio de lados, con repeticion automatica de las tomas fallidas.
- Revision automatica de tomas mediante un modelo de vision local (Qwen3-VL 8B) que describe lo ocurrido.
- Historial de proyecto con registro de cada decision, deshacer, repeticion, comparacion A/B y edicion de clips (recorte y division).
- Ejecucion completamente local, sin APIs de pago.
- No dispone de tool calling ni de soporte de agentes en el sentido de LLM; la orquestacion es interna al pipeline.

## Casos de uso

- Produccion de cortometrajes con IA: el sistema planifica, genera y evalua decenas de planos manteniendo la identidad de los actores, algo que un modelo de video aislado no sostiene entre tomas.
- Prototipado rapido de escenas para previsualizacion: escribir la accion en lenguaje natural y obtener tomas con personajes concretos a partir de fotos propias.
- Publicidad y contenido de marca con personajes recurrentes: la referencia principal por actor fija vestuario y aspecto, util cuando se repite el mismo personaje en varios planos.
- Series de video episodicas: la memoria de estado de escena en texto permite continuar la historia de un plano al siguiente sin arrastrar defectos visuales.
- Investigacion en continuidad audiovisual: el enfoque Clean Chain y las metricas de identidad y colocacion sirven para estudiar la deriva en generacion de video multi-plano.
- Formacion y demostraciones de flujos ComfyUI: el bundle se instala en una maquina Vast.ai con GPU de 24 GB y sirve como ejemplo de orquestacion modular.
- Edicion y seleccion de tomas: las puertas de revision y la comparacion A/B facilitan elegir la mejor toma antes de montar el corte final.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- GPU de 24 GB: RTX 4090, RTX 3090, A5000 o L4, segun la model card.
- Memoria de sistema: 64 GB o mas.
- Disco: 120 GB.
- Primera puesta en marcha: aproximadamente 53 GB de descargas y una instalacion en segundo plano.
- Despliegue: plantilla de Vast.ai con el bundle Director Studio sobre ComfyUI; el instalador se sigue con `tail -f /workspace/director_install.log` hasta el mensaje `DEMO INSTALL COMPLETED`.
- Modelos de la demo: H3 pruned w6a8 (16 GB), text encoder nvfp4 (15,7 GB), VAE de video int8 (2,8 GB) y Qwen3-VL 8B. La version completa BF16 requiere GPUs de 96 GB.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Sistema | Enfoque | Requisitos | Licencia | Disponibilidad |
|---|---|---|---|---|
| Director Studio (esta ficha) | Orquestacion multi-plano sobre ComfyUI + MiniMax H3 Ref2VA | GPU 24 GB, 64 GB RAM, 120 GB disco | MIT | Repo de Hugging Face y plantilla Vast.ai |
| ComfyUI (base) | Grafo de nodos para generacion de imagen y video | Segun modelos cargados | GPL-3.0 (proyecto base) | GitHub publico |
| MiniMax H3 Ref2VA (modelo subyacente) | Generacion de video por referencia | Segun variante (16 GB pruned a 96 GB BF16) | no disponible en esta informacion | Ficheros de Comfy-Org |

No se dispone de datos de benchmarks ni de otros sistemas de orquestacion multi-plano comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio no contiene pesos de modelo: es un bundle de orquestacion que descarga aproximadamente 53 GB de dependencias en el primer arranque.
- La demo usa modelos reducidos (w6a8, nvfp4, int8) y produce tomas con menos detalle que la version BF16 completa, que exige GPUs de 96 GB.
- No incluye personas, fotos ni videos de ejemplo: el usuario debe aportar fotos propias y solo de personas que hayan dado su consentimiento.
- La evaluacion automatica (identidad facial, colocacion, cortes) puede fallar; por eso existen puertas de revision humana para casos inciertos.
- El analisis visual depende de Qwen3-VL 8B y de la calidad de sus descripciones; errores en esa descripcion se propagan al estado de escena en texto.
- No hay informacion sobre sesgos, idiomas soportados ni resultados de benchmarks.
- La licencia MIT del repositorio no cubre necesariamente los modelos de terceros descargados (MiniMax H3, Qwen3-VL); conviene revisar sus licencias antes de un uso comercial.
- El proyecto se describe como experimental, con cambios de arquitectura basados en comportamiento observado, lo que implica menor estabilidad que un producto cerrado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/funkyarab32/Director-demo
- Plantilla de Vast.ai: https://cloud.vast.ai?ref_id=711729&template_id=05188193265b52bc7465c1b122e80bfb
- ComfyUI (proyecto base): https://github.com/comfyanonymous/ComfyUI
