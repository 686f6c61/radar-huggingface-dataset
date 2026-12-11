# Dexverse-CSI/xl-vla-reproduce

## Resumen

XL-VLA reproduce es un artefacto de investigacion publicado por Dexverse-CSI que reproduce, sobre el simulador DexVerse, el espacio latente de acciones compartido entre manos (cross-hand latent action space) propuesto en el articulo XL-VLA (arXiv:2603.10158). El objetivo es entrenar una unica politica de manipulacion diestra capaz de controlar cuatro manos roboticas de cinco dedos distintas (shadow, inspire, sharpa y wuji) sin necesidad de un modelo por efector: las articulaciones de los dedos se proyectan a un espacio latente compartido de 32 dimensiones y la muneca se expresa en un sistema de coordenadas estandar independiente de la mano.

El repositorio contiene dos piezas: los autoencoders por mano (`latent/`), que aprenden el mapeo entre articulaciones reales y el vector latente compartido, y una Diffusion Policy multitarea (`DP/`) entrenada directamente en ese espacio latente. La accion de la politica es un vector de 41 dimensiones formado por 9 valores de muneca estandar (posicion xyz mas rotacion en rot6d) y 32 dimensiones de latente de dedos. En ejecucion, el latente se decodifica con el decodificador de la mano concreta y la muneca se resuelve por cinematica inversa con correccion PoE.

Es relevante porque aborda uno de los cuellos de botella practicos de la robotica de manipulacion diestra: la fragmentacion del hardware. Al desacoplar la politica del efector mediante un cuello de botella latente, el mismo checkpoint puede desplegarse sobre manos morfologicamente distintas. El repositorio ocupa 16,8 GB, usa licencia MIT y esta etiquetado como pipeline de robotica, aunque no declara idiomas ni parametros de un modelo de lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Policy sobre espacio latente de acciones; autoencoders por mano para dedos y cinematica inversa PoE para muneca |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF ni cuantizadas) |
| Idiomas soportados | no disponible (modelo de robotica, sin interfaz de lenguaje natural) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura combina dos componentes. Por un lado, un conjunto de pares codificador-decodificador `E_h` / `D_h`, uno por cada mano de cinco dedos, que comprimen las articulaciones de los dedos a un latente de 32 dimensiones comun a todas las manos. Por otro, una Diffusion Policy multitarea que genera acciones en ese espacio latente de 41 dimensiones (9 de muneca estandar mas 32 de dedos). La muneca se normaliza a un marco independiente del efector mediante una correccion por tarea, y en tiempo de ejecucion se traduce a las articulaciones reales de cada mano con cinematica inversa y correccion PoE.

El entrenamiento se realiza en el simulador DexVerse sobre cuatro tareas de una sola mano: `Dexverse-GraspBleach-v0`, `Dexverse-GraspPan-v0`, `Dexverse-GraspKettle-v0` y `Dexverse-FunctionalHammerStrike-v0`, con cuatro manos (shadow, inspire, sharpa y wuji, todas derechas y con muneca flotante). La model card no especifica el numero de demostraciones, tokens de entrenamiento ni si se empleo RLHF o ajuste por preferencias; esos datos figuran como no disponibles. La innovacion tecnica central es el cuello de botella latente compartido, que fuerza a las distintas morfologias a alinearse en un mismo espacio de accion y permite reutilizar la politica entre efectores.

## Capacidades

- Generacion de trayectorias de accion para manipulacion diestra en simulacion, condicionadas a observaciones de la tarea.
- Control de cuatro morfologias de mano distintas (shadow, inspire, sharpa, wuji) con un unico espacio latente.
- Ejecucion multitarea sobre cuatro tareas de grasping y uso funcional de herramientas.
- Aprendizaje por imitacion mediante Diffusion Policy, adecuado para modelar distribuciones multimodales de acciones.
- Transferencia cross-embodiment a nivel de politica: el mismo checkpoint se decodifica con el decodificador de cada mano.
- No soporta tool calling, function calling, agentes de lenguaje, vision semantica ni capacidades multilingues: es un modelo de politica robotica, no un modelo de lenguaje.
- No dispone de modo de razonamiento explicito ni de etiquetas think.

