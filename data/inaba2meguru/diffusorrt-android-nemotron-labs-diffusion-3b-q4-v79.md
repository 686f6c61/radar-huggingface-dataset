# Inaba2Meguru/DiffusorRT-Android-Nemotron-Labs-Diffusion-3B-Q4-V79

## Resumen

DiffusorRT Android Nemotron-Labs-Diffusion-3B Q4 V79 es un paquete de ejecución derivado de `nvidia/Nemotron-Labs-Diffusion-3B`, un modelo de difusión de 3B parámetros publicado por NVIDIA Labs. El autor, Inaba2Meguru, ha re-cuantizado los pesos originales a 4 bits simétricos mediante GPTQ y los ha compilado en binarios de contexto `qnn.htp` (QAIRT 2.45.0.260326) para ejecutarse sobre la NPU Hexagon V79 de los SoC Qualcomm Snapdragon 8 Elite (SM8750) en Android.

El interés del paquete reside en que reúne en un único conjunto de pesos tres modos de decodificación —difusión, autorregresiva y auto-especulativa— y los empaqueta para inferencia en dispositivo móvil, algo poco habitual en modelos de 3B parámetros. No es un checkpoint de Transformers ni una aplicación: es un artefacto de despliegue con el modelo compilado, la configuración de la app (`phone.json`) y los activos del tokenizador (`bpe.json`).

