# HorizonRobotics/HWM-0-Mind2Act

## Resumen
HWM-0-Mind2Act es un checkpoint de politica robotica de tipo vision-language-action (VLA) desarrollado por Horizon Robotics dentro de la familia HWM-0 (world model). Controla un robot de doble brazo ARX X5 en el entorno de simulacion Mind2Act World, tomando como entrada imagenes de la cabeza y de las munecas, hasta 20 segundos de historial visual y un vector de estado de 32 dimensiones (20 caracteristicas de efector final y 12 posiciones articulares). El modelo predice secuencias de 48 pasos a 30 Hz; el cliente de evaluacion oficial ejecuta los primeros 30 pasos, usando las predicciones articulares para ambos brazos y los dos canales de apertura de pinza.

La propuesta tecnica combina un modelo de mundo de video con un modulo de accion: un codificador vision-lenguaje congelado interpreta la instruccion y las vistas de camara, y un transformer de acciones consume caracteristicas del modelo de prediccion de video para generar la trayectoria. Aprende a partir de videos humanos, demostraciones de robot e interacciones simuladas, un enfoque unificado que el informe tecnico presenta como via para escalar el aprendizaje robotico.

Su relevancia ahora es acotada pero clara: es un checkpoint abierto (Apache 2.0) para una tarea y un entorno concretos de manipulacion bimanual, con bundle completo de inferencia (transformer, VAE de video, procesador y scheduler) y un cliente de evaluacion reproducible. Con 45 descargas y 0 likes en el momento de la consulta, su uso es todavia de nicho investigador. El tamano del repositorio es de 27,4 GB y el numero exacto de parametros no esta publicado en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de acciones condicionado por un modelo de mundo de video, con codificador vision-lenguaje congelado y VAE de video |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | 20 segundos de historial visual (los tokens de contexto en lenguaje no estan indicados) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 27,4 GB, con `model_index.json`, procesador y scheduler) |

## Arquitectura y entrenamiento
HWM-0-Mind2Act se organiza en tres piezas: un codificador vision-lenguaje congelado que interpreta la instruccion en lenguaje natural junto con las imagenes de camara; un modelo de prediccion de video (con su VAE y scheduler propios) que aporta las caracteristicas visuales futuras; y un transformer de acciones que consume esas caracteristicas para emitir secuencias de acciones registradas a 30 Hz. La entrada de estado tiene 32 dimensiones (20 de efector final y 12 posiciones articulares) y la salida es un horizonte de 48 pasos, de los cuales el evaluador ejecuta 30; las posiciones articulares predichas se aplican a ambos brazos y los dos canales de apertura de pinza se usan para los grippers.

Segun la model card, el entrenamiento combina videos humanos, demostraciones de robot e interacciones simuladas, lo que apunta a un esquema de aprendizaje por imitacion multi-fuente. No se detallan en la informacion disponible el numero de tokens o episodios, la composicion exacta del dataset, ni si se emplearon fases de RLHF o DPO. El informe tecnico (arXiv:2612.24933) y el repositorio de codigo son las referencias para esos detalles. Tampoco se documentan innovaciones como decodificacion especulativa o atencion lineal en el material disponible.

## Capacidades
- Prediccion de acciones de manipulacion bimanual para el robot ARX X5 en Mind2Act World, con horizonte de 48 pasos a 30 Hz.
- Condicionamiento por instruccion en lenguaje natural mediante el codificador vision-lenguaje.
- Percepcion multimodal a partir de imagenes de cabeza y munecas, con hasta 20 segundos de historial visual.
- Uso de estado propioceptivo de 32 dimensiones (20 caracteristicas de efector final y 12 posiciones articulares).
- Generacion de trayectorias articulares para ambos brazos y comandos de apertura de pinza (dos canales).
- Prediccion de video como modulacion de la generacion de acciones (modelo de mundo).
- Enfoque unificado de aprendizaje desde videos humanos, demostraciones de robot y simulacion.
- No se documentan en la informacion disponible capacidades de tool calling, razonamiento multi-paso explicito, agentes de texto ni soporte multilingue.