## Casos de uso

- Investigacion en transferencia cross-embodiment: usar el espacio latente compartido para entrenar una politica en una mano y desplegarla en otra sin reentrenar desde cero, aprovechando los decodificadores por mano incluidos en `latent/`.
- Benchmarking de manipulacion diestra en simulacion: reproducir las cuatro tareas de DexVerse (`GraspBleach`, `GraspPan`, `GraspKettle`, `FunctionalHammerStrike`) como linea base comparable frente a politicas especificas por efector.
- Desarrollo de pipelines de imitation learning: emplear la Diffusion Policy multitarea como referencia para evaluar tecnicas de diffusion en espacios de accion de baja dimension (41 dimensiones).
- Prototipado de control de muneca flotante: reutilizar la capa de cinematica inversa con correccion PoE para integrar el modelo en otros simuladores o en un lazo de control real con la misma convencion de muneca.
- Estudio de cuellos de botella latentes: analizar como afecta la dimensionalidad del latente (32) a la fidelidad de reconstruccion de dedos y a la tasa de exito por tarea.
- Docencia y divulgacion en robotica: el repositorio MIT con estructura clara (`latent/` y `DP/`) sirve como material reproducible para explicar espacios de accion compartidos y diffusion policies.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tasas de exito, numeros de episodios ni comparaciones cuantitativas con otras politicas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamano del repositorio (16,8 GB) incluye pesos en safetensors de los autoencoders y la Diffusion Policy, pero no se desglosa por componente.
- GPU recomendadas: no disponible. Por el tipo de carga (diffusion policy de baja dimension y autoencoders), es previsible que quepa en GPU de consumo, pero no hay datos oficiales que lo confirmen.
- Compatibilidad con GPU de consumo: no confirmada por el autor.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI; el despliegue previsto es mediante el paquete `dexverse_xlvla/` del repositorio DexLatent (rama `dexverse`) sobre el simulador DexVerse.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| XL-VLA reproduce (este) | no disponible | no disponible | Diffusion Policy en latente compartido entre 4 manos | MIT | Hugging Face, 0 descargas |
| XL-VLA original (arXiv:2603.10158) | no disponible | no disponible | Espacio latente de acciones compartido entre manos | no disponible | Articulo; codigo base en DexLatent |
| Diffusion Policy estandar (por efector) | no disponible | no disponible | Politica especifica por morfologia | variable | Multiples implementaciones publicas |

La comparacion cuantitativa con alternativas no esta disponible: la model card no aporta metricas ni referencias de rendimiento frente a politicas especificas por mano.

## Limitaciones y advertencias

- Ambito restringido a simulacion: todas las tareas pertenecen a DexVerse y no se documenta validacion en hardware real.
- Solo manos derechas con muneca flotante; no cubre manos izquierdas, configuraciones bimanuales ni munecas fijas.
- Solo cuatro tareas de grasping y una de uso de herramienta; la generalizacion a objetos o tareas nuevas no esta evaluada.
- Sin datos de sesgos, alucinacion o robustez: al ser una politica robotica, el riesgo relevante es el fallo de ejecucion fisica, no la generacion de texto.
- Sin metricas publicadas de exito, lo que impide juzgar su calidad frente a alternativas.
- Licencia MIT permite uso comercial, pero el modelo depende del simulador DexVerse y del codigo DexLatent para funcionar; conviene revisar las licencias de esas dependencias.
- Repositorio con 0 descargas y 1 like: no hay evidencia de uso comunitario ni de mantenimiento continuado.
- El idioma de la documentacion es coreano; no hay version en castellano ni en ingles en la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Dexverse-CSI/xl-vla-reproduce
- Articulo XL-VLA: https://arxiv.org/abs/2603.10158
- Codigo DexLatent (rama `dexverse`, paquete `dexverse_xlvla/`): https://github.com/EmptyBlueBox/DexLatent
