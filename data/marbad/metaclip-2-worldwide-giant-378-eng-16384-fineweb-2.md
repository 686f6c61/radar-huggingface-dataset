# MarBad/metaclip-2-worldwide-giant-378-eng-16384-fineweb-2

## Resumen

metaclip-2-worldwide-giant-378-eng-16384-fineweb-2 es una variante del modelo multimodal MetaCLIP 2 Worldwide Giant 378 de Meta (facebook), publicada por el usuario MarBad. Se trata de un ajuste fino del modelo base en el que unicamente se ha recortado el vocabulario del tokenizador de texto, reduciendolo a los 16.384 tokens mas frecuentes segun el corpus fineweb-2 en ingles. El resto de los pesos del modelo es identico al original.

El modelo base es un CLIP de escala "giant" con resolucion de imagen de 378 pixeles, orientado a la alineacion entre texto e imagen en un espacio latente compartido. La variante publicada mantiene esa misma arquitectura y esos mismos pesos, pero con un vocabulario de texto mucho mas compacto, lo que reduce el tamano de la matriz de embeddings y puede abaratar el coste de inferencia en tareas que solo requieren texto en ingles.

La relevancia de esta ficha es acotada: no se trata de un modelo nuevo con capacidades adicionales, sino de una compresion del vocabulario de un CLIP existente. Es util para quien quiera desplegar un CLIP de imagen-texto con un tokenizador mas pequeno y un sesgo claro hacia el ingles, a costa de perder cobertura de vocabulario fuera de ese idioma. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y no se declara licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CLIP multimodal (torre de vision + torre de texto), base facebook/metaclip-2-worldwide-giant-378 |
| Parametros totales | 2.498.083.456 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se declaran variantes GGUF ni cuantizadas) |
| Idiomas soportados | no disponible oficialmente; el vocabulario se ha recortado sobre fineweb-2 en ingles, por lo que el sesgo es hacia el ingles |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de MetaCLIP 2, un modelo de tipo CLIP entrenado con pares imagen-texto para producir embeddings alineados en un espacio comun. El modelo base es la variante "worldwide giant" con resolucion de imagen de 378 pixeles. La unica modificacion introducida en esta publicacion es el recorte del vocabulario del tokenizador de texto a 16.384 tokens, seleccionados como los mas frecuentes en el corpus fineweb-2 en ingles. No se ha reentrenado la torre de vision ni el resto de la torre de texto: segun la model card, los textos cuyos tokens estan completamente cubiertos por el nuevo vocabulario producen exactamente los mismos vectores que el modelo base.

No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base, la composicion exacta del dataset, ni si hubo etapas de RLHF o DPO (en un CLIP estas etapas no son habituales). Tampoco se documenta en la model card el proceso de seleccion de los 16.384 tokens mas alla de la referencia a fineweb-2 en ingles. No se declaran innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de embeddings de imagen y de texto alineados en un espacio comun (retrieval imagen-texto y texto-imagen).
- Clasificacion zero-shot de imagenes mediante prompts de texto.
- Similitud imagen-texto para busqueda semantica y filtrado de pares.
- Extraccion de caracteristicas visuales para tareas downstream (deteccion, segmentacion, captioning) usando la torre de vision como backbone.
- Soporte de tool calling / function calling: no disponible (no es un modelo de lenguaje generativo).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas por el vocabulario recortado sobre ingles; no se declara cobertura de otros idiomas.
- Modo thinking, vision o audio: solo vision (imagen) y texto; no hay audio ni modo de razonamiento.

## Casos de uso

