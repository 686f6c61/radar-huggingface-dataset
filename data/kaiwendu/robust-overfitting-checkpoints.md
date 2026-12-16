# KaiwenDu/robust-overfitting-checkpoints

## Resumen

`KaiwenDu/robust-overfitting-checkpoints` es un repositorio de investigación que contiene checkpoints de PyTorch de un clasificador de imágenes PreActResNet-18 entrenado sobre CIFAR-10, publicado por Kaiwen Du en 2026 junto al artículo "Robust Overfitting Under Pixel-Space, Low-Frequency, and Mixed-Domain Training" (DOI: 10.5281/zenodo.2463819). No es un modelo de lenguaje ni un modelo fundacional: es un banco de 600 checkpoints (3 condiciones de entrenamiento × 5 semillas × 40 checkpoints) pensado para reproducir y analizar el fenómeno del robust overfitting en entrenamiento adversario.

El problema que aborda es la pérdida de robustez adversaria a lo largo del entrenamiento: en la condición pixel-only, la precisión robusta frente a PGD-20 cae de 51,22 % a 42,66 % entre la época 105 y la 200 mientras la precisión limpia sube a 84,40 %. El repositorio permite estudiar ese fenómeno con datos multi-semilla, además de comparar ataques en espacio de píxeles con ataques enmascarados en frecuencia mediante DCT (cutoff k=8) y una programación mixta 50/50 por épocas.

Su relevancia es metodológica y de investigación: ofrece checkpoints intermedios cada 5 épocas para trazar curvas de precisión limpia y robusta, algo poco habitual en repositorios de robustez adversaria. El tamaño del repositorio es de 111,0 GB, con licencia MIT y 0 descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | PreActResNet-18 (red residual convolucional con preactivación) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (clasificador de imágenes, entrada 32×32×3 de CIFAR-10) |
| Tipos de cuantizacion | no disponible (checkpoints en punto flotante PyTorch, sin versiones cuantizadas publicadas) |
| Idiomas soportados | en (etiqueta de la model card; la tarea es clasificación de imágenes, no procesamiento de lenguaje) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`.pt`), checkpoints individuales cada 5 épocas (`epoch_5.pt` a `epoch_200.pt`) |

## Arquitectura y entrenamiento

La arquitectura es PreActResNet-18, una ResNet de 18 capas con activaciones previas a las convoluciones, adaptada a la resolución de CIFAR-10 (32×32 píxeles, 10 clases). Se entrenó durante 200 épocas por ejecución, con 5 semillas (42, 43, 44, 45 y 46) en cada una de las tres condiciones: pixel-only (PGD-10 en espacio de píxeles), low-frequency-only (PGD-10 con máscara DCT y cutoff k=8) y mixed-domain (selección aleatoria 50/50 por época entre ambos tipos de ataque, con semilla). El presupuesto de perturbación es ℓ∞ con ε = 8/255 y tamaño de paso α = 2/255.

La innovación técnica del trabajo es el estudio sistemático del robust overfitting bajo diferentes dominios de ataque. Los resultados muestran que el entrenamiento solo en baja frecuencia produce una precisión robusta muy alta en su dominio (92,74 % a la época 195) pero nula transferencia a perturbaciones de píxel no restringidas (0,00 %). En mixed-domain, la robustez frente a PGD en píxeles correlaciona fuertemente con el dominio de ataque de la época inmediatamente anterior (r punto-biserial = 0,971), lo que indica que la caída de la época 85 a la 200 refleja la programación por épocas más que un robust overfitting puro. No se documenta en la información disponible el uso de RLHF, DPO ni técnicas de aumentación adicionales.

## Capacidades

- Clasificación de imágenes en 10 clases sobre CIFAR-10 (avión, automóvil, pájaro, gato, ciervo, perro, rana, caballo, barco, camión).
- Robustez adversaria frente a ataques PGD en espacio de píxeles (ε = 8/255) en la condición pixel-only.
- Robustez frente a perturbaciones de baja frecuencia enmascaradas con DCT (cutoff k=8) en la condición low-frequency-only.
- Evaluación de dinámicas de entrenamiento: 40 checkpoints por ejecución permiten trazar curvas de precisión limpia y robusta cada 5 épocas.
- Reproducción multi-semilla con 5 semillas por condición para estimar varianza.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un clasificador de imágenes, no un modelo generativo.
- No dispone de modo de pensamiento, visión general, audio ni otras modalidades fuera de la clasificación de imágenes de 32×32.

## Casos de uso

- Investigación sobre robust overfitting: usar la secuencia completa de 40 checkpoints (`epoch_5.pt` a `epoch_200.pt`) de cada semilla para reproducir y analizar las curvas de precisión limpia y robusta a lo largo del entrenamiento.
- Comparación de dominios de ataque: entrenar o evaluar modelos con PGD en píxeles frente a PGD con máscara DCT (k=8) usando los checkpoints de `pixel-only/` y `low-frequency-only/` como referencia para medir transferencia entre dominios.
- Análisis de programación mixta: estudiar la correlación entre el dominio de ataque de la época previa y la robustez resultante (r = 0,971) con los checkpoints de `mixed-domain/`, útil para diseñar esquemas de entrenamiento adversario más estables.
- Selección de checkpoints para evaluación: usar `epoch_105.pt` (pixel-only) para el pico de robustez en píxeles (51,22 %), `epoch_195.pt` (low-frequency-only) para el pico en baja frecuencia (92,74 %) o `epoch_200.pt` para la mayor precisión limpia (94,28 %).
- Benchmark de métodos de defensa: servir como línea base multi-semilla para comparar nuevas técnicas de entrenamiento adversario sobre CIFAR-10 con PreActResNet-18, con estimaciones de desviación estándar ya publicadas.
- Docencia y reproducción: el repositorio incluye scripts de evaluación y el código fuente del manuscrito en GitHub, lo que facilita replicar el experimento completo en un entorno académico.
- Estudio de transferencia de robustez: evaluar si la robustez en baja frecuencia (92,74 %) generaliza a otros ataques o dominios, dado que la transferencia a píxeles no restringidos es nula (0,00 %).

