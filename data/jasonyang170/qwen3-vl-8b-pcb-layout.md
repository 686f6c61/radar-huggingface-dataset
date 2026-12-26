# JasonYANG170/Qwen3-VL-8B-PCB-Layout

## Resumen

Qwen3-VL-8B-PCB-Layout es un adaptador LoRA publicado por el usuario JasonYANG170 sobre el modelo base multimodal Qwen/Qwen3-VL-8B-Instruct. Su proposito es asistir en la evaluacion visual de disenos de PCB (placas de circuito impreso) dentro del ecosistema EasyEDA (JLCEDA): el modelo recibe una imagen que contiene dos propuestas locales de layout o ruteo y decide cual es preferible segun criterios geometricos como separacion entre pistas, posicion de vias, numero de giros o estetica del trazado.

El adaptador no genera rutas por si mismo: trabaja sobre candidatos previamente producidos por una busqueda geometrica o un plugin de EasyEDA. La version V3 incluye el adaptador LoRA principal, dos evaluadores visuales independientes (uno para pares de lineas y otro de estetica) y un ejemplo de ruteo de una sola capa basado en busqueda geometrica.

Su relevancia es acotada pero especifica: cubre una tarea de vision aplicada al diseno electronico asistido por IA, donde los modelos generalistas suelen fallar al interpretar convenciones de layout. La model card advierte que el modelo solo procesa candidatos locales con una leyenda visual fija y no puede generar ruteo a partir de una captura completa de la placa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre Qwen3-VL-8B-Instruct (transformer multimodal con encoder visual y LLM) |
| Parametros totales | No disponible (adaptador LoRA con rango 16 sobre q_proj y v_proj de las ultimas 10 capas; el tamano del repo es 0.0 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el entrenamiento uso NF4 con doble cuantizacion y computo en BF16) |
| Idiomas soportados | zh |
| Licencia | No disponible |
| Formato de pesos | safetensors (libreria peft) |

## Arquitectura y entrenamiento

El modelo es un adaptador PEFT (LoRA) que se carga sobre Qwen/Qwen3-VL-8B-Instruct. El entrenamiento congela el encoder visual y solo actualiza parametros LoRA en las proyecciones q_proj y v_proj de las ultimas 10 capas del modelo de lenguaje, con rango 16 y alpha 32. Se uso cuantizacion NF4 con doble cuantizacion y computo en BF16. La version V3 se obtiene continuando el entrenamiento desde V2 durante dos epocas adicionales.

Los datos de entrenamiento se construyeron con la herramienta `easyeda-enhanced-pcb-skill`, que genera y verifica muestras de geometria local. Se partio de 37 disenos publicos de PCB, deduplicados a 35, agrupados por origen y caracteristicas geometricas: 25 placas para entrenamiento, 4 para validacion y 6 para test. V3 conserva 5,880 muestras de entrenamiento originales y anade 3,300 nuevas. La entrada es una imagen RGB de 448 x 448 con un candidato arriba (A) y otro abajo (B), en ventanas de 388 x 204; el modelo base reescala a 352 x 352 y se compara la puntuacion relativa del primer token de respuesta.

El repositorio incluye ademas dos evaluadores visuales independientes (uno de pares de lineas y otro de estetica) y un ejemplo de ruteo de una capa que combina busqueda geometrica con reranking visual.

## Capacidades

- Comparacion visual de pares de candidatos de layout de PCB en una imagen fija 448 x 448.
- Tareas de decision especificas indicadas por prompt: `route` (ruta en una capa que evita zonas prohibidas expandidas), `layout` (cajas de componentes sin invadir zonas prohibidas), `via` (anillo de via evitando obstaculos por capa), `layer` (elegir ruta a ambos lados de una via fija), `pair` (dos pistas de longitud igual, giros sincronos y separacion mantenida).
- Tareas de preferencia estetica: `style-lora` (preferencia estetica entre dos candidatos validos) y `style` (evaluador de estetica independiente que devuelve A, B o ? en caso de empate).
- Evaluacion individual de candidatos mediante el evaluador de pares de lineas (`pair-check`), que devuelve C si ambos superan un umbral de puntuacion o empatan.
- Razonamiento multimodal sobre imagenes con leyendas y convenciones fijas definidas en `prompts.json`.
- Soporte de tool calling, agentes o capacidades multilingues mas alla del chino: no disponible en la informacion proporcionada.

## Casos de uso

