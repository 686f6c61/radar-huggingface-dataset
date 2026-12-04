# elbahramino/uni-DAD-FSIG

## Resumen

Uni-DAD-FSIG es un conjunto de pesos entrenados publicado por Yara Bahram y colaboradores (Universidad de Quebec, ETS Montreal) que acompaña al artículo "Uni-DAD: Unified Distillation and Adaptation of Diffusion Models for Few-step Few-shot Image Generation", aceptado en CVPR 2026. No es un modelo de lenguaje ni un modelo generativo de propósito general: se trata de generadores de imágenes destilados para dominios concretos, capaces de producir muestras en solo 3 pasos de inferencia (NFE = 3) a partir de un ajuste de apenas 10 imágenes objetivo.

El repositorio contiene dos generadores independientes, uno adaptado al dominio Babies y otro a MetFaces, ambos derivados del modelo Guided-DDPM entrenado sobre FFHQ-256. La innovación central del trabajo es unificar en un único proceso la destilación de un modelo de difusión en pocos pasos y la adaptación a un dominio con muy pocos datos, evitando la degradación típica de los enfoques que abordan ambas tareas por separado.

Es relevante para investigadores que trabajan en generación few-shot, personalización de modelos de difusión y eficiencia de inferencia, ya que ofrece pesos reproducibles con métricas FID e Intra-LPIPS publicadas y un pipeline de evaluación reproducible sobre el código oficial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red de difusión basada en Guided-DDPM (UNet DhariwalUNetAdapter), destilada a 3 pasos (NFE = 3) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de generación de imágenes) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch `state_dict` (`.bin`, cargable con `torch.load`) |
| Resolución de imagen | 256 x 256 (heredada de FFHQ-256) |
| Pasos de inferencia | 3 (NFE = 3) |
| Datos de adaptación | 10 imágenes objetivo por dominio (Babies y MetFaces) |
| Tamaño del repositorio | 4.4 GB |
| Librería | PyTorch |

## Arquitectura y entrenamiento

Cada modelo es un generador estudiante obtenido mediante destilación a partir del modelo profesor Guided-DDPM entrenado en FFHQ-256. La red implementa la clase `DhariwalUNetAdapter` del repositorio oficial y se guarda como `state_dict` de PyTorch. El proceso de destilación reduce el número de evaluaciones de función (NFE) a 3, lo que supone un orden de magnitud menos de pasos que un muestreo de difusión estándar (habitualmente decenas de pasos).

El entrenamiento combina destilación y adaptación al dominio en un marco unificado, con un profesor objetivo ponderado por un hiperparámetro `a` (0.25 para Babies y 0.75 para MetFaces) que regula la mezcla entre el profesor original y el ajuste al dominio objetivo. La adaptación se realiza con solo 10 imágenes del dominio destino, lo que sitúa al modelo en el régimen de few-shot extremo. No se dispone de información sobre el número total de tokens, composición del dataset de destilación ni sobre el uso de RLHF o DPO, que no aplican a este tipo de modelo.

## Capacidades

- Generación de imágenes fotorrealistas de 256 x 256 en dominios concretos (rostros tipo Babies y MetFaces).
- Muestreo en solo 3 pasos de inferencia, lo que reduce drásticamente el coste computacional frente a difusión estándar.
- Adaptación few-shot: el modelo ha sido ajustado con 10 imágenes por dominio.
- Dos variantes de pesos independientes, una por dominio objetivo.
- Evaluación reproducible mediante script oficial que calcula FID sobre 5K muestras e Intra-LPIPS.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües, al no ser un modelo de lenguaje.
- No dispone de modo thinking, visión general, audio ni otras capacidades multimodales más allá de la generación de imágenes.

## Casos de uso

