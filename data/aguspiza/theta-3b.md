# aguspiza/theta-3B

## Resumen

Theta-3B es el checkpoint de 3.000 millones de parámetros de Theta, un modelo fundacional de redes neuronales desarrollado por Weight Space Labs. A diferencia de los modelos de lenguaje convencionales, Theta no aprende de texto, imágenes o código, sino de las propias redes neuronales: codifica los pesos de un modelo en un espacio latente compacto y diferenciable, y los decodifica de vuelta a redes funcionales. Resuelve así el problema de manipular y optimizar pesos de forma directa en el espacio de pesos (weight space learning).

El modelo es un transformer de 3B parámetros entrenado para reconstruir los pesos de 50.000 modelos de pesos abiertos, seleccionados de un conjunto de más de 3,2 millones de modelos alojados en Hugging Face. A pesar de estar entrenado únicamente para reconstruir pesos, muestra capacidades emergentes útiles: los modelos relacionados se agrupan en el espacio latente, un ResNet-50 de ImageNet alcanza un 60,4% de top-1 tras la reconstrucción y un 67,4% tras 10 pasos de refinamiento, y una CNN pequeña de CIFAR-10 alcanza el 66% de precisión en 2,8 veces menos pasos que Adam.

Es relevante ahora porque propone una vía alternativa a la optimización clásica de pesos: en lugar de entrenar redes desde cero, se pueden codificar, comparar, reconstruir y optimizar modelos en un espacio latente de baja dimensión. La ficha técnica se completa con los datos publicados en la model card y el repositorio del proyecto; los aspectos no documentados se indican como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo fundacional de espacio de pesos, con encoder y decoder de pesos) |
| Parametros totales | 3.000 millones (3B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (no es un modelo de lenguaje; no disponibles en la model card) |
| Licencia | MIT |
| Formato de pesos | safetensors (librería pytorch) |

## Arquitectura y entrenamiento

Theta-3B es un transformer de 3B parámetros que implementa un autoencoder de pesos: un encoder transforma los pesos de una red neuronal de entrada en un vector latente compacto y diferenciable, y un decoder reconstruye los pesos a partir de ese latente. El entrenamiento se realizó sobre 50.000 modelos de pesos abiertos, seleccionados de un conjunto de más de 3,2 millones de modelos de Hugging Face. El objetivo de entrenamiento es la reconstrucción de pesos, no la predicción de texto ni de etiquetas.

La innovación principal es tratar los pesos como datos: el espacio latente resultante permite comparar modelos (los relacionados caen juntos), reconstruirlos y optimizarlos directamente. La model card reporta que el refinamiento en el espacio latente (10 pasos) mejora la precisión de las redes decodificadas, y que la optimización latente supera a Adam sobre los pesos en número de pasos hasta una precisión objetivo (media geométrica de 1,46× sobre una CNN de CIFAR-10, un ViT pequeño y un MLP de Higgs). No se detallan en la información disponible la composición exacta del dataset, el número de tokens (no aplica en el sentido habitual) ni si hubo RLHF/DPO.

## Capacidades

- Codificación de los pesos de una red neuronal en un espacio latente compacto y diferenciable.
- Decodificación de latentes de vuelta a redes funcionales (reconstrucción de pesos).
- Refinamiento en el espacio latente: 10 pasos mejoran la precisión de las redes decodificadas.
- Optimización latente de pesos: menos pasos hasta una precisión objetivo que Adam sobre los pesos (1,46× de media geométrica en los tres casos reportados).
- Agrupación semántica: los modelos relacionados caen juntos en el espacio latente, lo que permite compararlos.
- Condicionamiento y guardado de pipelines (según el quickstart del repositorio).
- No es un modelo de lenguaje: no genera texto, no hace razonamiento lingüístico, no soporta tool calling ni agentes conversacionales.
- Capacidades multilingües, de visión o de audio: no disponibles (no aplican a su naturaleza).

## Casos de uso

- Reconstrucción y compresión de checkpoints: codificar los pesos de un modelo en un latente compacto y decodificarlos para recuperar una red funcional, útil para almacenar o transmitir modelos de forma más eficiente.
- Inicialización de entrenamiento: partir de un latente decodificado en lugar de pesos aleatorios, reduciendo el número de pasos necesarios para alcanzar una precisión objetivo (reportado hasta 2,8× menos pasos en una CNN de CIFAR-10 con la restricción de shell).
- Optimización en el espacio latente: optimizar el latente en lugar de los pesos individuales para tareas como el ajuste fino de una CNN o un ViT pequeño, con speedups de hasta 2,25× frente a Adam en la CNN de CIFAR-10.
- Búsqueda y comparación de modelos: usar la agrupación en el espacio latente para encontrar modelos relacionados o medir similitud entre checkpoints, por ejemplo para seleccionar candidatos en un model zoo.
- Refinamiento de modelos decodificados: aplicar 10 pasos de refinamiento latente para recuperar precisión perdida en la reconstrucción (por ejemplo, ResNet-50 de ImageNet pasa de 60,4% a 67,4% de top-1).
- Investigación en weight space learning: servir como base para experimentos de codificación, decodificación y condicionamiento de pesos, con pipeline en Python (`wsl-theta`) y ejemplos en un notebook de quickstart.
- Análisis de redes neuronales: estudiar la estructura del espacio de pesos y las relaciones entre arquitecturas (ResNet, ViT, MLP) a partir de sus latentes.

## Benchmarks y rendimiento

Resultados publicados en la model card (top-1 de reconstrucción y tras 10 pasos de refinamiento; media de 6 redes, originales 77,7%):

| Modelo | Reconstruccion, top-1 | Tras 10 pasos de refinamiento, top-1 | Aceleracion en optimizacion latente vs Adam |
|---|---:|---:|---:|
| Theta-200M | 37,9% | 44,6% | 1,33× |
| Theta-1B | 47,7% | 55,1% | 1,23× |
| Theta-3B | 55,0% | 65,3% | 1,46× |

Detalle por red (Theta-3B frente al original):

| Red | Original | Theta-3B (reconstruccion → refinamiento) |
|---|---:|---:|
| ResNet-18, CIFAR-10 (no vista) | 86,3% | 83,0 → 84,4% |
| ResNet-18, CIFAR-100 (no vista) | 69,6% | 60,3 → 65,4% |
| ViT-S, CIFAR-10 (no vista) | 85,1% | 73,3 → 81,8% |
| ResNet-18, ImageNet | 69,7% | 52,3 → 62,4% |
| ResNet-50, ImageNet | 76,3% | 60,4 → 67,4% |
| ViT-S, ImageNet | 79,4% | 0,8 → 30,6% |
| GPT-2 (6 capas × 128), LM1B: perdida next-token ↓ | 4,75 | 6,49 → 5,75 |

Optimización latente por tarea (pasos hasta la misma precisión de test, mediana de 10 semillas):

| Tarea | Adam | Theta-3B |
|---|---:|---:|
| CNN de CIFAR-10 (66% de precisión) | 7.934 | 3.766 (2,11×) |
| ViT pequeño, CIFAR-10 | 3.060 | 2.540 (1,20×) |
| MLP de Higgs | 1.730 | 1.400 (1,24×) |
| Media geométrica | — | 1,46× |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el repo ocupa 14,8 GB en safetensors, por lo que en precisión completa (fp16/bf16) se necesita del orden de 6-7 GB solo para los pesos, más memoria para el encoder/decoder y los pesos de la red tratada.
- GPU recomendadas: no disponibles de forma explícita; por tamaño, una GPU con al menos 16 GB (RTX 4090, A100, H100) es un punto de partida razonable, pero no está confirmado en la documentación.
- ¿Cabe en GPU de consumo? Probablemente en una RTX 4090 (24 GB) en fp16, pero no hay confirmación oficial; en cuantización no se documentan opciones.
- Opciones de despliegue: el paquete oficial `wsl-theta` con `WeightSpacePipeline.from_pretrained("weightspacelabs/theta-3B").to("cuda")`; no se documenta soporte para vLLM, llama.cpp, Ollama o TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Enfoque | Reconstruccion top-1 (media) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| Theta-3B | 3B | Autoencoder de pesos | 55,0% (65,3% refinado) | MIT | Hugging Face (weightspacelabs/theta-3B) |
| Theta-1B | 1B | Autoencoder de pesos | 47,7% (55,1% refinado) | MIT | Hugging Face (weightspacelabs/theta-1B) |
| Theta-200M | 200M | Autoencoder de pesos | 37,9% (44,6% refinado) | MIT | Hugging Face (weightspacelabs/theta-200M) |

No se dispone de datos de benchmarks comparables de otros modelos de espacio de pesos (SANE, GeoSANE, HuggingSANE, WeightCLIP, NiNo, GHN-3) en la información proporcionada; se citan como trabajo relacionado pero sin tabla comparativa de rendimiento.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no responde preguntas ni soporta conversación, tool calling o agentes.
- La reconstrucción no es perfecta: la media de top-1 reconstruido es 55,0% frente al 77,7% de las redes originales; algunas arquitecturas (ViT-S en ImageNet) se reconstruyen muy mal (0,8%).
- El refinamiento mejora los resultados pero no iguala a los originales en la mayoría de redes reportadas.
- Los resultados de optimización latente varían por tarea: en el ViT pequeño de CIFAR-10 el speedup es solo 1,20× y en algunos casos de Theta-1B fue inferior a Adam (0,97×).
- Sesgos conocidos: no documentados; al entrenar sobre modelos de Hugging Face, podría heredar sesgos de la distribución de modelos de ese repositorio.
- Riesgo de alucinación: no aplica en el sentido lingüístico, pero sí existe riesgo de reconstruir pesos que produzcan redes con comportamiento degradado o impredecible.
- Restricciones de licencia: MIT, permite uso comercial con atribución; conviene revisar la licencia del repositorio de código para dependencias.
- Caveats para producción: ecosistema joven (paquete `wsl-theta`), sin benchmarks de latencia/throughput publicados, y sin garantías de que el pipeline funcione con arquitecturas fuera de la distribución de entrenamiento.
- Idiomas: no aplica; la model card no declara idiomas soportados.

## Enlaces

- Hugging Face: https://huggingface.co/aguspiza/theta-3B
- Checkpoint oficial: https://huggingface.co/weightspacelabs/theta-3B
- Blog: https://weightspacelabs.ai/theta/
- Código: https://github.com/weightspacelabs/theta
- Quickstart (notebook): https://github.com/weightspacelabs/theta/blob/main/notebooks/quickstart.ipynb
- Licencia: https://github.com/weightspacelabs/theta/blob/main/LICENSE
- SANE: https://arxiv.org/abs/2406.09997
- GeoSANE: https://arxiv.org/abs/2603.23408
- HuggingSANE: https://arxiv.org/abs/2510.02096
- WeightCLIP: https://arxiv.org/abs/2607.03551
- NiNo: https://arxiv.org/abs/2409.04434
- GHN-3: https://arxiv.org/abs/2303.04143
- Survey of Weight Space Learning: https://arxiv.org/abs/2603.10090
- Benchmarking en weight space learning: https://openreview.net/forum?id=r2QmG8OjJ9
- Awesome Weight Space Learning: https://github.com/Zehong-Wang/Awesome-Weight-Space-Learning
