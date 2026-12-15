# Amazon-FAR/Ora-FP8

## Resumen

Ora-FP8 es la versión cuantizada en FP8 (E4M3) de Ora-BF16, un modelo vision-language-action (VLA) de 9B parámetros desarrollado por Amazon-FAR (Frontier AI & Robotics) dentro de la familia Qwen3.5. El modelo está diseñado específicamente para robótica: razona en lenguaje natural y controla dos brazos robóticos a una frecuencia de 30 Hz, integrando visión, texto y acciones motoras en un único modelo.

La cuantización aplica FP8 a los pesos de las proyecciones MLP, atención y atención lineal, usando una escala por fila de salida, mientras que el codificador visual permanece en BF16. El repositorio incluye además el procesador de cámara y los tokenizadores de texto y acciones necesarios para el despliegue completo del pipeline robótico.

Su relevancia radica en que permite ejecutar un VLA de 9B a 30 Hz en hardware con aceleración nativa FP8 (H100, H200), reduciendo el tamaño del repositorio a 24,1 GB y facilitando el control robótico de baja latencia en entornos de producción. La licencia Apache 2.0 permite uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-language-action (familia Qwen3.5), con atención lineal y MLP; codificador visual en BF16 |
| Parametros totales | 9.457.799.740 (~9,46B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 (E4M3), una escala por fila de salida; codificador visual en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 24,1 GB) |

## Arquitectura y entrenamiento

Ora es un modelo vision-language-action construido sobre la arquitectura Qwen3.5, con bloques de atención estándar y atención lineal, además de capas MLP. El modelo combina un codificador visual con un backbone de lenguaje y una cabeza de acciones que produce comandos motores para dos brazos robóticos a 30 Hz. La versión FP8 cuantiza las proyecciones MLP, atención y atención lineal a FP8 (E4M3) con una escala por fila de salida, manteniendo el codificador visual en BF16 para preservar la calidad de la percepción.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de técnicas de alineación como RLHF o DPO. La model card indica que el paper, el código de entrenamiento y la infraestructura de RL están "coming soon", por lo que los detalles de entrenamiento no están publicados en la información disponible.

## Capacidades

- Razonamiento en lenguaje natural ("reasons in words") como paso intermedio antes de generar acciones motoras.
- Control robótico de dos brazos a 30 Hz mediante una cabeza de acciones dedicada.
- Percepción visual a través de un codificador de imágenes en BF16 y un procesador de cámara incluido en el repositorio.
- Tokenización específica de acciones, además del tokenizador de texto.
- Pipeline de robótica (`pipeline: robotics`) orientado a tareas de manipulación y control.
- Capacidades multilingües: no disponible.
- Soporte de tool calling / function calling: no disponible.
- Modo de razonamiento extendido (etiquetas think): no disponible.

## Casos de uso

- Manipulación robótica de dos brazos en entornos industriales: el modelo genera comandos motores a 30 Hz a partir de observaciones visuales, adecuado para tareas de pick-and-place, ensamblaje o clasificación donde se requiere control en tiempo real.
- Teleoperación asistida: el razonamiento en lenguaje del modelo permite interpretar instrucciones verbales del operador y traducirlas en trayectorias de brazo, útil en entornos colaborativos.
- Automatización de laboratorios: con el procesador de cámara y los tokenizadores incluidos, se puede desplegar en estaciones que manipulan muestras o material de laboratorio siguiendo instrucciones en texto.
- Investigación en VLA: al ser Apache 2.0 y estar basado en Qwen3.5, sirve como punto de partida para fine-tuning en tareas robóticas específicas o para estudiar el efecto de la cuantización FP8 en políticas de control.
- Despliegue en clústeres con H100/H200: la cuantización FP8 aprovecha la aceleración nativa de estas GPU para ejecutar el modelo a 30 Hz con menor huella de memoria que la versión BF16.
- Control de robots en logística: clasificación y movimiento de paquetes o componentes donde la percepción visual y la generación de acciones deben ocurrir en el mismo bucle de control.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo FP8 ocupa 24,1 GB, por lo que se necesita al menos ~24-28 GB de VRAM para cargar los pesos completos en FP8, más memoria para activaciones y el codificador visual en BF16.
- GPU recomendadas: H100 y H200, ya que la model card indica explícitamente que FP8 es la opción adecuada "cuando es la menor precisión que tu GPU y runtime aceleran de forma nativa, como en una H100 o H200".
- GPU de consumo: no se indica compatibilidad con GPU consumer; el requisito de ~24 GB de pesos más activaciones descarta la mayoría de GPU de consumo, y la aceleración FP8 nativa no está disponible en todas ellas.
- Opciones de despliegue: no disponible (la model card enlaza al README de GitHub para instrucciones de uso, pero no se detallan frameworks como vLLM, llama.cpp, Ollama o TGI).
- Latencia y throughput: el modelo está diseñado para controlar dos brazos a 30 Hz, lo que implica un presupuesto de ~33 ms por paso de control; no se publican cifras de throughput en tokens/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ora-FP8 | 9,46B | no disponible | VLA robótica (dos brazos, 30 Hz) | Apache 2.0 | Hugging Face (Amazon-FAR) |
| Ora-BF16 | 9,46B (base) | no disponible | VLA robótica en BF16 | Apache 2.0 | Hugging Face (Amazon-FAR) |
| Alternativas VLA de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparación directa disponible en la información proporcionada es con Ora-BF16, su modelo base: misma arquitectura y tamaño, pero en BF16 sin cuantizar, lo que implica mayor huella de memoria y menor aprovechamiento de la aceleración FP8 en H100/H200. No se dispone de datos de otros modelos VLA comparables en la información suministrada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; no se documentan sesgos en la model card.
- Riesgo de alucinación: no evaluado en la información disponible; al ser un modelo de razonamiento en lenguaje antes de actuar, existe riesgo de que el razonamiento intermedio sea incorrecto y se traduzca en acciones motoras erróneas.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no están disponibles, lo que impide evaluar su idoneidad para conversaciones largas o multilingües.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución; no se indican restricciones adicionales.
- Caveats para producción: la cuantización FP8 depende de que el runtime y la GPU aceleren FP8 de forma nativa; en hardware sin soporte FP8 el rendimiento puede degradarse o requerir fallback. El codificador visual permanece en BF16, por lo que la memoria total supera la de los pesos FP8. No se dispone de información sobre el paper, el código de entrenamiento ni la infraestructura de RL, lo que limita la reproducibilidad y la auditoría del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/Amazon-FAR/Ora-FP8
- Modelo base (BF16): https://huggingface.co/Amazon-FAR/Ora-BF16
- Sitio del proyecto: https://ora-omni.github.io
- GitHub (README y uso): https://github.com/amazon-far/Ora#usage
- Colección de checkpoints: https://huggingface.co/collections/Amazon-FAR/ora-6b20afcb4bc1fc17457e350c
