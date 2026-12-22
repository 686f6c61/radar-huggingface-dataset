# mikelmh025/DuelGAN

## Resumen

DuelGAN es una colección de 18 generadores de imágenes incondicionales de 32 × 32 píxeles, publicada por mikelmh025 (Minghao Liu) como reconstrucción en PyTorch del método DuelGAN presentado en ECCV 2022. El modelo no es un modelo de lenguaje: se trata de una GAN convolucional que genera imágenes RGB de 32 × 32 a partir de vectores latentes de 100 dimensiones muestreados uniformemente en [−1, 1].

La propuesta técnica de DuelGAN consiste en estabilizar el entrenamiento de la GAN enfrentando dos discriminadores que intercambian objetivos duros o suaves con logits auxiliares acotados y promediado exacto de pares por minibatch. Los checkpoints incluidos se entrenaron desde cero durante 250 épocas sobre STL-10 (5.000 imágenes etiquetadas redimensionadas a 32 × 32) y CIFAR-10, con tres semillas de entrenamiento (0, 1 y 2) y distintos regímenes de vistas aumentadas (baseline, independent y shared).

El paquete es relevante como material de estudio reproducible de dinámicas de entrenamiento adversarial y modos de fallo de GAN, no como generador de imágenes de calidad fotográfica. El repositorio ocupa 0,2 GB, incluye únicamente pesos de generador en formato SafeTensors y no asigna licencia nueva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GAN convolucional (generador Deep32 para STL-10; generador convolucional para CIFAR-10) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo generativo de imágenes, latente de 100 dimensiones) |
| Tipos de cuantizacion | no disponible (pesos en SafeTensors, sin cuantizaciones publicadas) |
| Idiomas soportados | no aplica (generación de imágenes) |
| Licencia | no disponible (el autor indica que no asigna licencia nueva) |
| Formato de pesos | SafeTensors (con exportación desde el fichero PyTorch original; SHA-256 verificado) |

## Arquitectura y entrenamiento

DuelGAN emplea un generador convolucional que mapea un vector latente de 100 dimensiones a una imagen RGB de 32 × 32 (tensores de forma `(N, 3, 32, 32)`). Los modelos STL-10 usan la arquitectura Deep32 sobre las 5.000 imágenes etiquetadas del split de entrenamiento, redimensionadas a 32 × 32; los modelos CIFAR-10 usan un generador convolucional entrenado sobre el split de entrenamiento completo. El entrenamiento ignora las etiquetas de clase, por lo que la generación es incondicional.

La innovación central es el esquema de duelo entre dos discriminadores: ambos intercambian objetivos duros o suaves con logits auxiliares acotados y promediado exacto de pares por minibatch. Las variantes `independent` y `shared` añaden políticas de vistas aumentadas con traslaciones diferenciables y jitter fotométrico. Todos los checkpoints se entrenaron desde cero durante 250 épocas y cada fichero contiene los pesos finales del generador con EMA. El manifiesto `generators.csv` registra FID por semilla y los hashes del fichero PyTorch original y de la exportación a SafeTensors.

## Capacidades

- Generación incondicional de imágenes RGB de 32 × 32 píxeles a partir de ruido latente de 100 dimensiones.
- Muestreo determinista por semilla de ruido y por semilla de entrenamiento (0, 1 o 2), con 18 checkpoints seleccionables (`stl10-soft`, `stl10-hard`, `stl10-soft-independent`, `stl10-soft-shared`, `cifar10-soft`, `cifar10-hard`, cada uno con tres semillas).
- Ejecución en CPU sin necesidad de dataset ni discriminador: el script de muestreo descarga un único fichero SafeTensors, verifica su SHA-256 y guarda una rejilla de 64 imágenes.
- API de Python para integrar el generador en código propio mediante `load_generator` y `torch.inference_mode()`.
- No soporta tool calling, agentes, razonamiento multi-paso, texto, visión de entrada ni audio.

## Casos de uso

