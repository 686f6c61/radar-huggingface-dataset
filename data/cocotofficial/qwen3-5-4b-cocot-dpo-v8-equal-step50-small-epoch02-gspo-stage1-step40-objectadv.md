# cocotofficial/Qwen3.5-4B-CoCoT-DPO-v8-equal-Step50-Small-Epoch02-GSPO-Stage1-Step40-ObjectAdv

## Resumen

Qwen3.5-4B-CoCoT-DPO-v8-equal-Step50-Small-Epoch02-GSPO-Stage1-Step40-ObjectAdv es un checkpoint de ajuste fino multimodal publicado por el usuario cocotofficial en Hugging Face. Parte de un modelo base de la misma familia (la iteración Step20-ObjectAdv) y continúa su entrenamiento con 20 actualizaciones adicionales de GSPO (Group Sequence Policy Optimization) con ventajas a nivel de objeto, acumulando 40 actualizaciones en la Stage 1. El pipeline declarado es image-text-to-text, es decir, entrada conjunta de imagen y texto con salida de texto.

El modelo se presenta como especializado en razonamiento espacial (spatial-reasoning) y con etiquetas que apuntan a Three.js, lo que sugiere un ajuste orientado a tareas de comprensión de escenas y posiblemente generación de código de gráficos 3D. El nombre del repositorio refleja una cadena de entrenamiento larga: DPO sobre un modelo CoCoT, seguido de GSPO en dos etapas y con variantes de ventajas por objeto.

Con 5.174.964.736 parámetros reales en safetensors (aproximadamente 5,17 mil millones, pese a la denominación "4B" del nombre) y un tamaño de repositorio de 10,4 GB, se trata de un modelo de escala media que puede ejecutarse en hardware de gama alta de consumo con cuantización. La licencia es Apache 2.0 y la librería de referencia es transformers. No se dispone de información sobre idiomas soportados ni de resultados de benchmarks publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiqueta qwen3_5; presumiblemente transformer multimodal, sin detalle en la model card) |
| Parametros totales | 5.174.964.736 (dato real de safetensors) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors; no se listan GGUF ni otras variantes) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna. La etiqueta de la librería es `qwen3_5`, lo que indica que el modelo deriva de la familia Qwen 3.5, y el pipeline es image-text-to-text, por lo que se trata de un modelo multimodal con codificador de imagen y decodificador de lenguaje. No se especifican el número de capas, la dimensión oculta, el mecanismo de atención ni el codificador visual empleado.

El entrenamiento se articula en varias fases según el nombre del repositorio y la model card: un ajuste DPO (Direct Preference Optimization) sobre un modelo CoCoT, seguido de GSPO (Group Sequence Policy Optimization) en Stage 1. Este checkpoint concreto añade 20 actualizaciones de GSPO con ventajas a nivel de objeto (object-level token advantages) sobre el checkpoint Step20, alcanzando 40 actualizaciones acumuladas en Stage 1. No se detallan el volumen de datos, la composición del dataset, el número de tokens de entrenamiento ni los hiperparámetros de RL. El repositorio incluye pesos, tokenizador, configuración del procesador y plantilla de chat para inferencia.

## Capacidades

- Generación de texto e inferencia multimodal image-text-to-text: acepta imágenes y texto como entrada y produce texto.
- Razonamiento espacial (spatial-reasoning): etiqueta explícita del autor, orientada a comprensión de relaciones espaciales en escenas.
- Generación de código Three.js: la etiqueta `threejs` sugiere ajuste para producir código de gráficos 3D en el navegador.
- Conversacional: etiqueta `conversational` y plantilla de chat incluida en el repositorio.
- Ajuste por preferencias: entrenamiento DPO y GSPO, orientado a alinear respuestas con preferencias.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y multi-step reasoning: no disponible explícitamente; el pipeline multimodal y el ajuste por RL son compatibles, pero no se documenta.
- Capacidades multilingües: no disponible.
- Modo thinking, audio u otras capacidades especiales: no disponible.

## Casos de uso

