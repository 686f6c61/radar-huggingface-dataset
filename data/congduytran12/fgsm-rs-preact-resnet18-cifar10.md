# congduytran12/fgsm-rs-preact-resnet18-cifar10

## Resumen

El modelo `congduytran12/fgsm-rs-preact-resnet18-cifar10` es un clasificador de imágenes PreAct ResNet-18 entrenado desde cero sobre CIFAR-10 con entrenamiento adversario rápido (FGSM-RS), siguiendo el método de Wong, Rice y Kolter (2020). Lo publica el usuario congduytran12 como pieza del repositorio Adversarial-Training-Demo, que incluye el script de entrenamiento, el de evaluación y la definición de la red, y se sirve también en el Space ml-demos del mismo autor.

El problema que aborda es el de la robustez frente a perturbaciones adversarias de tipo L-infinito con presupuesto eps = 8/255 sobre imágenes de 32x32 píxeles. El entrenamiento con FGSM desde un inicio aleatorio permite obtener un modelo razonablemente robusto en menos de diez minutos sobre una T4 de Colab, lo que lo hace adecuado para docencia, demostraciones y experimentos reproducibles, no para producción.

Su relevancia es sobre todo didáctica y metodológica: es un punto de partida barato para estudiar el equilibrio entre precisión limpia (79,50% en 1.000 imágenes de test) y robustez (42,80% de peor caso bajo las cuatro ataques de AutoAttack estándar), con todas las cifras y el protocolo de evaluación documentados de forma explícita.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | PreAct ResNet-18 (width 64), red convolucional con normalización de entrada propia |
| Parametros totales | Aproximadamente 11,2 millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de visión; entrada de 3 x 32 x 32 píxeles) |
| Tipos de cuantizacion | No disponible (checkpoint en punto flotante PyTorch) |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | Checkpoint PyTorch (`.pt`, diccionario serializado con tensores; 42,7 MiB) |

## Arquitectura y entrenamiento

La red es un PreAct ResNet-18 de anchura 64, con aproximadamente 11,2 millones de parámetros, que normaliza sus propias entradas. Se entrenó sobre las 49.000 imágenes de entrenamiento de CIFAR-10 (se reservaron 1.000 para vigilar la precisión PGD-10 y seleccionar el checkpoint). El método es FGSM-RS: en cada lote se genera un ataque FGSM de un solo paso desde un inicio aleatorio, con paso 10/255 (1,25 x eps) y eps = 8/255. El calendario fue de 15 épocas con tamaño de lote 128, SGD con momento 0,9 y decaimiento de pesos 5e-4, y tasa de aprendizaje cíclica con pico 0,2 (subida hasta el 40% de las épocas y bajada hasta 0). Se aplicaron recorte aleatorio con relleno de ceros de 4 píxeles y volteo horizontal, en GPU.

El entrenamiento se ejecutó con precisión mixta en una Colab T4, a unos 38 segundos por época (menos de diez minutos en total), con semilla 0 y el id de ejecución `55eea0cdb018`. No se observó sobreajuste catastrófico: la precisión PGD-10 en el conjunto reservado subió del 23,9% tras la primera época al 47,1% en la última, con dos caídas pequeñas, y la regla de parada temprana nunca se activó. El conjunto de test se usó una sola vez, después de elegir el checkpoint.

## Capacidades

- Clasificación de imágenes de 32x32 píxeles en las 10 clases de CIFAR-10 (avión, automóvil, pájaro, gato, ciervo, perro, rana, caballo, barco y camión).
- Robustez frente a ataques L-infinito con eps = 8/255 en régimen de caja blanca.
- Entrada de imágenes en [0, 1] con normalización interna de la red, lo que simplifica el preprocesado.
- Carga de checkpoint con `torch.load(..., weights_only=True)`, restringida a tensores y valores simples.
- Integración con la demo Gradio del autor mediante URL y verificación de hash SHA-256.
- No dispone de generación de texto, tool calling, agentes, capacidades multilingües ni entrada de audio o vídeo.

## Casos de uso

- Docencia de seguridad en aprendizaje automático: el modelo permite mostrar en clase el compromiso entre precisión limpia y robustez ejecutando FGSM, APGD y ataques de gradiente libre en segundos.
- Demostración interactiva de ataques adversarios: integrado en el Space ml-demos mediante URL y hash, sirve para que un usuario suba o genere una imagen de 32x32 y observe la caída de precisión bajo ataque.
- Evaluación reproducible de defensas: al estar documentados semilla, calendario, hiperparámetros e id de ejecución, sirve como línea base para comparar métodos de entrenamiento adversario más elaborados.
- Investigación en entrenamiento adversario rápido: es una referencia práctica de FGSM-RS con PreAct ResNet-18 y detección de sobreajuste catastrófico mediante PGD-10 en un conjunto reservado.
- Pruebas unitarias de pipelines de evaluación: al pesar 42,7 MiB y cargar en CPU, se puede incluir en baterías de pruebas de librerías de ataques (AutoAttack, Torchattacks) como modelo de juguete con cifras conocidas.
- Prototipado de clasificadores robustos en entornos sin GPU: el entrenamiento completo cabe en menos de diez minutos de T4, por lo que sirve para validar modificaciones del código antes de escalar a modelos y datos mayores.

## Benchmarks y rendimiento