## Benchmarks y rendimiento

Resultados publicados en la model card, evaluados sobre el conjunto de test completo de CIFAR-10 con PGD-20 (ε = 8/255, α = 2/255), media ± desviación estándar sobre 5 semillas:

| Condición / checkpoint | Precisión limpia | Robusta Pixel-PGD-20 | Robusta Low-Freq PGD-20 | Conjunta |
|---|---:|---:|---:|---:|
| Pixel-only, época 105 (mejor robustez en píxeles) | 83,04 % ± 0,33 % | 51,22 % ± 0,28 % | 77,70 % ± 0,27 % | 51,22 % ± 0,28 % |
| Pixel-only, época 200 (final) | 84,40 % ± 0,09 % | 42,66 % ± 0,22 % | 76,48 % ± 0,26 % | 42,66 % ± 0,22 % |
| Low-frequency-only, época 195 (mejor robustez en baja frecuencia) | 94,24 % ± 0,19 % | 0,00 % ± 0,00 % | 92,74 % ± 0,17 % | 0,00 % ± 0,00 % |
| Low-frequency-only, época 200 (final) | 94,28 % ± 0,22 % | 0,00 % ± 0,00 % | 92,70 % ± 0,28 % | 0,00 % ± 0,00 % |
| Mixed-domain, época 85 (mejor robustez en píxeles y conjunta) | 71,86 % ± 0,88 % | 40,80 % ± 0,78 % | 66,16 % ± 0,80 % | 40,79 % ± 0,79 % |
| Mixed-domain, época 200 (final) | 90,33 % ± 3,45 % | 19,33 % ± 14,28 % | 85,20 % ± 4,29 % | 19,33 % ± 14,27 % |

No se han publicado resultados de benchmarks adicionales (por ejemplo, MMLU, HumanEval o GSM8K) en la información disponible, dado que la tarea es clasificación de imágenes.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; para una PreActResNet-18 en CIFAR-10 (32×32) el requisito es bajo, del orden de cientos de MB por checkpoint en precisión completa, pero no se ha publicado una cifra oficial.
- GPU recomendadas: cualquier GPU con soporte CUDA es suficiente para inferencia; no se especifican modelos concretos (A100, H100, RTX 4090) en la documentación.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU de consumo con CUDA, aunque no se detalla en la información disponible.
- Opciones de despliegue: PyTorch nativo (los checkpoints se cargan con la definición de PreActResNet-18 del repositorio GitHub companion); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles.
- Almacenamiento: el repositorio completo ocupa 111,0 GB, por lo que conviene descargar solo los checkpoints necesarios (por ejemplo, `epoch_105.pt` o `epoch_200.pt` de una semilla concreta) en lugar del repo entero.

## Comparativa con modelos similares

No se han publicado comparativas con otros modelos en la información disponible. Como referencia contextual, los clasificadores CIFAR-10 con PreActResNet-18 son una arquitectura estándar en la literatura de robustez adversaria (por ejemplo, trabajos de Madry et al. o Rice et al. sobre robust overfitting), pero no se dispone de datos comparativos oficiales en la model card.

| Modelo | Parámetros | Contexto | Precisión limpia | Robustez PGD | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| KaiwenDu/robust-overfitting-checkpoints | no disponible | no aplica | 84,40 % (pixel-only, ép. 200) | 51,22 % (ép. 105) | MIT | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos; al ser un clasificador CIFAR-10, hereda los sesgos del dataset (clases balanceadas, imágenes de baja resolución, dominio muy acotado).
- Riesgo de alucinación: no aplica en el sentido habitual, pero sí existe riesgo de clasificación errónea fuera de la distribución de CIFAR-10; el modelo no está pensado para imágenes del mundo real a resolución completa.
- Limitaciones de contexto o idioma: no procesa lenguaje; la etiqueta `en` de la model card es meramente administrativa. La entrada está restringida a imágenes de 32×32×3 y 10 clases.
- Restricciones de licencia: licencia MIT, permisiva para uso comercial, aunque el modelo es un artefacto de investigación sin garantías de robustez en producción.
- Caveats para producción: la robustez en píxeles decae con el entrenamiento (42,66 % en época 200 frente a 51,22 % en época 105); la condición low-frequency-only tiene 0,00 % de robustez frente a PGD en píxeles; la condición mixed-domain no ofrece robustez simultánea estable y muestra alta varianza en época 200 (± 14,28 % en robustez PGD). No debe usarse como sistema de defensa adversaria en producción sin validación adicional.
- El repositorio pesa 111,0 GB y contiene 600 checkpoints; descargarlo completo puede ser costoso en almacenamiento y ancho de banda.
- Los checkpoints requieren el código companion (definición de PreActResNet-18) para cargarse; no son autocontenidos.
- No se han publicado métricas de latencia, throughput ni requisitos de hardware oficiales.

## Enlaces

- Hugging Face: https://huggingface.co/KaiwenDu/robust-overfitting-checkpoints
- Repositorio GitHub companion: https://github.com/ItsKaiwenDu/mixed-domain-robust-overfitting
- DOI Zenodo: https://doi.org/10.5281/zenodo.2463819
- Dataset CIFAR-10: https://huggingface.co/datasets/uoft-cs/cifar10