- Busqueda semantica de imagenes por descripcion textual: se codifican las imagenes con la torre de vision y las consultas con la torre de texto, y se ordenan por similitud coseno. El vocabulario reducido abarata el coste de codificar consultas en ingles.
- Clasificacion zero-shot de catalogos de producto: se definen etiquetas en texto y se asignan a imagenes sin entrenamiento especifico, util para taxonomias que cambian con frecuencia.
- Filtrado y deduplicacion de datasets multimodales: se calcula la similitud entre pares imagen-texto para descartar pares mal alineados antes de entrenar otros modelos.
- Moderacion de contenido visual: se compara la imagen con un conjunto de prompts de texto que describen categorias prohibidas, aprovechando la alineacion imagen-texto.
- Generacion de caracteristicas para retrieval en motores de busqueda visual: la torre de vision sirve como extractor de embeddings para indexar grandes colecciones de imagenes.
- Prototipado rapido en entornos con recursos limitados: al tener un vocabulario de 16.384 tokens, la matriz de embeddings de texto es menor, lo que reduce ligeramente el uso de memoria frente al modelo base en despliegues centrados en texto en ingles.
- Anotacion asistida de imagenes: se recuperan las descripciones de texto mas proximas a cada imagen para preetiquetar datasets antes de la revision humana.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 2.498.083.456 parametros en precision completa (fp32) se necesitan aproximadamente 10 GB solo para los pesos; en fp16/bf16, unos 5 GB. El tamano del repositorio es de 10,0 GB, coherente con pesos en fp32 o con copias duplicadas de las torres.
- GPU recomendadas: A100 (40/80 GB), H100, L40S o RTX 6000 Ada para inferencia en fp32; una RTX 4090 (24 GB) o RTX 3090 (24 GB) es suficiente en fp16/bf16.
- Cabe en GPU de consumo: si, en fp16/bf16 en tarjetas con 8-12 GB o mas, siempre que se cargue una sola torre o se gestione la memoria con cuidado.
- Opciones de despliegue: transformers (carga directa de safetensors), ONNX Runtime si se exporta, y frameworks de retrieval que consuman embeddings CLIP. No se declaran pesos GGUF ni soporte en llama.cpp u Ollama (no aplica a un CLIP).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Resolucion imagen | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MarBad/metaclip-2-worldwide-giant-378-eng-16384-fineweb-2 | 2.498.083.456 | no disponible | 378 px | no disponible | Hugging Face (0 descargas) |
| facebook/metaclip-2-worldwide-giant-378 (base) | no disponible en la informacion | no disponible | 378 px | no disponible | Hugging Face |
| CLIP ViT-L/14 de OpenAI | no disponible en la informacion | 77 tokens de texto (tipico) | 336 px | no disponible | Hugging Face / OpenAI |

La comparativa se limita a lo declarado: esta variante solo se diferencia del modelo base de Meta en el vocabulario del tokenizador (16.384 tokens frente al original), manteniendo el resto de pesos identicos. No se dispone de datos de rendimiento para comparar numericamente con alternativas.

## Limitaciones y advertencias

- El vocabulario se ha recortado sobre fineweb-2 en ingles, por lo que los textos en otros idiomas pueden tokenizarse de forma deficiente o quedar fuera del vocabulario, degradando los embeddings de texto.
- Los textos que contienen tokens no cubiertos por el nuevo vocabulario no producen los mismos vectores que el modelo base; la equivalencia solo se garantiza para textos completamente cubiertos.
- No se declara licencia, lo que impide confirmar si el uso comercial esta permitido; hay que verificar la licencia del modelo base de Meta antes de desplegarlo en produccion.
- El repositorio tiene 0 descargas y 0 likes, y no hay documentacion de evaluacion: no hay evidencia publica de que el recorte de vocabulario no degrade tareas concretas.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero un CLIP puede producir similitudes espurias entre imagenes y textos no relacionados.
- Sesgos conocidos: no documentados en la informacion disponible; los sesgos del modelo base de Meta se heredan sin cambios.
- Limitaciones de contexto: la longitud maxima de texto no se declara; en CLIP suele ser corta (tipicamente 77 tokens), lo que restringe descripciones largas.
- Para produccion: conviene validar el modelo contra el base en el dominio concreto antes de sustituirlo, dado que el recorte de vocabulario puede afectar a la calidad del retrieval en textos con vocabulario especializado.

## Enlaces

- Hugging Face: https://huggingface.co/MarBad/metaclip-2-worldwide-giant-378-eng-16384-fineweb-2
- Modelo base: https://huggingface.co/facebook/metaclip-2-worldwide-giant-378
- Corpus fineweb-2 (referenciado en la model card): no disponible en la informacion proporcionada.
