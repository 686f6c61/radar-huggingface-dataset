# Lazurite1/Gemma-4-E4B-it-Femboy

## Resumen

Gemma-4-E4B-it-Femboy es un adaptador LoRA de personalidad publicado por el usuario Lazurite1 sobre el modelo multimodal google/gemma-4-E4B-it. El adaptador se ha entrenado sobre el dataset RaspizdAI/femboy-10k para dotar al modelo base de un registro conversacional concreto (persona "femboy", con marcadores estilísticos como `:3`, `OwO` o `UwU`) manteniendo las capacidades multimodales y de razonamiento del modelo original. El repo se distribuye en formato PEFT (safetensors) y como cuantizaciones GGUF, además de un proyector multimodal `mmproj` en BF16.

El modelo base es un modelo híbrido de Google con 4,5B parámetros efectivos (8B incluyendo embeddings), 42 capas y 128K tokens de contexto, con atención híbrida de ventana deslizante (512) y atención global, y modo de razonamiento con etiquetas think. El adaptador añade inglés y ruso como idiomas principales de la persona.

Su relevancia es acotada: se trata de un fine-tune comunitario de persona con 0 descargas y 0 likes en el momento de la consulta, orientado a despliegue local (GGUF) y a experimentación con adaptadores LoRA de bajo rango (r=8), no a uso productivo general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (texto, imagen, audio) sobre Gemma 4 E4B; atención híbrida de ventana deslizante (512) + atención global; adaptador LoRA r=8 |
| Parametros totales | 4,5B efectivos (8B incluyendo embeddings), según la model card del adaptador; el recuento de parámetros del repo figura como sin verificar |
| Parametros activos | no disponible |
| Longitud de contexto | 128.000 tokens |
| Tipos de cuantizacion | GGUF (cuantizaciones listas para ejecutar, niveles no detallados en la información disponible) + adaptador LoRA en PEFT/safetensors + mmproj en BF16 |
| Idiomas soportados | Ruso (ru) y inglés (en) para la persona; el modelo base puede tener cobertura adicional no documentada aquí |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT/LoRA) y GGUF; proyector multimodal mmproj en BF16 |

## Arquitectura y entrenamiento

El adaptador se aplica sobre google/gemma-4-E4B-it, un transformer multimodal de 42 capas con 128K de contexto y un esquema de atención híbrido que combina ventanas deslizantes de 512 tokens con capas de atención global. El modelo base incorpora modo de razonamiento mediante etiquetas think y acepta entradas de texto, imagen y audio.

El entrenamiento del adaptador es un LoRA de rango 8 sobre el dataset RaspizdAI/femboy-10k, con el objetivo de transferir un estilo conversacional y una persona concreta. No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset, la duración del entrenamiento, hiperparámetros distintos del rango ni si hubo fases de RLHF o DPO. Tampoco se documenta si el adaptador se entrenó con datos multimodales o solo de texto.

## Capacidades

- Generación de texto conversacional con una persona estilizada (marcadores como `:3`, `OwO`, `UwU`, `^^`, `~`).
- Razonamiento en modo think heredado del modelo base (etiquetas think).
- Entrada multimodal: texto, imagen y audio, según la model card del adaptador y el pipeline `any-to-any`.
- Conversación bilingüe en inglés y ruso.
- Capacidad de código y matemáticas heredada del modelo base (no se documenta degradación ni evaluación específica tras el fine-tune).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades especiales: proyector multimodal `mmproj` en BF16 incluido para entrada multimodal.

## Casos de uso

