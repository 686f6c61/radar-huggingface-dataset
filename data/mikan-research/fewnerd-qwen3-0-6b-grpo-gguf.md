# mikan-research/fewnerd-qwen3-0.6b-grpo-gguf

## Resumen

Few-NERD entity finder es un modelo de reconocimiento de entidades nombradas (NER) en ingles, desarrollado por mikan-research como parte de su proyecto abierto Mikan. Se trata de un ajuste fino del modelo base Qwen/Qwen3-0.6B (596 millones de parametros) que ha sido especializado en una unica tarea: extraer todas las entidades nombradas de una frase y clasificarlas en una de ocho categorias (persona, lugar, organizacion, edificio, obra de arte, producto, evento y otros), devolviendo la respuesta en JSON con el texto exacto de cada mencion.

El modelo resuelve un problema de extraccion de informacion en produccion: la necesidad de un NER preciso, barato y ejecutable en local, sin depender de APIs externas ni de GPUs. Para ello se uso destilacion desde un modelo grande (Qwen3-30B-A3B) sobre 12.000 frases, seguida de un ajuste LoRA y un entrenamiento con GRPO (Group Relative Policy Optimization) que refuerza las respuestas mas cercanas a las del profesor. La version publicada esta cuantizada a 4 bits en formato GGUF, ocupa 397 MB y funciona en CPU.

