# hf-intelligence-index/cifar10-plain-vs-resnet

## Resumen

`hf-intelligence-index/cifar10-plain-vs-resnet` es un repositorio de reproduccion experimental, no un modelo de lenguaje: contiene un script (`reproduce.py`) y los resultados de una reproduccion a pequena escala del resultado de "degradacion" de redes planas profundas descrito en He et al., *Deep Residual Learning for Image Recognition* (arXiv:1512.03385), seccion 4.2 y Figura 6. El autor es `hf-intelligence-index`, un indice de experimentos generados con la herramienta ml-intern de Hugging Face, y la licencia es MIT.

El objetivo es verificar empiricamente que una red convolucional plana de 56 capas obtiene peor error que una de 20 capas sobre CIFAR-10 (un fallo de optimizacion, no de sobreajuste), y que anadir conexiones residuales de identidad lo corrige. La conclusion del autor es afirmativa: con 20 epocas en una Tesla T4, la red plana de 56 capas es 35,7 puntos porcentuales peor que la de 20, y la misma red de 56 capas con atajos mejora 38,9 puntos respecto a la version plana.

Es relevante como material didactico y de verificacion reproducible de un resultado fundacional de deep learning, no como artefacto listo para produccion. El repositorio incluye pesos no publicados como checkpoint de inferencia, sino resultados en JSON y curvas de error en PNG.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN convolucional tipo VGG (redes planas y ResNet con atajos de identidad, opcion A) |
| Parametros totales | 269.722 (20 capas) / 853.018 (56 capas) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada 32x32x3) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica |
| Licencia | MIT |
| Formato de pesos | no disponible (el repositorio publica `results.json` y `curves.png`, no checkpoints) |

## Arquitectura y entrenamiento

Se reproducen cuatro redes sobre CIFAR-10: `plain20`, `plain56`, `resnet20` y `resnet56`. Las ResNet usan la "opcion A" del paper para los atajos: conexiones de identidad con zero-padding cuando cambia el numero de canales, sin parametros adicionales. Por eso ResNet y su contrapartida plana tienen exactamente el mismo numero de parametros (269.722 para 20 capas y 853.018 para 56 capas). El autor senala que la cifra de 272.474 habitualmente citada para ResNet-20 en CIFAR corresponde a la opcion B (dos proyecciones 1x1 de 16 a 32 y de 32 a 64 canales, 2.752 parametros extra).

El entrenamiento usa 20 epocas, batch size 128, learning rate 0,1 con la misma forma de decaimiento del paper (division por 10 al 50% y al 75% del schedule) y fp16 (AMP) salvo que se pase `--no-amp`. El paper original entrena 64.000 iteraciones (unas 164 epocas) con division por 10 en las iteraciones 32.000 y 48.000. La ejecucion completa tarda 747 s de entrenamiento y 13 min 27 s de reloj de pared en una Tesla T4, incluyendo instalacion de dependencias y descarga de CIFAR-10, con un coste aproximado de 0,09 USD en una T4-small.

## Capacidades

- Reproduccion reproducible de un experimento de investigacion con una sola orden (`uv run reproduce.py --seed 1`), usando metadatos inline de PEP 723 para instalar dependencias fijadas sin virtualenv.
- Clasificacion de imagenes CIFAR-10 (10 clases, 32x32) con redes convolucionales de 20 y 56 capas.
- Soporte de multiples semillas (`--seed`) y de subconjuntos de modelos (`--models plain20,plain56`).
- Opciones de configuracion: `--epochs`, `--batch-size`, `--lr`, `--no-amp` y `--push-to-hub ORG/REPO`.
- Generacion de artefactos de evaluacion: `results.json` y `curves.png` con las curvas de error de test.
- No dispone de tool calling, razonamiento multi-paso, capacidades multilingues ni modos especiales de inferencia.

## Casos de uso

- Docencia de deep learning: usar el script para mostrar en clase, con numeros medidos en una GPU de consumo, por que una red mas profunda puede optimizarse peor que una menos profunda y como los atajos residuales lo resuelven.
- Verificacion de resultados de un paper: ejecutar `reproduce.py --seed 1` y comparar la direccion del efecto (degradacion en redes planas, mejora con atajos) con la Figura 6 de arXiv:1512.03385.
- Estudio de variabilidad entre semillas: lanzar `uv run reproduce.py --seed 2 --out results_seed2.json` para medir cuanto cambia la brecha plain-56 frente a plain-20 con otra inicializacion.
- Analisis de presupuesto de entrenamiento: ejecutar con `--epochs 164` para acercarse al schedule del paper y comprobar si las ResNet alcanzan los 8,75% y 6,97% de error de test de la Tabla 6.
- Integracion en pipelines de evaluacion de experimentos: el flag `--push-to-hub ORG/REPO` permite subir `results.json` y `curves.png` a un repositorio para trazabilidad de experimentos.
- Referencia de implementacion: el script sirve como base para construir y entrenar variantes de ResNet en CIFAR-10 con AMP y un schedule de learning rate controlado.

