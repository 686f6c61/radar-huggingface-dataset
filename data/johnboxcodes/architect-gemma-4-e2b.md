# johnboxcodes/architect-gemma-4-e2b

## Resumen
Architect-gemma-4-e2b es un ajuste fino mediante LoRA de google/gemma-4-E2B-it orientado a tareas de arquitectura de software: diseno de sistemas, revision de arquitecturas, generacion de UML en Mermaid y lectura de diagramas en imagen. Lo desarrolla el usuario johnboxcodes y se publica como un adaptador sobre el modelo base de Google, con pesos completos en safetensors y versiones GGUF para llama.cpp.

El modelo resuelve un nicho concreto: asistir a desarrolladores y equipos de plataforma como interlocutor tecnico en preguntas del tipo "disena Twitter" o "necesitamos Kafka?", pidiendo primero requisitos de escala y latencia, y respondiendo con numeros, diagramas de texto y analisis de compromisos. Es relevante porque demuestra que un modelo pequeno (base E2B) puede adquirir habilidades de arquitectura con datos curados y LoRA, reduciendo el coste frente a modelos de mayor tamano.

El proyecto es muy reciente (creado el 26 de diciembre de 2026), con 0 descargas y 0 likes en Hugging Face, y el propio autor advierte que es un modelo pequeno que "afirma hechos erroneos con confianza". El alcance de parametros no esta verificado en la ficha de Hugging Face, por lo que no se infiere tamano de pesos ni VRAM a partir de ese dato.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con adaptador LoRA sobre las capas de lenguaje de Gemma 4 E2B; parte de vision sin cambios |
| Parametros totales | No disponible (el recuento de parametros de Hugging Face no esta verificado) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible en la ficha; el autor recomienda `-c 16384` en llama.cpp |
| Tipos de cuantizacion | Q4_K_M (3.4 GB), Q8_0 (4.9 GB); pesos completos en safetensors; adapter LoRA rank 64 y rank 32 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF (con `mmproj-f16.gguf` para vision y directorios `adapter/`) |

## Arquitectura y entrenamiento
El modelo parte de google/gemma-4-E2B-it y aplica LoRA unicamente sobre las capas de lenguaje, dejando intacta la parte de vision. Se entrenaron dos adaptadores en una RTX 5090 con 6.544 y 13.586 filas respectivamente; el segundo aprendio habilidades nuevas pero perdio algunas antiguas, por lo que el modelo publicado es una mezcla: 30% del primer entrenamiento y 70% del segundo (el adaptador de la segunda ronda, de rank 32, tambien se publica pero no se recomienda). El adaptador principal tiene rank 64.

Las conversaciones de entrenamiento fueron generadas por Qwen4-35B-A3B y verificadas por codigo, y el conjunto de datos no esta publicado. El corpus se construye sobre registros de decisiones de arquitectura (CC BY 4.0), propuestas de mejora de Kubernetes y arquitecturas de referencia de SAP (Apache 2.0), libros abiertos como .NET architecture guides, The System Design Primer, The Twelve-Factor App y The Architecture of Open Source Applications, preguntas y respuestas parafraseadas sobre ideas de Designing Data-Intensive Applications, e imagenes del Software Architecture Dataset (Open Database Licence) junto con diagramas generados por codigo. Se entreno sin texto de sistema y sin modo de razonamiento; la plantilla de chat descarta textos de sistema de mas de 40 caracteres y no se entreno para uso de herramientas. El autor no indica uso de RLHF o DPO.

## Capacidades
- Generacion de disenos de sistemas a partir de requisitos en lenguaje natural, con cifras, diagramas de texto, compromisos y casos de fallo.
- Plantear preguntas previas sobre escala, latencia y datos antes de disenar.
- Generacion de UML en Mermaid, seleccionando el tipo de diagrama adecuado.
- Revision de disenos pegados por el usuario y detectacion de fallos plantados.
- Respuestas a preguntas de decision del estilo "necesitamos Kafka?" con diagrama valido.
- Conversion de diagramas sin cambiar las flechas.
- Lectura de diagramas de arquitectura a partir de imagenes (pipeline image-text-to-text).
- Capacidades multilingues limitadas: solo ingles.
- No dispone de modo de pensamiento (thinking) ni de tool calling/function calling; el autor indica que no se entreno para herramientas.
- Capacidad conversacional multi-turno.

