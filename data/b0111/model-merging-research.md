# B0111/model-merging-research

## Resumen

`B0111/model-merging-research` no es un modelo de lenguaje, sino un repositorio de investigación que agrupa cientos de checkpoints de redes neuronales convolucionales y MLP entrenadas para estudiar técnicas de *model merging* (fusión de modelos). El autor, B0111, lo utiliza como copia de seguridad privada de sus experimentos de entrenamiento con la herramienta `mmr`, y el repositorio ocupa 186,1 GB en Hugging Face.

Los checkpoints cubren experimentos sobre CIFAR-10 y Fashion-MNIST con arquitecturas como MLP, ResNet-18, ResNet-20 y VGG-16, replicando recetas de artículos como Git Re-Basin, REPAIR, VF (QXY) e Ito 2025. Cada checkpoint incluye un JSON con su configuración completa y resultados de precisión de test, lo que permite reproducir barridos de anchura (*width sweep*) y comparar métodos de alineación de permutaciones.

Su relevancia es exclusivamente académica: sirve como material reproducible para investigar cómo fusionar redes entrenadas de forma independiente sin perder precisión, un problema central en *model merging* y en la construcción de modelos compuestos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MLP, ResNet-18, ResNet-20 y VGG-16 (redes convolucionales y MLP para visión) |
| Parametros totales | No disponible (depende de cada checkpoint; el repositorio agrupa múltiples modelos) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelos de visión, no de lenguaje) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | `.pt` (PyTorch) acompañado de un JSON de configuración y resultados |

## Arquitectura y entrenamiento

El repositorio contiene checkpoints de redes de visión de distintos tamaños y anchuras, entrenados con la herramienta `mmr` bajo el esquema `checkpoints/<dataset>/<arch>_w<width>_<norm>_<tag>/seed<s>.pt`. Las arquitecturas incluidas son MLP, ResNet-18 con BatchNorm, ResNet-20 con BatchNorm o LayerNorm, y VGG-16 con LayerNorm, evaluadas sobre CIFAR-10 y Fashion-MNIST.

Los experimentos replican recetas publicadas: Git Re-Basin (configuración oficial de Flax y barridos de anchura), REPAIR (arquitectura de la Fig. 4), VF/QXY (Tabla 1/8) e Ito 2025 (configuración del apéndice D, Tabla 1). Las anchuras varían entre 1×, 2×, 4×, 8× y 16×, con múltiples semillas por configuración (habitualmente de 1 a 10 semillas). No se documentan detalles sobre el número de tokens, composición del dataset ni técnicas de alineación más allá de las etiquetas de cada carpeta.

## Capacidades

- Clasificación de imágenes en CIFAR-10 y Fashion-MNIST con precisión de test documentada por checkpoint.
- Reproducción de experimentos de *model merging* mediante la comparación de checkpoints alineados con distintas técnicas (Git Re-Basin, REPAIR, VF).
- Barridos de anchura (*width sweep*) para estudiar el efecto del ancho de red en la fusionabilidad.
- Evaluación multi-semilla para medir varianza entre inicializaciones.
- No soporta generación de texto, tool calling, agentes, capacidades multilingües ni razonamiento multi-paso.

## Casos de uso

- Reproducción de resultados de Git Re-Basin: cargar los checkpoints `resnet20_w*_ln_grb022` y aplicar el algoritmo de alineación de permutaciones para verificar las precisiones reportadas en la Fig. 2 y la Fig. 4 del artículo.
- Estudio de REPAIR: utilizar los checkpoints `resnet20_w*_bn_repair` y `resnet18_w1_bn_repair` para comparar la precisión tras reparación frente a la fusión ingenua.
- Análisis de sensibilidad a la anchura: emplear los barridos `w1`, `w2`, `w4`, `w8`, `w16` de ResNet-20 para medir cómo escala la precisión de fusión con el ancho de la red.
- Validación de recetas de normalización: comparar ResNet-20 con BatchNorm frente a LayerNorm usando los checkpoints `_bn_repair` y `_ln_repair` bajo las mismas semillas.
- Detección de divergencias de entrenamiento: los checkpoints marcados con `⚠️ diverged` (por ejemplo, `vgg16_w1_none_vf` semillas 2, 3, 4 y 6 con precisión del 10 %) sirven como casos negativos para estudiar inestabilidad en la fusión.
- Benchmark de herramientas de *model merging*: usar el inventario completo como conjunto de pruebas para validar implementaciones de algoritmos de alineación de permutaciones.

