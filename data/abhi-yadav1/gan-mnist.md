# Abhi-yadav1/gan-mnist

## Resumen

`Abhi-yadav1/gan-mnist` es una implementación educativa de una GAN vanilla (Goodfellow et al., 2014) entrenada desde cero en Python puro, usando exclusivamente la biblioteca estándar (sin NumPy ni PyTorch). Forma parte del proyecto personal `build-your-own-neural-network` del autor y su propósito es demostrar la viabilidad de implementar y entrenar una red generativa adversarial sin dependencias de frameworks de deep learning.

El modelo consta de un generador de 227.344 parámetros (100 → 256 → 784) y un discriminador de 201.217 parámetros (784 → 256 → 1), con un total de 428.561 parámetros. Se entrenó durante 12 épocas sobre un subconjunto de 2.000 imágenes de MNIST, con un batch de 32 y semilla 42, empleando técnicas de estabilización como label smoothing (0,1), ratio 3:1 de pasos generador/discriminador y tasas de aprendizaje diferenciadas (3e-4 para G, 1e-4 para D). El entrenamiento completo requirió aproximadamente 2 horas y 40 minutos en un único hilo de CPU.

Es relevante como pieza didáctica y como referencia de reproducibilidad: el autor documenta honestamente un fallo de mode collapse, incluye los resultados completos en JSON y proporciona un script de verificación. No es un modelo de propósito general ni apto para producción: no genera dígitos reconocibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GAN vanilla (MLP): generador 100→256→784, discriminador 784→256→1 |
| Parametros totales | 428.561 (227.344 generador + 201.217 discriminador) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos en JSON en coma flotante) |
| Idiomas soportados | no disponible (genera imágenes de 28×28, no texto) |
| Licencia | no disponible |
| Formato de pesos | JSON (`gan_model.json` con arquitectura, configuración y pesos) |

## Arquitectura y entrenamiento

La arquitectura es una GAN clásica con dos perceptrones multicapa. El generador proyecta un vector latente de dimensión 100 a 256 unidades con activación LeakyReLU y luego a 784 salidas con activación tanh (imagen de 28×28 aplanada). El discriminador toma los 784 píxeles, pasa por 256 unidades LeakyReLU y produce una salida escalar con sigmoide que representa la probabilidad de que la entrada sea real.

El entrenamiento se realizó sobre 2.000 imágenes de MNIST (no el dataset completo de 60.000), durante 12 épocas, con batch de 32 y semilla 42. Para corregir un colapso inicial del generador se aplicaron tres ajustes: tres pasos de generador por cada paso de discriminador, label smoothing de 0,1 y tasas de aprendizaje asimétricas (lr_g = 3e-4, lr_d = 1e-4). El autor documenta una búsqueda de tres configuraciones para seleccionar estos hiperparámetros. No se emplearon técnicas de regularización arquitectónica como minibatch discrimination ni feature matching, lo que el propio autor identifica como causa del mode collapse observado.

## Capacidades

- Generación de imágenes sintéticas de 28×28 píxeles a partir de ruido latente gaussiano de dimensión 100.
- Discriminación binaria real/falso sobre imágenes de 28×28.
- Entrenamiento e inferencia en Python puro, sin dependencias externas de deep learning.
- Verificación reproducible de métricas mediante el script `tools/verify_gan.py`.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües ni de texto: no es un modelo de lenguaje.
- No dispone de modo thinking, visión general, audio ni otras capacidades especiales.

## Casos de uso

- Docencia de fundamentos de GANs: sirve para ilustrar el equilibrio minimax, el colapso de modos y las técnicas de estabilización (label smoothing, ratios de paso, learning rates asimétricos) sin la complejidad de un framework.
- Estudio de mode collapse: el propio autor documenta el fallo y sugiere mitigaciones arquitectónicas, lo que convierte el modelo en un caso práctico de diagnóstico.
- Referencia de implementación desde cero: útil para quienes quieran replicar una GAN en entornos restringidos donde no se pueden instalar NumPy o PyTorch.
- Verificación de reproducibilidad: el script de verificación permite comprobar que las métricas reportadas se sostienen con los pesos guardados, un ejercicio útil en auditoría de resultados de investigación.
- Pruebas de pipelines de serialización de pesos: el formato JSON plano con arquitectura y pesos embebidos sirve para validar herramientas de carga y validación de modelos.
- Base para extensiones didácticas: punto de partida para añadir minibatch discrimination, feature matching o entrenar sobre el dataset MNIST completo como ejercicio práctico.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| D loss / G loss final | 0,7329 / 0,6973 (cerca del equilibrio, ln 2 ≈ 0,693) |
| D(real) P(real) media | 0,816 (99% de imágenes reales clasificadas como reales) |
| D(fake) P(real) media | 0,685 |
| Imágenes generadas que engañan a D | 85% (86% con una nueva muestra de ruido) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, FID, IS) en la información disponible. Las métricas anteriores miden el equilibrio adversarial, no la calidad de las muestras; el autor advierte explícitamente que las muestras son texturas de ruido brillante sin dígitos reconocibles.

## Requisitos de hardware

- VRAM estimada para inferencia: despreciable; el modelo cabe en memoria RAM de cualquier equipo (menos de 2 MB de pesos en JSON).
- GPU recomendadas: ninguna; el entrenamiento se realizó en un único hilo de CPU.
- Cabe en cualquier GPU consumer y en CPU sin problema.
- Opciones de despliegue: ejecución directa con Python 3 estándar; no es compatible con vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput: el entrenamiento completo (12 épocas, 2.000 imágenes) requirió aproximadamente 2 horas y 40 minutos en un hilo de CPU; la inferencia de una imagen es prácticamente instantánea.

## Comparativa con modelos similares

No disponible. No se han proporcionado datos de modelos comparables en la información disponible. Como referencia cualitativa, las GAN de MNIST habituales (DCGAN, Radford et al., 2015) emplean arquitecturas convolucionales, el dataset completo de 60.000 imágenes y frameworks como PyTorch o TensorFlow; este modelo es un MLP entrenado sobre 2.000 imágenes en Python puro, por lo que la comparación directa de rendimiento no es significativa.

## Limitaciones y advertencias

- Mode collapse documentado: las muestras generadas son texturas de ruido brillante sin dígitos reconocibles; engañar al discriminador no equivale a aprender la distribución de dígitos.
- Entrenado sobre solo 2.000 imágenes de MNIST (frente a las 60.000 del dataset completo), lo que limita la diversidad aprendida.
- Sin licencia declarada: no se especifican condiciones de uso comercial ni de redistribución; debe contactarse con el autor antes de cualquier uso.
- Sin información sobre sesgos: al operar sobre MNIST, los sesgos potenciales se limitan a la distribución de estilos de escritura del subconjunto, no evaluados.
- No es un modelo de lenguaje: no admite prompts, contexto, tool calling ni generación de texto; cualquier uso en esos escenarios es inválido.
- Formato de pesos JSON no estándar: no es directamente compatible con herramientas de inferencia convencionales; requiere el script del autor.
- Reproducibilidad dependiente de la semilla 42 y de la implementación exacta en Python puro; pequeñas variaciones en el orden de operaciones pueden alterar los resultados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Abhi-yadav1/gan-mnist
- Repositorio del proyecto: https://github.com/abhiyadavj2006-del/build-your-own-neural-network
- Paper original de la GAN (Goodfellow et al., 2014): no disponible en la información proporcionada
- Paper de DCGAN (Radford et al., 2015): no disponible en la información proporcionada
- Demo o espacio interactivo: no disponible