## Casos de uso
- Diseno inicial de sistemas: un desarrollador plantea un caso ("disena Twitter") y el modelo devuelve una propuesta con requisitos, cifras y compromisos. Es adecuado porque se entreno especificamente para preguntar por escala antes de disenar.
- Revision de arquitecturas en revisiones de diseno: pegar un diseno existente para que busque fallos. Con la cautela de que solo detecta aproximadamente 4 de cada 10 fallos plantados.
- Generacion de diagramas UML en Mermaid: el modelo dibuja el tipo correcto de diagrama y produce codigo valido en la mayoria de los casos, integrable en documentacion o wikis.
- Documentacion de decisiones tecnicas: responde a preguntas de decision con diagramas validos, util para preparar ADRs.
- Extraccion de diagramas desde capturas o imagenes: lee diagramas de arquitectura en imagen con `mmproj-f16.gguf`; util para digitalizar pizarras o capturas, aunque el F1 en diagramas reales es bajo (~44-49%).
- Conversor de diagramas: transformar un diagrama a otro formato sin cambiar flechas, para migraciones de documentacion.
- Formacion o entrevistas tecnicas: usar el modelo como sparring partner para practicar diseno de sistemas, con la advertencia de que puede afirmar hechos erroneos con seguridad.

## Benchmarks y rendimiento
Resultados publicados por el autor sobre preguntas fuera del conjunto de entrenamiento, con el archivo en 4 bits y media de tres ejecuciones. Entre 14 y 29 preguntas por habilidad, por lo que diferencias de pocos puntos no son significativas.

| Habilidad | Antes (ronda 2) | Este modelo |
|---|---:|---:|
| Dibuja el tipo de UML correcto | 0% | 85% |
| Codigo UML valido | 4% | 77% |
| Dice que un buen diseno es bueno | 24% | 91% |
| Encuentra fallos plantados | 38% | 39% |
| Diagrama valido en respuestas de decision | 37% | 92% |
| Convierte un diagrama sin cambiar una flecha | 55% | 80% |
| Admite una etiqueta ilegible | 0% | 0% |
| Flechas en imagenes dificiles (F1) | 63% | 66% |
| Flechas en 14 diagramas reales (F1) | 49% | 44% |
| Nombres en 14 diagramas reales (F1) | 83% | 79% |
| Mantiene los limites duros del usuario | 100% | 98% |
| Sumas correctas en disenos completos | 91% | 90% |
| Nombra cuatro casos de fallo | 95% | 90% |
| Termina respuestas de "exactly once" sin dar vueltas (3 preguntas) | 100% | 78% |

Prueba antigua con 24 sistemas, una ejecucion cada uno:

| Criterio | Antes (ronda 2) | Este modelo |
|---|---:|---:|
| Pregunta primero | 24 de 24 | 23 de 24 |
| Todas las sumas correctas | 18 de 24 | 20 de 24 |
| Usa los numeros del usuario | 24 de 24 | 21 de 24 |
| Cubre lo esencial (por palabras) | 18 de 24 | 18 de 24 |
| No da vueltas | 24 de 24 | 23 de 24 |
| Nombra un icono de nube | 22 de 24 | 24 de 24 |

El autor advierte que esta version se eligio con ayuda de la prueba antigua, por lo que esas cifras la favorecen ligeramente.

