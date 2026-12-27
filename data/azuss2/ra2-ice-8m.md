# azuss2/ra2-ice-8m

## Resumen

ra2-ice-8m (denominado "Ice 8M | Iraq | v0036" en la model card) es un checkpoint de entrenamiento de un agente de aprendizaje por refuerzo orientado a partidas locales y headless de Yuri's Revenge, la expansion de Command & Conquer: Red Alert 2. Lo publica el usuario azuss2 en Hugging Face y se apoya en el codigo de entrenamiento RA2 Training y la infraestructura RA Arena. El modelo actua como un "jugador estrategico hibrido": combina observaciones escalares y de entidades con caracteristicas espaciales para emitir comandos de estrategia, mientras unos scripts en C++ gestionan las ordenes de unidades.

La red tiene 7.847.173 parametros y se entrena con PPO en partidas de autojuego emparejado sobre el mapa Ice, con niebla de guerra, tecnologia y superarmas activadas. El snapshot corresponde a la ronda 36 de una liga de autojuego (1.152 partidas verificadas) y a 846 actualizaciones del optimizador, contando el entrenamiento heredado. No es un modelo de lenguaje ni un modelo de vision generalista: es un checkpoint de politica de RL especializado en un unico dominio y un unico mapa, con una libro de aperturas asociado y checksums de integridad.

