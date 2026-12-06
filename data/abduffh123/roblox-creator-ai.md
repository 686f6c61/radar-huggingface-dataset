# Abduffh123/Roblox-Creator-AI

## Resumen

Roblox-Creator-AI es un ajuste fino de un modelo Qwen 3.5 de 4.000 millones de parametros, publicado por el usuario Abduffh123 bajo el nombre comercial de Coconut AI. Esta especializado en asistencia para el desarrollo de juegos en Roblox: diseno de bucles de juego, generacion de scripts en Luau, construccion de interfaces y sistemas de tienda mediante scripts de la Command Bar de Roblox Studio, y generacion de scripts Python para Blender orientados a mapas 3D y miniaturas. Se distribuye principalmente como un archivo GGUF cuantizado en Q4_K_M de aproximadamente 2,78 GB, pensado para ejecutarse en local con LM Studio u Ollama.

El modelo resuelve un problema muy concreto: dar a creadores noveles de Roblox un asistente que conozca las rutas exactas del Explorer de Studio (ServerScriptService, StarterPlayerScripts, ReplicatedStorage, StarterGui) y las APIs modernas de Luau (task.wait, DataStoreService, RemoteEvents, leaderstats), sin depender de servicios en la nube. Su propuesta de valor es el coste cero y la operacion completamente offline en portatiles convencionales con 8 GB de RAM y sin GPU dedicada.

La relevancia actual del modelo es limitada pero clara dentro de su nicho: es un artefacto pequeno, con licencia Apache 2.0 y con un unico archivo de pesos publicado, lo que facilita su adopcion por parte de la comunidad educativa de Roblox. No obstante, la informacion publica es escasa: no se documentan el dataset de ajuste, el proceso de entrenamiento ni resultados de evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen 3.5, segun los tags del repositorio); detalles no disponibles |
| Parametros totales | 4.326.350.848 (4,33 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M en formato GGUF (unico archivo publicado, ~2,78 GB) |
| Idiomas soportados | Ingles (segun el campo language de la model card); otros idiomas no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo Qwen3.5-4B.Q4_K_M.gguf); no se publican safetensors en el repositorio, aunque el dato de parametros procede de safetensors |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna mas alla de identificar el modelo base como Qwen 3.5 de 4B en los tags. Por convencion de la familia Qwen, se trata de un transformer decoder-only con atencion causal, pero no se confirman en la informacion disponible ni el numero de capas, ni las dimensiones ocultas, ni el mecanismo de atencion concreto. Tampoco se documenta si el ajuste se realizo mediante SFT, LoRA, DPO o una combinacion, ni el volumen o la composicion del dataset de entrenamiento especifico para Roblox y Luau.

La unica innovacion tecnica declarada es el empaquetado: el autor distribuye exclusivamente una cuantizacion Q4_K_M orientada a inferencia en CPU, con un prompt de sistema recomendado que fija el rol de mentor de Roblox Studio y obliga al modelo a indicar la ubicacion exacta en el Explorer para cada objeto y script. No se mencionan tecnicas como decodificacion especulativa, atencion lineal ni modos de razonamiento extendido.

## Capacidades

- Generacion de texto conversacional en ingles orientada a diseno de juegos de Roblox.
- Planificacion de bucles de juego, sistemas de progresion e ideas de monetizacion con Gamepasses para simuladores, obbies, tycoons y juegos de terror.
- Generacion de scripts Luau modernos con APIs concretas: task.wait, DataStoreService, RemoteEvents y leaderstats.
- Indicacion explicita de la ruta de colocacion en el Explorer de Roblox Studio para cada script y objeto.
- Generacion de scripts autocontenidos para la Command Bar de Roblox Studio que construyen interfaces y sistemas de tienda.
- Generacion de scripts Python con la API bpy para Blender, orientados a mapas 3D y miniaturas de juego.
- Compatibilidad declarada con el servidor MCP oficial de Roblox Studio, lo que permitiria al modelo interactuar con un place abierto en Studio.
- Soporte de tool calling o function calling: no disponible en la informacion proporcionada.
- Capacidades de agente multi-paso: no documentadas; la compatibilidad con MCP sugiere un uso asistido, pero no se detalla el flujo.
- Capacidades multilingues: solo se declara ingles.
- Vision, audio o modo de razonamiento explicito: no disponibles.

## Casos de uso

