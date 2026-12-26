# AMLAN69/Qwen3.5-2B-xrt

## Resumen

Qwen3.5-2B-xrt es un paquete de pesos cuantizados del modelo Qwen/Qwen3.5-2B, publicado por el usuario AMLAN69 bajo licencia Apache 2.0, destinado al runtime XformAI (formato `.xrt`). No es un modelo nuevo ni un fine-tune con datos adicionales propios: se trata de una redistribución del checkpoint base de Qwen reempaquetado en anchos de cuantización específicos para que pueda ejecutarse en un runtime concreto orientado a dispositivos móviles.

Lo relevante de esta publicación es su orientación a inferencia en CPU de teléfono (el autor reporta velocidades medidas en un Dimensity 1200) con capacidad multimodal de imagen y vídeo, incluyendo un codificador de imagen en 8 bits en todos los anchos. El modelo base es un transformer de 2 mil millones de parámetros; la ficha del modelo base en Qwen no está incluida en la información disponible, por lo que los detalles de arquitectura, contexto y entrenamiento del original no pueden confirmarse aquí.

El repositorio ocupa 1,4 GB y no presenta descargas ni interacciones, lo que indica una publicación reciente y de uso experimental o personal. Su interés práctico radica en la tabla comparativa de compromisos entre tamaño, fidelidad frente al paquete de 16 bits y velocidad en dispositivo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen/Qwen3.5-2B; detalles de atención y capas no disponibles) |
| Parámetros totales | 2B (según el nombre del modelo base) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Paquetes `.xrt` en anchos q16, q8, q6, q5, q4 y q3; codificador de imagen en 8 bits en todos los paquetes |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.xrt` (XformAI runtime); no se distribuyen safetensors ni GGUF |

Tamaños de los paquetes publicados:

| Fichero | Tamaño | Coincidencia de siguiente token con q16 | Velocidad en Dimensity 1200 (línea de comandos, 4 hilos) | Velocidad en app |
|---|---|---|---|---|
| `Qwen3.5-2B-q16.xrt` | 4110 MB | 100 % | 4,6 tok/s | 3 tok/s |
| `Qwen3.5-2B-q8.xrt` | 2233 MB | 97,7 % | 14 tok/s | 12 tok/s |
| `Qwen3.5-2B-q6.xrt` | 1995 MB | 97,7 % | 11-12 tok/s | 10 tok/s |
| `Qwen3.5-2B-q5.xrt` | 1760 MB | 92,2 % | 14 tok/s | 10 tok/s |
| `Qwen3.5-2B-q4.xrt` | 1408 MB | 83,6 % | 20 tok/s | 16 tok/s |
| `Qwen3.5-2B-q3.xrt` | 1236 MB | 82,0 % | 22 tok/s | 16-18 tok/s |

## Arquitectura y entrenamiento

La publicación no incluye cambios en la arquitectura respecto a Qwen/Qwen3.5-2B: según la model card, «los pesos son los del modelo base, bajo su licencia». Cada ancho de cuantización se generó directamente desde el checkpoint original, no por recuantización encadenada desde otro paquete, y todos ellos el 4 de diciembre de 2026. El autor indica además que el codificador de imagen se mantiene en 8 bits en todos los anchos, lo que explica que el ahorro de tamaño al bajar de q16 a q3 sea proporcionalmente menor de lo que cabría esperar por los pesos de lenguaje.

No se dispone de información sobre el número de tokens de entrenamiento del modelo base, la composición del dataset, ni si hubo fases de RLHF o DPO. Tampoco se documenta la innovación técnica del propio runtime XformAI (cómo ejecuta la atención, si usa cuantización de activaciones, etc.). La única métrica de fidelidad aportada es la coincidencia de siguiente token frente al paquete de 16 bits: 97,7 % en q8 y q6, 92,2 % en q5, 83,6 % en q4 y 82,0 % en q3.

## Capacidades

- Generación de texto en formato de chat, según los ejemplos de la model card (pregunta de texto y aritmética simple).
- Respuesta a preguntas sobre imágenes y vídeo, gracias al codificador de imagen incluido en el paquete.
- Aritmética básica: el paquete responde correctamente a «12 más 30» desde q16 hasta q4; en q3 falla y devuelve 48.
- Ejecución en CPU sin aceleradores, con 4 hilos en un Dimensity 1200.
- Soporte de tool calling / function calling: no disponible en la información.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información.
- Capacidades multilingües: no disponible en la información.
- Modo de razonamiento extenso (etiquetas think): no documentado en esta publicación.

## Casos de uso

- Asistente multimodal offline en móvil: el paquete q4 (1408 MB) rinde 16 tok/s en la aplicación sobre un Dimensity 1200, permitiendo responder preguntas sobre fotos capturadas por el dispositivo sin conexión ni servidores externos.
- Clasificación y descripción de imágenes en campo: en escenarios sin cobertura (inspección de obra, agricultura, inventario) el paquete q6 o q8 con codificador de imagen a 8 bits permite describir o etiquetar fotos y fotogramas de vídeo localmente.
- Prototipos de accesibilidad: descripción de escenas y lectura de contenido visual para personas con discapacidad visual, donde la latencia de 10-16 tok/s es suficiente para respuestas breves.
- Pruebas de portabilidad de modelos: usar los seis anchos publicados para medir la degradación de calidad introducida por la cuantización en tareas concretas (el autor reporta que q3 falla en aritmética y en explicaciones), útil para decidir el ancho mínimo aceptable antes de entrenar o integrar.
- Integración en aplicaciones Android de terceros mediante el runtime XformAI, aprovechando que los paquetes están pregenerados y no requieren conversión en el dispositivo.
- Evaluación de fidelidad frente al paquete de 16 bits: el porcentaje de coincidencia de siguiente token (97,7 % en q8/q6, 83,6 % en q4) proporciona un criterio cuantitativo para elegir entre tamaño y exactitud en entornos de memoria restringida.
- Base para recuantizaciones o destilaciones propias: al tratarse de pesos del modelo base bajo Apache 2.0, se pueden reutilizar como punto de partida, siempre que el runtime destino lea el formato `.xrt`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Los únicos datos cuantitativos aportados por el autor son la coincidencia de siguiente token frente al paquete de 16 bits (tabla de especificaciones) y las velocidades de generación en un Dimensity 1200, junto con tres comprobaciones cualitativas (pregunta de texto, «12 más 30», pregunta con imagen) que resultan correctas desde q16 hasta q4 y fallan en q3.

## Requisitos de hardware

- VRAM o memoria RAM estimada: entre 1236 MB (q3) y 4110 MB (q16) de pesos; el autor señala que el paquete q16 requiere un teléfono con al menos 8 GB de memoria.
- GPU recomendadas: no disponible; la información solo documenta ejecución en CPU.
- Cabe en GPU de consumo: no confirmado, ya que no se incluyen implementaciones CUDA ni ROCm.
- Despliegue: exclusivamente mediante el runtime XformAI (ficheros `.xrt`); no se ofrecen pesos en safetensors, GGUF, Ollama, vLLM ni TGI.
- Latencia y throughput: 3-22 tok/s en CPU según ancho y modo (app o línea de comandos con 4 hilos) sobre un Dimensity 1200; el autor califica el q16 como «lento».

## Comparativa con modelos similares

No se han proporcionado datos de otros modelos en la información disponible. La comparación posible es interna a esta misma publicación:

| Paquete | Tamaño | Fidelidad vs q16 | Velocidad (app) | Calidad observada por el autor |
|---|---|---|---|---|
| q16 | 4110 MB | 100 % | 3 tok/s | Correcto; requiere 8 GB de memoria |
| q8 | 2233 MB | 97,7 % | 12 tok/s | Correcto |
| q6 | 1995 MB | 97,7 % | 10 tok/s | Correcto |
| q5 | 1760 MB | 92,2 % | 10 tok/s | Correcto |
| q4 | 1408 MB | 83,6 % | 16 tok/s | Correcto |
| q3 | 1236 MB | 82,0 % | 16-18 tok/s | Explicaciones confusas y error aritmético |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card.
- Riesgo de alucinación y de error matemático: a partir de q3 la aritmética simple falla (el autor reporta 48 para «12 más 30») y las explicaciones se vuelven confusas, por lo que q3 no es recomendable para tareas que requieran exactitud numérica.
- Contexto e idiomas: la longitud de contexto y la cobertura lingüística no están documentadas; no debe asumirse soporte multilingüe amplio.
- Licencia: los pesos heredan la licencia Apache 2.0 del modelo base, lo que permite uso comercial; sin embargo, el autor no publica términos adicionales ni garantías, y el formato `.xrt` vincula el uso al runtime XformAI.
- Acoplamiento a plataforma: los pesos solo son utilizables con el runtime XformAI; no hay exportación a ONNX, GGUF ni safetensors, lo que limita su portabilidad a otros ecosistemas de inferencia.
- Rendimiento y soporte: la publicación es reciente, sin descargas ni interacciones, y las métricas de rendimiento proceden de un único dispositivo (Dimensity 1200), por lo que no representan otros procesadores ni GPUs.
- La ficha del modelo base (arquitectura, contexto, dataset, benchmarks) no está incluida en la información disponible y debe consultarse en el repositorio original de Qwen.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AMLAN69/Qwen3.5-2B-xrt
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Paper, blog, repositorio de código o demo del runtime XformAI: no disponibles en la información proporcionada.
