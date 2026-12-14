# baroned/Qwen3.5-4B-en-vi-explain-q4f16_1-MLC

## Resumen

Qwen3.5-4B-en-vi-explain-q4f16_1-MLC es un ajuste fino del modelo Qwen/Qwen3.5-4B (Apache-2.0) publicado por el usuario baroned. El modelo está especializado en una tarea muy concreta: traducción entre inglés y vietnamita con explicación pedagógica de cada oración, descomponiéndola en unidades, vinculando cada unidad inglesa con sus palabras vietnamitas y anotando el significado, la categoría gramatical y una nota breve por unidad. Está pensado como motor de una extensión de navegador que funciona íntegramente en el cliente.

La relevancia técnica del artefacto no está en el modelo base, sino en el proceso de destilación y en el formato de despliegue: se entrenó mediante LoRA (rango 16, todas las capas, 1 época, learning rate 1e-4 con decaimiento coseno, pérdida solo sobre las respuestas) usando como datos las respuestas de Qwen3.5-9B sobre 1.447 oraciones, y los pesos resultantes se fusionaron y cuantizaron a `q4f16_1` para MLC-LLM, de modo que se ejecutan en el navegador sobre WebGPU mediante WebLLM.

El resultado es un estudiante de 4B parámetros que reproduce aproximadamente la calidad de anotación de su profesor de 9B en la tarea objetivo, con un tamaño de descarga de unos 2,2 GB y una latencia menor. No es un modelo de propósito general: está sobreajustado a un único formato de prompt y su utilidad fuera de ese pipeline es limitada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (hereda la de Qwen/Qwen3.5-4B), ajustado con LoRA y fusionado; pesos convertidos a MLC-LLM |
| Parámetros totales | 4B (según el modelo base Qwen3.5-4B) |
| Parámetros activos | no disponible (no es un modelo MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | q4f16_1 (MLC-LLM): pesos de 4 bits con activaciones en float16 |
| Idiomas soportados | inglés (en), vietnamita (vi) |
| Licencia | Apache-2.0 |
| Formato de pesos | MLC-LLM (artefacto compilado para WebGPU/WebLLM); tamaño del repo 2,4 GB, descarga ~2,2 GB |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un transformer denso de 4.000 millones de parámetros del que la model card no detalla capas, dimensiones ocultas ni ventana de contexto. Sobre esa base se aplicó un ajuste fino supervisado con LoRA de rango 16 en todas las capas, durante una sola época, con learning rate 1e-4 y decaimiento coseno, calculando la pérdida únicamente sobre los tokens de respuesta. El entrenamiento se realizó con MLX; después se fusionaron los adaptadores y se convirtió el modelo a MLC-LLM con cuantización `q4f16_1`.

Los datos de entrenamiento son sintéticos por diseño: 1.447 oraciones en inglés y vietnamita, cada una con su respuesta de explicación generada por Qwen3.5-9B (también en `q4f16_1`). No se usó texto escrito por humanos ni texto raspado de la web. Se trata, por tanto, de una destilación de comportamiento en un dominio estrecho: el estudiante aprende a imitar el formato y el estilo de anotación del profesor, no conocimiento nuevo. La innovación destacable es de despliegue: el artefacto se carga con la librería oficial `Qwen3.5-4B-q4f16_1-MLC` de la lista precompilada de WebLLM, sobrescribiendo únicamente el campo `model` con la URL del repositorio, lo que permite inferencia local en navegador sin infraestructura de servidor.

## Capacidades

- Traducción inglés-vietnamita y vietnamita-inglés dentro del pipeline de la extensión.
- Explicación oración a oración: segmentación en unidades, alineación entre unidades inglesas y palabras vietnamitas, y anotación de significado, categoría gramatical y nota breve por unidad.
- Generación de texto y razonamiento básico heredados del modelo base de 4B, aunque degradados fuera del formato de entrenamiento.
- Ejecución local en navegador sobre WebGPU mediante WebLLM (probado con WebLLM 0.2.89).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponibles como característica entrenada.
- Capacidades multilingües: limitadas a inglés y vietnamita.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Extensión de navegador para aprendizaje de vietnamita: el modelo traduce y desglosa cada oración en unidades con su categoría gramatical y una nota, lo que permite al usuario entender la correspondencia palabra a palabra sin salir de la página que está leyendo. Es el caso de uso para el que fue entrenado y el único con calidad medida.
- Diccionario contextual en línea: al seleccionar una frase en una web, el modelo genera la traducción y la alineación de unidades, aprovechando que todo el cómputo ocurre en el dispositivo y no se envía texto a ningún servidor.
- Herramienta de estudio sin conexión ni backend: con ~2,2 GB de descarga y WebGPU, se puede desplegar como aplicación estática en GitHub Pages o similar, eliminando costes de inferencia y requisitos de privacidad de datos.
- Asistencia a traductores inglés-vietnamita: las notas por unidad y la categoría gramatical sirven como borrador revisable para textos cortos, teniendo en cuenta las limitaciones medidas en oraciones largas.
- Material didáctico automatizado: generación de pares oración-explicación para ejercicios de gramática y vocabulario, siempre que el formato de prompt sea el de entrenamiento.
- Investigación sobre destilación en el borde: el artefacto sirve como caso de estudio reproducible de destilación de un profesor de 9B a un estudiante de 4B cuantizado, con métricas de tiempo y acierto publicadas.
- Evaluación comparativa de despliegue MLC/WebLLM: útil para medir latencia y viabilidad de modelos de 4B en navegador en hardware consumer (medido en Apple M3 Max con Chrome).

## Benchmarks y rendimiento

La model card incluye una comparación directa contra el profesor Qwen3.5-9B, medida sobre 20 oraciones de puntuación en un Apple M3 Max con Chrome:

| Métrica | Qwen3.5-9B | Este modelo (4B) |
|---|---|---|
| Tiempo de explicación, 20 oraciones | 338 s | 222 s |
| Tiempo de traducción, 60 oraciones | 66 s | 46 s |
| Unidades enlazadas correctamente | 152 | 152 |
| Categorías gramaticales correctas | 155 | 157 |
| Longitud media de la nota | 29,5 caracteres | 30,6 caracteres |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Descarga de pesos: aproximadamente 2,2 GB (repositorio de 2,4 GB) en cuantización `q4f16_1`.
- VRAM/ memoria: no se especifica un mínimo; al ejecutarse en navegador, el requisito práctico es memoria de GPU accesible por WebGPU. Como referencia orientativa, un modelo de 4B en 4 bits ocupa del orden de 2-3 GB de memoria de pesos, más caché KV y buffers de runtime.
- GPU recomendadas: no disponibles en la información proporcionada. La única medición publicada se hizo en un Apple M3 Max (GPU integrada de Apple Silicon).
- ¿Cabe en GPU consumer? Sí, previsiblemente en cualquier GPU con soporte WebGPU y memoria suficiente (tarjetas de 8 GB o más), aunque no hay validaciones publicadas para modelos concretos.
- Opciones de despliegue: WebLLM (versión probada 0.2.89) sobre WebGPU, usando la librería precompilada `Qwen3.5-4B-q4f16_1-MLC`. No se documentan despliegues con vLLM, llama.cpp, Ollama o TGI para este artefacto.
- Latencia y throughput: 222 s para explicar 20 oraciones y 46 s para traducir 60 oraciones en Apple M3 Max con Chrome, lo que equivale a unos 11 s por explicación y 0,77 s por traducción en ese hardware.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-4B-en-vi-explain-q4f16_1-MLC (este) | 4B | no disponible | Traducción en-vi con explicación, destilado de 9B, cuantizado q4f16_1 para WebLLM | Apache-2.0 | Hugging Face, 0 descargas, 0 likes |
| Qwen/Qwen3.5-4B (base) | 4B | no disponible | Modelo generalista | Apache-2.0 | Hugging Face (modelo base) |
| Qwen3.5-9B (profesor) | 9B | no disponible | Modelo generalista usado como generador de datos y referencia de calidad | no disponible en la información | Referenciado en la model card |

Frente al base de 4B, este modelo gana especialización y formato de salida estructurado a costa de flexibilidad; frente al profesor de 9B, reduce el tiempo de cómputo entre un 30 % y un 34 % con una calidad de anotación prácticamente idéntica en las métricas publicadas, pero empeora en dos de las 60 oraciones de traducción y acorta las notas un 20 % en oraciones largas.

## Limitaciones y advertencias

- Sobreajuste al formato: fue entrenado para un único formato de prompt; con otros prompts se comporta como un modelo de 4B corriente o peor.
- Errores de traducción medidos: 2 de 60 oraciones de prueba son incorrectas donde el 9B acierta; en concreto, "can't afford" pierde su significado y "colder and colder" se traduce palabra por palabra.
- Notas más cortas en oraciones largas: en frases de 60-80 palabras, las notas son un 20 % más breves que las del profesor de 9B.
- Datos sintéticos: el entrenamiento se hizo exclusivamente con salidas de Qwen3.5-9B, por lo que hereda los sesgos y errores del profesor sin corrección humana.
- Riesgo de alucinación: no evaluado en la información disponible; al ser un modelo destilado en dominio estrecho, la generación fuera de la tarea de traducción-explicación no está validada.
- Cobertura lingüística: solo inglés y vietnamita; no se ha validado su comportamiento en castellano ni en otros idiomas.
- Sin métricas de benchmarks estándar: no hay resultados de MMLU, HumanEval u otros, lo que impide comparaciones convencionales.
- Adopción nula: 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción por terceros.
- Licencia Apache-2.0: permite uso comercial, pero el artefacto depende de la librería precompilada de WebLLM y de la compatibilidad con versiones concretas (probado con 0.2.89), lo que puede romper con actualizaciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/baroned/Qwen3.5-4B-en-vi-explain-q4f16_1-MLC
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Repositorio WebLLM: https://github.com/mlc-ai/web-llm
- Proyecto MLC-LLM: https://github.com/mlc-ai/mlc-llm
