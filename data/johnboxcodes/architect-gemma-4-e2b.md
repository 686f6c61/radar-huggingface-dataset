# johnboxcodes/architect-gemma-4-e2b

## Resumen

Architect Gemma 4 E2B es un ajuste fino mediante LoRA del modelo google/gemma-4-E2B-it, desarrollado por el usuario johnboxcodes, orientado a tareas de diseno de sistemas y arquitectura de software. Resuelve un problema concreto: dotar a un modelo pequeno de la capacidad de comportarse como un arquitecto de soluciones, formulando preguntas sobre escala, latencia y datos antes de proponer un diseno, generando diagramas UML en Mermaid, revisando disenos existentes y leyendo diagramas de arquitectura a partir de imagenes para convertirlos en descripciones tecnicas.

El modelo se distribuye en formato safetensors (pesos completos) y GGUF (cuantizaciones Q4_K_M de 3,4 GB y Q8_0 de 4,9 GB), ademas del adaptador LoRA aislado (rank 128) y un fichero mmproj-f16.gguf necesario para el procesamiento de imagenes en llama.cpp. Soporta un pipeline image-text-to-text, lo que le permite recibir diagramas como entrada visual ademas de texto.

Su relevancia actual radica en que demuestra que un ajuste fino especializado sobre un modelo base pequeno puede cubrir un nicho tecnico concreto (arquitectura de software y UML) con una huella de recursos reducida, ejecutable en un portatil mediante llama.cpp con cuantizacion de 4 bits. El autor es explicito sobre sus limitaciones: el modelo afirma hechos incorrectos con confianza y debe usarse como interlocutor de contraste, no como autoridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Gemma 4 E2B con adaptador LoRA, rank 128) |
| Parametros totales | No disponible (el recuento no esta verificado; no se infiere del tamano de pesos) |
| Parametros activos | No disponible |
| Longitud de contexto | Hasta 16384 tokens en la configuracion de llama-server recomendada por el autor |
| Tipos de cuantizacion | Q4_K_M (3,4 GB), Q8_0 (4,9 GB), pesos completos en safetensors |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF, adaptador LoRA (rank 128) |
| Modelo base | google/gemma-4-E2B-it |
| Pipeline | image-text-to-text |
| Libreria | transformers |
| Tamano del repositorio | 61,0 GB |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del modelo base google/gemma-4-E2B-it mediante LoRA (rank 128). No se dispone de informacion detallada sobre la arquitectura interna del modelo base mas alla de que se trata de una familia de transformers multimodal (image-text-to-text). El ajuste se realizo sin texto de sistema y sin modo de pensamiento; la plantilla de chat descarta texto de sistema superior a 40 caracteres. El modelo no fue entrenado para usar herramientas (tool calling).

Los datos de entrenamiento no estan documentados en la informacion disponible: no se indica el numero de tokens, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. El autor menciona varias iteraciones de entrenamiento (una segunda ronda con rank 32 no recomendada, una quinta ronda experimental y una version anterior bajo la etiqueta round-3). Se incluye un directorio `fifth-training/` descrito como experimento con mejor rendimiento en imagenes con el fichero de 4 bits pero peor en revisiones. El repositorio incluye codigo y resultados de evaluacion en los directorios `results/` y `code/`.

## Capacidades

- Generacion de disenos de sistemas: ante una peticion como "disena Twitter", formula primero preguntas sobre escala, latencia y datos, y luego propone un diseno con cifras, diagrama textual, compromisos y casos de fallo.
- Generacion de diagramas UML en sintaxis Mermaid, con validacion de que el tipo de UML sea correcto y el codigo sea valido.
- Revision de disenos: analiza un diseno pegado por el usuario y detecta fallos (planted faults), aunque con tasas de exito limitadas (44% en el modelo solo, 62% con reglas en la aplicacion de chat).
- Respuesta a preguntas arquitectonicas concretas como "necesitamos Kafka?".
- Lectura de diagramas de arquitectura desde imagenes: convierte diagramas en descripciones tecnicas, detecta flechas y nombres de componentes.
- Capacidades multimodal image-text-to-text heredadas del modelo base.
- Conversacion multi-turno en ingles.
- No dispone de soporte de tool calling ni fue entrenado para ello.
- No dispone de modo de pensamiento (thinking mode); el autor indica que se entreno sin thinking.
- Capacidades multilingues: solo ingles.

## Casos de uso

