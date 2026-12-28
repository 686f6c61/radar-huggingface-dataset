# heyanzhuo/kandinsky-sr-fluxenc-pruned

## Resumen

`kandinsky-sr-fluxenc-pruned` es un encoder VAE de la familia FLUX podado por canales y destilado por características, publicado por el usuario `heyanzhuo`. Sustituye al encoder original `flux_enc_576x704.bin` (34,3 M de parámetros) con una versión de 5,48 M de parámetros, lo que reduce el cómputo aproximadamente 6,8 veces manteniendo la salida en el espacio latente. El modelo se distribuye en formato ONNX y está orientado a pipelines de superresolución y a despliegues con el backend QNN (Qualcomm Neural Networks), según las etiquetas de la model card.

La relevancia radica en que los encoders VAE suelen ser el cuello de botella en memoria y latencia en pipelines de superresolución basados en latentes; esta versión comprimida permite encajar el encoder en dispositivos con recursos limitados sin cambiar la interfaz del pipeline. Fue entrenada con destilación de características en cuatro etapas supervisada por el encoder VAE completo de FLUX, sobre una NVIDIA RTX PRO 6000 Blackwell Server Edition.

La ficha se elabora a partir de la información pública disponible del repositorio (0 descargas, 0 likes, creado el 27 de diciembre de 2026). No se publican resultados de benchmarks estándar, datos de idiomas ni especificaciones completas de arquitectura del encoder.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder VAE de FLUX, podado por canales (canales `[48, 96, 192, 256]`) |
| Parametros totales | 5,48 M (original sin podar: 34,3 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo autoregresivo; entrada de imagen 576x704 según el nombre del archivo original) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de vision, no de texto) |
| Licencia | other |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

El modelo es un encoder VAE de la familia FLUX (`vae-encoder`) reducido mediante poda por canales: parte de la arquitectura original `flux_enc_576x704.bin` de 34,3 M de parámetros y la reduce a 5,48 M con canales `[48, 96, 192, 256]`, lo que representa aproximadamente 6,8 veces menos cómputo. La model card indica que la poda es "warm-started", es decir, inicializada desde los pesos del encoder original en lugar de entrenar desde cero, y que el resultado es un reemplazo directo ("drop-in replacement") del encoder sin fuga diagonal ("zero diagonal hatching").

El entrenamiento se realizó con destilación de características en cuatro etapas ("4-Stage Feature Distillation") usando como profesor el encoder VAE completo de FLUX. Se entrenaron 10 épocas y 18.740 pasos con batch de 16, durante 210,8 minutos en una NVIDIA RTX PRO 6000 Blackwell Server Edition. Las métricas de validación publicadas son: Huber en latente de 0,020325, L1 en latente de 0,036559 y PSNR de recodificación de 44,77 dB. No se especifican el tamaño ni la composición del dataset de entrenamiento, ni si hubo etapas de RLHF/DPO (no aplica a un encoder).

## Capacidades

- Codificación de imágenes al espacio latente de FLUX para pipelines de superresolución.
- Reemplazo directo del encoder `flux_enc_576x704.bin` con 6,8 veces menos cómputo.
- Ejecución en formato ONNX, compatible con backends de inferencia como ONNX Runtime y QNN.
- Poda por canales con destilación en cuatro etapas que preserva la calidad latente (PSNR de recodificación de 44,77 dB según la model card).
- Soporte de tool calling / function calling: no aplica (modelo de visión).
- Soporte de agentes y razonamiento multi-paso: no aplica.
- Capacidades multilingües: no aplica.
- Capacidad especial: encoder VAE variacional para el espacio latente de FLUX; no se mencionan modos de pensamiento, visión generativa ni audio.

## Casos de uso