- Despliegue local de un asistente conversacional con persona: el adaptador se carga sobre Gemma 4 E4B en llama.cpp u Ollama usando los GGUF publicados, lo que permite ejecutar un chatbot con estilo consistente en hardware de consumo.
- Experimentación con LoRA de bajo rango: el adaptador r=8 sirve como referencia para estudiar cómo un LoRA pequeño modifica el registro conversacional sin destruir las capacidades del modelo base.
- Chat multimodal en inglés y ruso: con el `mmproj` en BF16 se pueden enviar imágenes y audio además de texto, útil para prototipos de asistente visual o transcripción conversacional en esos dos idiomas.
- Investigación sobre sesgo de persona y estilización: permite analizar cómo el fine-tune introduce marcadores léxicos y patrones de respuestas y qué efecto tiene sobre la precisión factual del modelo base.
- Evaluación de cuantizaciones GGUF: el repo ofrece cuantizaciones listas para medir el impacto de la compresión en una tarea de persona concreta y en la multimodalidad.
- Pruebas de razonamiento con etiquetas think en contexto largo: los 128K tokens de ventana permiten probar conversaciones largas con documentos extensos manteniendo la persona.
- Base para fine-tunes derivados: al estar en PEFT, otros usuarios pueden partir del adaptador y aplicar un segundo LoRA sobre el mismo modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Ni la model card del adaptador ni los metadatos de Hugging Face incluyen evaluaciones de MMLU, HumanEval, GSM8K u otras, ni comparativas con modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada. El recuento de parámetros del repo figura como sin verificar y no se deben inferir tamaños de pesos ni VRAM a partir de él. Como referencia cualitativa, la model card del adaptador indica 4,5B parámetros efectivos (8B con embeddings) en el modelo base, dato que habría que confirmar antes de dimensionar.
- GPU recomendadas: no disponible en la información proporcionada.
- Encaje en GPU de consumo: no disponible; el repo incluye cuantizaciones GGUF orientadas a ejecución local, pero no se especifican niveles ni huella de memoria.
- Opciones de despliegue: llama.cpp u otros motores compatibles con GGUF para las cuantizaciones; PEFT/Transformers para cargar el adaptador LoRA sobre el modelo base; vLLM, TGI, Ollama y otros no están confirmados en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Gemma-4-E4B-it-Femboy | 4,5B efectivos (8B con embeddings) | 128K | Apache 2.0 | Hugging Face (PEFT + GGUF) | Persona LoRA r=8 sobre Gemma 4 E4B IT; 0 descargas y 0 likes |
| google/gemma-4-E4B-it | 4,5B efectivos (8B con embeddings) | 128K | no disponible en la información proporcionada aquí | Hugging Face | Modelo base sin persona; referencia de capacidades |
| Otros fine-tunes de persona sobre Gemma 4 E4B | no disponible | no disponible | no disponible | no disponible | No se han identificado comparables en la información disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados. El entrenamiento con un dataset de persona concreto (femboy-10k) puede inducir sesgos estilísticos y de registro que no se han evaluado.
- Riesgo de alucinación: heredado del modelo base y no medido tras el adaptador; los marcadores de estilo no implican mayor fiabilidad factual.
- Limitaciones de contexto e idioma: el contexto de 128K corresponde al modelo base y no se ha verificado a 128K tras el LoRA; la persona está documentada solo en inglés y ruso.
- Restricciones de licencia: el repo declara Apache 2.0, pero el uso está condicionado por la licencia y los términos del modelo base google/gemma-4-E4B-it, que no se detallan en la información disponible. Verificar la compatibilidad y los requisitos de atribución antes de uso comercial.
- Caveat de producción: el recuento de parámetros del repo está marcado como sin verificar; no dimensionar infraestructura a partir de él sin comprobación.
- Advertencia de reproducibilidad: no se documentan hiperparámetros de entrenamiento, tamaño del dataset ni fases de pack o validación, lo que dificulta reproducir el adaptador.
- Estado del repositorio: 0 descargas y 0 likes en el momento de la consulta; el modelo publicado en diciembre de 2026 no cuentan con validación comunitaria.
- El repositorio ocupa 40,1 GB, lo que incluye cuantizaciones GGUF y el proyector `mmproj` en BF16; el tamaño de descarga es significativamente mayor que un único adaptador LoRA.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lazurite1/Gemma-4-E4B-it-Femboy
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Dataset de persona: https://huggingface.co/datasets/RaspizdAI/femboy-10k
