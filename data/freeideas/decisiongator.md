# freeideas/DecisionGator

## Resumen

DecisionGator 0.4.1 es un modelo de clasificación zero-shot en inglés construido sobre DeBERTa-v3-large (435 M de parámetros) afinado por MoritzLaurer y después reentrenado por freeideas sobre un dataset propio de pares texto-pregunta-respuesta. Su propósito es responder preguntas de sí o no formuladas en lenguaje natural sobre un texto y devolver una probabilidad calibrada, además de elegir entre varias opciones cuando se le pasa una lista. Está empaquetado en formato ONNX con cuantización de 8 y 4 bits (578 MB en disco, unos 1,5 GB en memoria), lo que permite ejecutarlo en CPU sin conexión de red dentro de una librería nativa para Python, Java, JavaScript, C#, C, Rust y Go.

El proyecto se enmarca en lo que su autor llama "system-one": decisiones rápidas y baratas en lugar de generación autoregresiva. Con una ventana de entrada de 256 tokens (unos 200 palabras) y latencias medidas de 115 ms para entradas cortas y unos 300 ms a 256 tokens en un M1 Pro con 8 hilos, está pensado para clasificación y enrutado de bajo coste, no para razonamiento complejo.

Su relevancia actual es práctica: ofrece una alternativa offline y determinista a llamar a un LLM para tareas de filtrado, etiquetado binario o selección entre opciones, con informes de precisión reproducibles publicados por el autor y un recetario abierto para reentrenar añadiendo ejemplos corregidos. El modelo tiene 0 descargas y 0 likes en Hugging Face en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder DeBERTa-v3-large con cabeza de entailment (clasificación NLI) |
| Parametros totales | 435 M (modelo base DeBERTa-v3-large) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens (entrada: texto + pregunta + criterios opcionales) |
| Tipos de cuantizacion | INT8 y INT4 (ONNX cuantizado) |
| Idiomas soportados | inglés |
| Licencia | MIT (pesos); código del proyecto Apache-2.0 |
| Formato de pesos | ONNX (repositorio de 0,6 GB) |

## Arquitectura y entrenamiento

El modelo parte de `MoritzLaurer/deberta-v3-large-zeroshot-v2.0`, un DeBERTa-v3-large de 435 M de parámetros con cabeza de entailment entrenado para clasificación zero-shot. DecisionGator conserva esa cabeza y se afina sobre el dataset publicado `freeideas/DecisionGator-yes-no`, compuesto por casos de sí/no y de elección múltiple. No se indica en la información disponible el número de tokens de entrenamiento ni si hubo fases de RLHF o DPO; dado que es un encoder discriminativo, no se esperan.

La innovación técnica principal no está en la arquitectura, sino en el despliegue: el autor documenta que la cuantización directa a 8 bits falló y optó por almacenar pesos en enteros de 8 y 4 bits mediante ONNX Runtime, reduciendo el artefacto a 578 MB con un consumo en ejecución de aproximadamente 1,5 GB. El paquete completo se distribuye como librería nativa (`.so`, `.dll`, `.dylib` o WebAssembly) que incluye modelo, tokenizador y runtime, con llamadas como `is_yes`, `is_yes_p` y `choose`. Los datos de entrenamiento añadidos por el proyecto son sintéticos y están publicados como CC0.

## Capacidades

- Clasificación zero-shot de sí/no sobre un texto en inglés, con salida de probabilidad (`is_yes_p`).
- Selección entre opciones (`choose`) pasando una lista de alternativas y devolviendo la elegida.
- Clasificación de texto y zero-shot classification como tareas de pipeline declaradas.
- Ejecución completamente offline en CPU, sin llamadas de red.
- Integración mediante librería nativa con API preparada para Python, Java, JavaScript, C#, C, Rust y Go, además de WebAssembly.
- Uso directo con ONNX Runtime propio para quien no quiera la librería envolvente.
- No dispone de tool calling, modo de razonamiento explícito, visión, audio ni generación de texto libre.
- Capacidad multilingüe: solo inglés.

## Casos de uso

- Enrutado y filtrado de correos o tickets: formular preguntas como "¿se pide una cita?" o "¿es un intento de phishing?" sobre cada mensaje y usar el umbral de probabilidad para decidir si pasa a un humano o a una cola concreta. La latencia de 115-300 ms en CPU permite procesar lotes sin GPU.
- Moderación de comentarios en aplicaciones web: ejecutar en WebAssembly en el navegador o en el servidor con la librería nativa para clasificar contenido ofensivo o spam, tal como muestran los informes del autor con 95,8 % en SMS spam y 79,4 % en tuits ofensivos.
- Triaje en pipelines de atención al cliente: combinar preguntas binarias encadenadas ("¿es una reclamación?", "¿menciona una devolución?") para asignar categorías sin coste de tokens.
- Clasificación de reseñas y encuestas: usar `choose` para elegir entre etiquetas definidas por el equipo (positivo/negativo/neutro o tipologías de queja) sobre textos de menos de 200 palabras.
- Validación de formularios y respuestas cortas: comprobar si un texto cumple un criterio explícito ("¿incluye una fecha de nacimiento?") en herramientas internas donde no se quiere depender de un servicio externo.
- Automatización de pruebas y evaluación de prompts: sustituir llamadas a un LLM en tests de CI que solo necesitan una decisión booleana estable y reproducible, reduciendo coste y latencia.
- Sistemas con requisitos de privacidad o entornos aislados: al ser offline y con artefacto de 578 MB, encaja en despliegues sin salida a internet o en dispositivos de borde.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card y en los informes del repositorio:

| Prueba | Resultado |
|---|---|
| Casos sí/no retenidos (480) | 435 correctos (90,6 %) |
| Casos nuevos (80) | 74 correctos (92,5 %) |
| Elección múltiple (20) | 18 correctos |
| Aritmética y límites numéricos exactos | 70 % |
| SMS spam (etiquetado humano) | 95,8 % |
| Reseñas de películas (etiquetado humano) | 91,2 % |
| Tuits ofensivos (etiquetado humano) | 79,4 % |
| JevBench fácil (48 preguntas) | 48/48 |
| JevBench medio (72 preguntas) | 52/72 |
| JevBench difícil (111 preguntas) | 16/111 (82 exceden los 256 tokens y cuentan como error) |
| Confianza ≥ 90 % en JevBench | 72 aciertos de 73 |

Latencia medida por el autor en M1 Pro con 8 hilos: 115 ms para entrada corta y unos 300 ms a 256 tokens.

## Requisitos de hardware

- VRAM: no requiere GPU; el modelo funciona en CPU. En memoria ocupa aproximadamente 1,5 GB en ejecución con los pesos cuantizados de 578 MB.
- GPU recomendadas: no disponibles; no es un modelo pensado para GPU, aunque puede ejecutarse con ONNX Runtime si se dispone de un backend compatible.
- Compatibilidad con GPU de consumo: irrelevante para el caso de uso, ya que el diseño es CPU-first.
- Opciones de despliegue: ONNX Runtime (Python, C, C#, Java, Rust, Go), librería nativa del proyecto, WebAssembly en navegador. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a un encoder de clasificación.
- Latencia y throughput: 115 ms por entrada corta y unos 300 ms a 256 tokens (mediana en caliente, M1 Pro, 8 hilos). El throughput no está publicado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DecisionGator 0.4.1 | 435 M | 256 tokens | Clasificación sí/no y elección, ONNX cuantizado offline | MIT (pesos) | Hugging Face, GitHub, demo web |
| MoritzLaurer/deberta-v3-large-zeroshot-v2.0 | 435 M | 512 tokens (DeBERTa-v3) | Zero-shot classification con entailment | MIT, con aviso sobre datos no comerciales en checkpoints sin `-c` | Hugging Face |
| Modelos NLI tipo DeBERTa-v3-base (p. ej. fine-tunes de MNLI) | ~184 M | 512 tokens | Clasificación por entailment, sin capa de decisión sí/no | variable según checkpoint | Hugging Face |
| LLM pequeños para clasificación vía prompt | 1-8 B | miles de tokens | Generación cero-shot guiada por instrucciones | variable | Hugging Face, proveedores de API |

La ventaja de DecisionGator frente al checkpoint base de MoritzLaurer es el empaquetado: cuantización ONNX, API de decisión y librería multiplataforma con ejecución offline, a cambio de reducir la ventana a 256 tokens. Frente a un LLM pequeño, gana en coste, determinismo y huella (578 MB y CPU), pero pierde en longitud de contexto, idiomas y razonamiento numérico.

## Limitaciones y advertencias

- Solo inglés: no hay soporte multilingüe.
- Límite estricto de 256 tokens (unos 200 palabras); los textos más largos se truncan o cuentan como error, como ocurre en 82 de las 111 preguntas difíciles de JevBench.
- Debilidad en aritmética y comparaciones numéricas exactas (70 % en las pruebas sintéticas del autor).
- Calibración inconsistente entre dominios: con confianza ≥ 90 %, hubo un 2,5 % de falsos positivos en reseñas y un 20,5 % en tuits ofensivos. Es necesario fijar umbrales por dominio.
- La propia model card advierte de que los datos de entrenamiento del checkpoint base de MoritzLaurer (sin sufijo `-c`) incluyen material con licencias no comerciales y que las opiniones legales sobre la licencia del modelo derivado están divididas. Aunque los pesos se publican como MIT, esto debe revisarse antes de un uso comercial.
- Diferencias de redondeo en la aritmética cuantizada entre Apple silicon, Intel y WebAssembly: casos frontera pueden dar respuestas distintas según la máquina. Las respuestas con alta confianza coinciden.
- El modelo no genera texto ni justifica su respuesta: devuelve una probabilidad o una opción, sin trazas de razonamiento.
- Las pruebas propias del autor son mayoritariamente sintéticas y generadas por máquina, lo que limita su valor predictivo sobre datos reales.
- Repositorio sin tracción registrada (0 descargas, 0 likes) y creado en diciembre de 2026: riesgo de mantenimiento y de falta de validación independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/freeideas/DecisionGator
- Dataset de entrenamiento: https://huggingface.co/datasets/freeideas/DecisionGator-yes-no
- Modelo base: https://huggingface.co/MoritzLaurer/deberta-v3-large-zeroshot-v2.0
- Repositorio del proyecto: https://github.com/CarlFreeAiEngineer/DecisionGator
- Demo en navegador: https://DecisionGator.com/try.html?s=hf
- Notas sobre cuantización: https://DecisionGator.com/smaller.html
- Documentación de umbrales: https://DecisionGator.com/threshold.html?s=hf
- Informe de evaluación JevBench: https://DecisionGator.com/exam.html?s=hf
- Informes de precisión reproducibles: https://github.com/CarlFreeAiEngineer/DecisionGator/blob/main/reports/accuracy-v4.1.md
- Receta para corregir errores y reentrenar: https://github.com/CarlFreeAiEngineer/DecisionGator/blob/main/WRONG-ANSWER.md
- Perfil del autor: https://github.com/CarlFreeAiEngineer