Resultados de precisión (%) sobre las primeras 1.000 imágenes de test de CIFAR-10, L-infinito eps = 8/255, caja blanca, obtenidos con `evaluate.py` del repositorio. APGD-CE, APGD-T, FAB-T y Square son los cuatro ataques de AutoAttack estándar. "Peor caso" es la proporción de imágenes que ninguno de los cinco ataques consigue engañar.

| Modelo | Limpio | FGSM | APGD-CE | APGD-T | FAB-T | Square | Peor caso |
|---|---|---|---|---|---|---|---|
| Estándar (RobustBench WideResNet-28-10, referencia) | 94,80 | 30,50 | 0,00 | 0,00 | 0,00 | 0,30 | 0,00 |
| Este modelo | 79,50 | 52,10 | 45,30 | 42,80 | 43,20 | 50,90 | 42,80 |

- La cifra a citar es 42,80% de peor caso, determinado por APGD-T.
- Sobre las 10.000 imágenes de test, la precisión limpia es 79,14%. Bajo PGD-20 con un reinicio sobre las primeras 1.000 imágenes, la precisión es 46,20%.
- El ataque Square sin gradiente (50,90%) y FGSM de un paso (52,10%) dejan más imágenes correctas que los ataques de gradiente iterados (42,80% a 45,30%).

## Requisitos de hardware

- Inferencia en CPU: el checkpoint de 42,7 MiB y 11,2 millones de parámetros se carga y ejecuta en CPU con `fast_at.load_checkpoint`, en modo evaluación.
- VRAM estimada: no disponible de forma explícita; por tamaño de pesos en punto flotante simple, unos 45 MiB de pesos más activaciones mínimas para imágenes de 3 x 32 x 32.
- GPU recomendadas: el autor indica que el entrenamiento cabe en una T4 gratuita de Colab con precisión mixta; no hay datos de rendimiento para A100, H100 ni RTX 4090.
- Cabe en cualquier GPU de consumo actual y también en entornos sin GPU.
- Opciones de despliegue: carga directa con PyTorch, descarga mediante `huggingface_hub.hf_hub_download` y uso dentro de la demo Gradio del autor; no se indica soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; solo se conoce el tiempo de entrenamiento (unos 38 segundos por época en una T4).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (FGSM-RS PreAct ResNet-18) | Aprox. 11,2 M | 3 x 32 x 32, CIFAR-10 | 79,50% limpio; 42,80% peor caso | MIT | Hugging Face y repositorio del autor |
| WideResNet-28-10 estándar (RobustBench, referencia en la model card) | No disponible | CIFAR-10 | 94,80% limpio; 0,00% peor caso | No disponible | RobustBench |
| Modelo del paper de Wong, Rice y Kolter (2020) | No disponible | CIFAR-10 | Aprox. 84% limpio; aprox. 46% con PGD-50 y 10 reinicios | No disponible | Repositorio del paper |
| Mejores modelos de RobustBench | No disponible; descritos como mucho más grandes | CIFAR-10 | No disponible en la información proporcionada | No disponible | RobustBench |

## Limitaciones y advertencias

- Una sola ejecución, una sola semilla y 1.000 imágenes evaluadas: el intervalo de confianza al 95% es de aproximadamente más o menos 3 puntos para las cifras entre 40 y 50, por lo que diferencias pequeñas como la de APGD-T y FAB-T carecen de significado.
- Las cifras bajo ataque son cotas superiores de la robustez real; no hay garantías certificadas.
- Solo se cubre la norma L-infinito con eps = 8/255 sobre CIFAR-10 en imágenes de 32 x 32; no se hace ninguna afirmación para otras normas, otros presupuestos u otros datos.
- No es la evaluación del paper: el 46% aproximado del artículo corresponde a PGD con 50 pasos y 10 reinicios, mientras que el 46,20% de la model card es PGD-20 con un reinicio, un ataque más débil, por lo que no son comparables. La precisión limpia está unos 5 puntos por debajo del 84% aproximado del paper, y el autor no investigó la causa.
- Es mucho menos robusto que los mejores modelos de RobustBench, que son bastante más grandes y se entrenaron con 300 millones de imágenes sintéticas adicionales.
- El autor advierte explícitamente de que no es una defensa en la que confiar.
- Riesgo de sesgos y de alucinación en el sentido habitual de modelos de lenguaje: no aplica, aunque no se documentan sesgos del conjunto CIFAR-10.
- Licencia MIT: permite uso comercial y modificación con atribución, sin restricciones adicionales documentadas.
- Al cargar el checkpoint se debe usar `torch.load(..., weights_only=True)`; el log de entrenamiento y el checkpoint con distinto id de ejecución no se corresponden.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/congduytran12/fgsm-rs-preact-resnet18-cifar10
- Archivo de pesos: https://huggingface.co/congduytran12/fgsm-rs-preact-resnet18-cifar10/resolve/main/fgsm_rs_preact_resnet18.pt
- Repositorio de entrenamiento y evaluación: https://github.com/congduytran12/Adversarial-Training-Demo
- Demo en Gradio: https://huggingface.co/spaces/congduytran12/ml-demos
- Wong, Rice y Kolter (2020), Fast is better than free: https://arxiv.org/abs/2001.03994
- Croce y Hein (2020), AutoAttack: https://arxiv.org/abs/2003.01690
- Referencia adicional citada en los tags: https://arxiv.org/abs/2007.02617
- Conjunto de datos CIFAR-10: https://huggingface.co/datasets/uoft-cs/cifar10