## Benchmarks y rendimiento

Los datos de precisión de test están disponibles en el inventario del repositorio para cada checkpoint. Se muestran a continuación algunos representativos:

| Checkpoint | Dataset | Semillas | Precisión test (%) |
|---|---|---|---|
| `resnet18_w1_bn_repair` | CIFAR-10 | 1-6 | 95,8 - 96,1 |
| `resnet20_w16_ln_repair` | CIFAR-10 | 1-4 | 96,0 - 96,2 |
| `resnet20_w1_bn_repair` | CIFAR-10 | 1-6 | 92,9 - 93,2 |
| `resnet20_w1_ln_grb022` | CIFAR-10 | 0-3 | 90,6 - 91,0 |
| `vgg16_w1_bn_vf` | CIFAR-10 | 1-3 | 93,3 - 93,7 |
| `vgg16_w1_ln_grbvgg` | CIFAR-10 | 0-3 | 90,9 - 91,5 |
| `mlp_w1_none_ar_ito` | CIFAR-10 | 1-10 | 52,0 - 53,5 |
| `mlp_w1_none_ito` | Fashion-MNIST | 1-10 | 89,3 - 89,7 |
| `mlp_w1_none_ito_torch` | Fashion-MNIST | 1-10 | 89,0 - 90,1 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) porque los modelos no son de lenguaje.

## Requisitos de hardware

- VRAM estimada: no disponible de forma agregada; depende de cada checkpoint. Los modelos ResNet-20 y MLP caben holgadamente en cualquier GPU consumer; VGG-16 con anchura 4× requiere más memoria pero sigue siendo manejable en una RTX 4090.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para los checkpoints más pequeños; para los VGG-16 de mayor anchura se recomienda 16 GB o más.
- Cabe en GPU consumer: sí, en la mayoría de configuraciones (RTX 3060, 4070, 4090).
- Opciones de despliegue: carga directa con PyTorch (`torch.load`) y ejecución con la herramienta `mmr` del autor. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a modelos de visión).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. El repositorio no es un modelo único sino una colección de checkpoints de investigación, por lo que no existe una comparativa directa con modelos de la misma categoría. Como referencia, los experimentos replican configuraciones de los artículos Git Re-Basin, REPAIR, VF (QXY) e Ito 2025, cuyos resultados originales podrían servir como comparación externa.

## Limitaciones y advertencias

- El repositorio está marcado como privado en la model card; el acceso público puede no estar garantizado.
- No se especifica licencia, lo que impide determinar si el uso comercial está permitido.
- Los checkpoints están orientados exclusivamente a investigación en *model merging* sobre visión; no son modelos de propósito general.
- Algunos checkpoints presentan divergencia durante el entrenamiento (precisión del 10 % en CIFAR-10, equivalente a azar), por lo que deben filtrarse antes de usarse.
- El inventario contiene entradas con metadatos incompletos (campos `?` en paper y experimento), lo que dificulta la trazabilidad de algunos experimentos.
- El tamaño del repositorio (186,1 GB) implica costes de descarga y almacenamiento considerables.
- No hay información sobre sesgos, alucinación ni limitaciones idiomáticas porque no es un modelo de lenguaje.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/B0111/model-merging-research
- No se han encontrado otros enlaces (papers, blogs, repos o demos) en la información proporcionada.