Su relevancia ahora es limitada fuera de ese nicho: no hay datos de benchmarks, ni licencia declarada, ni metricas de tasa de victoria frente a la IA Brutal del juego. Resulta util como referencia reproducible para quien investigue RL aplicado a juegos de estrategia en tiempo real con la base de codigo citada, pero no constituye un modelo listo para produccion ni para tareas generales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red hibrida de RL: caracteristicas escalares, embeddings de entidades con pooling, dos convoluciones espaciales y GRU de 1.536 unidades ocultas, con cuatro cabezas de estrategia enmascaradas y una cabeza de estimacion de valor |
| Parametros totales | 7.847.173 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (no aplica; el agente consume observaciones de estado del juego y mantiene estado recurrente via GRU) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles (modelo de politica de juego, no de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | PyTorch (`ice-8m.pt`), acompanado de `ice-8m.book` (libro de aperturas) y `SHA256SUMS` |

## Arquitectura y entrenamiento

La red procesa las observaciones del jugador en varios flujos: caracteristicas escalares del estado global, embeddings de entidades agregados mediante pooling y dos capas convolucionales sobre representaciones espaciales, todo ello combinado con una GRU de 1.536 unidades ocultas que aporta memoria temporal entre pasos. Cuatro cabezas de estrategia enmascaradas y una cabeza de valor alimentan al controlador escrito en C++; las ordenes concretas de unidades se delegan a scripts. El libro `ice-8m.book` cubre seis contextos de apertura.

El entrenamiento usa PPO en autojuego emparejado ("paired self-play") sobre el mapa Ice en Yuri's Revenge headless, con observaciones visibles al jugador y con niebla de guerra, tecnologia y superarmas habilitadas. El snapshot se guarda tras 36 rondas de la liga (1.152 partidas verificadas) y 846 actualizaciones del optimizador incluyendo entrenamiento heredado. El checkpoint incluye pesos, estado de Adam, estado del generador aleatorio, semilla de entrenamiento y contador de actualizaciones. No se documenta numero de tokens (no aplica), composicion del dataset (no aplica) ni fases de RLHF o DPO.

## Capacidades

- Generacion de decisiones de estrategia en partidas de Yuri's Revenge mediante cuatro cabezas de estrategia enmascaradas.
- Estimacion de valor del estado mediante cabeza dedicada, usada durante el entrenamiento PPO.
- Memoria temporal entre pasos gracias a la GRU de 1.536 unidades.
- Procesamiento de caracteristicas espaciales del mapa mediante dos convoluciones.
- Gestion de comandos de unidades delegada a scripts en C++ del controlador.
- Consumo de observaciones de jugador con niebla de guerra activa.
- Uso de libro de aperturas para seis contextos de inicio.
- Reanudacion de entrenamiento: el checkpoint conserva optimizador, estado RNG, semilla y contador de actualizaciones.
- No dispone de generacion de texto, codigo, matematicas, vision generalista, tool calling, agentes multi-paso fuera del juego ni capacidades multilingues.

## Casos de uso

- Investigacion en RL para juegos de estrategia en tiempo real: usar el checkpoint como inicializacion (`--init`) para nuevos experimentos PPO contra la IA Brutal de las tres facciones, partiendo de una politica ya entrenada en autojuego.
- Reproduccion de experimentos de autojuego: lanzar `Start-SelfPlay.cmd --workers 32 --minutes 480` con el checkpoint v0036 para continuar la liga y comparar curvas de aprendizaje con las del autor.
- Validacion de integridad del pipeline: ejecutar `ice_start.py --device cuda --check --init runs\hf-v0036\ice-8m.pt`, que juega 512 frames contra un oponente Brutal nativo, verifica la repeticion y compara las decisiones del jugador con la red PyTorch.
- Estudio de arquitecturas hibridas para agentes de juego: analizar el rendimiento de la combinacion escalar + embeddings de entidades + convoluciones espaciales + GRU frente a alternativas puramente convolucionales o recurrentes.
- Benchmark interno de controladores: usar el checkpoint como referencia fija mientras se evaluan cambios en el controlador C++ o en los scripts de unidades.
- Docencia y practicas de PPO: el repositorio permite estudiar un caso real de PPO con cabezas enmascaradas y cabeza de valor, aunque requiere ficheros del juego original que no se distribuyen.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que el numero de rondas mide actividad de entrenamiento y no establece una tasa de victoria frente a Brutal ni generalizacion a mapas o inicios no vistos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; con 7,85 M de parametros el modelo es muy pequeno y cabe con holgura en cualquier GPU moderna, aunque no se documenta el consumo real del entorno de juego.
- GPU recomendadas: la model card menciona ejecucion con `--device cuda` y `--workers 32`, sin listar modelos concretos de GPU.
- Cabe en GPU de consumo: si, por tamano de red; no se especifica un modelo minimo.
- Opciones de despliegue: el checkpoint se carga con el cargador del repositorio `Lapotron/ra2training` (`superai/learner.py`) usando la carga restringida de solo pesos de PyTorch. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles.
- Requiere ficheros del juego original (no incluidos en el repositorio) y, para Windows, seguir las instrucciones de instalacion del repositorio de entrenamiento.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada modelos comparables de la misma categoria (agentes de RL para Yuri's Revenge o Red Alert 2 con checkpoint publico en Hugging Face).

## Limitaciones y advertencias

- Entrenado en autojuego emparejado sobre un unico mapa (Ice); no hay evidencia de generalizacion a mapas o posiciones iniciales no vistas.
- El numero de rondas (36) y partidas (1.152) mide actividad de entrenamiento, no tasa de victoria ni calidad de la politica.
- Reproducir la liga original exige oponentes congelados, versiones concretas del controlador y registros de partidas que no se incluyen en el repositorio.
- El repositorio excluye datos del juego original y repeticiones personales; es necesario disponer de ficheros propios de Yuri's Revenge.
- Licencia no declarada: no hay autorizacion explicita para uso comercial ni para redistribucion.
- El checkpoint incluye estado del optimizador, estado RNG y semilla; conviene tratarlo como material de entrenamiento y no como artefacto de produccion.
- Riesgo de alucinacion no aplica en el sentido habitual (no es un modelo de lenguaje), pero si existe riesgo de sobreajuste al escenario de entrenamiento.
- No se documentan sesgos, idiomas ni cuantizaciones; cualquier afirmacion al respecto seria especulativa.
- El libro de aperturas `ice-8m.book` debe mantenerse junto al checkpoint `ice-8m.pt`; separarlos puede alterar el comportamiento.

## Enlaces

- Hugging Face: https://huggingface.co/azuss2/ra2-ice-8m
- Repositorio de entrenamiento RA2 Training: https://github.com/Lapotron/ra2training
- Instrucciones de instalacion en Windows: https://github.com/Lapotron/ra2training/tree/main#install-on-a-windows-training-machine
- Cargador de checkpoint (`learner.py`): https://github.com/Lapotron/ra2training/blob/a0bb70ddafb4ab4d59c91bd8fea251ea0bc166a6/superai/learner.py
- Checkpoint `ice-8m.pt`: https://huggingface.co/azuss2/ra2-ice-8m/resolve/main/ice-8m.pt
- Libro de aperturas `ice-8m.book`: https://huggingface.co/azuss2/ra2-ice-8m/resolve/main/ice-8m.book
