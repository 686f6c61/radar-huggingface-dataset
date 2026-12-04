# MultiverseComputingCAI/Ash-DROID

## Resumen

Ash-DROID es un modelo vision-language-action (VLA) desarrollado por Multiverse Computing (organización MultiverseComputingCAI) orientado a robótica, concretamente a la manipulación robótica de propósito general al estilo del proyecto DROID. El modelo parte de una arquitectura VLA y ha sido sometido a un proceso de compresión propietario denominado CompactifAI, que combina técnicas de cuantización y tensor networks para reducir el coste computacional manteniendo el rendimiento. El resultado es un checkpoint compacto de aproximadamente 1.507 millones de parámetros (1,5 B) y 3 GB en safetensors.

La relevancia de este modelo radica en su enfoque: en lugar de entrenar un VLA desde cero, aplica compresión agresiva sobre un modelo base para hacerlo desplegable en hardware más modesto, algo crítico en robótica embebida donde las GPU de datacenter no están disponibles. Está entrenado sobre el dataset PolaRiS y acepta instrucciones en inglés junto con observaciones visuales para producir acciones motoras.

El acceso está restringido (gated): es necesario aceptar los términos de la licencia `ash-droid-license-terms` en Hugging Face antes de descargar los pesos. La información pública disponible sobre hiperparámetros de entrenamiento, composición exacta del dataset y resultados de benchmarks es limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA); variante comprimida mediante CompactifAI |
| Parametros totales | 1.506.968.288 (1,5 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el checkpoint se distribuye ya comprimido; no se detallan esquemas adicionales) |
| Idiomas soportados | inglés (en) |
| Licencia | ash-droid-license-terms (acceso restringido, requiere aceptación) |
| Formato de pesos | safetensors |
| Pipeline | robotics |
| Tamano del repo | 3,0 GB |
| Dataset de entrenamiento | owhan/PolaRiS-datasets |

## Arquitectura y entrenamiento

Ash-DROID es un modelo vision-language-action: recibe como entrada observaciones visuales (imágenes de cámara del robot) junto con una instrucción en lenguaje natural, y produce como salida acciones de control motor. La arquitectura sigue el paradigma VLA habitual, con un codificador visual, un backbone de lenguaje y un cabezal de acciones, aunque los detalles concretos de cada componente no se especifican en la información disponible.

El rasgo diferencial es la aplicación de CompactifAI, la técnica de compresión de Multiverse Computing que combina cuantización con tensor networks para reducir el número efectivo de parámetros y el coste de inferencia. El modelo se entrena sobre el dataset PolaRiS, orientado a manipulación robótica. No se dispone de información pública sobre el número de tokens de entrenamiento, la composición exacta del dataset, ni si se aplicaron fases de RLHF o DPO. Tampoco se detallan innovaciones de decodificación o atención.

## Capacidades

- Control robótico por instrucciones en lenguaje natural: genera acciones motoras a partir de observaciones visuales y comandos textuales.
- Comprensión visual: procesa imágenes de cámaras para interpretar la escena y los objetos.
- Manipulación de propósito general: orientado a tareas de agarre, colocación y manipulación de objetos.
- Ejecución de políticas de imitación: entrenado sobre datos de demostraciones (PolaRiS).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: solo inglés.
- Capacidades especiales (thinking mode, visión, audio): visión integrada como parte del pipeline VLA; no se documentan otras.

## Casos de uso

- Manipulación robótica en laboratorio: el modelo recibe la imagen de la cámara y una instrucción como "coge el cubo rojo" y emite la secuencia de acciones para el brazo robótico; su tamaño de 1,5 B facilita el despliegue en estaciones de trabajo con GPU de gama media.
- Investigación en VLA comprimidos: sirve como punto de comparación para estudiar el impacto de CompactifAI frente al modelo base sin comprimir, midiendo la pérdida de precisión en tareas de manipulación.
- Prototipado en robótica de bajo coste: al requerir menos recursos que un VLA de mayor tamaño, permite iterar políticas en robots con hardware limitado.
- Evaluación de políticas en simulación: puede integrarse en entornos simulados tipo PolaRiS para validar políticas antes de transferirlas a hardware real.
- Docencia y formación: útil para demostrar el pipeline completo de un VLA (percepción, instrucción, acción) en cursos de robótica e IA.
- Benchmarking de compresión: referencia para medir throughput y latencia de un VLA compacto frente a alternativas no comprimidas en tareas de manipulación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: con 1,5 B parámetros en safetensors de 3 GB (aproximadamente 16 bits), la inferencia en precisión nativa requiere del orden de 4-6 GB de VRAM contando activaciones y buffers de imagen.
- GPU recomendadas: RTX 4090, RTX 3090, A100 o H100 para despliegues de mayor throughput; también cabe en GPUs consumer de 8 GB o más si se cuantiza adicionalmente.
- Cabe en GPU consumer: sí, previsiblemente en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 y superiores.
- Opciones de despliegue: no se documentan integraciones específicas con vLLM, llama.cpp, Ollama o TGI; al ser un modelo de robótica, el despliegue se haría mediante el stack de inferencia del proyecto DROID o scripts propios en PyTorch.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Acceso |
|---|---|---|---|---|---|
| Ash-DROID | 1,5 B | no disponible | VLA robótica | ash-droid-license-terms | Restringido |
| OpenVLA | 7 B | no disponible | VLA robótica | permisiva (modelo abierto) | Abierto |
| RT-2 (Google DeepMind) | no disponible | no disponible | VLA robótica | propietaria | No público |

La comparación cuantitativa de rendimiento no está disponible. Ash-DROID destaca por su tamaño reducido (1,5 B frente a los 7 B de OpenVLA) gracias a la compresión, a costa de una licencia restrictiva y acceso controlado.

## Limitaciones y advertencias

- Acceso restringido: requiere aceptar los términos de la licencia en Hugging Face; no es descargable libremente.
- Licencia `ash-droid-license-terms`: es necesario revisar las condiciones antes de cualquier uso comercial; no se garantiza permiso de uso comercial.
- Solo inglés: las instrucciones deben formularse en inglés.
- Sesgos: no documentados, pero al entrenarse sobre un dataset concreto de robótica puede heredar sesgos de las demostraciones (objetos, entornos y tareas limitados).
- Riesgo de alucinación y fallos de política: como todo VLA, puede generar acciones incorrectas o inseguras ante escenas fuera de distribución.
- Contexto e idioma limitados: no se especifica la ventana de contexto ni el soporte de instrucciones largas.
- Falta de documentación pública: no hay datos de benchmarks, hiperparámetros ni detalles de entrenamiento, lo que dificulta la reproducibilidad.
- Uso en producción: requiere validación exhaustiva en el dominio robótico concreto y mecanismos de seguridad externos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MultiverseComputingCAI/Ash-DROID
- Dataset PolaRiS: https://huggingface.co/datasets/owhan/PolaRiS-datasets
- Paper CompactifAI (arXiv:2403.12945): https://arxiv.org/abs/2403.12945
- Paper arXiv:2504.16054: https://arxiv.org/abs/2504.16054
- Paper arXiv:2602.11337: https://arxiv.org/abs/2602.11337
- Paper arXiv:2604.09860: https://arxiv.org/abs/2604.09860
- Paper arXiv:2510.03827: https://arxiv.org/abs/2510.03827
- Paper arXiv:2306.03310: https://arxiv.org/abs/2306.03310
