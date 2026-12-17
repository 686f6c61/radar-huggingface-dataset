# Abhi-yadav1/gan-mnist

## Resumen

`Abhi-yadav1/gan-mnist` es un repositorio de GAN condicionales entrenados desde cero sobre el conjunto MNIST, desarrollado por el usuario Abhi-yadav1 como parte del proyecto educativo "build-your-own-neural-network". Su rasgo distintivo no es el rendimiento, sino la implementación: todo el entrenamiento se ha realizado en Python puro usando únicamente la biblioteca estándar, sin NumPy ni PyTorch, lo que lo convierte en una pieza didáctica para entender el funcionamiento interno de una GAN.

El repositorio contiene tres generaciones del modelo. La versión v1 (vanilla, 428.561 parámetros totales) sufrió colapso de modos y produjo ruido sin dígitos reconocibles. La v2 introdujo minibatch discrimination como corrección arquitectónica, sin éxito. La versión v6, la más reciente, añade feature matching contra una CNN de dígitos congelada y logra muestras legibles con una precisión condicional del 96,2 %–97,0 % medida con clasificadores independientes.

No es un modelo de lenguaje ni un modelo de difusión: es una GAN condicional de 100 dimensiones latentes más un one-hot de dígito objetivo, entrenada sobre las 60.000 imágenes de MNIST durante 10 épocas. Su relevancia es exclusivamente pedagógica y de investigación básica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GAN condicional (MLP generador y discriminador); v6 con feature matching |
| Parametros totales | 428.561 en v1 (generador 227.344, discriminador 201.217); no disponible para v6 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo generativo de imágenes, no de texto) |
| Tipos de cuantizacion | no disponible (pesos en JSON de texto plano) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | JSON (`gan_v6_full_model.json` de 4,0 MB; `gan_model.json` de 9,4 MB en v1) |

## Arquitectura y entrenamiento

La v1 emplea un generador MLP de 100 (latente) → 256 (LeakyReLU) → 784 (tanh) y un discriminador de 784 → 256 (LeakyReLU) → 1 (sigmoid), con 428.561 parámetros en total. Se entrenó durante 12 épocas sobre 2.000 imágenes de MNIST (seed 42, batch 32), con 3 pasos de generador por paso de discriminador, label smoothing de 0,1 y tasas de aprendizaje de 3e-4 para el generador y 1e-4 para el discriminador. El entrenamiento tardó aproximadamente 2 h 40 min en un único hilo de CPU.

La v2 añadió minibatch discrimination como corrección arquitectónica, pero el discriminador dominó (pérdida D de 1,03 a 0,44, pérdida G de 0,82 a 1,73) y la ejecución se detuvo en la época 6 de 12. La v6, la versión vigente, introduce feature matching por clase contra una CNN de dígitos preentrenada y congelada: la pérdida del generador es BCE(fool D) + 0,25 × MSE entre las características ocultas de 64 dimensiones de la imagen falsa y el centroide medio de características de la clase de dígito objetivo. El generador es condicional (z=100 más one-hot del dígito). Se entrenó sobre las 60.000 imágenes de MNIST durante 10 épocas, con batch 32 y seed 42, en aproximadamente 22 h 47 min en una sola CPU con Python puro.

## Capacidades

- Generación condicional de imágenes de dígitos manuscritos de 28×28 píxeles (MNIST), controlando la clase mediante un vector one-hot.
- Generación de muestras legibles por ojo humano en la v6 (20/20 muestras legibles según el autor).
- Evaluación de fidelidad condicional mediante clasificadores independientes (MLP y CNN) no usados en entrenamiento.
- Inspección de muestras en formato ASCII art (`gan_v6_full_samples.txt`).
- Ejecución de la inferencia en el navegador mediante una demo web que carga los pesos desde el repositorio.
- No soporta tool calling, agentes, razonamiento multi-paso, visión, audio ni capacidades multilingües: no es un modelo de lenguaje.

## Casos de uso

- Docencia de redes generativas adversariales: el código en Python puro permite leer y ejecutar cada operación (multiplicaciones matriciales, retropropagación) sin capas de abstracción, ideal para asignaturas de aprendizaje profundo.
- Estudio de colapso de modos y estrategias de mitigación: el repositorio documenta honestamente tres intentos (v1 vanilla, v2 con minibatch discrimination, v6 con feature matching) y sus métricas, lo que sirve como caso práctico de depuración de GAN.
- Experimentos de feature matching contra un clasificador congelado: la v6 ejemplifica cómo una pérdida auxiliar basada en características intermedias puede rescatar un generador cuando la señal adversarial se colapsa.
- Demostración interactiva en navegador: la demo HTML carga los pesos JSON y genera muestras en el cliente, útil para talleres y charlas sin necesidad de instalar dependencias.
- Verificación reproducible de resultados: el script `tools/verify_gan.py` vuelve a puntuar D(real), D(fake) y la tasa de engaño desde los pesos guardados, lo que permite auditar las cifras publicadas.
- Prototipado educativo de generación condicional: sirve como base mínima para quien quiera extender una GAN condicional a otros conjuntos de datos pequeños sin depender de frameworks.

