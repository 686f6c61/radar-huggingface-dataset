# Inaba2Meguru/DiffusorRT-Android-Qwen3-BD3LM-0.6B-Q4-V79

## Resumen

DiffusorRT-Android-Qwen3-BD3LM-0.6B-Q4-V79 es un paquete de ejecución compilado para Android que lleva el modelo Qwen3 BD3LM de 0,6B de parámetros, cuantizado a 4 bits, a la NPU Hexagon V79 de los SoC Qualcomm Snapdragon 8 Elite (SM8750). Lo publica el usuario Inaba2Meguru bajo licencia Apache 2.0, y deriva del checkpoint base dllm-hub/Qwen3-0.6B-diffusion-bd3lm-v0.1.

Se trata de un modelo de chat basado en difusión por bloques (block diffusion), no de un transformer autorregresivo clásico, empaquetado con binarios de contexto qnn.htp (QAIRT 2.45.0.260326) y los activos de tokenizador (bpe.json) y configuración (phone.json) que consume la aplicación DiffusorRT. Los pesos en 4 bits se recuantizaron de forma simétrica con GPTQ a partir del checkpoint original, lo que produce pesos más cercanos al original que una cuantización afín de MLX y obliga a un paquete de ejecución propio, distinto del de iPhone.

Su relevancia es práctica: demuestra la inferencia local de un modelo de difusión de lenguaje de 0,6B en la NPU de un móvil Android de gama alta, con un repositorio de 1,8 GB que incluye todo lo necesario para integrarlo en la app. No es un checkpoint de Transformers ni una aplicación, sino datos de modelo compilados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Difusión por bloques (block diffusion) sobre Qwen3; modelo base dllm-hub/Qwen3-0.6B-diffusion-bd3lm-v0.1 |
| Parámetros totales | 0,6B (según el nombre del modelo y el checkpoint base) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | 4 bits, simétrica, recuantizada con GPTQ |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | Binarios de contexto qnn.htp (QAIRT 2.45.0.260326) para NPU Hexagon V79; activos phone.json y bpe.json en package/ |
| Tamaño del repositorio | 1,8 GB |
| SoC objetivo | Qualcomm Snapdragon 8 Elite (SM8750), Hexagon V79 |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3-0.6B-diffusion-bd3lm-v0.1, una variante de difusión por bloques construida sobre Qwen3 de 0,6B parámetros. En lugar de generar token a token de forma autorregresiva, la difusión por bloques desruidiza bloques de tokens en paralelo, lo que permite un control de longitud y una generación potencialmente más paralela que la decodificación clásica. Los detalles de entrenamiento del checkpoint base (número de tokens, composición del dataset, uso de RLHF o DPO) no están disponibles en la información proporcionada.

La innovación de este repositorio concreto está en el despliegue: los pesos en 4 bits se recuantizaron de forma simétrica con GPTQ desde el checkpoint upstream, lo que según el autor acerca más los pesos al original que una cuantización afín de MLX. A partir de ahí se compilaron binarios de contexto qnn.htp con QAIRT 2.45.0.260326 para ejecutar el modelo en la NPU Hexagon V79 del Snapdragon 8 Elite. El paquete incluye android-pack.json, que detalla para cada fichero su ruta dentro de la carpeta de modelos de la app, su tamaño y su SHA-256, e indica qué ficheros provienen del paquete de iPhone (1,17 GB en total).

## Capacidades

- Generación de texto conversacional (modelo de chat) mediante difusión por bloques.
- Inferencia local en NPU Hexagon V79 de dispositivos Snapdragon 8 Elite.
- Ejecución en 4 bits con pesos recuantizados simétricamente con GPTQ.
- Integración con la aplicación DiffusorRT para Android mediante package/, phone.json y bpe.json.
- Verificación de integridad de la descarga mediante SHA-256 en android-pack.json.
- Soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión o audio: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Chat local en móvil sin conexión: la app DiffusorRT carga el paquete desde Android/data/ai.diffusorrt.phone/files/models/qwen3-bd3-q4-v79/ y ejecuta el modelo en la NPU del Snapdragon 8 Elite, sin enviar datos a la nube.
- Asistentes personales en el dispositivo: un modelo de 0,6B en 4 bits ocupa poco espacio y permite respuestas conversacionales dentro de una app Android con latencia de NPU, adecuado para sugerencias de texto o respuestas rápidas.
- Prototipado de investigación en difusión de lenguaje: permite experimentar con un modelo de difusión por bloques de 0,6B en hardware móvil, útil para estudiar la calidad y el comportamiento de la generación por bloques en un entorno real.
- Evaluación de cuantización GPTQ simétrica en NPU: el paquete sirve para comparar la calidad de los pesos GPTQ 4 bits frente a la cuantización afín de MLX en el paquete de iPhone, con el mismo modelo base.
- Distribución reproducible de modelos en apps Android: android-pack.json con rutas, tamaños y SHA-256 facilita que una app descargue y verifique el paquete fijando un commit del repositorio.
- Pruebas de despliegue en NPU Hexagon: los binarios qnn.htp con QAIRT 2.45.0.260326 permiten validar el flujo de compilación y ejecución de un modelo de difusión en el Hexagon V79 antes de integrarlo en producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica que los resultados de hardware, cuando se reportan, son específicos del dispositivo y del prompt.

