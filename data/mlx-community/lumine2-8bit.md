# mlx-community/Lumine2-8bit

## Resumen

Lumine2-8bit es la conversión cuantizada a 8 bits del modelo Lumine2, un agente de juego multimodal (visión-lenguaje) desarrollado por LumineResearch. El modelo recibe capturas de pantalla de videojuegos y genera acciones de teclado y ratón, lo que lo convierte en un agente visual de control directo para entornos de juego en tiempo real. Esta variante concreta ha sido producida por la comunidad mlx-community para ejecutarse en Apple Silicon mediante la librería mlx-vlm.

El modelo base emplea una arquitectura del tipo qwen3_5 (según los tags del repositorio) con aproximadamente 9.410 millones de parámetros totales, y está orientado a la tarea image-text-to-text. Su relevancia radica en que aborda un problema poco cubierto por los LLM generalistas: el control de agentes en videojuegos mediante entrada de teclado y ratón a partir de píxeles, sin necesidad de API del juego ni de información interna del motor.

Esta ficha describe la variante cuantizada de 8 bits con grupo de 64, que ocupa unos 10,4 GB en disco, mantiene el codificador visual en BF16 y está pensada para despliegue local en hardware Apple. Los idiomas declarados son inglés y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_5 (transformer multimodal vision-lenguaje), según tags del repositorio |
| Parametros totales | 9.409.813.744 (dato real de safetensors) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit affine, group size 64 (capas del modelo de lenguaje); codificador visual en BF16; existe variante bf16 complementaria |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (layout MLX) |
| Tamano del repo | 10,4 GB |
| Libreria de inferencia | mlx-vlm (verificado con mlx-vlm 0.8.2, mlx 0.32.5) |
| Pipeline | image-text-to-text |
| Modelo base | LumineResearch/Lumine2 |

## Arquitectura y entrenamiento

La información disponible no detalla la composición del dataset de entrenamiento, el número de tokens utilizados ni si se aplicaron fases de RLHF o DPO. Lo que sí se conoce es que se trata de un modelo multimodal de tipo vision-lenguaje con arquitectura qwen3_5, que combina un codificador visual con un modelo de lenguaje y produce como salida secuencias estructuradas de acciones en lugar de texto libre. El modelo base incorpora tensores de borrador (MTP draft tensors) para decodificación especulativa; esta conversión MLX los omite deliberadamente.

La conversión a MLX aplica cuantización afín de 8 bits con tamaño de grupo 64 a las capas elegibles del modelo de lenguaje, mientras que el codificador visual permanece en BF16. Se conservan el tokenizer original, los ficheros de procesador y la plantilla de chat. La salida del modelo se organiza en seis "action slices" delimitadas por tokens especiales (`<|action_start|>`, `<|action_sep|>`, `<|action_end|>`), donde cada slice corresponde a una entrada de teclado o ratón. El preprocesado de imagen verificado en la model card aplica codificación JPEG de calidad 95, reescalado a 1280×720 y posterior redimensionado a 800×448.

## Capacidades

- Generación de acciones de teclado y ratón a partir de capturas de pantalla de videojuegos, con salida estructurada en seis slices de acción.
- Comprensión de imágenes (image-text-to-text) orientada a la interpretación de escenas de juego.
- Control de agente en tiempo real mediante un cliente que captura pantalla y envía entrada al servidor compatible.
- Soporte de plantilla de chat y prompts de sistema específicos por juego y por modo (por ejemplo, modo "instant").
- Modo de razonamiento desactivable (`--no-enable-thinking` en la CLI de mlx-vlm), lo que sugiere soporte de etiquetas think en el modelo base.
- Capacidades multilingües limitadas a inglés y chino.
- No se documenta soporte de tool calling ni function calling en la información disponible.
- No se documenta soporte de audio ni de vídeo multi-frame; el ejemplo de la model card es de un único frame.

## Casos de uso

