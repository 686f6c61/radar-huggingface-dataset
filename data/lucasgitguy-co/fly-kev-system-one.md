# Lucasgitguy-co/Fly-Kev-System-One

## Resumen

Fly Kev System One es un clasificador de decisiones publicado por Lucasgitguy-co (usuario de Hugging Face) que combina un encoder de lenguaje congelado (Kev-0.8B, basado en Qwen3.5-0.8B) con una "circuito" biológicamente inspirado de 80 células y 1.296 aristas dirigidas, derivado de la reconstrucción del conectoma de la mosca de la fruta (Drosophila melanogaster, FlyEM MaleCNS v1.0). El modelo resuelve un problema concreto: ajustar puntuaciones por opción producidas por un modelo base para tareas de decisión estructurada (elección múltiple, sí/no y valoración ordinal).

El pipeline recibe un estado estructurado o texto compartido y produce, de forma independiente, una distribución de probabilidad sobre opciones, la probabilidad de "verdadero" para preguntas binarias y el nivel esperado (base cero) para ratings. La innovación destacada es el uso de un circuito neuronal de mosca como capa de ajuste residual sobre las puntuaciones del modelo base: la proyección estimula 32 entradas del circuito, que aplica cinco actualizaciones de tasa con inhibición divisiva y contactos excitatorios normalizados, y una proyección desde 16 células de salida genera un residual sobre la puntuación de Kev.

Es relevante porque demuestra que un ajuste extremadamente compacto (2.576 parámetros entrenados sobre las puntuaciones cacheadas de Kev) puede aportar una mejora medible de precisión (77,27 % frente a 73,12 %) en un modelo de 0,8B, con entrenamiento en CPU y sin necesitar GPU. El repositorio de Hugging Face ocupa 0,0 GB y el proyecto incluye scripts de inferencia local, servidor HTTP y entrenamiento en Modal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder congelado Kev-0.8B (base Qwen3.5-0.8B) + head de pointer + circuito de conectoma de mosca (80 nodos, 1.296 aristas) como capa residual |
| Parametros totales | No disponible (base Kev-0.8B de ~0,8B; head nuevo de 2.576 parametros entrenables) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (inferencia por defecto en CPU) |
| Idiomas soportados | en (ingles) segun tags; idiomas no disponibles en metadatos de HF |
| Licencia | MIT (codigo del bundle); Kev y Qwen base bajo Apache 2.0; conectoma bajo CC BY 4.0 |
| Formato de pesos | no disponible (se mencionan pesos base, adaptador Kev y head entrenado incluidos) |

## Arquitectura y entrenamiento

El sistema encadena tres componentes. Primero, un base congelado Qwen3.5-0.8B con el adaptador Kev, que lee la petición y produce una puntuación para cada respuesta admisible. Segundo, un head de pointer entrenado que recibe esas puntuaciones, estadísticas de distribución, tipo de pregunta, nivel ordinal (si aplica) y palabras hasheadas de las claves de opción (sin targets ni identificadores de benchmark como entrada). Tercero, el circuito biológicamente inspirado: una proyección estimula 32 entradas, cinco actualizaciones de tasa con fugas (leaky rate updates) usan contactos excitatorios normalizados, inhibición divisiva, sesgos de célula y tasas de fuga aprendidas, y una proyección desde 16 células de salida añade un residual a la puntuación de Kev. El grafo (80 nodos, 1.296 aristas dirigidas) permanece fijo durante el ajuste y el signo de fuente cero no contribuye corriente. Es una aproximación de tasa graduada; la capacidad lingüística proviene de Kev.

El entrenamiento del head y del circuito optimiza 2.576 parámetros usando 3.506 etiquetas de pregunta procedentes de dos paneles de desarrollo previos. Las preguntas que comparten grupo o ID de registro se mantienen separadas entre splits. El conjunto de validación tiene 855 preguntas y selecciona época y temperatura. El test piloto reservado y balanceado tiene 1.302 preguntas en 833 grupos (1.182 de elección, 80 de sí/no, 40 de valoración). El entrenamiento se ejecuta en Modal en una única función CPU con dos núcleos y 4 GiB de RAM, con un timeout de 20 minutos; se indica explícitamente que no hace falta GPU. Los datos del circuito provienen del snapshot JSON de FlySweeper (derivado de Fly Dino, a su vez de FlyEM MaleCNS v1.0 de HHMI Janelia y Google Research, CC BY 4.0); la dinámica por célula se apoya en el modelo de tasa de Shiu, gfly y una implementación snnTorch.

## Capacidades

- Clasificación de texto y decisión estructurada sobre un estado textual o estructurado compartido.
- Respuesta a preguntas de elección múltiple con distribución de probabilidad sobre opciones.
- Preguntas binarias sí/no con probabilidad de "verdadero" (etiqueta "noul" en la model card).
- Valoración ordinal con predicción del nivel esperado (base cero).
- Inferencia local en CPU con servidor HTTP opcional (`decide.py --port`).
- Entrenamiento reproducible en Modal o local (`train.py`).
- Idioma: inglés (según los tags del modelo).
- No se documentan capacidades de visión, audio, generación abierta de texto, tool calling ni agentes multi-paso.

## Casos de uso

