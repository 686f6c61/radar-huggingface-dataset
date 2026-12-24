# B0111/model-merging-research

## Resumen

`B0111/model-merging-research` no es un modelo de lenguaje, sino un repositorio de investigación de 323,6 GB que actúa como copia de seguridad de checkpoints de experimentos de *model merging* (fusión de modelos). Lo mantiene el usuario B0111 y contiene pesos entrenados con la herramienta `mmr` sobre arquitecturas de visión clásicas (MLP, ResNet18, ResNet20 y VGG16) y conjuntos de datos de imágenes pequeños (CIFAR-10 y Fashion-MNIST).

Su relevancia es metodológica: la model card documenta un inventario reproducible de experimentos que replican recetas de artículos como Git Re-Basin, REPAIR, VF (QXY) e Ito 2025, con múltiples semillas, distintos anchos de red y métricas de precisión de test. Es material de referencia para investigadores que estudian alineación de permutaciones y fusión de redes neuronales, no para despliegue en producción.

El repositorio no incluye pipeline, licencia, idiomas ni una arquitectura de transformer; los ficheros son checkpoints `.pt` con su configuración JSON asociada, organizados por `checkpoints/<dataset>/<arch>_w<width>_<norm>_<tag>/seed<s>.pt`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Redes convolucionales y MLP de visión (MLP, ResNet18, ResNet20, VGG16) con normalización BN o LN |
| Parametros totales | No disponible (varía por checkpoint; anchos de 0,125× a 16× en ResNet20/VGG16) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (modelos de clasificación de imágenes) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | No disponible |
| Formato de pesos | `.pt` (PyTorch) acompañado de JSON de configuración y resultados |

## Arquitectura y entrenamiento

