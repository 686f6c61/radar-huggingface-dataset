# fourlastor/ygo-model-releases

## Resumen

`ygo-model-releases` es un repositorio de pesos de redes neuronales entrenadas con aprendizaje por refuerzo para jugar duelos de Yu-Gi-Oh!, desarrollado por el autor fourlastor como parte del proyecto `ygo-training`. No se trata de un modelo de lenguaje, sino de una coleccion de redes de politica (policy networks) publicadas junto a cada release del entrenamiento, empaquetadas en formato `safetensors` con sus checksums SHA-256 para garantizar la integridad de los ficheros.

El repositorio resuelve el problema de distribucion y verificacion de los pesos entrenados: cada red se acompana de un fichero JSON que define como procesa su entrada (segun la especificacion de `ygo-model-input`) y de un fichero de salidas de referencia (`outputs.json`) que permite validar portes e implementaciones alternativas. La informacion disponible no detalla arquitectura, numero de parametros, longitud de contexto ni composicion del dataset de entrenamiento.

Por su naturaleza, el modelo esta orientado exclusivamente a la investigacion en IA para juegos y al desarrollo de agentes que jueguen a Yu-Gi-Oh!. Su relevancia es acotada: interesara a quien trabaje en reinforcement learning aplicado a juegos de cartas con espacio de estados complejo y a quien quiera reimplementar o verificar la inferencia de estas redes fuera del ecosistema original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (red de politica para RL; detalles no publicados en la informacion disponible) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (pesos); el motor de duelo y los scripts de cartas son AGPL v3 |
| Formato de pesos | safetensors (con ficheros JSON de configuracion de entrada y de salidas de referencia) |

## Arquitectura y entrenamiento

La informacion proporcionada no describe la arquitectura interna de las redes (capas, dimensiones, tipo de encoder de estado). Lo que si se indica es el metodo de entrenamiento: aprendizaje por refuerzo, dentro del proyecto `ygo-training`, que produce releases sucesivos; cada release anade sus redes a este repositorio con los mismos ficheros y checksums que el release original.

La interfaz de entrada esta formalizada en el proyecto `ygo-model-input`: cada red incluye un fichero `NETWORK.json` que especifica como se transforma el estado de un duelo en el vector de entrada, y un fichero `NETWORK.outputs.json` con las respuestas esperadas a los vectores de decision de `ygo-model-input`, utilizable como test de conformidad al portar la inferencia. No se detalla el numero de tokens, la composicion del dataset ni si se emplearon tecnicas de ajuste adicionales.

## Capacidades

- Jugar duelos de Yu-Gi-Oh! mediante una politica entrenada con reinforcement learning.
- Procesar el estado de un duelo segun la especificacion de entrada de `ygo-model-input`.
- Producir decisiones verificables contra las salidas de referencia incluidas en cada release.
- Seleccion de red por release: el fichero `releases.json` lista todas las redes, con release, titulo, fecha de publicacion, URL de GitHub, nombre de red y SHA-256 de los pesos.
- No soporta generacion de texto, codigo, vision, audio, tool calling ni razonamiento multi-paso en el sentido de un LLM.

## Casos de uso

- Investigacion en reinforcement learning para juegos de cartas: usar las redes como linea base o punto de partida para experimentos con un espacio de estados parcialmente observable y gran numero de acciones legales, como es el caso de Yu-Gi-Oh!.
- Verificacion de portes de inferencia: comparar las salidas de una implementacion propia contra `NETWORK.outputs.json` para validar que la transformacion de entrada y el forward pass coinciden con los del autor.
- Evaluacion comparativa entre releases: cargar redes de distintas versiones listadas en `releases.json` y medir su tasa de victoria o calidad de decision para estudiar la evolucion del entrenamiento.
- Construccion de un agente jugador completo: integrar la red con el motor de duelo y los scripts de cartas (bajo AGPL v3) para levantar un bot funcional en entornos de prueba.
- Reproducibilidad de resultados: los checksums SHA-256 permiten auditar que los pesos usados en un experimento son exactamente los publicados en un release concreto.
- Docencia y divulgacion: ilustrar un pipeline completo de RL aplicado a un juego complejo, desde la definicion de la observacion hasta la publicacion de pesos verificables.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a la pagina de cada release en GitHub para conocer como se entrenaron y midieron las redes, pero esos datos no forman parte de la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; depende del tamano de cada red, que no se especifica.
- GPU recomendadas: no disponible. Dado el caracter de red de politica para un juego de cartas, es plausible que quepa en GPU de consumo, pero no hay datos que lo confirmen.
- Compatibilidad con GPU de consumo: no confirmada.
- Opciones de despliegue: carga directa de `safetensors` con las herramientas de `ygo-training` (que tambien distribuye los ficheros `.pt`); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de RL para Yu-Gi-Oh! ni datos de rendimiento que permitan una comparacion fundamentada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto ni responde a prompts; solo produce decisiones de juego a partir de vectores de estado definidos por `ygo-model-input`.
- La licencia Apache 2.0 cubre unicamente los pesos. Para jugar con ellos se necesita el motor de duelo y los scripts de cartas, sujetos a AGPL v3, lo que impone obligaciones de copyleft sobre el conjunto desplegado.
- El repositorio sigue el ciclo de releases de `ygo-training`; las redes se anaden cuando se publica un release, por lo que la lista puede quedar desactualizada respecto al proyecto principal.
- Sin datos publicos de benchmarks en la informacion disponible, no es posible estimar la fuerza de juego ni comparar releases de forma objetiva sin evaluarlos uno mismo.
- Riesgo de alucinacion: no aplica en el sentido de un LLM, pero una red de politica puede tomar decisiones de baja calidad en estados poco representados durante el entrenamiento.
- Sesgos conocidos: no disponibles.
- Limitaciones de idioma: no aplica.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/fourlastor/ygo-model-releases
- Proyecto de entrenamiento: https://github.com/fourlastor/ygo-training
- Releases de `ygo-training`: https://github.com/fourlastor/ygo-training/releases
- Especificacion de entrada del modelo: https://github.com/fourlastor/ygo-model-input