- Agentes de juego automatizados: el modelo puede controlar un personaje en un videojuego capturando la pantalla y emitiendo pulsaciones de teclas y movimientos de ratón, integrándose con el cliente oficial de Lumine 2 para partidas en vivo.
- Investigación en agentes visuales: sirve como banco de pruebas para estudiar cómo un modelo vision-lenguaje traduce píxeles en acciones de bajo nivel, con salidas estructuradas y fáciles de parsear.
- Evaluación de políticas de control en entornos simulados: permite comparar estrategias de prompting (modo instant frente a otros modos) sobre el mismo motor de inferencia.
- Prototipado local en Apple Silicon: al estar empaquetado para mlx-vlm, permite iterar sobre agentes de juego en un portátil o estación Mac sin GPU dedicada, con un peso de 10,4 GB en disco.
- Generación de demostraciones y datasets de interacción: el modelo puede producir trayectorias sintéticas de acciones a partir de capturas, útiles para aumentar datos de entrenamiento de otros agentes.
- Benchmarking de cuantización: al existir una variante bf16 complementaria, esta versión de 8 bits permite medir la degradación de calidad frente al modelo original en tareas de control de juego.
- Integración en pipelines de investigación multimodal: el formato safetensors MLX y la plantilla de chat estándar facilitan el uso dentro de flujos de evaluación con mlx-vlm.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/unified memory estimada: los pesos ocupan unos 10,4 GB en disco en formato 8-bit; en memoria unificada se recomienda al menos 12-16 GB libres para pesos más caché KV y buffers de inferencia.
- GPU recomendadas: Apple Silicon (verificado en M3 Max con Python 3.12); no se documenta soporte para GPU NVIDIA o AMD en esta variante MLX.
- ¿Cabe en GPU de consumo? Sí, en equipos Apple Silicon con memoria unificada suficiente (M-series con 16 GB o más); no aplica a GPU de consumo NVIDIA por el formato MLX.
- Opciones de despliegue: mlx-vlm (versión 0.8.2 probada) sobre mlx 0.32.5; requiere macOS 15 o superior por la dependencia de OpenCV 5.1.0.95. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles en la información proporcionada.
- Dependencias del ejemplo: opencv-python 5.1.0.95, Pillow 13.0.0.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. La única referencia directa es la variante bf16 del mismo modelo, que se compara a continuación en los aspectos documentados.

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Lumine2-8bit (esta ficha) | 9.409.813.744 | no disponible | 8-bit affine, group 64 | Apache 2.0 | Hugging Face, mlx-vlm |
| Lumine2-bf16 (variante complementaria) | no disponible (mismo modelo base) | no disponible | BF16 | Apache 2.0 | Hugging Face, mlx-vlm |
| Lumine2 (modelo base) | no disponible | no disponible | original | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- Idiomas limitados a inglés y chino; no se declara soporte de castellano ni de otros idiomas.
- Es un modelo especializado en control de juego; su uso fuera de ese dominio no está documentado y probablemente degrade su utilidad.
- La salida depende de tokens especiales (`<|action_start|>`, `<|action_sep|>`, `<|action_end|>`); si se eliminan o filtran, las acciones no se pueden parsear correctamente.
- Riesgo de alucinación inherente a los modelos vision-lenguaje: puede emitir acciones incoherentes con la escena o fallar en la interpretación de estados poco representados.
- La conversión omite los tensores de borrador MTP del modelo base, por lo que no se beneficia de la decodificación especulativa original.
- Solo se ha verificado un caso de un único frame; no hay evidencia documentada de robustez en secuencias largas o en juegos distintos del ejemplo.
- Requiere macOS 15 o superior por la dependencia de OpenCV; no es desplegable en Linux ni Windows con esta librería.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base y del cliente oficial de Lumine 2 para despliegues en producción.
- No se documentan sesgos específicos ni evaluaciones de seguridad; el modelo podría reproducir sesgos presentes en los datos de entrenamiento, no disponibles.
- El número de descargas (11) y likes (1) es muy bajo, lo que sugiere poca validación comunitaria de esta conversión concreta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mlx-community/Lumine2-8bit
- Modelo base: https://huggingface.co/LumineResearch/Lumine2
- Checkpoint fuente: https://huggingface.co/LumineResearch/Lumine2/tree/64536d015fde3c5b519b05b314ada4c64beb646f
- Variante bf16 complementaria: https://huggingface.co/mlx-community/Lumine2-bf16
- Repositorio mlx-vlm: https://github.com/Blaizzy/mlx-vlm
- Proyecto y cliente Lumine 2: https://github.com/LumineResearch/Lumine2
- Licencia: https://huggingface.co/mlx-community/Lumine2-8bit/blob/main/LICENSE
