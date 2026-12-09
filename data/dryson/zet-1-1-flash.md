# dryson/zet-1.1-flash

## Resumen

zet-1.1-flash es un ajuste fino (fine-tune) del modelo microsoft/Phi-4-mini-instruct, desarrollado por el usuario dryson y publicado en Hugging Face. Se trata de un asistente de programación compacto de 3.836 millones de parámetros, especializado en la generación de escenas 3D autocontenidas en HTML con Three.js, en patrones de codificación asistida por IA y en estructura disciplinada de código. El modelo hereda la licencia MIT del modelo base y se distribuye como un checkpoint completo en fp16.

El modelo parte de la arquitectura transformer de Phi-4-mini-instruct y ha sido ajustado mediante QLoRA de 4 bits sobre un corpus de instrucciones de 60 GB denominado dryson/zet-1-data-v4. Cada ejemplo del corpus combina una petición profesional con una respuesta estructurada que cubre implementación, justificación y plan de pruebas. El resultado es un modelo orientado a producir respuestas completas y razonadas en el dominio del código, no solo fragmentos.

Su relevancia radica en su tamaño reducido (3,8B) y su licencia permisiva, que lo hacen desplegable en hardware modesto, incluida una única GPU T4, el mismo entorno en el que fue entrenado. No obstante, el propio autor advierte de que el entrenamiento fue limitado (150 pasos de optimizador, 16 plantillas de partida) y de que la diversidad semántica del corpus es reducida, por lo que debe evaluarse con cautela antes de usarlo en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Phi-4-mini-instruct) |
| Parametros totales | 3.836.021.760 (3,8B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el entrenamiento uso secuencias de 1024 tokens) |
| Tipos de cuantizacion | El repo se publica en fp16; el autor entreno con QLoRA NF4 de 4 bits con doble cuantizacion. No se documentan otros formatos publicados |
| Idiomas soportados | no disponible en la model card; las explicaciones generadas son en ingles |
| Licencia | MIT (heredada del modelo base) |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de microsoft/Phi-4-mini-instruct, un transformer decoder-only de 3,8B parámetros. El autor no modifica el modelo base, sino que entrena un adaptador LoRA sobre él y lo fusiona posteriormente en el checkpoint, que se publica completo en fp16. El ajuste emplea QLoRA de 4 bits (NF4 con doble cuantización), rango 32, alpha 64, dropout 0,05, aplicado a las proyecciones de atención y MLP.

El entrenamiento se realizó sobre el dataset dryson/zet-1-data-v4, un corpus de instrucciones de 60 GB en el que cada ejemplo es una petición profesional con una respuesta estructurada (implementación, justificación y plan de pruebas). Se realizaron 150 pasos de optimizador con batch 1, acumulación de gradiente 4, learning rate 1e-4 con warmup y decaimiento coseno, longitud de secuencia de 1024 tokens y una única GPU NVIDIA T4. El autor indica que partió de 16 plantillas curadas expandidas hasta los 60 GB, lo que limita la diversidad semántica del corpus. No se documenta el uso de RLHF ni DPO.

## Capacidades

- Generación de código en HTML y JavaScript, con especial énfasis en escenas 3D autocontenidas basadas en Three.js (importación del módulo ES core desde CDN, controles de cámara implementados manualmente en un único archivo).
- Generación de texto conversacional con plantilla de chat (rol system, user y assistant).
- Estructuración de respuestas de programación en tres bloques: implementación, justificación de decisiones y plan de pruebas.
- Patrones de codificación asistida por IA y arquitectura de código.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso más allá de la estructura de respuesta descrita.
- Capacidades multilingües no documentadas; las explicaciones se generan en inglés.
- No se documentan capacidades de visión, audio ni modo de razonamiento (thinking).

## Casos de uso