El repositorio ocupa 6,8 GB e incluye referencias a archivos del paquete de iPhone que deben descargarse de otro repositorio (4,69 GB en total). La licencia es la NVIDIA Nemotron Open Model License.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusión (familia Nemotron-Labs-Diffusion), con modos de decodificación de difusión, autorregresiva y auto-especulativa sobre los mismos pesos |
| Parametros totales | 3B (según el nombre del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits simétrica con GPTQ (re-cuantizada desde el checkpoint upstream) |
| Idiomas soportados | no disponible |
| Licencia | nvidia-nemotron-open-model-license |
| Formato de pesos | Binarios de contexto `qnn.htp` (QAIRT 2.45.0.260326) para NPU Hexagon V79; no es un checkpoint de Transformers |

## Arquitectura y entrenamiento

El modelo base es `nvidia/Nemotron-Labs-Diffusion-3B` (revisión `0d51902d`), un modelo de difusión de 3B parámetros. La model card del paquete indica que los mismos pesos sirven para decodificación por difusión, autorregresiva y auto-especulativa, lo que sugiere un diseño que permite alternar entre paradigmas de generación sin cambiar de checkpoint.

El paquete de Inaba2Meguru no entrena el modelo: re-cuantiza los pesos a 4 bits simétricos con GPTQ, una elección que el autor describe como más cercana al checkpoint original que los pesos 4-bit afines de MLX, y por ello el paquete de ejecución es propio y no reutiliza el de iPhone. Los binarios se compilan con QAIRT 2.45.0.260326 para el Hexagon V79. No se dispone de datos sobre el conjunto de entrenamiento, número de tokens, composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto mediante decodificación por difusión, autorregresiva o auto-especulativa sobre los mismos pesos.
- Ejecución en la NPU Hexagon V79 de Snapdragon 8 Elite (SM8750) mediante binarios `qnn.htp`.
- Integración con la app DiffusorRT para Android a través de `phone.json` y `bpe.json`.
- Capacidades de razonamiento, código, matemáticas o visión: no disponibles en la información proporcionada.
- Soporte de tool calling o function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles.
- Modo de pensamiento (etiquetas think), audio u otras modalidades: no disponible.

## Casos de uso

- Inferencia local en móvil con Snapdragon 8 Elite: el paquete está compilado específicamente para la NPU Hexagon V79, de modo que la app DiffusorRT puede ejecutar el modelo sin conexión en un teléfono SM8750, aprovechando la aceleración del NPU en lugar de la CPU o GPU.
- Asistentes personales sin conexión: al ejecutarse íntegramente en el dispositivo, el modelo permite generar texto en escenarios sin red, con los datos del usuario sin salir del teléfono.
- Prototipado de decodificación por difusión en dispositivo: el paquete permite comparar en hardware real los modos de difusión, autorregresivo y auto-especulativo con los mismos pesos, útil para investigar latencia y calidad en plataformas móviles.
- Aplicaciones de privacidad sensible: al no requerir servicios en la nube, encaja en casos donde el texto generado no debe abandonar el dispositivo, como notas personales o borradores de mensajes.
- Evaluación de cuantización 4-bit GPTQ en NPU: investigadores pueden medir la degradación de calidad frente al checkpoint upstream de 3B y frente a la variante 4-bit afín de MLX.
- Integración en pipelines de aplicaciones Android: el archivo `android-pack.json` documenta rutas, tamaños y SHA-256 de cada archivo, lo que facilita la verificación de integridad y el empaquetado en el directorio `Android/data/ai.diffusorrt.phone/files/models/nemotron-3b-q4-v79/`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- SoC obligatorio: Qualcomm Snapdragon 8 Elite (SM8750) con NPU Hexagon V79; los binarios de contexto solo se ejecutan en esa NPU.
- VRAM/RAM estimada: no disponible de forma explícita; el repositorio ocupa 6,8 GB y el paquete completo de descarga se indica en 4,69 GB.
- GPU recomendadas: no aplica; el paquete está orientado a la NPU Hexagon V79, no a GPU de escritorio.
- Compatibilidad con GPU de consumo: no disponible; el artefacto no es un checkpoint de Transformers ni GGUF.
- Opciones de despliegue: app DiffusorRT para Android con QAIRT 2.45.0.260326; no se indica soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la model card advierte que los resultados de hardware, cuando se reportan, son específicos del dispositivo y del prompt.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DiffusorRT Android Nemotron-Labs-Diffusion-3B Q4 V79 | 3B | no disponible | qnn.htp (NPU Hexagon V79) | nvidia-nemotron-open-model-license | Hugging Face, 0 descargas |
| nvidia/Nemotron-Labs-Diffusion-3B (upstream) | 3B | no disponible | checkpoint de Transformers | nvidia-nemotron-open-model-license | Hugging Face |
| Paquete DiffusorRT para iPhone (referenciado en la model card) | 3B | no disponible | paquete propio para iPhone | no disponible | referenciado en `android-pack.json` |

El paquete Android no es intercambiable con el de iPhone: el autor indica que los pesos 4-bit GPTQ simétricos son propios y que el paquete de ejecución es distinto.

## Limitaciones y advertencias

- El artefacto solo funciona en la NPU Hexagon V79 de Snapdragon 8 Elite (SM8750); no es portable a otros SoC ni a GPU de escritorio.
- No es un checkpoint de Transformers ni una aplicación: requiere la app DiffusorRT y seguir `android-pack.json` para colocar los archivos en la ruta correcta.
- Los binarios se compilaron con QAIRT 2.45.0.260326; versiones distintas del runtime pueden no ser compatibles.
- La cuantización 4-bit GPTQ introduce degradación de calidad frente al checkpoint upstream; no se han publicado métricas que la cuantifiquen.
- La licencia NVIDIA Nemotron Open Model License es "other" y no equivale a Apache 2.0 ni MIT; deben revisarse sus términos antes de uso comercial.
- El repositorio tiene 0 descargas y 0 likes, y fue creado en noviembre de 2026; no hay evidencia pública de validación por terceros.
- Sesgos conocidos, riesgo de alucinación, limitaciones de contexto e idioma: no disponibles en la información proporcionada.
- El paquete referencia archivos del paquete de iPhone que deben descargarse de otro repositorio (4,69 GB en total), lo que complica el despliegue.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Inaba2Meguru/DiffusorRT-Android-Nemotron-Labs-Diffusion-3B-Q4-V79
- Modelo base: https://huggingface.co/nvidia/Nemotron-Labs-Diffusion-3B
- Revisión del modelo base citada: https://huggingface.co/nvidia/Nemotron-Labs-Diffusion-3B/tree/0d51902da1f8869f83413ce642fab402fa5641e0
- Licencia: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-nemotron-open-model-license/