- Formacion y mentoría en arquitectura de software: el modelo actua como interlocutor que pregunta por requisitos antes de proponer un diseno, lo que resulta util para ensenar a desarrolladores junior a estructurar el analisis de sistemas.
- Generacion rapida de diagramas UML en Mermaid: un equipo puede solicitar diagramas de clases, secuencia o componentes en sintaxis Mermaid e integrarlos directamente en documentacion Markdown o wikis, gracias a la validacion del codigo Mermaid.
- Revision preliminar de disenos en code review de arquitectura: el modelo puede recibir un diseno existente y senalar posibles fallos, usando los resultados como lista de preguntas a verificar por un arquitecto humano (el autor advierte que el 40% de las alertas sobre disenos correctos pueden ser falsos positivos).
- Documentacion de diagramas existentes: convertir diagramas de arquitectura en imagenes a descripciones tecnicas en texto, util para documentar sistemas legados cuyos diagramas solo existen como imagenes. El rendimiento es adecuado para diagramas con hasta 8 flechas (F1 0,73) y decae con mas flechas (F1 0,46).
- Apoyo en decisiones tecnicas puntuales: responder preguntas del tipo "necesitamos Kafka?" o "exactly-once" con razonamiento estructurado, usando el modelo como sparring partner para contrastar opiniones.
- Despliegue en portatil o entorno con recursos limitados: con el fichero Q4_K_M de 3,4 GB y llama.cpp, un desarrollador puede ejecutar el modelo localmente para consultas de diseno sin depender de servicios en la nube.
- Generacion de propuestas de diseno con cifras: el modelo produce disenos con numeros y estimaciones (93% de sumas correctas en disenos completos en las pruebas del autor), util para borradores iniciales que luego se refinan.

## Benchmarks y rendimiento

Los datos provienen de evaluaciones propias del autor con preguntas no vistas en el entrenamiento, usando el fichero de 4 bits y promedio de tres ejecuciones. La evaluacion emplea codigo plano, sin juez modelo. El autor advierte que entre 14 y 29 preguntas por habilidad hacen que pocos puntos de diferencia carezcan de significancia.

| Habilidad | Version anterior | Version actual |
|---|---:|---:|
| Dibuja el tipo de UML correcto | 85% | 90% |
| Codigo UML valido | 77% | 85% |
| Reconoce un buen diseno como bueno | 91% | 96% |
| Encuentra fallos plantados | 39% | 44% |
| Diagrama valido en respuestas de decision | 92% | 92% |
| Convierte un diagrama sin cambiar una flecha | 80% | 73% |
| Admite una etiqueta ilegible | 0% | 38% |
| Flechas en imagenes dificiles (F1) | 66% | 68% |
| Flechas en 14 diagramas reales (F1) | 45% | 49% |
| Nombres en 14 diagramas reales (F1) | 79% | 84% |
| Mantiene los limites duros del usuario | 98% | 95% |
| Sumas correctas en disenos completos | 90% | 93% |
| Nombra cuatro casos de fallo | 90% | 98% |
| Termina respuestas "exactly once" sin dar vueltas (3 preguntas) | 78% | 89% |

Prueba antigua con 24 sistemas, una ejecucion cada uno:

| Criterio | Version anterior | Version actual |
|---|---:|---:|
| Formula preguntas primero | 23 de 24 | 24 de 24 |
| Todas las sumas correctas | 20 de 24 | 17 de 24 |
| Usa los numeros del usuario | 21 de 24 | 23 de 24 |
| Cubre lo esencial (por palabras) | 18 de 24 | 20 de 24 |
| No da vueltas | 23 de 24 | 23 de 24 |
| Nombra un icono de nube | 24 de 24 | 23 de 24 |

Prueba ampliada con 53 diagramas draw.io de 36 proyectos publicos (27 de diciembre de 2026): la aplicacion encuentra el 48% de las flechas y el 74% de las flechas declaradas son correctas (promedio de dos ejecuciones). Hasta 8 flechas el rendimiento es bueno (F1 0,73); con mas de 8 flechas es pobre (F1 0,46). El fichero de 4 bits encuentra el 40%.