## Benchmarks y rendimiento

Resultados del repositorio (`results.json`, semilla 1, 20 epocas):

| Modelo | Parametros | Error de train | Error de test | Paper (Tabla 6) | Diferencia |
|---|---:|---:|---:|---:|---:|
| `plain20` | 269.722 | 12,99% | 15,62% | no impreso | no aplica |
| `plain56` | 853.018 | 52,75% | 51,32% | no impreso | no aplica |
| `resnet20` | 269.722 | 9,64% | 13,07% | 8,75% | +4,32 pp |
| `resnet56` | 853.018 | 9,37% | 12,40% | 6,97% | +5,43 pp |

Diferencias derivadas:

- `plain56` menos `plain20` en error de test: +35,70 pp, degradacion reproducida.
- `resnet56` menos `resnet20` en error de test: -0,67 pp, mas profundidad es mejor.
- Plana a ResNet con 20 capas: 15,62% a 13,07% (-2,55 pp).
- Plana a ResNet con 56 capas: 51,32% a 12,40% (-38,92 pp).

Caveats declarados por el autor: el paper no imprime ningun numero para las redes planas (solo curvas en la Figura 6 izquierda y el dato de que plain-110 supera el 60% de error), por lo que la comparacion con el paper solo es posible en direccion. Las ResNet estan 4-5 puntos peores en terminos absolutos por el presupuesto de 20 epocas frente a las 164 del paper, y ambas seguian mejorando en la epoca 20. La degradacion observada es mucho mas extrema que en el paper porque `plain56` aun no ajusta el conjunto de entrenamiento (error de train 52,75% mayor que el de test 51,32%).

## Requisitos de hardware

- GPU: los resultados del repositorio se midieron en una Tesla T4; no se publican requisitos minimos.
- VRAM estimada: no disponible en la informacion proporcionada; por el tamano de las redes (0,27M y 0,85M parametros) y el batch de 128 con fp16, el uso de memoria es bajo, pero no se da una cifra.
- GPU de consumo: no se indica compatibilidad explicita con RTX 4090 u otras; el autor solo documenta la T4.
- Despliegue: no aplica como servidor de inferencia; la ejecucion es un script Python con `uv` (PEP 723) que gestiona las dependencias.
- Tiempo y coste: 747 s de entrenamiento, 13 min 27 s de reloj de pared por ejecucion completa en T4, aproximadamente 0,09 USD en una T4-small a 0,40 USD/hora.

## Comparativa con modelos similares

No disponible. El repositorio no es un modelo de lenguaje ni un checkpoint de inferencia, por lo que no hay alternativas comparables en la misma categoria dentro de la informacion proporcionada. Como referencia interna, la comparativa relevante es entre las cuatro redes del propio repositorio (ver la tabla de benchmarks) y frente a las cifras de la Tabla 6 de arXiv:1512.03385.

## Limitaciones y advertencias

- No es un modelo entrenado listo para uso: el repositorio contiene codigo y resultados, no pesos publicados como checkpoint de inferencia.
- La comparacion numerica con el paper solo es valida en direccion: el paper no imprime valores de error para las redes planas.
- Las ResNet del repositorio estan 4-5 puntos porcentuales por encima del error de test del paper (13,07% frente a 8,75% y 12,40% frente a 6,97%) por el presupuesto de 20 epocas frente a las 164 del paper.
- La degradacion de `plain56` (+35,70 pp) es mucho mas severa que la del paper porque la red aun no converge; no debe interpretarse como una reproduccion cuantitativa exacta.
- La mejora de `resnet56` sobre `resnet20` (0,67 pp) es menor que la del paper (1,78 pp), coherente con el subentrenamiento.
- El numero de parametros depende de la opcion de atajos: con la opcion A (la usada en CIFAR-10) ResNet y red plana coinciden; la cifra de 272.474 para ResNet-20 corresponde a la opcion B.
- Licencia MIT: permite uso comercial y modificacion con atribucion; no se indican restricciones adicionales.
- No se documentan sesgos, riesgos de alucinacion ni limitaciones de idioma porque no aplican a este artefacto.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/hf-intelligence-index/cifar10-plain-vs-resnet
- Paper reproducido (He et al., 2015): https://arxiv.org/abs/1512.03385
- Herramienta ml-intern de Hugging Face: https://hf.co/chat?mode=ml-intern
- PEP 723 (metadatos inline para scripts Python): https://peps.python.org/pep-0723/