El repositorio agrupa checkpoints de clasificación de imágenes entrenados con la herramienta `mmr`. Las arquitecturas cubiertas son MLP, ResNet18, ResNet20 (con normalización BatchNorm o LayerNorm y anchos relativos de 1×, 2×, 4×, 8× y 16×) y VGG16 (anchos de 0,125×, 0,25×, 0,5×, 1×, 2× y 4×). Los experimentos se asocian a recetas publicadas: Git Re-Basin (configuraciones oficiales en flax y ajustes propios), REPAIR (arquitectura y barrido de ancho de la Fig. 4), VF/QXY (Tabla 1/8) e Ito 2025 (ajustes de MLP del apéndice D, Tabla 1), además de barridos de ancho sin permutación (ICLR'26) y alguna variante sin identificar marcada con `?`.

Los conjuntos de datos son CIFAR-10 y Fashion-MNIST. Cada carpeta contiene varias semillas (habitualmente de 0 a 6 o de 1 a 10) con precisión de test registrada, por ejemplo 96,0-96,1 % para ResNet18 REPAIR, 95,2-95,5 % para ResNet20-LN 16× Git Re-Basin, 96,0-96,2 % para ResNet20-LN 16× REPAIR y 93,3-93,7 % para VGG16-BN 1× VF. El inventario señala explícitamente un caso divergente: `vgg16_w1_none_vf` con las semillas 2, 3, 4 y 6 colapsadas a 10,0 % de precisión, mientras que las semillas 1, 5 y 7 se mantienen en 91,4-92,0 %. El repositorio se declara privado en la model card y se regenera con `scripts/server/checkpoint_inventory.py`.

## Capacidades

- Clasificación de imágenes en CIFAR-10 (10 clases) y Fashion-MNIST (10 clases) mediante checkpoints individuales.
- Reproducción de experimentos de fusión de modelos (Git Re-Basin, REPAIR, VF/QXY, Ito 2025) con múltiples semillas y barridos de ancho.
- Variantes con BatchNorm y LayerNorm para estudiar el efecto de la normalización en el alineamiento de permutaciones.
- Registro de métricas de precisión de test por semilla, útil para análisis estadístico de varianza entre semillas.
- No soporta generación de texto, código, razonamiento, tool calling, agentes, visión general ni capacidades multilingües.

## Casos de uso

- Reproducción de resultados de Git Re-Basin: usar los checkpoints `resnet20_w{1,2,4,8,16}_ln_grb022` para verificar las cifras de precisión tras fusión de modelos publicadas en la Fig. 2 y la Fig. 4 del artículo.
- Validación de métodos de reparación de permutaciones: comparar los checkpoints REPAIR con los de Git Re-Basin bajo la misma arquitectura y ancho para medir la ganancia de precisión atribuible al método de reparación.
- Estudio de la varianza entre semillas: el inventario incluye hasta 10 semillas por configuración (por ejemplo, `mlp_w1_none_ito` en CIFAR-10 con precisiones de 52,0 % a 53,5 %), lo que permite estimar intervalos de confianza en experimentos de fusión.
- Análisis de sensibilidad al ancho de red: los barridos de 1× a 16× en ResNet20-LN y de 0,125× a 4× en VGG16 permiten trazar curvas precisión-ancho y estudiar su efecto en la alineabilidad.
- Detección de fallos de entrenamiento o divergencia: el caso `vgg16_w1_none_vf` con semillas colapsadas a 10,0 % sirve como ejemplo documentado de divergencia que los pipelines de investigación deben filtrar.
- Punto de partida para pipelines de fusión propios: los ficheros `.pt` con JSON de configuración permiten cargar pares de modelos de la misma arquitectura y aplicar algoritmos de alineación sin reentrenar desde cero.
- Auditoría de reproducibilidad: el inventario generado automáticamente con `checkpoint_inventory.py` permite contrastar qué experimentos están completos (marcados como usables) y cuáles faltan en el repositorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en el formato habitual (MMLU, HumanEval, GSM8K) porque el repositorio no contiene modelos de lenguaje. La model card sí incluye precisiones de test de CIFAR-10 y Fashion-MNIST por configuración, resumidas a continuación:

| Configuración | Semillas | Precisión de test (%) |
|---|---|---|
| CIFAR-10 MLP Ito 2025 (1×) | 1-10 | 52,0-53,5 |
| CIFAR-10 ResNet18 REPAIR (1×) | 1-6 | 95,8-96,1 |
| CIFAR-10 ResNet20-LN 16× Git Re-Basin | 0-3 | 95,2-95,5 |
| CIFAR-10 ResNet20-LN 16× REPAIR | 1-4 | 96,0-96,2 |
| CIFAR-10 ResNet20-BN 8× REPAIR | 1-6 | 95,6-96,4 |
| CIFAR-10 VGG16-BN 1× VF | 1-3 | 93,3-93,7 |
| CIFAR-10 VGG16-LN 4× Git Re-Basin | 0-3 | 92,8-93,0 |
| Fashion-MNIST MLP Ito 2025 (1×) | 1-10 | 89,3-89,7 |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; los modelos son pequeños (MLP y ResNet20 de ancho 1× caben en cualquier GPU consumer), mientras que los anchos de 16× en ResNet20-LN y los VGG16 escalados requieren más memoria pero siguen siendo manejables en una única GPU.
- GPU recomendadas: no disponible en la documentación; por el tamaño de las arquitecturas, cualquier GPU con al menos 8 GB sería suficiente para inferencia y evaluación.
- Cabe en GPU consumer: sí, previsiblemente en tarjetas como RTX 3060, RTX 4090 o similares para las configuraciones de ancho bajo; no hay datos confirmados para los anchos mayores.
- Opciones de despliegue: carga directa de ficheros `.pt` con PyTorch; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. Se trata de un repositorio de checkpoints de investigación y no de un modelo publicado con benchmarks comparables frente a alternativas de la misma categoría.

## Limitaciones y advertencias

- No es un modelo de lenguaje ni un modelo de propósito general: solo clasifica imágenes de CIFAR-10 y Fashion-MNIST.
- La licencia no está especificada, por lo que no se puede asumir uso comercial sin consultar al autor.
- El repositorio se describe como privado en la model card; el acceso a los pesos puede estar restringido aunque el ID sea visible.
- El tamaño total es de 323,6 GB, lo que hace inviable su descarga completa en entornos domésticos.
- El inventario contiene entradas sin identificar marcadas con `?` (por ejemplo, los barridos `vgg16_w*_ln_grbvgg`) y un caso con semillas divergentes (`vgg16_w1_none_vf`, semillas 2, 3, 4 y 6 con 10,0 % de precisión); conviene revisar la usabilidad de cada checkpoint antes de usarlo.
- No hay información sobre sesgos, robustez fuera de distribución ni comportamiento en dominios distintos de los dos conjuntos entrenados.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/B0111/model-merging-research
- No se han encontrado otros enlaces (papers, blogs, repos o demos) en la información disponible.