## Benchmarks y rendimiento

Resultados medidos de la v6 (según la model card):

| Metrica | Valor |
|---|---|
| Precisión condicional, crítico de entrenamiento congelado | 198/200 = 99,0 % |
| Precisión condicional, MLP independiente (1.000 muestras nuevas) | 97,0 % |
| Precisión condicional, CNN independiente (1.000 muestras nuevas) | 96,2 % |
| Precisión condicional por dígito (crítico) | 0,95–1,00 en todos los dígitos |
| MSE de feature matching | 0,973 → 0,444 |
| Muestras legibles a ojo | 20/20 |

Resultados de la v1 (según la model card):

| Metrica | Valor |
|---|---|
| Pérdida final D / G | 0,7329 / 0,6973 (cerca del equilibrio, ln 2 ≈ 0,693) |
| D(real) media P(real) | 0,816 (99 % de imágenes reales clasificadas como reales) |
| D(fake) media P(real) | 0,685 |
| Imágenes generadas que engañan a D | 85 % (86 % con nuevo sorteo de ruido) |

No se han publicado resultados de benchmarks estándar (FID, IS) en la información disponible.

## Requisitos de hardware

- VRAM: no aplica; el modelo es una GAN de 428.561 parámetros en v1 y pesos de 4,0 MB en v6, ejecutable en CPU.
- GPU recomendadas: no se requiere GPU; el entrenamiento se realizó íntegramente en CPU (2 h 40 min en v1, 22 h 47 min en v6).
- Cabe en cualquier GPU consumer e incluso en CPU de gama baja; la inferencia es trivial en memoria.
- Opciones de despliegue: ejecución directa con Python estándar (sin dependencias), o en navegador mediante la demo HTML que carga los pesos JSON.
- Latencia y throughput: no disponibles de forma explícita; el coste dominante es el entrenamiento, no la inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Abhi-yadav1/gan-mnist (v6) | no disponible (v1: 428.561) | no aplica | 96,2–97,0 % precisión condicional (clasificadores independientes) | no disponible | Hugging Face, demo web |
| DCGAN sobre MNIST (referencia clásica) | ~3–4 M | no aplica | muestras nítidas de dígitos | código abierto (referencia) | implementaciones múltiples |
| cGAN MLP estándar sobre MNIST | ~0,4–1 M | no aplica | variable según entrenamiento | variable | implementaciones múltiples |

La comparativa con modelos de lenguaje no procede: este repositorio es una GAN de imágenes de juguete, no un modelo fundacional. Frente a implementaciones estándar de DCGAN o cGAN en PyTorch, su interés no es el rendimiento sino la ausencia total de dependencias y la documentación honesta de fracasos.

## Limitaciones y advertencias

- La cifra del 99,0 % se mide sobre el mismo crítico congelado cuyas características optimiza la pérdida de feature matching, por lo que sobreestima la calidad real; los clasificadores independientes la sitúan en ~96–97 %.
- Las muestras son dígitos legibles, pero con trazos más gruesos y ruidosos que MNIST real; no alcanzan la calidad de MNIST limpio.
- El discriminador colapsó en la v6 (P(real) ≈ 0,455 para reales y 0,431 para falsas); la señal de dígito proviene del término de feature matching, no del realismo adversarial.
- La v1 y la v2 son resultados negativos honestos: la v1 produce ruido brillante con colapso de modos y la v2, aunque mejora la diversidad, sigue generando manchas sin dígito reconocible.
- No hay licencia declarada en el repositorio, lo que impide asumir permisos de uso comercial o redistribución.
- El campo de idiomas y el pipeline no están disponibles; el modelo no procesa texto ni tiene capacidades multilingües.
- Es un artefacto educativo: no debe usarse como componente de producción ni como generador de imágenes de calidad.

## Enlaces

- Hugging Face: https://huggingface.co/Abhi-yadav1/gan-mnist
- Repositorio GitHub del proyecto: https://github.com/abhiyadavj2006-del/build-your-own-neural-network
- Demo del proyecto: https://abhiyadavj2006-del.github.io/build-your-own-neural-network/
- Demo de la GAN en navegador: https://abhiyadavj2006-del.github.io/build-your-own-neural-network/demo/gan.html
- Sitio alternativo: http://abhiyadav.cv/
