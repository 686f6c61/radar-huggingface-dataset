# mikan-research/fewnerd-qwen3-0.6b-grpo-lora

## Resumen

fewnerd-qwen3-0.6b-grpo-lora es un adaptador LoRA de 40 MB para el modelo base Qwen/Qwen3-0.6B, desarrollado por mikan-research dentro del proyecto abierto Mikan. Su única tarea es la extracción de entidades nombradas (NER) en inglés: recibe una frase y devuelve un JSON con cada entidad citada literalmente y clasificada en una de ocho categorías (persona, localización, organización, edificio, obra de arte, producto, evento y otros). No es un modelo de propósito general, sino un especialista destilado de un modelo mayor.

El modelo se construyó por destilación desde Qwen3-30B-A3B: el modelo grande etiquetó 12.000 frases de ejemplo, el pequeño aprendió a imitarlas mediante LoRA y después se afinó con GRPO (Group Relative Policy Optimization) recompensando las respuestas más cercanas a las del profesor. El resultado es un sistema aproximadamente 50 veces menor que el modelo del que aprende, pensado para ejecutarse en hardware propio sin enviar texto de usuarios a servidores de terceros.

Su relevancia radica en la metodología de evaluación: antes del entrenamiento se fijó una regla de aceptación (con un 95 % de confianza, no perder más de 3 puntos de exactitud frente al modelo grande) y se validó una sola vez sobre 3.000 frases anotadas por humanos. El adaptador obtuvo un 37,9 % de coincidencia exacta de JSON frente al 31,9 % de Qwen3-30B-A3B, superando el criterio. Conviene leer ese número con cautela: la métrica es estricta (un solo error invalida la respuesta completa) y el modelo pequeño gana en parte porque enumera menos entidades dudosas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) con adaptador LoRA; destilación más GRPO |
| Parametros totales | 0,6 mil millones (modelo base Qwen3-0.6B); adaptador LoRA de 40 MB |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Qwen3-0.6B) |
| Tipos de cuantizacion | El adaptador se distribuye en safetensors; el autor publica variantes GGUF de 4 bits (397 MB) y w4a16 (850 MB) |
| Idiomas soportados | Ingles |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); variantes GGUF y w4a16 en repos separados |

## Arquitectura y entrenamiento

El adaptador se monta sobre Qwen3-0.6B, un transformer decoder-only de 0,6 mil millones de parámetros. Solo se entrena el adaptador LoRA, no los pesos completos, lo que permite entrenar e inferir en una única GPU. La tarea se formula como generación de texto estructurado: la salida es un objeto JSON con una lista de entidades, cada una con su tipo y el texto exacto tal como aparece en la frase de entrada.

El pipeline de entrenamiento tiene tres fases. Primero, Qwen3-30B-A3B (un MoE abierto de 30 mil millones de parámetros) generó las anotaciones para 12.000 frases, eliminando el etiquetado manual. Segundo, el modelo pequeño aprendió por imitación supervisada esas respuestas. Tercero, se aplicó GRPO: para cada ítem se muestrean varias respuestas y se recompensan las más próximas a la del profesor. La evaluación se diseñó con la regla de aceptación fijada de antemano y una única pasada sobre 3.000 frases del conjunto de test de Few-NERD con anotación humana, evitando ajustar el criterio a posteriori.

## Capacidades

- Extracción de entidades nombradas en inglés con ocho tipos: persona, localización, organización, edificio, obra de arte, producto, evento y otros.
- Salida en JSON con cita literal de cada entidad, apta para indexación, enlazado o redacción automatizada.
- Generación de texto conversacional (pipeline text-generation), aunque especializada en la tarea NER.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidad multilingüe limitada al inglés.
- No se documenta modo thinking, visión ni audio.

## Casos de uso

- Redacción de datos personales (PII) en pipelines de texto: el modelo identifica nombres de personas y organizaciones con su posición textual exacta, lo que permite sustituirlos por marcadores antes de almacenar o compartir documentos.
- Indexación y enlazado de entidades en bases documentales: al devolver JSON con el texto literal, se puede mapear cada mención a una entrada de un grafo de conocimiento o de un catálogo interno.
- Enriquecimiento de registros en atención al cliente: extraer empresas, productos y localizaciones de tickets o correos para clasificarlos y enrutarlos automáticamente, ejecutando el modelo en hardware propio para no exponer conversaciones.
- Preprocesado para motores de búsqueda internos: generar metadatos de entidades sobre corpus en inglés antes de la indexación, con coste bajo gracias al tamaño reducido del modelo.
- Anonimización en entornos regulados: al caber en una GPU de consumo o incluso en CPU con la variante GGUF, permite desplegar el filtrado de entidades dentro de la infraestructura del cliente sin dependencia de APIs externas.
- Etiquetado asistido para anotadores humanos: el modelo propone entidades y tipos sobre nuevos textos en inglés, que revisores corrigen después, reduciendo el esfuerzo de anotación en proyectos de datos.
- Base para afinar una tarea NER específica de dominio: al ser un adaptador LoRA sobre un modelo abierto, se puede continuar el entrenamiento con datos propios en Python con transformers.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados de forma independiente):

