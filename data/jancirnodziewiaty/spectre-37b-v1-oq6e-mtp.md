# jancirnodziewiaty/Spectre-37B-v1-oQ6e-mtp

## Resumen

Spectre-37B-v1-oQ6e-mtp es una version cuantizada en precision mixta del modelo TheDrummer/Spectre-37B-v1, publicada por el usuario jancirnodziewiaty. La cuantizacion se ha realizado con la herramienta oQ (oMLX v0.8.5.dev1), orientada a la libreria MLX de Apple, y combina capas en 6 bits afines (grupo 64), 8 bits afines y BF16 para lograr un promedio efectivo de 6,957 bits por peso sobre el checkpoint completo.

El checkpoint ocupa 32,7 GB en disco (30,453 GiB de almacenamiento logico de pesos) y agrupa tres componentes: el modelo de lenguaje (36,561B parametros logicos), el codificador visual (0,570B) y una cabeza MTP (0,470B). Ademas incorpora un modelo drafter para decodificacion especulativa, TheDrummer/Artemis-31B-v1.2-MTP, lo que habilita multi-token prediction durante la inferencia.

Su relevancia practica es acotada pero concreta: permite ejecutar un modelo de 37,6B parametros con vision en equipos Apple Silicon con memoria unificada, reduciendo el peso de 16 bits a aproximadamente 7 bits sin perder las capas mas sensibles. Al estar etiquetado con `gemma4` como arquitectura base, se trata de un derivado de la familia Gemma 4, aunque la model card no detalla la ficha tecnica original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Gemma 4 (tag `gemma4`), con cabeza MTP y modulo de vision |
| Parametros totales | 37,600B (36,561B lenguaje, 0,570B vision, 0,470B MTP head) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Precision mixta: 6-bit afines grupo 64 (87,525% de pesos), 8-bit afines grupo 64 (9,707%), BF16 (2,768%); promedio efectivo 6,957 bits/peso |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | MLX safetensors (repo de 32,7 GB; 30,453 GiB de pesos) |

## Arquitectura y entrenamiento

La model card solo documenta el proceso de cuantizacion, no el entrenamiento original. El modelo deriva de TheDrummer/Spectre-37B-v1, etiquetado como `gemma4`, lo que apunta a una arquitectura transformer de la familia Gemma 4 con un modulo de vision de 0,570B parametros y una cabeza MTP (multi-token prediction) de 0,470B. No se dispone de informacion sobre numero de tokens de entrenamiento, composicion del dataset ni uso de RLHF o DPO en la informacion proporcionada.

La innovacion destacable es la cuantizacion mixta de oQ: se asignan 6 bits afines (grupo 64) al 87,5% de los pesos y se reservan 8 bits afines y BF16 para las capas mas sensibles, consiguiendo 6,50 y 8,50 bits efectivos respectivamente. Ademas, el checkpoint incluye el drafter TheDrummer/Artemis-31B-v1.2-MTP, que habilita decodificacion especulativa con prediccion de varios tokens por paso, reduciendo la latencia de generacion en MLX.

## Capacidades

- Generacion de texto autoregresiva en formato MLX safetensors.
- Procesamiento de imagenes mediante el modulo de vision incluido (0,570B parametros), lo que sugiere capacidades multimodales texto-imagen.
- Multi-token prediction y decodificacion especulativa mediante la cabeza MTP y el drafter Artemis-31B-v1.2-MTP.
- Soporte de cuantizacion en 6 y 8 bits con grupo 64, pensado para inferencia en memoria unificada de Apple Silicon.
- Tool calling, function calling, agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles.
- Modo de razonamiento explicito o flags de thinking: no disponible.

## Casos de uso

