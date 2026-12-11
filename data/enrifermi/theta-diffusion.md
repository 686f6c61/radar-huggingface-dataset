# EnriFermi/theta-diffusion

## Resumen

Theta-diffusion es un modelo de difusión que opera en el espacio de pesos (weight-space) en lugar de en el espacio de datos. Lo desarrolla EnriFermi y se publica bajo licencia MIT. No genera texto ni imágenes: aprende a predecir los pesos latentes de una red SmallCNN concreta, de modo que el ruido se elimina sobre los vectores latentes de la red en lugar de sobre píxeles. El modelo acompaña al artículo "Diffusion and optimization have more in common than meets the eye", que conecta la difusión con los optimizadores aprendidos.

El repositorio contiene dos denoisers: uno de 330 millones de parámetros (width 1.024, 24 bloques, 16 cabezas) y otro de 35 millones (width 512, 10 bloques, 8 cabezas). Ambos son transformers que procesan los 126 chunks latentes (128 números cada uno) de una SmallCNN de 14.666 pesos. La variable de difusión es el desplazamiento normalizado de los latentes respecto a su inicialización, con un schedule cosine variance-preserving y predicción del objetivo v.

Es relevante porque demuestra empíricamente que un denoiser de difusión puede usarse como optimizador: con un único nivel de ruido (t = 0,4) y el gradiente de la tarea como entrada, el denoiser propone el siguiente punto del espacio de pesos y el gradiente del optimizador fluye a través de él. En el artículo, el modelo de 300M alcanza un 66 % de precisión en CIFAR-10 en 905 pasos (mediana), frente a 1.190 del modelo de 30M.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer sobre chunks latentes (difusión en espacio de pesos) |
| Parámetros totales | 330 M (modelo grande) y 35 M (modelo pequeño) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | 126 chunks latentes de 128 números (16.128 valores de entrada) |
| Tipos de cuantización | no disponible (checkpoints en punto flotante PyTorch) |
| Idiomas soportados | no aplica (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | checkpoint `.pt` de PyTorch (`torch.load`) |

## Arquitectura y entrenamiento

El denoiser es un transformer que recibe, por cada chunk latente, el valor ruidoso x_t, el gradiente de la tarea, la inicialización a, la posición del chunk, el nivel de ruido y la pérdida de la tarea. Predice el objetivo v de una difusión con schedule cosine variance-preserving. La variable de difusión es x0 = (u − a − m) / d, con estadísticas por coordenada m y d del zoo de redes. En el uso del artículo se fija t = 0,4, se anulan la pérdida y el gradiente de entrada, y el gradiente del optimizador se propaga a través del denoiser (`src/through_denoiser.py`).

El modelo de 300M se entrenó con `src/train_node.py` en 4 GPUs, 256 redes por GPU, dos batches por actualización, durante 26.295 pasos y 5,0 horas, sobre un zoo de 70.651 redes. El de 30M se entrenó con `src/train.py` en una GPU, 256 redes por batch, tres ejecuciones consecutivas, 13.100 pasos y 6,74 horas, sobre 4.095 redes; esta versión incluye una entrada de memoria, un paso de Adam interno y un unroll de 64 pasos en las dos últimas ejecuciones. La función de pérdida combina el error cuadrático de v con la pérdida de la tarea en la estimación limpia (peso 1); en el modelo pequeño el gradiente se calcula en la estimación del denoiser y en el grande en el punto ruidoso, desactivándose en el 10 % de los ejemplos. Los zoos se generan con redes SmallCNN entrenadas mediante optimización latente de Theta sobre tareas aleatorias de 10 etiquetas de las clases 0-79 de CIFAR-100 (`src/make_zoo.py`).

## Capacidades

- Denoising en espacio de pesos: predice la corrección de los 126 chunks latentes de una SmallCNN de Theta-200M.
- Optimización aprendida: actúa como optimizador de un solo paso a t = 0,4 cuando se le pasa el gradiente de la tarea.
- Condicionamiento por gradiente y pérdida: acepta el gradiente de la tarea y el valor de la pérdida como entradas.
- Soporte de memoria de optimización (modelo de 30M): entrada de memoria y paso de Adam interno.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües ni de generación de texto, visión o audio.
- No dispone de modo thinking ni de etiquetas think.

## Casos de uso

- Investigación en optimizadores aprendidos: usar el denoiser como sustituto o complemento de la optimización latente de Theta para estudiar convergencia y calidad de las soluciones en tareas de clasificación de 10 clases.
- Experimentos de difusión en espacio de pesos: reproducir los resultados del artículo sobre CIFAR-10, SVHN, MNIST, Fashion-MNIST, KMNIST y EuroSAT con el checkpoint de 300M o el de 30M.
- Meta-aprendizaje sobre zoos de redes: entrenar nuevos zoos de SmallCNN con `src/make_zoo.py` y evaluar la transferencia del denoiser a distribuciones de tareas distintas.
- Estudio de la conexión difusión-optimización: analizar cómo el gradiente que atraviesa el denoiser modifica la dinámica de optimización frente al descenso de gradiente clásico.
- Benchmarking de eficiencia: comparar el coste de un paso por el denoiser (3,5 a 3,9 veces un paso de optimización latente en H100) con la ganancia en número de pasos hasta el 66 % de precisión.
- Docencia y divulgación: ilustrar con un caso reproducible la idea de que la difusión y la optimización comparten estructura matemática, usando los checkpoints públicos y el código del repositorio.
- Reproducibilidad de resultados: validar las cifras de `docs/NUMBERS.md` con los scripts de entrenamiento y evaluación publicados.

## Benchmarks y rendimiento

| Modelo | Tarea | Métrica | Resultado |
|---|---|---|---|
| node_26295 (300M) | CIFAR-10 | Pasos medianos hasta 66 % (imágenes de test) | 905 |
| base_16x64 (30M) | CIFAR-10 | Pasos medianos hasta 66 % (imágenes de test) | 1.190 |

No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks estándar de lenguaje, ya que el modelo no es un modelo de lenguaje. Las cifras de la tabla proceden del artículo y de `docs/NUMBERS.md`.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el checkpoint de 300M ocupa parte de los 1,9 GB del repositorio y el de 30M es sensiblemente menor.
- GPU recomendadas: H100 para las mediciones del artículo (un paso por el denoiser cuesta 3,5 a 3,9 veces un paso de optimización latente, con 50 o 1 redes a la vez); el entrenamiento del modelo de 300M usó 4 GPUs y el del de 30M una sola GPU.
- GPU de consumo: no se han publicado pruebas en RTX 4090 ni en otras GPU consumer; el modelo de 30M es el candidato más plausible por tamaño, pero no hay datos confirmados.
- Opciones de despliegue: carga directa con `torch.load` y el código de `github.com/EnriFermi/theta-diffusion`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: solo se conoce la relación de coste por paso frente a la optimización latente en H100; no hay cifras absolutas de latencia ni de tokens por segundo (no aplica).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Theta-diffusion (300M) | 330 M | 126 chunks × 128 | Denoising en espacio de pesos de SmallCNN | MIT | Hugging Face y GitHub |
| Theta-diffusion (30M) | 35 M | 126 chunks × 128 | Denoising en espacio de pesos de SmallCNN | MIT | Hugging Face y GitHub |
| Optimización latente de Theta-200M | no aplica (optimizador) | latentes de SmallCNN | Optimización de latentes de red | no disponible en la información | `weightspacelabs/theta-200M` |

No se dispone de otros modelos comparables de difusión en espacio de pesos en la información proporcionada.

## Limitaciones y advertencias

- Solo funciona con la SmallCNN del cuaderno de Theta (14.666 pesos, entradas 3 × 32 × 32, 10 salidas) dentro del espacio latente de Theta-200M; otra arquitectura requiere un zoo nuevo y un denoiser nuevo.
- Entrenado sobre tareas de 10 etiquetas de las clases 0-79 de CIFAR-100; no ha visto en entrenamiento imágenes, etiquetas ni redes de CIFAR-10, clases 80-99 de CIFAR-100, copias cercanas de imágenes de CIFAR-10 ni SVHN.
- El modelo de 30M se monitorizó durante el entrenamiento con CIFAR-10 y tareas de clases 80-99 sin propagar sus gradientes, pero no se registró si esas comprobaciones influyeron en la parada manual; el de 300M no hizo tales comprobaciones.
- El checkpoint de 300M se convirtió desde una revisión de entrenamiento sin entrada de gradiente, añadiendo columnas de ceros a la capa de entrada; su diccionario `args` contiene opciones que el `src/train_node.py` actual ya no tiene.
- El coste por paso es 3,5 a 3,9 veces el de la optimización latente en H100; la ganancia está en los gradientes de tarea, no en el tiempo de cómputo.
- Riesgo de alucinación y sesgos: no aplica en el sentido habitual de modelos de lenguaje, pero el denoiser puede producir estimaciones de pesos poco fiables fuera de la distribución del zoo de entrenamiento.
- No hay restricciones de uso comercial más allá de la licencia MIT, que permite uso, modificación y redistribución con atribución.
- Para producción no se documentan procesos de servido, cuantización ni integración con frameworks de inferencia estándar.

## Enlaces

- Hugging Face: https://huggingface.co/EnriFermi/theta-diffusion
- Repositorio de código: https://github.com/EnriFermi/theta-diffusion
- Modelo base del espacio latente: https://huggingface.co/weightspacelabs/theta-200M
- Artículo de referencia: "Diffusion and optimization have more in common than meets the eye" (citado en la model card; no se proporciona URL directa)
- Documentación de resultados: `docs/NUMBERS.md` (en el repositorio)
- Guía de reproducción: `docs/REPRODUCE.md` (en el repositorio)