- **Reranking de candidatos en un plugin de EasyEDA**: el plugin genera dos o mas rutas candidatas con una busqueda geometrica que respeta ancho de pista y separacion minima, y el modelo compara las imagenes para elegir la mejor. Es adecuado porque las reglas geometricas producen soluciones validas pero a menudo con giros y vias suboptimas, y el modelo puntua preferencias esteticas que las reglas no capturan.
- **Verificacion de separacion entre pistas paralelas**: en tareas `pair` y `pair-check`, el modelo evalua si dos pistas mantienen distancia uniforme, giros sincronos y longitud coincidente, lo que sirve como pre-filtro antes de lanzar un DRC nativo en EasyEDA.
- **Seleccion de ubicacion de vias**: con la tarea `via`, el modelo compara posiciones de anillo de via entre dos propuestas para evitar obstaculos en cada capa, siempre que los candidatos ya hayan sido generados por geometria.
- **Asistencia a disenadores noveles**: el modelo puede exponer visualmente por que un candidato es preferible a otro, por ejemplo por menor numero de doblajes o mejor orden en las pistas, sirviendo de apoyo formativo en revisiones de layout.
- **Pre-filtrado en pipelines de generacion de PCB**: puede integrarse como paso de reranking entre la busqueda geometrica y el volcado al proyecto EDA, reduciendo el numero de candidatos que llegan al diseñador humano.
- **Evaluacion de estetica de trazado en validaciones internas**: el evaluador independiente `style` compara caracteristicas visuales de dos candidatos ya validos por reglas y permite priorizar opciones en revisiones de calidad.
- **Prototipado de ruteo en una capa**: con el ejemplo `beautiful_route.py` y un JSON de puntos fijos, obstaculos y reglas, se puede obtener una ruta en una capa con puntos de giro en milimetros antes de revisarla en EasyEDA.

## Benchmarks y rendimiento

Resultados de la comparacion entre V2 y V3 sobre las placas reservadas para test, segun la model card:

| Tarea | V2 | V3 |
|---|---:|---:|
| Tres opciones original | 910/1,200 | 1,019/1,200 |
| Tres opciones nuevas | 256/480 | 320/480 |
| Preferencia estetica, LoRA | 133/160 | 141/160 |
| Pares de dos lineas, evaluador independiente | 118/240 | 203/240 |
| Preferencia estetica, evaluador independiente | 160/160 | 160/160 |

Notas de la propia model card: V3 sigue aceptando erroneamente 116 candidatos no validos en el conjunto de tres opciones nuevas; el evaluador independiente de pares de lineas pasa de 240/240 a 235/240 en el test original; las etiquetas de estetica provienen de reglas geometricas y no de una evaluacion humana a ciegas. No hay datos de MMLU, HumanEval, GSM8K ni otros benchmarks generales publicados para este adaptador.

## Requisitos de hardware

- Entorno de referencia indicado por el autor: Python 3.13, PyTorch 2.8, CUDA 12.8 y GPU NVIDIA con soporte BF16.
- VRAM estimada: no disponible explicitamente. El adaptador LoRA sobre un modelo base de 8B en BF16 requiere del orden de 16-20 GB de VRAM en inferencia, pero esta cifra no la confirma la informacion proporcionada.
- GPU recomendadas: no disponibles en la informacion proporcionada. La model card solo exige GPU NVIDIA con BF16 y CUDA 12.8.
- Encaje en GPU de consumo: no se indica. Con cuantizacion inferior a BF16 es plausible en GPU de consumo de gama alta, pero no hay confirmacion del autor.
- Opciones de despliegue: la libreria es `peft` y el autor distribuye scripts de inferencia locales (`predict.py`, `beautiful_route.py`) que leen pesos locales y usan `hf download` para obtener los repositorios. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-VL-8B-PCB-Layout (este) | Adaptador LoRA, tamano de repo 0.0 GB | No disponible | Adaptador multimodal para layout de PCB | No disponible | Hugging Face, repositorio publico sin login |
| Qwen/Qwen3-VL-8B-Instruct | 8B (base) | No disponible | LLM multimodal general | No disponible | Hugging Face |
| Evaluadores heuristicos de DRC en EasyEDA | No aplica | No aplica | Reglas geometricas nativas | No disponible | Integrado en EasyEDA |

No se conocen otros adaptadores publicos especificos de Qwen3-VL para layout de PCB en la informacion proporcionada; la comparacion con alternativas de la misma categoria no puede elaborarse mas alla de la lista anterior.

## Limitaciones y advertencias

- El modelo solo procesa candidatos locales con una leyenda visual fija; no puede generar ruteo a partir de una captura completa de la placa.
- No sustituye a un DRC nativo: antes de escribir en el proyecto EDA hay que revisar geometria y, despues, ejecutar DRC, comprobaciones de conectividad, impedancia y tiempos.
- Sesgos o tasas de error documentadas: 116 falsos positivos en el conjunto de tres opciones nuevas de V3; el evaluador independiente de pares de lineas cae de 240/240 a 235/240.
- Las puntuaciones de estetica no deben interpretarse como probabilidad de pasar DRC.
- El idioma declarado es solo chino; el rendimiento en otros idiomas no esta documentado.
- Licencia no indicada en la informacion disponible: conviene comprobarla antes de cualquier uso comercial.
- El repositorio no contiene pesos del modelo base, proyectos originales de PCB ni el conjunto de entrenamiento completo.
- La version cargada del modelo base esta fijada a una revision concreta (`0c351dd01ed87e9c1b53cbc748cba10e6187ff3b`); otras revisiones pueden romper la compatibilidad.

## Enlaces

- Hugging Face: https://huggingface.co/JasonYANG170/Qwen3-VL-8B-PCB-Layout
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
- Paper, blog o demo adicionales: no disponibles en la informacion proporcionada.