- Enrutamiento de decisiones en pipelines de datos: el modelo clasifica estados estructurados con etiquetas de elección múltiple y devuelve una distribución calibrada útil para umbrales confiables.
- Validación de formularios o encuestas: las preguntas de sí/no y de valoración ordinal permiten convertir respuestas textuales en probabilidades y niveles esperados con una única pasada.
- Clasificación de incidencias: el head independiente del tipo de pregunta permite usar el mismo modelo para categorizar tickets (elección múltiple) y confirmar flags binarias (sí/no).
- Filtrado de contenido en inglés: con 0,8B de base y el head de 2.576 parámetros, se puede servir en CPU (sin GPU) para preclasificar antes de un modelo mayor.
- Evaluación comparativa de conectomas: el proyecto expone métricas (precisión top-option y Brier multiclase) que permiten comparar el circuito de mosca frente a un head lineal o a Kev sin ajuste.
- Prototipado en investigación neurocomputacional: la implementación PyTorch de tasas con fugas e inhibición divisiva sirve para reproducir experimentos de dinámica de conectoma en un grafo real de 80 nodos.
- Servicio HTTP local: `decide.py --port 8009` expone `/v1/systemone` como endpoint JSON, adecuado para pruebas en aplicaciones de escritorio o entornos sin red.
- Reentrenamiento del head: con 2.576 parámetros entrenables y puntuaciones cacheadas de Kev, es viable reajustar el head a paneles propios sin GPU.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el test piloto reservado (1.302 preguntas, 833 grupos; 1.182 de elección, 80 de sí/no, 40 de valoración), en CPU local:

| Sistema | Top-option accuracy | Brier multiclase |
|---|---|---|
| Fly Kev System One (local, CPU) | 77,27 % | 0,3100 |
| Kev (entradas congeladas, sin head) | 73,12 % | 0,3497 |
| Kev + temperatura ajustada en validación | 73,12 % | 0,3487 |

Notas: las valoraciones ordenadas usan precisión de nivel superior en esta comparación; los resultados están ponderados por pregunta; los autores advierten que no miden la ventaja frente a un head aprendido de tamaño similar con otro cableado. No se han publicado resultados de benchmarks estándar adicionales (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Inferencia por defecto en CPU; el propio pipeline declara que la inferencia corre en CPU, por lo que no requiere GPU.
- Entrenamiento del head (2.576 parámetros) en Modal con dos núcleos de CPU y 4 GiB de RAM, timeout de 20 minutos; "una GPU no es necesaria para esta etapa".
- VRAM estimada para el base de 0,8B: no disponible (no se publica; depende de cuantización y runtime).
- GPU recomendadas: no disponibles; el proyecto está orientado a CPU.
- Despliegue: script CLI `decide.py` y servidor HTTP local en el puerto 8009; requisitos en `requirements.txt` para Python 3.12. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Almacenamiento: repo de Hugging Face de 0,0 GB; los pesos base y el adaptador se mencionan como incluidos, pero no se detalla su tamaño.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Fly Kev System One | Head 2.576 + base Kev-0.8B (~0,8B) | no disponible | Clasificación de decisiones (choice, sí/no, ordinal) | MIT (bundle); Apache 2.0 (base) | Hugging Face (29 descargas) y scripts locales |
| jaredpalmer/kev-0.8b (modelo base) | ~0,8B | no disponible | Decisiones / score por opción | Apache 2.0 | Hugging Face |
| Qwen3.5-0.8B (base del encoder) | ~0,8B | no disponible | LM generalista | Apache 2.0 | Hugging Face |
| Head lineal/plugin sobre Kev | No disponible | n/a | Clasificación | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos con alternativas de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El modelo está orientado a inglés; no se documentan otros idiomas.
- Los resultados (77,27 % de top-option accuracy, Brier 0,3100) provienen de un piloto propio y los propios autores advierten que no demuestran ventaja sobre un head aprendido de tamaño similar con otro cableado.
- La independencia de los splits solo se define respecto a los datos de entrenamiento del head; la cobertura de entrenamiento del modelo padre (Kev/Qwen) es una consideración separada.
- La dinámica del circuito es una aproximación de tasa graduada con kernels densos sobre un grafo pequeño; no equivale a una simulación spiking ni a un conectoma funcional completo.
- Los datos del conectoma tienen licencia CC BY 4.0 con atribución obligatoria (HHMI Janelia, Google Research y colaboradores, vía FlySweeper y Fly Dino); el bundle también incorpora código bajo Apache 2.0 de Kev (rev. `556167b5...`, adaptador `9a45d25e...`) y Qwen (`dc7cdfe2...`).
- Uso comercial: MIT para el bundle, pero las licencias subyacentes (Apache 2.0, CC BY 4.0) imponen atribución y conservación de avisos; revisar antes de producción.
- Riesgo de alucinación y sesgos: no documentados de forma específica; el modelo reutiliza el conocimiento y posibles sesgos del base Kev/Qwen.
- El repositorio tiene 0 descargas relevante (29 descargas, 0 likes) y una licencia mixta; conviene validar el código `train.py`/`decide.py` antes de adoptarlo en producción.
- La model card menciona etiquetas de razonamiento (etiquetas think) en el ecosistema Qwen, no en esta ficha; no hay instrucciones de seguridad o mitigación documentadas.
- No se documentan longitudes de contexto ni cuantizaciones soportadas, lo que limita la planificación de despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/Lucasgitguy-co/Fly-Kev-System-One
- Modelo base Kev: https://huggingface.co/jaredpalmer/kev-0.8b
- Repositorio kev-improved: https://github.com/Gitguy268/kev-improved
- Circuito FlySweeper: https://github.com/Kaos599/fly-brain-minesweeper/blob/main/data/malecns_circuit.json
- Fly Dino: https://github.com/cobanov/flyjump
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
- Fruit-fly brain research: https://github.com/AbijahKaj/fruit-fly-brain-research
- gfly: https://github.com/SimonSaysGiveMeSmile/gfly
- Shiu model: https://github.com/philshiu/Drosophila_brain_model
- snnTorch port: https://github.com/Neuromorphicism/fly-brain-snntorch
- Awesome Fly: https://github.com/cobanov/awesome-fly
