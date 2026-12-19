# Amazon-FAR/Ora-FP8

## Resumen

Ora-FP8 es la versión cuantizada a FP8 del modelo Ora-BF16, un modelo vision-language-action (VLA) de 9,46 mil millones de parámetros desarrollado por Amazon-FAR (Frontier AI Research). El modelo está diseñado específicamente para robótica: razona en lenguaje natural y controla dos brazos robóticos a una frecuencia de 30 Hz, combinando percepción visual, razonamiento textual y generación de acciones motoras en un único modelo.

La cuantización se aplica a los pesos de las proyecciones MLP, atención y atención lineal, convertidos a FP8 (formato E4M3) con una escala por fila de salida, mientras que el codificador visual permanece en BF16. El repositorio incluye además el procesador de cámara y los tokenizadores de texto y de acciones. La arquitectura subyacente es de tipo Qwen3.5, según las etiquetas del Hub, y la licencia Apache 2.0 facilita su uso comercial e industrial.

Su relevancia radica en ser una de las pocas alternativas abiertas de modelos VLA de escala media (9B) con cuantización nativa FP8, pensada para despliegue en GPUs con soporte acelerado de FP8 como H100 o H200, donde se obtiene el máximo rendimiento sin sacrificar la precisión del codificador visual.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) basada en Qwen3.5, con atención lineal y proyecciones MLP/atención |
| Parámetros totales | 9.457.799.740 (aproximadamente 9,46B) |
| Parámetros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | FP8 (E4M3) con una escala por fila de salida; codificador visual en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Pipeline | robotics |
| Modelo base | Amazon-FAR/Ora-BF16 |
| Tamaño del repositorio | 12,1 GB |

## Arquitectura y entrenamiento

Ora es un modelo vision-language-action de 9B parámetros que integra un codificador visual (mantenido en BF16 en esta versión cuantizada), un backbone de lenguaje basado en Qwen3.5 con capas de atención lineal, y cabezas de generación de acciones para control robótico. La cuantización FP8 se aplica únicamente a los pesos de las proyecciones MLP, atención y atención lineal, usando una escala por fila de salida, lo que reduce el tamaño del modelo y permite aceleración nativa en hardware con soporte FP8 (H100, H200). El codificador visual permanece en BF16 para preservar la fidelidad de la percepción.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF o DPO. El autor indica que el paper, el código de entrenamiento y la infraestructura de RL están "coming soon", por lo que los detalles de entrenamiento no están publicados. La innovación técnica destacable es la propia integración de razonamiento en palabras con control motor a 30 Hz en un modelo de 9B, junto con la cuantización FP8 por fila que mantiene el codificador visual en BF16.

## Capacidades

- Razonamiento en lenguaje natural (reasoning in words) combinado con generación de acciones motoras.
- Control de dos brazos robóticos a 30 Hz.
- Percepción visual mediante codificador de cámara incluido en el repositorio.
- Tokenización de texto y de acciones (tokenizadores incluidos).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente.
- Capacidades multilingües: no disponible.
- Modo de pensamiento (thinking mode): no disponible.
- Capacidades de visión: sí (codificador visual en BF16).

## Casos de uso

- Control de brazos robóticos en entornos industriales: el modelo genera acciones motoras a 30 Hz para dos brazos, adecuado para tareas de manipulación como pick-and-place, ensamblaje o clasificación de piezas, donde la frecuencia de control y la percepción visual son críticas.
- Robótica de servicio en entornos domésticos: al combinar razonamiento en lenguaje con control motor, puede interpretar instrucciones verbales y traducirlas en secuencias de acciones sobre objetos, útil en prototipos de asistentes domésticos.
- Investigación en VLA: como modelo abierto con licencia Apache 2.0 y cuantización FP8, sirve como base para experimentos de aprendizaje por refuerzo o fine-tuning en robótica, especialmente en GPUs H100/H200 donde FP8 se acelera nativamente.
- Despliegue en edge con GPUs de datacenter: la versión FP8 reduce el tamaño del repositorio a 12,1 GB, facilitando la carga en memoria y el despliegue en servidores con H100/H200 para inferencia de baja latencia a 30 Hz.
- Evaluación comparativa de cuantización: permite comparar el rendimiento de FP8 frente a BF16 (Ora-BF16) en tareas de control robótico, midiendo el impacto de la cuantización en la precisión de las acciones.
- Integración en pipelines de simulación y gemelo digital: el modelo puede ejecutarse en entornos simulados para validar políticas de control antes de desplegarlas en hardware real, gracias a su naturaleza de política de robótica.
- Demostración interactiva: el Space de Hugging Face (Amazon-FAR/Ora) permite probar el modelo sin infraestructura propia, útil para evaluar capacidades antes de invertir en despliegue.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 12,1 GB en FP8; se estima un consumo de VRAM en torno a 12-16 GB para los pesos, más el codificador visual en BF16 y las activaciones, por lo que se recomienda al menos 24 GB de VRAM para un despliegue cómodo.
- GPU recomendadas: H100 o H200, donde FP8 se acelera nativamente (según indica el autor); también GPUs con soporte FP8 como L40S o RTX 4090 (Ada Lovelace) para inferencia.
- ¿Cabe en consumer GPU? Sí, en GPUs con al menos 24 GB de VRAM como RTX 4090, aunque el rendimiento FP8 nativo es mejor en H100/H200.
- Opciones de despliegue: no se especifican en la información disponible; el repositorio incluye procesador de cámara y tokenizadores, pero no se indican frameworks concretos (vLLM, llama.cpp, Ollama, TGI).
- Latencia y throughput estimados: no disponibles; el requisito de control a 30 Hz implica una latencia por paso inferior a 33 ms, pero no se publican mediciones.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Los modelos VLA abiertos de escala similar (como OpenVLA o variantes de RT-2) no aparecen referenciados en la información disponible, por lo que no se puede establecer una comparativa con datos verificados.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles.
- Riesgo de alucinación: no disponible; al ser un modelo de razonamiento en lenguaje, existe riesgo inherente de generar razonamientos incorrectos que deriven en acciones erróneas.
- Limitaciones de contexto o idioma: no se especifica la longitud de contexto ni los idiomas soportados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución, con obligación de incluir aviso de licencia y atribución.
- Caveats para producción: la cuantización FP8 puede degradar la precisión respecto a BF16; el autor recomienda FP8 solo cuando sea la precisión más baja que la GPU y el runtime aceleren nativamente (H100/H200). El codificador visual permanece en BF16, por lo que el despliegue debe soportar precisión mixta. El paper, código de entrenamiento e infraestructura de RL no están publicados ("coming soon"), lo que limita la reproducibilidad y la auditoría del entrenamiento. No se documentan benchmarks ni latencias medidas.

## Enlaces

- Hugging Face: https://huggingface.co/Amazon-FAR/Ora-FP8
- Modelo base: https://huggingface.co/Amazon-FAR/Ora-BF16
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/Amazon-FAR/Ora
- Sitio del proyecto: https://ora-omni.github.io
- GitHub README: https://github.com/amazon-far/Ora#usage
- Colección de checkpoints: https://huggingface.co/collections/Amazon-FAR/ora-6b20afcb4bc1fc17457e350c