El autor advierte que la fuerza del nuevo entrenamiento se eligio sobre otras preguntas, pero ambas pruebas se usaron en versiones anteriores y las imagenes nuevas se generaron para parecerse a los diagramas reales, por lo que las cifras favorecen ligeramente al modelo. En un diagrama real, la clave de respuestas omitio dos flechas; ambas columnas usan la clave corregida.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3,4 GB con el fichero Q4_K_M (GGUF) y 4,9 GB con Q8_0; el fichero mmproj-f16.gguf anade requisitos adicionales para el procesamiento de imagenes.
- GPU recomendadas: no se especifican en la informacion disponible; el autor indica que el fichero Q4_K_M de 3,4 GB esta pensado para llama.cpp en un portatil.
- Cabe en GPU de consumo: si, en tarjetas con al menos 4 GB de VRAM para Q4_K_M (el autor lo describe como ejecutable en un portatil con llama.cpp).
- Opciones de despliegue: transformers (pesos completos en safetensors), llama.cpp / llama-server (GGUF con mmproj para imagenes). El comando recomendado por el autor es: `llama-server -hf johnboxcodes/architect-gemma-4-e2b:Q4_K_M --jinja --reasoning off --temp 0.4 --top-p 0.95 -c 16384`.
- Latencia y throughput estimados: no disponible.
- La parte de vision solo esta disponible en la aplicacion de chat y no en el fichero del modelo ejecutado en solitario.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. El modelo base google/gemma-4-E2B-it es la referencia natural, pero no se han facilitado sus especificaciones ni resultados de benchmarks para establecer una comparacion cuantitativa. Tampoco se han identificado otros ajustes finos de la misma categoria y tamano en la informacion disponible.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| johnboxcodes/architect-gemma-4-e2b | No disponible | Hasta 16384 tokens | Apache 2.0 | Hugging Face (9386 descargas) | Ajuste LoRA sobre Gemma 4 E2B, especializado en diseno de sistemas |
| google/gemma-4-E2B-it | No disponible | No disponible | No disponible en la informacion | Hugging Face | Modelo base |
| Alternativas de la misma categoria | No disponible | No disponible | No disponible | No disponible | No identificadas en la informacion |

## Limitaciones y advertencias

- El autor advierte explicitamente: "Es un modelo pequeno. Afirma hechos incorrectos con confianza. Usalo como interlocutor de contraste, no como autoridad."
- Riesgo de alucinacion: el modelo afirma hechos incorrectos con seguridad; los disenos generados deben verificarse por un arquitecto humano.
- Revision de disenos debil: encuentra el 44% de los fallos plantados en solitario y el 62% con las reglas de la aplicacion de chat (sobre lo que muestra el dibujo), con un 40% de falsos positivos sobre disenos correctos (algunos realmente tienen el fallo, por lo que deben leerse como preguntas).
- Lectura de diagramas reales debil: con 53 diagramas reales encuentra el 48% de las flechas y el 74% de las flechas declaradas son correctas; con mas de 8 flechas el rendimiento es pobre (F1 0,46). En la prueba anterior de 14 diagramas, casi la mitad de las flechas se pierden y una de cada tres flechas marcadas como "seguras" era incorrecta.
- El fichero de 4 bits es mas debil en lectura de imagenes (encuentra el 40% de las flechas) y en revisiones que la quinta iteracion experimental.
- Idioma: solo ingles; no se documenta soporte multilingue.
- Contexto limitado a 16384 tokens en la configuracion recomendada.
- Sin soporte de tool calling ni de modo de pensamiento; la plantilla de chat descarta texto de sistema superior a 40 caracteres.
- La parte de vision solo esta disponible en la aplicacion de chat, no en el fichero del modelo ejecutado en solitario.
- Restricciones de licencia: Apache 2.0 (uso comercial permitido), aunque el modelo base google/gemma-4-E2B-it tiene su propia licencia que debe verificarse; no se dispone de datos de la licencia del modelo base en la informacion proporcionada.
- El tamano del repositorio (61,0 GB) es grande debido a la inclusion de multiples artefactos (pesos completos, GGUF, adaptadores, experimentos); para despliegue en produccion conviene descargar solo el fichero necesario.
- Los resultados de benchmarks provienen de evaluaciones del propio autor con muestras pequenas (14 a 29 preguntas por habilidad) y posibles sesgos de seleccion de datos de prueba; pocos puntos de diferencia no son significativos.
- El directorio `adapter-second-training-alone/` no se recomienda (experimento antiguo, rank 32).
- El directorio `fifth-training/` es un experimento con mejor rendimiento en imagenes con el fichero de 4 bits pero peor en revisiones.

## Enlaces

- Hugging Face: https://huggingface.co/johnboxcodes/architect-gemma-4-e2b
- Aplicacion de chat (Space): https://huggingface.co/spaces/johnboxcodes/solutions-architect
- Version anterior (tag round-3): https://huggingface.co/johnboxcodes/architect-gemma-4-e2b/tree/round-3
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Demo en video: https://huggingface.co/johnboxcodes/architect-gemma-4-e2b/resolve/main/demo-3.mp4
- Poster del video: https://huggingface.co/johnboxcodes/architect-gemma-4-e2b/resolve/main/demo-3.jpg
- Resultados y codigo de evaluacion: directorios `results/` y `code/` dentro del repositorio de Hugging Face