## Requisitos de hardware

- NPU Qualcomm Hexagon V79 del Snapdragon 8 Elite (SM8750); los binarios de contexto qnn.htp solo se ejecutan en la NPU de ese SoC.
- Repositorio de 1,8 GB; el paquete completo de la app ocupa 1,17 GB según android-pack.json.
- VRAM o memoria equivalente: no disponible.
- GPU recomendadas: no aplica; el paquete está compilado para NPU Hexagon, no para GPU de escritorio.
- Compatibilidad con GPU consumer: no disponible; no hay paquete para RTX 4090 ni similares.
- Opciones de despliegue: aplicación DiffusorRT para Android con QAIRT 2.45.0.260326; no se indica soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DiffusorRT-Android-Qwen3-BD3LM-0.6B-Q4-V79 | 0,6B | No disponible | qnn.htp (NPU Hexagon V79) | Apache 2.0 | Hugging Face, 0 descargas |
| dllm-hub/Qwen3-0.6B-diffusion-bd3lm-v0.1 | 0,6B | No disponible | Checkpoint upstream | No disponible | Hugging Face |
| Paquete DiffusorRT para iPhone (mismo modelo base) | 0,6B | No disponible | Paquete iOS (1,17 GB) | Apache 2.0 | Referenciado en android-pack.json |

No se dispone de datos de rendimiento para comparar cualitativamente con alternativas; la comparación se limita a parámetros, formato, licencia y disponibilidad.

## Limitaciones y advertencias

- Los binarios qnn.htp solo funcionan en la NPU Hexagon V79 del Snapdragon 8 Elite; no son portables a otros SoC ni a GPU de escritorio.
- No es un checkpoint de Transformers ni una aplicación: es un paquete de datos compilados para la app DiffusorRT.
- Los pesos en 4 bits con GPTQ introducen pérdida de precisión frente al checkpoint original; no se han publicado métricas de degradación.
- No hay información sobre sesgos, riesgo de alucinación ni limitaciones de contexto o idioma.
- La licencia Apache 2.0 permite uso comercial, pero los derechos del checkpoint upstream quedan en manos de sus autores; deben respetarse LICENSE y NOTICE.
- El repositorio tiene 0 descargas y 0 likes, por lo que no hay evidencia comunitaria de funcionamiento ni de resultados reproducidos.
- Los resultados de hardware reportados por el autor son específicos del dispositivo y del prompt.
- Para integrar el paquete en una app conviene fijar un commit del repositorio y verificar los SHA-256 de android-pack.json.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Inaba2Meguru/DiffusorRT-Android-Qwen3-BD3LM-0.6B-Q4-V79
- Checkpoint base: https://huggingface.co/dllm-hub/Qwen3-0.6B-diffusion-bd3lm-v0.1
- Revisión del checkpoint base citada: https://huggingface.co/dllm-hub/Qwen3-0.6B-diffusion-bd3lm-v0.1/tree/60f77bba67ba94231c16f5fb29bc66c500b038f1
- Licencia: https://huggingface.co/Inaba2Meguru/DiffusorRT-Android-Qwen3-BD3LM-0.6B-Q4-V79/blob/main/LICENSE
- Aviso de atribución: https://huggingface.co/Inaba2Meguru/DiffusorRT-Android-Qwen3-BD3LM-0.6B-Q4-V79/blob/main/NOTICE
- Paquete de integración: https://huggingface.co/Inaba2Meguru/DiffusorRT-Android-Qwen3-BD3LM-0.6B-Q4-V79/tree/main/package
