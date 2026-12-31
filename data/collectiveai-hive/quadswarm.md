# CollectiveAI-Hive/Quadswarm

## Resumen

QuadSwarm es un prototipo experimental de sistema multiagente desarrollado por CollectiveAI-Hive que coordina dos modelos de lenguaje quantizados en formato GGUF para resolver tareas mediante intercambio estructurado de respuestas. No es un modelo único, sino un sistema que empaqueta dos modelos participantes (Qwen2.5-14B-Instruct y Qwen3-8B-Instruct) junto con un script de coordinación (`quadswarm.py`) que orquesta una secuencia de turnos entre ambos.

El problema que aborda es la falta de implementaciones completas de "enjambres" de modelos pequeños y eficientes en Hugging Face: muchos repositorios publican modelos individuales pensados para participar en un swarm, pero sin la lógica de coordinación que los conecte. QuadSwarm propone una arquitectura de dos participantes con separación de información privada y colaboración a través de respuestas sucesivas en la secuencia Modelo A → Modelo B → Modelo A → Modelo B → respuesta final.

Su relevancia es limitada y experimental: se trata de un prototipo en desarrollo activo, con 0 descargas y 0 likes en el momento de la ficha, entrenado y probado sobre una configuración de 2× NVIDIA T4. La suma de pesos empaquetados ocupa 14,0 GB en el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (sistema multi-modelo; pesos base de tipo transformer, no se detalla en la model card) |
| Parametros totales | 14.770.033.664 (metadatos del Hub para el paquete completo) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (ambos modelos), con matriz de importancia (tag `imatrix`) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp) |

## Arquitectura y entrenamiento

QuadSwarm no es un modelo entrenado, sino una envoltura de inferencia coordinada sobre dos modelos preentrenados por terceros: Qwen2.5-14B-Instruct (Q4_K_M) como "Modelo A" y Qwen3-8B-Instruct (Q4_K_M) como "Modelo B". No se ha publicado información sobre datos de entrenamiento, número de tokens, composición del dataset, ni procesos de RLHF o DPO aplicados por CollectiveAI-Hive: el valor añadido del proyecto está en el orquestador Python, no en los pesos.

La innovación técnica reside en el pipeline de coordinación: los modelos se cargan de forma independiente y se ejecuta una secuencia alterna de cuatro turnos antes de emitir la respuesta final. El prototipo explora además la separación de información privada entre participantes, de modo que cada modelo recibe contexto distinto y la colaboración se produce únicamente mediante las respuestas intercambiadas, no por acceso directo a las entradas originales del otro. La model card no especifica decodificación especulativa, attention linear ni mecanismos de compresión adicionales más allá de la cuantización imatrix Q4_K_M.

## Capacidades

- Generación de texto y razonamiento multietapa a través de la cadena de turnos entre dos modelos.
- Coordinación multiagente con roles asimétricos y separación de información entre participantes.
- Soporte de inferencia local mediante llama-cpp-python con descarga de capas (offloading) a GPU.
- Exploración de colaboración entre modelos pequeños y eficientes, con reemplazo configurable de los participantes (la elección de modelos no es requisito arquitectónico permanente).
- Generación conversacional en inglés.
- No se documenta soporte de tool calling, function calling, visión, audio ni modo thinking en la información disponible.

## Casos de uso

- **Prototipado de sistemas multiagente**: investigadores que quieran partir de una implementación funcional con dos GGUFs coordinados pueden clonar el repositorio y ejecutar `python quadswarm.py` sin construir el orquestador desde cero.
- **Estudio de separación de información**: el diseño permite asignar contexto privado diferente a cada participante y observar cómo se integra en la respuesta conjunta, útil para experimentos de colaboración con conocimiento distribuido.
- **Evaluación de cuantizaciones Q4_K_M en cadena**: al empaquetar dos modelos cuantizados con imatrix, sirve para medir cómo se degrada la calidad al combinar varios modelos cuantificados frente al uso aislado.
- **Benchmark de infraestructura dual-GPU de bajo coste**: el experimento reportado con 2× NVIDIA T4 sirve como referencia reproducible para medir latencia y uso de VRAM en plataformas de gama media en la nube.
- **Investigación en eficiencia de enjambres**: punto de partida para sustituir los modelos por alternativas más pequeñas y comparar la calidad de la colaboración bajo restricciones de VRAM.
- **Docencia y demostraciones de orquestación**: el repositorio contiene el script, los pesos y las instrucciones completas de instalación, lo que facilita mostrar el funcionamiento de una pipeline multi-turno con llama.cpp.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: 14,0 GB de pesos empaquetados (repo) más cachés de contexto y sobrecarga de inferencia por cada modelo; no se detalla el desglose por participante.
- GPU recomendadas: el experimento reportado se ejecutó en 2× NVIDIA T4, una por participante; otras configuraciones "pueden requerir ajustes y no necesariamente han sido probadas", según la model card.
- Cabe en GPU de consumo: no disponible confirmación; los dos modelos Q4_K_M superan la VRAM típica de una RTX 4090 (24 GB) si ambos se cargan simultáneamente con contexto amplio, aunque la model card no publica el consumo medido.
- Opciones de despliegue: llama-cpp-python con soporte CUDA; el repositorio incluye `quadswarm.py` como punto de entrada. Se requiere Python 3.10 o superior, driver NVIDIA, CUDA y huggingface-hub con psutil.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo / sistema | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| QuadSwarm (este) | 14.770.033.664 en paquete (dos GGUFs Q4_K_M) | No disponible | Sin benchmarks publicados | Apache 2.0 | Hugging Face, 0 descargas, 0 likes |
| Qwen2.5-14B-Instruct | 14 B | No disponible en la información | No disponible en la información | Apache 2.0 (modelo base) | Amplia en Hugging Face |
| Qwen3-8B-Instruct | 8 B | No disponible en la información | No disponible en la información | Apache 2.0 (modelo base) | Amplia en Hugging Face |

No se dispone de datos de benchmarks ni de comparativas con otros sistemas de enjambre multi-modelo en la información proporcionada.

## Limitaciones y advertencias

- Prototipo experimental en desarrollo activo: la model card indica explícitamente que no debe considerarse un framework generalista ni maduro.
- Solo inglés: el sistema está etiquetado únicamente con `en`, sin soporte multilingüe documentado.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad frente a un modelo único mayor.
- Repositorio con 0 descargas y 0 likes: sin validación por parte de la comunidad.
- Dependencia de una configuración hardware concreta (2× T4) que no ha sido validada en otras plataformas; una instalación de llama-cpp-python solo CPU no reproduce el experimento.
- Riesgo de alucinación inherente a la generación de modelos Qwen cuantizados en Q4_K_M, sin documentación de mitigaciones en la cadena de coordinación.
- La model card está parcialmente truncada en la información disponible: faltan secciones posteriores sobre manejo de errores, límites de contexto y uso comercial más allá de la licencia Apache 2.0.
- Riesgo de errores en cascada: cualquier incorrección del Modelo A se propaga al Modelo B y de nuevo hacia la respuesta final, dado el diseño en cadena.

## Enlaces

- Hugging Face: https://huggingface.co/CollectiveAI-Hive/Quadswarm
- Modelo base 1: https://huggingface.co/Qwen/Qwen2.5-14B-Instruct
- Modelo base 2: https://huggingface.co/Qwen/Qwen3-8B
- Repositorio Git LFS: `git clone https://huggingface.co/CollectiveAI-Hive/Quadswarm`