- Superresolución local en dispositivos con NPU: el tamaño reducido (5,48 M de parámetros) y el formato ONNX/QNN permiten desplegar el encoder en hardware Qualcomm para reescalado de imágenes sin depender de servidores.
- Pipelines de difusión en producción: sustituye al encoder original de 34,3 M en un flujo FLUX existente sin modificar el código, reduciendo el tiempo de codificación de imagen de entrada.
- Procesamiento por lotes de imágenes en GPU consumer: la reducción de cómputo de 6,8 veces permite procesar lotes mayores en tarjetas con menos VRAM.
- Superresolución en tiempo real en aplicaciones de cámara o vídeo: la menor latencia del encoder facilita mantener tasas de fotogramas aceptables en hardware de borde.
- Integración en herramientas de edición de imagen con backend ONNX: al estar en ONNX, se puede cargar en ONNX Runtime para aplicaciones de escritorio sin necesidad de dependencias de PyTorch.
- Evaluación y destilación de encoders VAE: sirve como caso de estudio reproducible de poda por canales con destilación de características supervisada por un encoder completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card sí reporta métricas internas de validación durante el entrenamiento:

| Metric | Value |
| --- | --- |
| Mejor Huber en latente de validación | 0,020325 |
| Mejor L1 en latente de validación | 0,036559 |
| Mejor PSNR de recodificación en validación | 44,77 dB |
| Canales | `[48, 96, 192, 256]` (5,48 M de parámetros) |
| Épocas / pasos | 10 / 18.740 (batch=16) |
| Tiempo de entrenamiento | 210,8 min |
| GPU de entrenamiento | NVIDIA RTX PRO 6000 Blackwell Server Edition |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 5,48 M de parámetros, el espacio de pesos es de decenas de MB, por lo que cabe en GPUs consumer de gama baja.
- GPU recomendadas: no disponible en la model card; la GPU usada para entrenar fue una NVIDIA RTX PRO 6000 Blackwell Server Edition.
- Compatibilidad con GPU consumer: previsiblemente sí, dado el tamaño reducido del modelo (5,48 M de parámetros), aunque no hay datos publicados de latencia ni de VRAM pico medida.
- Opciones de despliegue: ONNX Runtime y backend QNN (Qualcomm Neural Networks), según las etiquetas de la model card. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un encoder VAE).
- Latencia y throughput estimados: no disponibles; la model card solo indica una reducción de cómputo de aproximadamente 6,8 veces respecto al encoder original de 34,3 M.

## Comparativa con modelos similares

| Modelo | Parámetros | Formato | Licencia | Notas |
|---|---|---|---|---|
| heyanzhuo/kandinsky-sr-fluxenc-pruned | 5,48 M | ONNX | other | Encoder VAE podado y destilado; versión pruned del encoder FLUX |
| flux_enc_576x704.bin (encoder FLUX original) | 34,3 M | binario original | la licencia de FLUX aplicable | Referencia de la que deriva; ~6,8× más cómputo |
| Otros encoders VAE para difusión | no disponible | no disponible | no disponible | No se dispone de datos fiables en la información proporcionada |

No se han encontrado en la información disponible otros modelos comparables con especificaciones verificables; cualquier comparación adicional sería especulativa.

## Limitaciones y advertencias

- Licencia "other": no se detallan los términos exactos en la model card; es obligatorio revisar el fichero de licencia del repositorio antes de cualquier uso comercial.
- Modelo de nicho: 0 descargas y 0 likes en el momento de la consulta, sin evidencia externa de uso en producción ni de pruebas independientes.
- Sin benchmarks públicos: las únicas métricas disponibles son las reportadas por el propio autor en su entrenamiento; no hay validación externa independiente.
- Orientado exclusivamente a la codificación de imágenes al espacio latente de FLUX; no es un modelo de texto ni genera imágenes por sí mismo.
- Compatibilidad limitada al espacio latente esperado por el pipeline FLUX/Kandinsky correspondiente; cambiar la arquitectura destino puede degradar la calidad.
- El formato ONNX y el backend QNN están orientados a despliegues concretos; el soporte en otros runtimes no está documentado.
- No se documentan sesgos, datos de entrenamiento ni procedencia del dataset de destilación, lo que dificulta evaluar riesgos de dominio.
- El nombre del repositorio menciona "kandinsky-sr", pero la model card describe un encoder FLUX; conviene verificar en cada pipeline qué encoder espera el modelo de superresolución.

## Enlaces

- Hugging Face: https://huggingface.co/heyanzhuo/kandinsky-sr-fluxenc-pruned
- Paper: no disponible
- Blog: no disponible
- Repositorio de código: no disponible
- Demo: no disponible