## Casos de uso
- Evaluacion estandarizada en Mind2Act World: usar `hwm-serve` y el cliente oficial con calibracion de escena y especificaciones de tarea para reproducir resultados del informe tecnico y comparar variantes de HWM-0 bajo el mismo protocolo.
- Investigacion en manipulacion bimanual: el modelo sirve como politica base para tareas de coordinacion entre dos brazos con pinzas, aportando predicciones articulares y comandos de pinza ya alineados con el controlador del entorno.
- Aprendizaje robotico desde multiples fuentes de datos: reutilizar el checkpoint como inicializacion para experimentos de imitation learning que mezclen videos humanos, demostraciones y simulacion, aprovechando que el pipeline ya integra la prediccion de video.
- Generacion de datos sinteticos y planificacion con modelo de mundo: las caracteristicas del modelo de prediccion de video pueden emplearse para anticipar la evolucion visual ante las acciones propuestas antes de ejecutarlas en simulacion.
- Benchmarking de arquitecturas VLA: servir de referencia abierta (Apache 2.0) con bundle completo para medir tasas de exito en tareas de manipulacion dentro de un harness publico.
- Prototipado de servidores de politica robotica: el layout `model_index.json` y el servidor `hwm-serve` permiten probar integraciones cliente-servidor, incluido el handshake RPC que valida el digest del transformer.
- Verificacion de integridad en despliegue: descargar con la CLI de Hugging Face y validar con `SHA256SUMS` antes de montar el servidor, un flujo util en entornos de laboratorio con varias maquinas.
- Educacion y experimentacion en simulacion: el entorno Mind2Act World y un checkpoint abierto permiten inspeccionar el comportamiento de un sistema VLA real sin requerir hardware robotico fisico.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card remite al informe tecnico (arXiv:2612.24933) para las metricas.

## Requisitos de hardware
- VRAM estimada: no disponible de forma oficial. Como referencia, el repositorio pesa 27,4 GB y el bundle incluye transformer, codificador vision-lenguaje congelado, VAE de video, procesador y scheduler; esto sugiere un requisito de memoria considerablemente superior al de un VLM pequeno, aunque no se publican cifras.
- GPU recomendadas: no indicadas por el autor. Por el tamano del bundle, el despliegue realista se situa en GPU de servidor (por ejemplo, A100 o H100), aunque no hay recomendacion oficial.
- GPU de consumo: no se documenta compatibilidad con tarjetas de consumo; no disponible.
- Opciones de despliegue: el unico procedimiento oficial es el paquete HWM con `hwm-serve --model HorizonRobotics/HWM-0-Mind2Act`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y rendimiento: no disponibles; el modelo predice 48 pasos a 30 Hz y el cliente ejecuta los 30 primeros, pero no se publican tiempos de inferencia por paso.
- Verificacion de descarga: `hf download` mas `sha256sum --check SHA256SUMS`. El procesador incluye el digest del transformer para el handshake RPC.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / horizonte | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HWM-0-Mind2Act (Horizon Robotics) | no disponible | 20 s de historial visual; 48 pasos de accion @ 30 Hz | Politica VLA bimanual en Mind2Act World (ARX X5) | Apache 2.0 | Hugging Face + codigo + informe |
| Alternativas en la categoria VLA robotico abierto | no disponible | no disponible | manipulacion robotica general | no disponible | no disponible |

No se dispone en la informacion proporcionada de datos fiables sobre modelos comparables concretos de la misma categoria, tamano y tarea para rellenar la tabla sin inventar cifras.

## Limitaciones y advertencias
- Entorno acotado: la model card indica que el checkpoint controla un ARX X5 en Mind2Act World; no hay evidencia de generalizacion a otros robots, sensores o escenas fuera de ese perfil.
- Dependencia del cliente y del evaluador oficiales, de la calibracion de escena y de las especificaciones de tarea; el despliegue fuera de ese harness no esta documentado.
- No se publican parametros, datos de entrenamiento, benchmarks ni requisitos de hardware, lo que dificulta estimar coste, rendimiento y comparaciones.
- Idiomas no disponibles: no se especifica el soporte lingueistico del codificador vision-lenguaje ni el idioma de las instrucciones.
- Riesgo de ejecucion incorrecta de acciones: al ser una politica de control fisico en simulacion, errores en la trayectoria articular o en la apertura de pinza pueden provocar fallos de tarea; no se documentan mecanismos de seguridad.
- Licencia: Apache 2.0 con obligaciones de atribucion y NOTICE.md; los avisos de activos de Mind2Act aplican por separado y el snapshot del perfil X5 no concede derechos adicionales de redistribucion.
- El `SHA256SUMS` y el digest del transformer en el procesador se incluyen para integridad, pero no se documenta un esquema de actualizacion o versionado de riesgos.
- Repositorio muy reciente (creado en diciembre de 2026) con pocas descargas; sin comunidad que haya validado el despliegue.

## Enlaces
- Hugging Face: https://huggingface.co/HorizonRobotics/HWM-0-Mind2Act
- Informe tecnico (arXiv:2612.24933): https://arxiv.org/abs/2612.24933
- Proyecto HWM: https://horizonrobotics.github.io/HWM/
- Codigo HWM: https://github.com/HorizonRobotics/HWM
- Coleccion HWM en Hugging Face: https://huggingface.co/collections/HorizonRobotics/hwm
- Mind2Act World: https://github.com/Mind2Act-Benchmark/Mind2Act_World
- Avisos de terceros de Mind2Act (fichero THIRD_PARTY.md, commit 04f838e): https://github.com/Mind2Act-Benchmark/Mind2Act_World/blob/04f838e8d90ae08c55eab45d7b219b707a7d2895/THIRD_PARTY.md
