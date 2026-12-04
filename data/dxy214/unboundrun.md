# dxy214/UnboundRun

## Resumen

UnboundRun es un modelo de mundo (world model) orientado a la generación de vídeo en primera persona para parkour, desarrollado por el autor dxy214 y publicado en el repositorio YeyingLab. No es un modelo de lenguaje, sino un renderizador causal de vídeo RGB que transforma una secuencia de observaciones "whitebox" (geometría y estado del motor de juego) junto con un único fotograma de estilo en un vídeo coherente de cuatro fotogramas por bloque. Se construye como un fine-tuning del modelo base Wan-AI/Wan2.2-TI2V-5B, un modelo de difusión vídeo-a-vídeo de aproximadamente 5.000 millones de parámetros.

El modelo resuelve el problema de generar vídeo fotorrealista y temporalmente consistente a partir de información estructurada de un motor de juego, lo que permite controlar la trayectoria y la física de la escena sin depender únicamente de prompts de texto. La innovación principal es la condicionamiento "whitebox": el renderizador recibe la geometría del motor como señal de control y utiliza una memoria guiada por visibilidad 3D para mantener la coherencia entre bloques de fotogramas.

Es relevante ahora porque combina un modelo de difusión de vídeo de código abierto (Wan2.2) con un pipeline de renderizado causal de dos pasos de denoising, lo que reduce el coste computacional frente a la generación de vídeo tradicional y abre la puerta a aplicaciones de simulación, previsualización y creación de contenido interactivo. El repositorio tiene 10 GB de pesos y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusión vídeo-a-vídeo basado en transformer (fine-tuning de Wan2.2-TI2V-5B) con VAE causal compartido |
| Parametros totales | Aproximadamente 5.000 millones (heredados de Wan2.2-TI2V-5B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (procesa bloques de 4 fotogramas con memoria KV) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo de vídeo, no de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (dit_step500.safetensors), más VAE en .pth y text_table.pt |

## Arquitectura y entrenamiento

UnboundRun se basa en Wan2.2-TI2V-5B, un modelo de difusión de vídeo con arquitectura transformer y un VAE causal que comprime el vídeo en el espacio latente. El renderizador final es un "student" de la etapa 3 del pipeline de entrenamiento, que genera vídeo RGB en bloques de cuatro fotogramas mediante dos pasos de denoising y una confirmación limpia del KV cache (clean KV commit). La memoria guiada por visibilidad 3D, implementada en el repositorio de código fuente, utiliza la geometría opcional del motor para mantener la coherencia temporal entre bloques.

El entrenamiento se realizó sobre el dataset GameCrafter-Parkour-v3, que contiene datos emparejados de entrenamiento y validación. No se dispone de información sobre el número exacto de tokens o fotogramas de entrenamiento, la composición detallada del dataset ni si se aplicaron técnicas de RLHF o DPO (no aplicables a un modelo de difusión de vídeo). La innovación técnica destacable es el condicionamiento whitebox, que permite controlar la generación mediante la geometría del motor en lugar de solo texto, y el esquema de renderizado causal por bloques con memoria KV.

## Capacidades

- Generación de vídeo RGB en primera persona a partir de observaciones whitebox y un fotograma de estilo.
- Renderizado causal por bloques de cuatro fotogramas con dos pasos de denoising.
- Condicionamiento por geometría del motor (whitebox conditioning) para controlar trayectoria y física.
- Memoria guiada por visibilidad 3D para coherencia temporal entre bloques.
- Estilización visual a partir de un único fotograma de referencia.
- No soporta tool calling ni function calling (no es un modelo de lenguaje).
- No soporta agentes ni razonamiento multi-paso en el sentido de LLM.
- Capacidades multilingües no aplicables (modelo de vídeo).
- No dispone de modo thinking, visión general ni audio.

## Casos de uso

- Previsualización de niveles de parkour: el modelo genera vídeo fotorrealista a partir de la geometría del motor, permitiendo a los diseñadores visualizar el resultado antes de renderizar en producción.
- Creación de contenido para videojuegos: se puede usar para generar cinemáticas o secuencias de gameplay estilizadas a partir de datos del motor, reduciendo el coste de renderizado tradicional.
- Simulación y entrenamiento de agentes: el renderizador produce observaciones visuales coherentes que pueden alimentar políticas de aprendizaje por refuerzo en entornos de parkour.
- Prototipado rápido de estilos visuales: con un solo fotograma de estilo, el modelo aplica esa estética a toda la secuencia, útil para explorar direcciones artísticas.
- Generación de datasets sintéticos: se pueden crear vídeos etiquetados con ground truth de geometría para entrenar otros modelos de visión o de control.
- Demostraciones interactivas: el pipeline causal por bloques permite generar vídeo en tiempo casi real para aplicaciones de visualización en vivo.
- Investigación en world models: sirve como base para estudiar condicionamiento whitebox y memoria temporal en modelos de difusión de vídeo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; al tratarse de un modelo de aproximadamente 5.000 millones de parámetros en precisión completa, se estiman entre 10 y 20 GB de VRAM para los pesos, más el espacio para el VAE y las activaciones.
- GPU recomendadas: A100 (40 GB u 80 GB), H100, RTX 4090 (24 GB) para inferencia en precisión reducida.
- Cabe en GPU consumer: probablemente en RTX 4090 (24 GB) y RTX 3090 (24 GB) con cuantización o precisión media; no confirmado.
- Opciones de despliegue: el repositorio de código fuente (GitHub YeyingLab/UnboundRun) proporciona instrucciones de inferencia; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a difusión de vídeo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| UnboundRun | ~5.000 M | Bloques de 4 fotogramas | No disponible | Apache 2.0 | Hugging Face (dxy214/UnboundRun) |
| Wan2.2-TI2V-5B | ~5.000 M | No disponible | No disponible | Apache 2.0 | Hugging Face (Wan-AI/Wan2.2-TI2V-5B) |
| Otros modelos de vídeo (p. ej., Stable Video Diffusion) | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al ser un modelo de vídeo entrenado con datos específicos de parkour, puede presentar sesgos en la representación de escenas y estilos.
- Riesgo de alucinación: como modelo generativo, puede producir artefactos visuales o inconsistencias temporales, especialmente fuera de la distribución de entrenamiento.
- Limitaciones de contexto o idioma: no aplica idioma; la ventana de contexto se limita a bloques de cuatro fotogramas con memoria KV, lo que puede afectar a secuencias muy largas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se debe conservar el aviso de licencia y atribuir al autor original; el VAE proviene de Wan2.2 y mantiene su propia licencia.
- Caveats para producción: el modelo depende de la geometría del motor (whitebox) para un rendimiento óptimo; sin ella, la calidad puede degradarse. El repositorio tiene 0 descargas y 0 likes, lo que indica que es un modelo reciente y poco validado por la comunidad. No se han publicado benchmarks que permitan comparar su rendimiento de forma objetiva.

## Enlaces

- Hugging Face: https://huggingface.co/dxy214/UnboundRun
- Código fuente e instrucciones de inferencia: https://github.com/YeyingLab/UnboundRun
- Página del proyecto y demos: https://yeyinglab.github.io/UnboundRun/
- Dataset de entrenamiento y validación: https://huggingface.co/datasets/teawhite/GameCrafter-Parkour-v3
- Modelo base Wan2.2-TI2V-5B: https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B
- VAE oficial de Wan2.2: https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B/blob/921dbaf3f1674a56f47e83fb80a34bac8a8f203e/Wan2.2_VAE.pth