| Modelo | Tarea / dataset | Metrica | Resultado |
|---|---|---|---|
| fewnerd-qwen3-0.6b-grpo-lora (este modelo) | NER, Few-NERD supervised (tipos gruesos), test | Coincidencia exacta de JSON | 37,9 % |
| Qwen3-30B-A3B (modelo profesor) | NER, Few-NERD supervised (tipos gruesos), test | Coincidencia exacta de JSON | 31,9 % |
| fewnerd-qwen3-0.6b-grpo-gguf | NER, Few-NERD supervised (tipos gruesos), test | Coincidencia exacta de JSON | 37,0 % |
| fewnerd-qwen3-0.6b-grpo-w4a16 | NER, Few-NERD supervised (tipos gruesos), test | Coincidencia exacta de JSON | 37,1 % |
| fewnerd-smollm2-1.7b-grpo-lora | NER, Few-NERD supervised (tipos gruesos), test | Coincidencia exacta de JSON | 38,1 % |
| fewnerd-smollm2-1.7b-grpo-gguf | NER, Few-NERD supervised (tipos gruesos), test | Coincidencia exacta de JSON | 38,6 % |
| fewnerd-smollm2-1.7b-grpo-w4a16 | NER, Few-NERD supervised (tipos gruesos), test | Coincidencia exacta de JSON | 35,7 % |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador LoRA ocupa 40 MB y el modelo base Qwen3-0.6B en precisión completa ronda 1,2 GB; con la variante w4a16 de 850 MB cabe en GPUs de gama baja.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM para el adaptador más el modelo base; para servir con vLLM en producción se recomienda una GPU de datacenter (A100, H100) o una RTX 4090 para cargas moderadas.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060 o superiores; la variante GGUF de 4 bits (397 MB) está pensada para ejecutarse en CPU sin GPU.
- Opciones de despliegue: transformers con PEFT para el adaptador, vLLM con la variante w4a16, llama.cpp con la variante GGUF, y el demo Space del autor para pruebas rápidas.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Exactitud JSON (Few-NERD test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| fewnerd-qwen3-0.6b-grpo-lora | 0,6 B + LoRA 40 MB | no disponible | 37,9 % | CC BY-SA 4.0 | Hugging Face |
| fewnerd-smollm2-1.7b-grpo-lora | 1,7 B + LoRA 72 MB | no disponible | 38,1 % | no disponible | Hugging Face |
| fewnerd-qwen3-0.6b-grpo-gguf | 0,6 B, 4 bits | no disponible | 37,0 % | CC BY-SA 4.0 | Hugging Face |
| Qwen3-30B-A3B (profesor) | 30 B totales | no disponible | 31,9 % | no disponible | Hugging Face |

## Limitaciones y advertencias

- Especialización estrecha: solo realiza NER en inglés; no es un asistente general ni un modelo conversacional fiable fuera de esa tarea.
- Sesgos: al entrenarse por destilación de un modelo grande, puede heredar sesgos de sus anotaciones y de la distribución de Few-NERD, con cobertura limitada a tipos gruesos de entidades.
- Riesgo de alucinación: puede omitir entidades o asignar tipos incorrectos; la métrica de coincidencia exacta (37,9 %) implica que la mayoría de frases del test no se resuelven de forma perfecta.
- El modelo pequeño tiende a enumerar menos entidades dudosas, lo que infla su exactitud frente al profesor en esta métrica concreta; no debe interpretarse como superioridad general.
- Limitación de idioma: solo inglés; su uso con textos en castellano u otros idiomas no está respaldado por la evaluación.
- Licencia CC BY-SA 4.0: permite uso comercial, pero obliga a compartir las obras derivadas bajo la misma licencia y a atribuir; revisar compatibilidad si se integra en productos propietarios.
- La evaluación procede del propio autor y figura como no verificada; conviene validar el rendimiento en el dominio concreto antes de producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mikan-research/fewnerd-qwen3-0.6b-grpo-lora
- Variante GGUF: https://huggingface.co/mikan-research/fewnerd-qwen3-0.6b-grpo-gguf
- Variante w4a16: https://huggingface.co/mikan-research/fewnerd-qwen3-0.6b-grpo-w4a16
- Variante SmolLM2 LoRA: https://huggingface.co/mikan-research/fewnerd-smollm2-1.7b-grpo-lora
- Variante SmolLM2 GGUF: https://huggingface.co/mikan-research/fewnerd-smollm2-1.7b-grpo-gguf
- Variante SmolLM2 w4a16: https://huggingface.co/mikan-research/fewnerd-smollm2-1.7b-grpo-w4a16
- Demo Space: https://huggingface.co/spaces/mikan-research/demo
- Proyecto Mikan: https://github.com/mikan-research/mikan
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Dataset Few-NERD: https://huggingface.co/datasets/DFKI-SLT/few-nerd
- Dataset de destilación: https://huggingface.co/datasets/mikan-research/fewnerd-distill
