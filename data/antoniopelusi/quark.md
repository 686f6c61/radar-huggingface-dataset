# antoniopelusi/quark

## Resumen

Quark es un modelo de lenguaje decoder-only de 9.972.224 parámetros (aproximadamente 10 millones) entrenado desde cero por antoniopelusi sobre el dataset Quark-dataset. Se trata de un experimento de escala muy reducida, con 10 capas, dimensión oculta de 256, 4 cabezas de atención y una ventana de contexto de 1.472 tokens, pensado para conversación en inglés mediante plantilla ChatML.

Su relevancia es fundamentalmente educativa y de investigación: permite estudiar el ciclo completo de entrenamiento (tokenizador byte-level BPE de 8.192 tokens, preentrenamiento en texto e historias y ajuste posterior en conversaciones con replay de texto) en un modelo que cabe en cualquier GPU de consumo. La distribución se realiza en formato GGUF float16 con arquitectura GPT-NeoX, ejecutable en llama.cpp y Ollama.

La licencia Apache 2.0 facilita su reutilización y modificación, aunque su tamaño limita severamente la calidad de generación y la fiabilidad factual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (GPT-NeoX), Pre-LayerNorm, RoPE, embeddings atados |
| Parametros totales | 9.972.224 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.472 tokens |
| Tipos de cuantizacion | GGUF F16 (unico archivo publicado); cuantizaciones adicionales no disponibles |
| Idiomas soportados | ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (F16); arquitectura GPT-NeoX compatible con llama.cpp |

## Arquitectura y entrenamiento

Modelo transformer decoder-only con 10 capas, hidden size de 256, 4 cabezas de atención de 64 dimensiones cada una, feed-forward con activación GELU de 4 x hidden size, normalización Pre-LayerNorm, posiciones mediante RoPE y embeddings de entrada y salida atados. El vocabulario es de 8.192 tokens byte-level BPE e incluye los tokens especiales `<|pad|>`, `<|im_start|>` y `<|im_end|>`; la plantilla de chat es ChatML y la generación se detiene al emitir `<|im_end|>`.

El entrenamiento se realizó desde cero en dos fases: primero sobre texto, historias y algunas conversaciones; después, mayoritariamente sobre conversaciones con un pequeño replay de texto e historias. No se documenta en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni el uso de RLHF o DPO. El archivo GGUF almacena los sesgos de atención y feed-forward como ceros y duplica el embedding atado, por lo que las herramientas que cuentan tensores reportan más de 9.972.224 parámetros.

## Capacidades

- Generación de texto en inglés en formato conversacional con plantilla ChatML.
- Diálogo de un solo turno o multiturno muy corto, limitado por la ventana de 1.472 tokens.
- Continuación de historias y texto narrativo breve, gracias al replay de texto e historias durante el entrenamiento.
- Detención controlada de la generación mediante el token `<|im_end|>`.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de razonamiento extendido.
- Capacidad multilingüe no disponible: solo inglés.
- Capacidad de código y matemáticas no documentada.

## Casos de uso

- Prototipado educativo de pipelines de entrenamiento: sirve para validar tokenizador, plantilla ChatML y bucle de entrenamiento en dos fases en un entorno de recursos mínimos.
- Pruebas de integración con llama.cpp y Ollama: al ser un GGUF GPT-NeoX pequeño, permite verificar el flujo completo de carga, tokenización y generación en local antes de pasar a modelos mayores.
- Demostraciones de inferencia en CPU o GPU de gama baja: su tamaño de ~10 M de parámetros permite ejecutarlo en portátiles y entornos sin GPU dedicada.
- Experimentos de investigación sobre escalado y curvas de aprendizaje: útil como punto de partida de ablaciones con presupuestos de cómputo reducidos.
- Generación de texto narrativo muy breve en aplicaciones de juguete o tests de regresión de software de inferencia.
- Evaluación de cuantizaciones y comparativas de herramientas: permite medir latencia y consumo de memoria de llama.cpp con un modelo de huella mínima.
- No se recomienda para atención al cliente, generación de código en producción ni tareas que requieran fiabilidad factual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en F16: aproximadamente 20 MB para los pesos (9,97 M de parámetros x 2 bytes), más overhead de contexto y runtime; el consumo real depende de la implementación.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM es suficiente; no requiere A100, H100 ni RTX 4090.
- Cabe en GPU de consumo de cualquier generación e incluso en CPU.
- Opciones de despliegue: llama.cpp (arquitectura GPT-NeoX), Ollama mediante el Modelfile incluido (`ollama run hf.co/antoniopelusi/quark`) y cualquier runtime compatible con GGUF.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Quark (antoniopelusi) | 9,97 M | 1.472 tokens | Apache 2.0 | GGUF en Hugging Face y Ollama |
| Modelos comparables de ~10 M | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de modelos comparables de la misma categoría y escala con datos verificables de parámetros, contexto, rendimiento y licencia.

## Limitaciones y advertencias

- Tamaño extremadamente reducido (9,97 M de parámetros): la calidad de generación será baja y la probabilidad de alucinación y de texto incoherente es alta, como advierte el propio autor en la model card.
- Ventana de contexto de solo 1.472 tokens, insuficiente para documentos largos o conversaciones extensas.
- Entrenado únicamente en inglés; no hay soporte multilingüe documentado.
- No se documentan datos de sesgo, composición del dataset ni filtrado de contenido; el riesgo de sesgos no está caracterizado.
- No hay benchmarks publicados que permitan estimar su rendimiento frente a alternativas.
- Aunque la licencia Apache 2.0 permite uso comercial, el modelo no es adecuado para producción por su fiabilidad limitada.
- El archivo GGUF duplica el embedding atado y almacena sesgos en cero, lo que puede provocar discrepancias en el recuento de parámetros entre herramientas.

## Enlaces

- Hugging Face: https://huggingface.co/antoniopelusi/quark
- Dataset: https://huggingface.co/datasets/antoniopelusi/quark-dataset
- Código de entrenamiento y detalles: https://github.com/antoniopelusi/quark