- Prototipado de bucles de juego para creadores noveles: el modelo propone la estructura completa de un simulador u obby (progresion, recompensas, economia de Gamepasses) y la acompana de los scripts iniciales, lo que reduce la barrera de entrada para usuarios sin experiencia en programacion.
- Generacion de scripts Luau listos para pegar en Studio: dado que el prompt de sistema fuerza a indicar la ruta del Explorer, el creador puede colocar cada script en ServerScriptService o StarterPlayerScripts sin ambiguedad, lo que acelera la integracion en proyectos pequenos.
- Construccion rapida de tiendas e interfaces: el modelo emite scripts para la Command Bar de Studio que crean GUIs y sistemas de compra de forma autocontenida, util para maquetas y pruebas de concepto antes de refactorizar el codigo a mano.
- Persistencia de datos en juegos educativos: la generacion de ejemplos con DataStoreService y leaderstats sirve como material didactico para ensenar a guardar puntuaciones y estadisticas de jugador en proyectos de aprendizaje.
- Generacion de assets en Blender: los scripts bpy permiten crear mapas 3D basicos y miniaturas promocionales sin salir del flujo de trabajo del creador, lo que resulta practico para game jams y prototipos con presupuesto cero.
- Asistencia offline en portatiles modestos: al ejecutarse con LM Studio u Ollama sobre CPU con 8 GB de RAM, el modelo es adecuado para talleres, aulas y entornos con conectividad limitada o politicas que prohiben enviar codigo a servicios externos.
- Integracion con Roblox Studio via MCP: en flujos donde el servidor MCP oficial este configurado, el modelo puede proponer y aplicar cambios sobre un place abierto, lo que agiliza tareas repetitivas de andamiaje de proyectos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el modo recomendado; el archivo Q4_K_M ocupa aproximadamente 2,78 GB y el autor indica que funciona en CPU con un minimo de 8 GB de RAM.
- GPU recomendadas: no se especifican. Cualquier GPU consumer con al menos 4 GB de VRAM libre puede alojar la cuantizacion Q4_K_M completa; no se documentan pruebas con A100, H100 ni RTX 4090.
- Cabe en GPU consumer: si, en modelos con 4 GB o mas de VRAM; el caso de uso declarado es incluso sin GPU dedicada.
- Opciones de despliegue: LM Studio y Ollama son los metodos documentados por el autor. Al ser un GGUF estandar, tambien seria compatible con llama.cpp y con servidores GGUF de proposito general, aunque no se detalla en la model card.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Roblox-Creator-AI (Coconut AI) | 4,33 B | no disponible | Ajuste fino para Roblox/Luau y Blender | Apache 2.0 | GGUF Q4_K_M en Hugging Face |
| Qwen 3.5 4B (modelo base) | ~4 B | no disponible en esta ficha | Modelo generalista | segun el modelo base | Amplia, multiples formatos |
| Alternativas especializadas en Luau/Roblox | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos publicados de benchmarks ni de otros ajustes finos comparables en la informacion proporcionada, por lo que la comparacion cuantitativa de rendimiento no es posible.

## Limitaciones y advertencias

- Solo se declara soporte de ingles; no hay evidencia de calidad en castellano ni en otros idiomas.
- No se documentan sesgos conocidos, pero al ser un ajuste fino de un modelo generalista sin dataset publicado, pueden persistir sesgos del modelo base.
- Riesgo de alucinacion en APIs de Roblox: el modelo puede generar funciones o propiedades de Luau inexistentes o desactualizadas; todo script debe revisarse en Studio antes de usarse en produccion.
- La longitud de contexto no esta documentada, lo que impide planificar su uso en proyectos grandes con muchos archivos de codigo.
- El repositorio contiene un unico archivo GGUF Q4_K_M; no se ofrecen otras cuantizaciones ni pesos completos en safetensors para reentrenamiento o ajuste posterior.
- El enlace a la demo web de Hugging Face que aparece en la model card apunta a la pagina generica de Hugging Face, no a un Space concreto, por lo que la demo no es verificable.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte; la responsabilidad sobre el codigo generado recae en el desarrollador.
- El modelo tiene un volumen muy bajo de adopcion (104 descargas y 1 like en el momento de la consulta), lo que limita la evidencia de la comunidad sobre su calidad real.
- No se documenta compatibilidad con tool calling estandar, por lo que integrarlo en pipelines de agentes requiere validacion adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Abduffh123/Roblox-Creator-AI
- LM Studio: https://lmstudio.ai
- Ollama: no disponible en la informacion proporcionada
- Servidor MCP de Roblox Studio: no disponible en la informacion proporcionada
- Paper o blog tecnico del modelo: no disponible
- Demo web: no disponible (el enlace de la model card apunta a la pagina generica de Hugging Face)