## Requisitos de hardware
- El tamano de pesos no se infiere de la ficha; el autor publica archivos GGUF concretos: Q4_K_M de 3.4 GB y Q8_0 de 4.9 GB, mas `mmproj-f16.gguf` para vision.
- Con Q4_K_M de 3.4 GB, cabe holgadamente en GPUs de consumo con 8 GB o mas de VRAM; con Q8_0 de 4.9 GB, se recomienda 8 GB o mas, especialmente si se cargan imagenes.
- GPU recomendadas: el autor entreno en RTX 5090; para inferencia no se especifican modelos concretos, pero por tamano de archivo es apta para RTX 3060, RTX 4060, RTX 4090 y similares; en A100/H100 sobra con holgura.
- Despliegue: llama.cpp mediante `llama-server` (archivo Q4_K_M probado por el autor), transformers para pesos safetensors y servidores compatibles con endpoints. No se indica soporte probado de vLLM, TGI u Ollama.
- Comando recomendado por el autor: `llama-server -hf johnboxcodes/architect-gemma-4-e2b:Q4_K_M --jinja --reasoning off --temp 0.4 --top-p 0.95 -c 16384`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
No se dispone de comparativas con otros modelos especializados en arquitectura de software en la informacion proporcionada. Como referencia de base, el modelo se construye sobre google/gemma-4-E2B-it (licencia y specs no detalladas aqui) y añade habilidades especificas via LoRA.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| johnboxcodes/architect-gemma-4-e2b | No disponible (basado en Gemma 4 E2B) | No disponible (recomendado 16384 en llama.cpp) | Ver tabla de benchmarks | Apache 2.0 | HF (0 descargas, 0 likes) |
| google/gemma-4-E2B-it | No disponible | No disponible | No disponible | No disponible en la informacion | HF |
| Alternativas de la misma categoria | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias
- El autor advierte explicitamente: "es un modelo pequeno; afirma hechos erroneos con confianza; usalo como sparring partner, no como autoridad".
- Revisiones: solo encuentra aproximadamente 4 de cada 10 fallos plantados.
- Diagramas reales densos: mas de la mitad de las flechas son erroneas o faltan; F1 de flechas cae al 44% en diagramas reales.
- No admite etiquetas ilegibles: 0% de reconocimiento de ilegibilidad, tanto antes como despues del entrenamiento.
- Aritmetica: las sumas son mayormente correctas pero puede confundir una media con un pico o ignorar picos indicados.
- Preguntas de "exactly once": 2 de 9 respuestas se repitieron hasta cortarse; el autor recomienda preguntar de nuevo.
- No hay evaluacion humana de si los disenos son sensatos: las pruebas cubren forma, limites, sumas y lectura.
- La plantilla de chat descarta textos de sistema de mas de 40 caracteres; no se entreno con ellos.
- No soporta tool calling ni function calling; no tiene modo de pensamiento (thinking).
- Solo ingles.
- Muchos benchmarks se hicieron con 14-29 preguntas y con el conjunto de validacion que sirvio para elegir el modelo, lo que introduce sesgo optimista.
- El conjunto de datos de entrenamiento no es publico; los autores de las obras usadas no han respaldado el modelo.
- Stars/descargas: 0 descargas y 0 likes, lo que indica que es un proyecto muy reciente y poco validado por la comunidad.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/johnboxcodes/architect-gemma-4-e2b
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Demo (chat app): https://huggingface.co/spaces/johnboxcodes/solutions-architect
- Corpus de architecture decision records: https://doi.org/10.5281/zenodo.21464514
- Kubernetes enhancement proposals: https://github.com/kubernetes/enhancements
- SAP architecture center: https://github.com/SAP/architecture-center
- Microsoft .NET architecture docs: https://github.com/dotnet/docs
- Microsoft code-with-engineering-playbook: https://github.com/microsoft/code-with-engineering-playbook
- The System Design Primer: https://github.com/donnemartin/system-design-primer
- The Twelve-Factor App: https://github.com/twelve-factor/twelve-factor
- Kubernetes documentation repo: https://github.com/kubernetes/website
- The Architecture of Open Source Applications: https://aosabook.org
- Software Architecture Dataset: https://www.kaggle.com/datasets/carlosrian/software-architecture-dataset
- Generador de datos (Qwen4-35B-A3B): https://huggingface.co/Qwen/Qwen4-35B-A3B