- Investigación en generación few-shot: reproducir los resultados del artículo con los pesos publicados y el script `eval_released.sh` para validar FID e Intra-LPIPS sobre 5K muestras.
- Personalización de dominios con datos escasos: adaptar el generador a un nuevo dominio visual disponiendo solo de unas pocas imágenes de referencia, siguiendo la receta del paper.
- Aumento de datos sintéticos: generar muestras adicionales de un dominio concreto (por ejemplo, rostros de un estilo o demografía específica) para entrenar clasificadores o detectores con pocos ejemplos reales.
- Benchmarking de métodos de destilación: usar los pesos como línea base frente a otras técnicas de destilación de difusión en pocos pasos.
- Docencia y divulgación: ilustrar el funcionamiento de la destilación de modelos de difusión con un caso reproducible y métricas publicadas.
- Prototipado rápido de pipelines de generación de imágenes de bajo coste: al requerir solo 3 NFE, el modelo es adecuado para entornos con recursos limitados o para experimentos iterativos.
- Estudio de sesgos y privacidad en modelos generativos: analizar qué aprende un generador a partir de 10 imágenes y cómo se reflejan las características del dominio en las muestras.

## Benchmarks y rendimiento

| Modelo / dominio | FID ↓ (5K muestras) | Intra-LPIPS ↑ |
|---|---|---|
| Babies (10-shot) | 46.03 | 0.436 |
| MetFaces (10-shot) | 58.93 | 0.372 |

No se han publicado en la información disponible resultados comparativos con otros métodos (por ejemplo, DDPM few-shot, StyleGAN con ajuste fino u otras técnicas de destilación) más allá de estos dos valores absolutos.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio pesa 4.4 GB, por lo que la inferencia en FP32 requiere al menos esa cantidad de memoria más el overhead del runtime.
- GPU recomendadas: no especificadas en la información disponible; por el tamaño del modelo y la resolución 256 x 256, una GPU consumer moderna (RTX 3060 o superior) debería ser suficiente, aunque no se confirma.
- Cabe en GPU consumer: probablemente sí, pero no confirmado por el autor.
- Opciones de despliegue: PyTorch nativo mediante `torch.load` y el código oficial del repositorio `uni-DAD`; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles; al usar solo 3 NFE, la inferencia es sustancialmente más rápida que un muestreo de difusión estándar, pero no se aportan cifras.

## Comparativa con modelos similares

No se dispone de datos comparativos en la información proporcionada. Como referencias conceptuales de la misma categoría podrían citarse métodos de destilación de difusión en pocos pasos (por ejemplo, Latent Consistency Models o DMD) y métodos de generación few-shot basados en GAN (por ejemplo, ajuste fino de StyleGAN2), pero no se han publicado en esta ficha cifras que permitan una comparación rigurosa. Se indica por tanto "no disponible" para la comparativa cuantitativa.

## Limitaciones y advertencias

- Modelo especializado: solo genera imágenes de 256 x 256 en los dominios Babies y MetFaces; no es un generador de propósito general.
- Entrenado con 10 imágenes por dominio, lo que limita la diversidad y puede provocar sobreajuste a las características concretas de esas muestras.
- FID relativamente alto (46.03 y 58.93), indicativo de una calidad de muestra inferior a la de generadores entrenados con datasets completos.
- No se documentan sesgos específicos, pero al derivar de FFHQ-256 hereda los sesgos demográficos y de estilo del dataset original.
- Riesgo de alucinación no aplica en el sentido de los modelos de lenguaje, pero sí existe riesgo de generar imágenes irreales o artefactos propios de la destilación agresiva a 3 pasos.
- Licencia Apache 2.0: permite uso comercial, pero el usuario debe verificar las condiciones del modelo profesor original (Guided-DDPM FFHQ-256) y de los datasets empleados.
- No se proporcionan garantías de robustez ni de calidad en dominios distintos a los publicados.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria independiente.

## Enlaces

- Hugging Face: https://huggingface.co/elbahramino/uni-DAD-FSIG
- Paper (arXiv): https://arxiv.org/abs/2511.18281
- Código: https://github.com/yaramohamadi/uni-DAD
