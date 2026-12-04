# lab-cosmo/upet

## Resumen

uPET es una familia de modelos de potencial interatomico (machine-learned interatomic potentials, MLIP) desarrollada por el laboratorio COSMO (EPFL) bajo el identificador `lab-cosmo/upet`. No es un modelo de lenguaje: es un conjunto de modelos de redes neuronales entrenados para predecir energias y fuerzas atomicas en simulaciones de dinamica molecular, lo que lo situa en la categoria de modelos para ciencia de materiales y quimica computacional.

El repositorio agrupa pesos preentrenados de arquitecturas tipo PET (Point Edge Transformer), un modelo de grafo equivariante disenado para escalar a sistemas moleculares y cristalinos grandes con coste computacional cuasi-lineal. El modelo resuelve el problema de sustituir potenciales empiricos (como EAM o Tersoff) y calculos DFT de alto coste por un potencial aprendido que mantiene precision cercana a DFT con un coste varios ordenes de magnitud inferior.

Es relevante ahora porque la comunidad de materiales necesita potenciales universales que funcionen fuera de distribucion (distintas fases, temperaturas y composiciones) y que puedan ejecutarse en GPU de consumo. El tamano del repositorio (18,9 GB) refleja que contiene multiples checkpoints de distintos tamanos y tareas, no un unico modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Point Edge Transformer (PET), red neuronal de grafo equivariante |
| Parametros totales | no disponible (repositorio multi-checkpoint) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (no es modelo de lenguaje; ventana = radio de corte atomico) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica |
| Licencia | BSD-3-Clause |
| Formato de pesos | no disponible en la informacion proporcionada |

## Arquitectura y entrenamiento

La arquitectura PET (Point Edge Transformer) es una red neuronal de grafo equivariante a rotaciones y traslaciones que opera sobre nubes de puntos atomicas. Modela las interacciones como mensajes sobre aristas (pares de atomos) y actualiza representaciones nodales mediante mecanismos de atencion, lo que permite capturar interacciones de largo alcance dentro del radio de corte. La equivarianza garantiza que las predicciones de energia y fuerzas respeten las simetrias fisicas del sistema.

El repositorio `upet` distribuye pesos preentrenados y afinados para distintas tareas (potenciales universales, potenciales especificos de sistema, y modelos de aprendizaje activo). Los detalles concretos sobre numero de tokens/estructuras de entrenamiento y composicion del dataset no estan disponibles en la informacion proporcionada.

## Capacidades

- Prediccion de energia potencial de sistemas atomicos (moleculas y solidos periodicos).
- Prediccion de fuerzas atomicas y tensiones (stress) para dinamica molecular.
- Soporte de simulaciones NVT/NPT y calculos de propiedades termodinamicas.
- Modelos universales que cubren multiples elementos quimicos (rango exacto no disponible).
- Checkpoints especificos por sistema para mayor precision en dominios concretos.
- Integracion con el ecosistema `metatomic` / `metatensor` para despliegue en motores de simulacion.

## Casos de uso

- Dinamica molecular de alta escala: sustituir DFT por uPET para simular cajas de miles de atomos durante nanosegundos, con precision cercana a DFT y coste de GPU.
- Cribado de materiales: calcular energias de formacion y estabilidad de candidatos estructurales en pipelines automatizados antes de validacion DFT.
- Calculo de propiedades termicas: obtener capacidades calorificas, coeficientes de expansion y conductividad via dinamica molecular con potenciales aprendidos.
- Estudio de transiciones de fase: explorar superficies de energia potencial para identificar minimos y estados de transicion con menor coste que metodos de primeros principios.
- Simulacion de defectos y superficies: evaluar energias de formacion de vacantes, intersticios y fronteras de grano en cristales.
- Aprendizaje activo: usar los checkpoints como punto de partida para reentrenar con datos DFT especificos del sistema de interes (fine-tuning con `metatrain`).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; depende del checkpoint concreto y del tamano del sistema simulado.
- GPU recomendadas: no disponible en la informacion proporcionada; en general, los MLIP de este tipo se ejecutan en GPU NVIDIA (A100, H100, RTX 4090) y tambien en CPU para sistemas pequenos.
- Cabe en GPU de consumo: probable para checkpoints pequenos, pero no confirmado en la informacion disponible.
- Opciones de despliegue: ecosistema `metatomic` / `metatensor`, motores de simulacion compatibles (LAMMPS, ASE); vLLM/llama.cpp/Ollama no aplican.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| uPET (lab-cosmo) | no disponible | no aplica | BSD-3-Clause | Hugging Face |
| MACE-MP | no disponible en esta ficha | no aplica | MIT (segun publicacion) | Disponible |
| CHGNet | no disponible en esta ficha | no aplica | BSD-3-Clause (segun publicacion) | Disponible |
| Orb | no disponible en esta ficha | no aplica | Apache-2.0 (segun publicacion) | Disponible |

Nota: los datos de los modelos comparables no se han verificado en la informacion proporcionada; se indican como referencia general.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no procesa texto ni admite prompts; su uso requiere integrarlo en un motor de simulacion atomica.
- La precision fuera de la distribucion de entrenamiento (temperaturas extremas, presiones altas, elementos no cubiertos) puede degradarse.
- Riesgo de extrapolacion incorrecta en sistemas muy distintos a los datos de entrenamiento; se recomienda validacion contra DFT.
- La licencia BSD-3-Clause permite uso comercial con atribucion, pero conviene revisar los terminos de los checkpoints individuales y de las dependencias.
- El repositorio es multi-checkpoint; es necesario identificar el checkpoint adecuado para cada sistema.
- No hay informacion disponible sobre sesgos ni sobre el rango exacto de elementos quimicos cubiertos.

## Enlaces

- Hugging Face: https://huggingface.co/lab-cosmo/upet
- Repositorio `metatrain` (entrenamiento): https://github.com/metatensor/metatrain
- Repositorio `metatomic` (despliegue): https://github.com/metatensor/metatomic
- Documentacion de metatensor: https://docs.metatensor.org