- Estudio reproducible de dinámicas adversariales: los 18 checkpoints permiten comparar variantes de duelo (hard frente a soft, vistas independent frente a shared) y semillas en un mismo protocolo, útil para investigar estabilidad y colapso de modo en GAN.
- Docencia y formación en entrenamiento de GAN: el repositorio incluye un estudio de diez métodos y un estudio de aumentación con control sin duelo, lo que facilita reproducir experimentos en CPU con requisitos mínimos.
- Benchmark de métricas de evaluación: el manifiesto `generators.csv` con FID-5k por semilla sirve como referencia para validar implementaciones propias del cálculo de FID.
- Generación de rejillas de muestra para documentación técnica: el comando `python -m modern.pretrained` produce una imagen de 64 muestras lista para informes o páginas de proyecto.
- Prototipado de pipelines de generación latente: la API de Python con latentes uniformes en [−1, 1] permite integrar el generador en experimentos de interpolación o análisis del espacio latente.
- Análisis de sesgos y artefactos visuales: las imágenes de baja resolución y los modos repetitivos documentados por el autor sirven como caso de estudio de fallos típicos (borrosidad, repetición) en modelos generativos pequeños.

## Benchmarks y rendimiento

El autor publica FID-5k (5.000 imágenes generadas frente a 5.000 imágenes de entrenamiento), con media y desviación estándar muestral sobre tres semillas:

| Modelo | Vistas de entrenamiento | FID-5k medio ± SD |
|---|---|---:|
| `stl10-soft` | Baseline | 56,60 ± 1,38 |
| `stl10-hard` | Baseline | 57,30 ± 1,62 |
| `stl10-soft-independent` | Independent | 52,25 ± 1,44 |
| `stl10-soft-shared` | Shared | 52,75 ± 2,13 |
| `cifar10-soft` | Baseline | 66,28 ± 1,62 |
| `cifar10-hard` | Baseline | 66,17 ± 1,79 |

El estudio de aumentación incluye un control sin duelo que obtuvo 51,58 con vistas shared. El autor advierte que las puntuaciones solo son comparables dentro del mismo dataset y protocolo, que tres semillas dejan incertidumbre sustancial y que el paper de ECCV empleó un protocolo de evaluación distinto.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio completo ocupa 0,2 GB y cada checkpoint es un único fichero SafeTensors, por lo que la huella en memoria es muy reducida.
- GPU recomendadas: no se especifican; el muestreo está pensado para ejecutarse en CPU.
- Cabe en cualquier GPU consumer y en CPU sin GPU dedicada.
- Opciones de despliegue: script `modern.pretrained` del repositorio (PyTorch + safetensors + Pillow + NumPy) o carga directa con `load_generator` en Python 3.10 o superior. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han publicado comparativas con otros modelos en la información disponible. Como referencia interna del propio repositorio, las variantes de DuelGAN se comparan entre sí en la tabla de FID anterior (por ejemplo, `stl10-soft-independent` con 52,25 frente a `stl10-soft` con 56,60). No hay datos de alternativas externas como DCGAN, StyleGAN o BigGAN en el material proporcionado.

## Limitaciones y advertencias

- Resolución fija de 32 × 32 píxeles; las imágenes pueden ser borrosas o repetitivas, según el propio autor.
- Los modelos están pensados para estudiar entrenamiento de GAN y modos de fallo, no para generación de imágenes de calidad.
- Solo se publican pesos de generador: no hay estado del optimizador, datos de entrenamiento ni pesos de discriminador.
- Licencia no disponible: el autor indica explícitamente que no asigna licencia nueva, por lo que el uso comercial queda sin marco claro.
- Evaluación con solo tres semillas, con incertidumbre sustancial; los FID solo son comparables dentro del mismo dataset y protocolo.
- Los checkpoints originales de ECCV no están incluidos; estos modelos son una reconstrucción entrenada desde cero durante 250 épocas.
- El modelo ignora etiquetas de clase: no permite generación condicionada.
- No es un modelo de lenguaje: no tiene capacidades de texto, código, tool calling ni multilingüismo.

## Enlaces

- Hugging Face: https://huggingface.co/mikelmh025/DuelGAN
- Página de proyecto y comparación interactiva: https://mikelmh025.github.io/Minghao-web-page/labs/duelgan/
- Repositorio GitHub: https://github.com/mikelmh025/DuelGAN
- Release v1.0.0: https://github.com/mikelmh025/DuelGAN/releases/tag/v1.0.0
- Paper ECCV 2022 (arXiv): https://arxiv.org/abs/2101.07524
- Estudio de diez métodos: https://github.com/mikelmh025/DuelGAN/tree/v1.0.0/modern/studies/ten
- Estudio de aumentación: https://github.com/mikelmh025/DuelGAN/blob/v1.0.0/modern/studies/README.md#independent-versus-shared-views
