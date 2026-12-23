# dendriteholdings/Ingot-VII-Affine-9B

## Resumen

Ingot-VII-Affine-9B es un modelo de lenguaje de 8.953.803.264 parametros (aproximadamente 9B) publicado en formato GGUF por dendriteholdings. No es un modelo entrenado desde cero, sino la cuantizacion ganadora de un concurso en Ingot, una subred de Bittensor en la que los mineros cuantizan un modelo profesor fijo y el validador corona la copia que mas se aproxima a el. El modelo base es dendriteholdings/Affine-9B-head y los pesos son la subida literal del minero (hotkey `5F6ZHwWNoYwQtbeyNE34YYK2g4PHcsVWzDRhiynX5di3s2FR`, uid 222), sin modificaciones.

Su relevancia reside en que documenta un metodo de evaluacion objetivo para cuantizacion: la divergencia KL por token de respuesta frente al profesor en BF16, ponderada por dominio, con un valor de 0,07566 frente a 0,07901 del modelo anterior que supero. El repositorio ocupa 4,1 GB, lo que confirma una cuantizacion agresiva respecto a los ~18 GB que ocuparian los pesos en BF16.

La principal advertencia tecnica es que **no funciona con llama.cpp estandar**: requiere un fork especifico (DendriteLabs/llama.cpp) en el commit `40e2018`, con el mismo layout y tokenizador que Ingot-genesis-Affine-9B-4GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: dendriteholdings/Affine-9B-head) |
| Parametros totales | 8.953.803.264 (~9B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (un unico archivo `Ingot-VII-Affine-9B.gguf`, ~4,1 GB en repo) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (libreria: llama.cpp) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base Affine-9B-head: no se especifica si es un transformer denso, MoE o hibrido, ni el numero de capas, dimensiones de atencion o mecanismo de atencion. Tampoco hay datos sobre el dataset de entrenamiento original, numero de tokens, composicion ni si se aplico RLHF o DPO.

Lo que si esta documentado es el proceso de cuantizacion: el modelo es el resultado de un concurso de cuantizacion en la subred Ingot de Bittensor. Los mineros compiten por producir una cuantizacion del profesor (Affine-9B en BF16) que minimice la divergencia KL por token de respuesta respecto al profesor, ponderada por la proporcion de muestras de cada dominio. El modelo presentado obtuvo KL = 0,07566 en su evaluacion ganadora, frente a 0,07901 del modelo reinante al que supero. El layout y el tokenizador son identicos a los de Ingot-genesis-Affine-9B-4GB, lo que sugiere un formato GGUF personalizado no compatible con llama.cpp estandar.

## Capacidades

- Generacion de texto conversacional (pipeline_tag: text-generation, tag conversational).
- Inferencia via llama.cpp (fork DendriteLabs) con soporte de `--jinja` para plantillas de chat.
- Compatibilidad con endpoints (tag endpoints_compatible).
- No hay informacion disponible sobre razonamiento, generacion de codigo, matematicas, vision, audio, tool calling, function calling, agentes o modo thinking.
- No hay informacion disponible sobre capacidades multilingues ni sobre etiquetas think.

## Casos de uso

- **Evaluacion de tecnicas de cuantizacion**: el modelo sirve como referencia empirica de una cuantizacion de ~9B a ~4 GB con una fidelidad medida (KL 0,07566) frente al profesor BF16. Se usaria para comparar metodos de cuantizacion propios contra una linea base publicada y reproducible.
- **Investigacion en destilacion y compresion de modelos**: al estar documentado el criterio de seleccion (KL ponderada por dominio), es util como caso de estudio de como evaluar la fidelidad de una copia comprimida respecto a un profesor, mas alla de benchmarks de tarea.
- **Despliegue en entornos con VRAM limitada**: un GGUF de ~4,1 GB cabe en GPUs de consumo de 8 GB o menos y en CPU con llama.cpp, lo que permite servir generacion de texto conversacional en hardware modesto. Requiere el fork DendriteLabs, no llama.cpp estandar.
- **Reproduccion de pipelines de Bittensor/Ingot**: para participantes de la subred que necesiten ejecutar localmente el modelo coronado y verificar su comportamiento frente al profesor en los mismos dominios de evaluacion.
- **Prototipado conversacional con `llama-server`**: el comando documentado (`llama-server -m Ingot-VII-Affine-9B.gguf -ngl 99 -fa on --jinja`) levanta una API compatible con plantillas Jinja para pruebas de chat multi-turno.
- **Analisis de formatos GGUF no estandar**: como ejemplo practico de un GGUF con layout y tokenizador personalizados que exige un fork de llama.cpp, util para quien desarrolle herramientas de conversion o inspeccion de pesos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato cuantitativo es la divergencia KL frente al profesor BF16:

| Metrica | Ingot-VII-Affine-9B | Modelo reinante al que supero |
|---|---|---|
| KL(profesor ‖ modelo) por token de respuesta, ponderada por dominio | 0,07566 | 0,07901 |

Menor es mejor. No hay datos de MMLU, HumanEval, GSM8K ni de throughput o latencia.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4,1 GB de pesos en el GGUF publicado, mas overhead de contexto KV; con `-ngl 99` se descargan todas las capas a GPU.
- GPU recomendadas: cualquier GPU con 6-8 GB de VRAM o mas deberia poder cargar el modelo; no hay datos publicados de rendimiento por GPU.
- Cabe en GPU de consumo (por ejemplo, RTX 3060 12 GB, RTX 4060 8 GB, RTX 4090) segun el tamano del archivo; no se especifica cuantizacion exacta (Q4, Q5, etc.) ni calidad asociada.
- Opciones de despliegue: exclusivamente el fork DendriteLabs/llama.cpp en el commit `40e2018879d328e41cb0695ecaa862755172612c`, compilado con `-DGGML_CUDA=ON` para GPU. llama.cpp estandar no lo ejecuta. No hay informacion sobre vLLM, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No hay datos suficientes para una comparativa rigurosa: se desconocen arquitectura, contexto, licencia y benchmarks de tarea del modelo. La unica referencia disponible es el modelo con el que comparte layout y tokenizador.

| Modelo | Parametros | Formato | Contexto | KL vs profesor | Licencia |
|---|---|---|---|---|---|
| Ingot-VII-Affine-9B | ~9B (8.953.803.264) | GGUF (~4,1 GB) | no disponible | 0,07566 | no disponible |
| Ingot-genesis-Affine-9B-4GB | no disponible | GGUF | no disponible | no disponible | no disponible |
| Affine-9B-head (profesor) | ~9B | no disponible (BF16 en evaluacion) | no disponible | referencia | no disponible |

## Limitaciones y advertencias

- **Compatibilidad de runtime**: no funciona con llama.cpp estandar; exige el fork DendriteLabs/llama.cpp en el commit `40e2018`. Cualquier actualizacion del fork o cambio de layout puede romper la carga.
- **Licencia no disponible**: no se indica licencia, por lo que no se puede confirmar el uso comercial. Debe consultarse con el autor antes de cualquier despliegue en produccion.
- **Idiomas no disponibles**: se desconoce el soporte multilingue; no asumir castellano u otros idiomas.
- **Riesgo de alucinacion**: no hay datos de evaluacion de tarea ni de calibracion; al ser una cuantizacion agresiva (~4 GB para ~9B), cabe esperar degradacion respecto al profesor, aunque la KL publicada sea baja.
- **Contexto desconocido**: no se especifica la longitud de contexto, lo que impide planificar conversaciones largas o RAG con ventanas amplias.
- **Procedencia**: los pesos son la subida literal de un minero de Bittensor; el autor del repositorio actua como espejo publico, no como desarrollador del modelo.
- **Sin datos de sesgos**: no hay informacion sobre sesgos conocidos ni sobre la composicion del dataset de entrenamiento del profesor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dendriteholdings/Ingot-VII-Affine-9B
- Modelo base: https://huggingface.co/dendriteholdings/Affine-9B-head
- Modelo con layout y tokenizador compartidos: https://huggingface.co/dendriteholdings/Ingot-genesis-Affine-9B-4GB
- Fork de llama.cpp requerido: https://github.com/DendriteLabs/llama.cpp
- Commit de evaluacion: https://github.com/DendriteLabs/llama.cpp/commit/40e2018879d328e41cb0695ecaa862755172612c