- Inferencia local en Mac con Apple Silicon: ejecutar un modelo de 37,6B en un Mac Studio o MacBook Pro con memoria unificada suficiente, aprovechando MLX y la cuantizacion de ~7 bits para reducir el footprint frente a BF16.
- Aplicaciones de vision por computador en local: clasificacion, descripcion o VQA de imagenes combinando el codificador visual de 0,570B con el modelo de lenguaje.
- Generacion de texto con baja latencia: usar el drafter MTP (Artemis-31B-v1.2-MTP) para decodificacion especulativa en tareas interactivas de chat o autocompletado.
- Prototipado de asistentes multimodales sin GPU dedicada: el formato MLX permite desarrollar y probar en portatiles Apple sin depender de CUDA ni de servicios en la nube.
- Experimentacion con tecnicas de cuantizacion: el checkpoint sirve como referencia para comparar precision mixta (6/8/BF16) frente al modelo base en tareas de evaluacion propias.
- Investigacion sobre multi-token prediction: permite estudiar el impacto del drafter MTP en throughput y calidad frente a una decodificacion autoregresiva estandar.
- Despliegue educativo o de laboratorio: un modelo de escala 37B con vision y cuantizado es util para cursos y pruebas internas en hardware de consumo sin exponer datos a APIs externas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Almacenamiento: 32,7 GB en disco para el repositorio completo; los pesos logica suponen 30,453 GiB.
- Memoria para inferencia: al menos ~31 GiB de memoria unificada para cargar el checkpoint completo en MLX; en la practica se recomienda 64 GB o mas en Apple Silicon para dejar margen para KV cache y activaciones.
- Hardware objetivo: Apple Silicon (M1/M2/M3/M4 Max o Ultra, Mac Studio). El formato es MLX, por lo que no es directamente ejecutable en GPU NVIDIA o AMD sin conversion.
- GPU consumer: no aplica de forma directa; en GPUs de consumo tipo RTX 4090 (24 GB) no cabe el checkpoint completo sin cuantizacion adicional o descarga a disco.
- Opciones de despliegue: libreria MLX y servidor oMLX; no se indica compatibilidad directa con vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput: no disponibles; el autor menciona la inclusion de un drafter MTP para mejorar la generacion, pero no aporta cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion | Formato | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| jancirnodziewiaty/Spectre-37B-v1-oQ6e-mtp | 37,600B logicos | ~6,957 bits/peso (mixta 6/8/BF16) | MLX safetensors | no disponible | no disponible | Hugging Face, 46 descargas |
| TheDrummer/Spectre-37B-v1 (base) | ~37,6B (sin cuantizar) | sin cuantizar | safetensors (BF16) | no disponible | no disponible | Hugging Face |
| TheDrummer/Artemis-31B-v1.2-MTP (drafter) | ~31B | no aplica (drafter) | safetensors | no disponible | no disponible | Hugging Face |

Otros modelos comparables de la misma categoria no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a ~7 bits/peso puede degradar calidad en tareas sensibles frente al modelo base en BF16; no se publican evaluaciones comparativas.
- No hay datos de longitud de contexto, idiomas soportados ni licencia, lo que impide evaluar su idoneidad para produccion comercial.
- El modelo esta atado al ecosistema MLX (Apple): no es utilizable directamente en entornos CUDA ni en la mayoria de suite de inferencia convencionales.
- El repositorio tiene un uso muy bajo (46 descargas, 0 likes), por lo que no hay evidencia externa de calidad ni reportes de bugs.
- No se documenta manejo de sesgos, alucinaciones ni comportamiento multilingue.
- El alcance de los recuentos de parametros no esta verificado por el autor y no debe tomarse como base para calcular requisitos de VRAM.
- La etiqueta `gemma4` sugiere herencia arquitectonica de Gemma, pero no se confirma en la ficha ni se detalla la licencia efectiva de los pesos derivados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jancirnodziewiaty/Spectre-37B-v1-oQ6e-mtp
- Modelo base original: https://huggingface.co/TheDrummer/Spectre-37B-v1
- Drafter MTP incluido: https://huggingface.co/TheDrummer/Artemis-31B-v1.2-MTP
- Herramienta de cuantizacion oQ (oMLX): https://github.com/jundot/omlx