- Razonamiento espacial sobre imágenes: el modelo puede recibir una fotografía o render y responder preguntas sobre posiciones relativas, distancias y relaciones entre objetos, aprovechando el ajuste con ventajas a nivel de objeto.
- Generación de escenas Three.js: dado un enunciado en lenguaje natural o una imagen de referencia, producir código JavaScript de Three.js para reconstruir una escena 3D, gracias a la etiqueta específica del ajuste.
- Asistencia en herramientas de diseño 3D: integrado en un editor, el modelo puede interpretar capturas de la escena y sugerir transformaciones, materiales o cámaras en forma de código.
- Prototipado rápido de interfaces 3D en web: generar esqueletos de escenas interactivas para equipos de front-end que trabajan con WebGL y Three.js.
- Análisis de imágenes técnicas: descripción estructurada de diagramas, planos o capturas de aplicaciones 3D con vocabulario espacial preciso.
- Evaluación de modelos multimodales en investigación: al ser un checkpoint intermedio de una cadena GSPO/DPO, sirve para estudiar el efecto de las actualizaciones de RL con ventajas por objeto en tareas de razonamiento espacial.
- Chat multimodal conversacional: atención a usuarios que adjuntan imágenes y mantienen diálogo multi-turno, siempre que el contexto lo permita (longitud no documentada).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 10,4 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica se recomienda al menos 16 GB de VRAM.
- Cuantización a 8 bits: alrededor de 5-6 GB de pesos; a 4 bits: alrededor de 3 GB, aunque no se publican variantes GGUF oficiales y habría que generarlas con herramientas de conversión.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 6000 Ada para despliegue en fp16 con contexto amplio; RTX 4090 (24 GB) para fp16 con margen; RTX 4080/4070 Ti Super (16 GB) para fp16 ajustado o 8 bits.
- GPU de consumo: cabe en RTX 4090 y en tarjetas de 16 GB con cuantización; en 8 GB solo con cuantización agresiva a 4 bits y contexto reducido.
- Opciones de despliegue: transformers (librería declarada), vLLM y TGI si el soporte de la arquitectura qwen3_5 multimodal está disponible en esas herramientas; llama.cpp/Ollama requerirían conversión a GGUF no publicada.
- Latencia y throughput: no disponibles; dependen del hardware y del soporte multimodal del runtime.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-4B-CoCoT GSPO Stage1 Step40 (este) | 5,17 B | no disponible | image-text-to-text | Apache 2.0 | Hugging Face, 32 descargas |
| Qwen2.5-VL-3B / 7B (referencia de familia) | 3 B / 7 B | no disponible en esta ficha | image-text-to-text | Apache 2.0 (variantes) | Amplia |
| Checkpoint previo Step20-ObjectAdv (mismo autor) | no disponible | no disponible | image-text-to-text | Apache 2.0 | Hugging Face |

La comparación con modelos de la familia Qwen oficial es orientativa: no se dispone de datos de rendimiento del modelo evaluado que permitan una comparación cuantitativa. Los modelos comparables de la misma categoría (multimodales de 3-7 mil millones de parámetros) incluyen Qwen2.5-VL, InternVL2.5 y MiniCPM-V, pero no se han verificado sus especificaciones en esta ficha.

## Limitaciones y advertencias

- Model card muy escueta: no se documentan datos de entrenamiento, arquitectura, contexto ni evaluación, lo que dificulta validar su comportamiento en producción.
- Riesgo de alucinación: como todo modelo generativo de ~5 B, puede inventar detalles sobre imágenes o código; requiere validación en tareas críticas.
- Sesgos: no documentados; el ajuste DPO/GSPO puede heredar sesgos del modelo base y de los datos de preferencias, sin que el autor los describa.
- Idiomas: no se especifican; el soporte multilingüe no está garantizado.
- Contexto: longitud no disponible; no se debe asumir una ventana amplia en conversaciones multi-turno o imágenes de alta resolución.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías ni soporte; conviene revisar también la licencia del modelo base de la cadena.
- Checkpoint intermedio: al tratarse de una iteración Step40 de un proceso de RL en curso, puede estar menos estabilizado que un modelo final publicado.
- Disponibilidad: solo 32 descargas y 0 likes; no hay evidencia de validación por la comunidad ni variantes cuantizadas oficiales.
- Nombre del repositorio engañoso respecto al tamaño: "4B" en el nombre frente a 5,17 B reales; planificar el hardware con el dato de safetensors.

## Enlaces

- Hugging Face: https://huggingface.co/cocotofficial/Qwen3.5-4B-CoCoT-DPO-v8-equal-Step50-Small-Epoch02-GSPO-Stage1-Step40-ObjectAdv
- Modelo base (Step20): https://huggingface.co/cocotofficial/Qwen3.5-4B-CoCoT-DPO-v8-equal-Step50-Small-Epoch02-GSPO-Stage1-Step20-ObjectAdv
- Revisión concreta del modelo base citada en la model card: https://huggingface.co/cocotofficial/Qwen3.5-4B-CoCoT-DPO-v8-equal-Step50-Small-Epoch02-GSPO-Stage1-Step20-ObjectAdv/tree/e7c7d026f3c232499945823b094294cda0fe03b1
- Papers, blogs, repos o demos adicionales: no disponibles en la información proporcionada.