Su relevancia actual radica en que demuestra que un modelo de 0,6B puede igualar o superar a un modelo de 30B en una tarea estrecha y bien definida, con un protocolo de evaluacion preregistrado (regla de aprobado fijada antes del entrenamiento) y un coste de inferencia minimo: unos 2,6 segundos por frase en una CPU de 2 nucleos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), ajuste fino con LoRA y GRPO |
| Parametros totales | 596.049.920 (0,6B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits (GGUF, Q4); existe variante w4a16 y adaptador LoRA en precision original |
| Idiomas soportados | en (ingles) |
| Licencia | cc-by-sa-4.0 |
| Formato de pesos | GGUF (397 MB, archivo unico para llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-0.6B, un transformer decoder-only de 596 millones de parametros. Sobre el se aplico un ajuste fino con LoRA (entrenando solo un adaptador, no el modelo completo) para que reprodujese las respuestas de un profesor de 30B, Qwen3-30B-A3B, que etiqueto 12.000 frases de ejemplo. Posteriormente se aplico GRPO: para cada item el modelo genera varias respuestas candidatas y se le recompensa por aquellas mas cercanas a la salida del profesor, lo que incrementa la precision en la tarea.

La innovacion principal no es arquitectonica sino metodologica: un protocolo de evaluacion preregistrado. Antes de entrenar se fijo una regla de aprobado (con un 95% de confianza, el modelo pequeno no debe estar mas de 3 puntos por debajo del grande), y ambos se evaluaron una sola vez sobre 3.000 frases con anotaciones humanas no vistas. La cuantizacion a 4 bits redujo el modelo de 1,19 GB a 397 MB con una perdida de 1,0 puntos de precision. El dataset de destilacion (mikan-research/fewnerd-distill) y el benchmark Few-NERD (DFKI-SLT/few-nerd, configuracion supervised, split test) estan referenciados en la model card.

## Capacidades

- Reconocimiento de entidades nombradas en ingles con ocho tipos: persona, lugar, organizacion, edificio, arte, producto, evento y otros.
- Extraccion de todas las entidades de una frase y salida en JSON estructurado, citando el texto exacto de cada mencion.
- Generacion de texto conversacional (pipeline text-generation), aunque especializada en la tarea NER.
- Formato de salida parseable por programas para indexacion, enlazado o redaccion (redaction) de entidades.
- Ejecucion en CPU mediante llama.cpp, sin necesidad de GPU.
- No se declaran capacidades de tool calling, agentes, vision, audio ni modo de razonamiento explicito en la informacion disponible.

## Casos de uso

- Anonimizacion y redaccion de datos personales: el modelo identifica nombres de personas, lugares y organizaciones en texto en ingles y devuelve JSON con las menciones exactas, lo que permite sustituirlas antes de almacenar o compartir documentos.
- Indexacion y enriquecimiento de corpus documentales: al extraer entidades con tipo y texto literal, un pipeline puede construir indices de entidades para busqueda o vinculacion (entity linking) sobre grandes volumenes de texto sin coste de API.
- Procesamiento en el borde (edge) y en local: con 397 MB y ejecucion en CPU de 2 nucleos en unos 2,6 segundos por frase, es adecuado para portatiles, entornos sin GPU o despliegues con requisitos de privacidad que impiden enviar texto a servidores externos.
- Preprocesado para pipelines de NLP: la salida JSON sirve como entrada a sistemas de resolucion de entidades, grafos de conocimiento o analisis de relaciones en articulos y noticias.
- Moderacion y analisis de contenido: deteccion de menciones a organizaciones, productos o eventos en textos generados por usuarios para clasificacion o alerta.
- Extraccion de informacion en investigacion: al ser un modelo abierto con licencia cc-by-sa-4.0, puede usarse como baseline reproducible en experimentos de NER y destilacion, con adaptador LoRA disponible para reentrenamiento.

## Benchmarks y rendimiento

Resultados declarados por el autor (model-index de la model card), sobre Few-NERD supervised, split test, con metrica de coincidencia exacta del JSON:

| Modelo | Exact JSON match (%) |
|---|---|
| fewnerd-qwen3-0.6b-grpo-gguf (este modelo) | 37,0 |
| fewnerd-qwen3-0.6b-grpo-w4a16 | 37,1 |
| fewnerd-qwen3-0.6b-grpo-lora | 37,9 |
| fewnerd-smollm2-1.7b-grpo-gguf | 38,6 |
| fewnerd-smollm2-1.7b-grpo-w4a16 | 35,7 |
| fewnerd-smollm2-1.7b-grpo-lora | 38,1 |
| Qwen3-30B-A3B (profesor) | 31,9 |

La metrica es estricta: un solo nombre omitido, extra o mal tipado invalida toda la respuesta. El autor indica que las puntuaciones son bajas en general porque las anotaciones humanas siguen reglas detalladas que el modelo grande solo vio mediante pocos ejemplos.

## Requisitos de hardware

- VRAM estimada: no requiere GPU; el archivo GGUF de 397 MB cabe en memoria RAM de cualquier equipo moderno.
- GPU recomendadas: no aplica para esta variante; la variante w4a16 (850 MB) esta pensada para vLLM sobre GPU.
- Cabe en GPU consumer: si, en cualquier GPU consumer si se usa la variante w4a16; la variante GGUF esta disenada para CPU.
- Opciones de despliegue: llama.cpp (formato GGUF); la variante w4a16 para vLLM; el adaptador LoRA para transformers en Python.
- Latencia y throughput: aproximadamente 2,6 segundos por frase en una CPU de 2 nucleos, sin GPU (dato del autor).

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Contexto | Exact match (%) | Licencia |
|---|---|---|---|---|---|
| fewnerd-qwen3-0.6b-grpo-gguf | 0,6B | GGUF 4 bits | no disponible | 37,0 | cc-by-sa-4.0 |
| fewnerd-qwen3-0.6b-grpo-lora | 0,6B | LoRA | no disponible | 37,9 | cc-by-sa-4.0 |
| fewnerd-smollm2-1.7b-grpo-gguf | 1,7B | GGUF 4 bits | no disponible | 38,6 | cc-by-sa-4.0 |
| Qwen3-30B-A3B (profesor) | 30B (MoE) | no disponible | no disponible | 31,9 | no disponible |

## Limitaciones y advertencias

- Solo soporta ingles; no se declaran capacidades multilingues.
- La metrica de coincidencia exacta es muy estricta y las puntuaciones absolutas son bajas (37,0%), por lo que en produccion conviene validar con metricas a nivel de entidad (precision, recall, F1) y no solo con coincidencia exacta del JSON.
- Riesgo de alucinacion: el modelo puede listar entidades dudosas o inventar tipos; el autor senala que los modelos pequenos puntuan mas alto en parte porque listan menos nombres dudosos, lo que puede traducirse en omisiones.
- Licencia cc-by-sa-4.0: permite uso comercial pero exige compartir las obras derivadas bajo la misma licencia, lo que puede ser restrictivo para productos propietarios.
- Longitud de contexto no disponible; el modelo esta pensado para una frase por peticion, no para documentos largos.
- La evaluacion se hizo sobre un unico test de 3.000 frases; no hay datos de robustez ante dominios distintos al de Few-NERD.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en produccion por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mikan-research/fewnerd-qwen3-0.6b-grpo-gguf
- Variante w4a16: https://huggingface.co/mikan-research/fewnerd-qwen3-0.6b-grpo-w4a16
- Adaptador LoRA: https://huggingface.co/mikan-research/fewnerd-qwen3-0.6b-grpo-lora
- Variante SmolLM2 GGUF: https://huggingface.co/mikan-research/fewnerd-smollm2-1.7b-grpo-gguf
- Variante SmolLM2 w4a16: https://huggingface.co/mikan-research/fewnerd-smollm2-1.7b-grpo-w4a16
- Variante SmolLM2 LoRA: https://huggingface.co/mikan-research/fewnerd-smollm2-1.7b-grpo-lora
- Demo Space: https://huggingface.co/spaces/mikan-research/demo
- Proyecto Mikan: https://github.com/mikan-research/mikan
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Dataset Few-NERD: https://huggingface.co/datasets/DFKI-SLT/few-nerd
- Dataset de destilacion: https://huggingface.co/datasets/mikan-research/fewnerd-distill