- Generación de prototipos 3D para la web: el modelo produce un archivo HTML único con Three.js que se guarda como index.html y se abre directamente en el navegador, lo que agiliza la creación de demos de producto o visualizaciones interactivas.
- Enseñanza de estructura de código: dado que cada respuesta incluye implementación, justificación y plan de pruebas, puede usarse como generador de material didáctico para explicar decisiones de diseño a estudiantes de programación.
- Asistente de codificación en el editor: con 3,8B parámetros y licencia MIT, puede integrarse en extensiones de IDE o entornos locales para autocompletar y explicar fragmentos de código sin depender de servicios en la nube.
- Generación de escenas de visualización técnica: modelos de coches, objetos o entornos simples con controles de órbita, útiles para prototipos de configuradores de producto.
- Base para ajustes posteriores: al ser un checkpoint completo en fp16 con licencia MIT, sirve como punto de partida para fine-tunes adicionales en dominios de código específicos sobre hardware de gama media.
- Despliegue en entornos con recursos limitados: su tamaño permite inferencia en una única GPU T4 o en GPUs de consumo, adecuado para pruebas internas y pipelines de generación de código en lote.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que TerminalBench y DeepSWE no se ejecutaron y que no se realizó ninguna comprobación de ejecución WebGL sobre las escenas generadas durante el entrenamiento.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 7,7 GB en fp16 (3,8B parámetros × 2 bytes); alrededor de 2,5 GB en cuantización de 4 bits y unos 4,5 GB en 8 bits, estimaciones derivadas del tamaño del modelo.
- GPU recomendadas: NVIDIA T4 (entorno de entrenamiento del autor), A100 o H100 para mayor throughput; RTX 4090 y RTX 3090 para inferencia en fp16 sin problemas.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más en fp16 y en tarjetas con 4-6 GB si se cuantiza.
- Opciones de despliegue: transformers (documentado en la model card), text-generation-inference (etiqueta endpoints_compatible), y previsiblemente llama.cpp, Ollama o vLLM si se generan pesos GGUF o se sirve el checkpoint safetensors; estos últimos no están documentados por el autor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| dryson/zet-1.1-flash | 3,8B | no disponible | MIT | Fine-tune de Phi-4-mini-instruct especializado en Three.js y estructura de código |
| microsoft/Phi-4-mini-instruct | 3,8B | no disponible en la informacion proporcionada | MIT | Modelo base; capacidades generales de instrucciones e inferencia |
| Qwen2.5-Coder-3B | 3,1B | no disponible en la informacion proporcionada | Apache 2.0 (segun su model card) | Alternativa de tamaño similar orientada a código; no verificada en esta busqueda |

No se dispone de datos de benchmarks del modelo que permitan una comparación cuantitativa con las alternativas.

## Limitaciones y advertencias

- Diversidad semántica limitada: el corpus de entrenamiento se generó a partir de 16 plantillas curadas expandidas hasta 60 GB, lo que puede provocar respuestas repetitivas o poco variadas.
- Entrenamiento muy corto: solo 150 pasos de optimizador en una única T4, insuficiente para un ajuste profundo; el modelo puede no haber interiorizado del todo el dominio objetivo.
- Sin verificación de ejecución: las escenas 3D generadas no se probaron en un navegador ni con WebGL durante el entrenamiento, por lo que requieren validación manual antes de usarse.
- Riesgo de alucinación: como todo modelo de lenguaje, puede inventar APIs, nombres de funciones o rutas de importación; la instrucción de sistema del autor restringe el uso de Three.js core, pero no garantiza el cumplimiento.
- Idioma: las explicaciones se generan en inglés; no hay datos sobre calidad en castellano u otros idiomas.
- Sesgos: no se documentan evaluaciones de sesgo; al derivar de Phi-4-mini-instruct, hereda los sesgos del modelo base y de los datos de ajuste.
- Licencia: MIT permite uso comercial, pero el autor no ofrece garantías y el modelo se distribuye sin evaluaciones de seguridad.
- Benchmarks ausentes: no hay resultados de TerminalBench, DeepSWE ni otras pruebas estándar, lo que dificulta comparar su rendimiento real.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dryson/zet-1.1-flash
- Dataset de entrenamiento: https://huggingface.co/datasets/dryson/zet-1-data-v4
- Modelo base: https://huggingface.co/microsoft/Phi-4-mini-instruct
