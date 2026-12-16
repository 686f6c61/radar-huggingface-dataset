# kurbanintelligencelab/CliffordIP

## Resumen

CliffordIP es un modelo de potencial interatómico (interatomic potential) para ciencia de materiales, desarrollado por Kurban Intelligence Lab y publicado en la revista npj Computational Materials en 2026. Su propuesta central es imponer equivarianza rotacional mediante el uso de álgebra de Clifford: la energía total predicha de un sistema de átomos debe permanecer invariante al rotar la configuración, mientras que las fuerzas atómicas deben rotar de forma consistente con los átomos.

El problema que aborda es el de predecir energía y fuerzas de sistemas moleculares y catalíticos con precisión suficiente para simulaciones atomísticas. Según la model card, el modelo reporta una mejora del 20–24 % en el error absoluto medio (MAE) de energía frente a la siguiente mejor línea base en los subconjuntos de CO₂RR, N₂RR y formación de C₂ del benchmark OC20/OC22.

La relevancia actual radica en que la equivarianza rotacional es una simetría física fundamental que muchos modelos de potencial interatómico aproximan solo de forma parcial. CliffordIP la incorpora de forma explícita en la representación geométrica, lo que reduce el espacio de hipótesis y mejora la generalización en configuraciones no vistas. El repositorio de Hugging Face incluye un ejemplo compacto de entrenamiento con dos capas de interacción, pensado como demostración del flujo de software más que como modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal basada en álgebra de Clifford para representación geométrica; el ejemplo compacto usa dos capas de interacción |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de potencial interatómico, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo numérico para ciencia de materiales) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`run.pt` como checkpoint de entrenamiento) |

## Arquitectura y entrenamiento

CliffordIP representa la información geométrica de un sistema atómico mediante álgebra de Clifford y aprende una energía escalar junto con fuerzas vectoriales. La restricción de diseño es la equivarianza rotacional: al rotar una configuración atómica, la energía debe permanecer fija y cada vector de fuerza debe rotar con los átomos. El ejemplo incluido en el repositorio emplea dos capas de interacción, mientras que la implementación completa para datos catalíticos periódicos utiliza los cargadores de OC20 y OC22.

El procedimiento de entrenamiento incluido en el repositorio es deliberadamente simple: el objetivo suma el error cuadrático medio de la energía al error cuadrático medio ponderado de las componentes de fuerza, con optimizador Adam, tasa de aprendizaje constante y recorte de gradiente a norma unitaria. El cargador divide los datos en un 80 % de entrenamiento y el 20 % restante de validación, redondeando hacia abajo. No se especifica en la información disponible el número de tokens, la composición del dataset ni si se emplearon técnicas de RLHF o DPO, algo que en cualquier caso no aplica a este tipo de modelo. La model card advierte explícitamente que los diez ejemplos sintéticos incluidos (un enlace en extensión en un sistema de tres átomos) sirven para probar el flujo de software y que sus errores no tienen interpretación científica.

## Capacidades

- Predicción de energía total de un sistema molecular o catalítico en eV.
- Predicción de fuerzas atómicas por componente en eV/Å.
- Equivarianza rotacional explícita: energía invariante y fuerzas que rotan con los átomos.
- Entrenamiento y evaluación sobre datos moleculares propios en formato NumPy (`molecules.npz` con posiciones, números atómicos, energía y fuerzas).
- Soporte para datos periódicos de catalizadores mediante los protocolos OC20 y OC22 en la implementación completa.
- Reanudación de entrenamientos con estado del optimizador, parámetros del modelo, huella de datos y estado aleatorio.
- No dispone de generación de texto, razonamiento, código, visión, tool calling ni capacidades multilingües, al no ser un modelo de lenguaje.

## Casos de uso

- Simulación de reacciones catalíticas en superficies: el modelo puede evaluar energía y fuerzas de configuraciones intermedias en reacciones como CO₂RR o N₂RR, donde la equivarianza rotacional reduce el error de interpolación en orientaciones no vistas durante dinámica molecular.
- Cribado de catalizadores: para explorar miles de configuraciones adsorbato-superficie, un potencial con energía invariante a rotaciones permite comparar energías de adsorción de forma consistente sin recalibrar por orientación.
- Entrenamiento de potenciales específicos con datos propios: el flujo `train.py --data molecules.npz` permite ajustar el modelo a un conjunto molecular propio con energía y fuerzas calculadas por DFT, útil para grupos que quieran un potencial especializado en una familia de moléculas.
- Validación de software en pipelines de investigación: los diez ejemplos sintéticos y el modo `--evaluate` sirven para verificar que el entorno, el guardado de checkpoints y la reproducibilidad funcionan antes de lanzar entrenamientos costosos.
- Estudio de formación de enlaces C–C: el subconjunto de formación de C₂ es uno de los evaluados en el paper, por lo que el modelo es adecuado para analizar rutas de acoplamiento en reacciones electrocatalíticas.
- Integración en flujos de dinámica molecular: las fuerzas predichas en eV/Å pueden alimentar integradores de dinámica molecular para relajación estructural o trayectorias a temperatura finita, siempre que se valide el comportamiento físico en configuraciones retenidas.
- Reproducción de benchmarks OC20/OC22: los protocolos enlazados permiten comparar resultados con otras líneas base bajo unidades, definiciones de objetivo y particiones de datos compatibles.

## Benchmarks y rendimiento

| Benchmark / subconjunto | Resultado reportado | Comparación |
|---|---|---|
| CO₂RR (OC20/OC22) | 20–24 % menor MAE de energía | Frente a la siguiente mejor línea base |
| N₂RR (OC20/OC22) | 20–24 % menor MAE de energía | Frente a la siguiente mejor línea base |
| Formación de C₂ (OC20/OC22) | 20–24 % menor MAE de energía | Frente a la siguiente mejor línea base |

No se han publicado en la información disponible valores absolutos de MAE, ni resultados de otros benchmarks como MMLU, HumanEval o GSM8K, que no aplican a este tipo de modelo. Los únicos números concretos son el rango de mejora relativa del 20–24 % en MAE de energía en los tres subconjuntos citados.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El ejemplo compacto de dos capas de interacción está diseñado para ejecutarse en CPU con Python 3.12 y un entorno virtual limpio.
- GPU recomendadas: no disponibles en la información proporcionada. El repositorio no especifica requisitos de GPU para el ejemplo ni para la implementación completa con OC20/OC22.
- Cabe en GPU de consumo: el ejemplo de demostración está pensado para CPU, por lo que previsiblemente cabe en cualquier GPU de consumo; no se confirma para la implementación completa.
- Opciones de despliegue: ejecución directa con PyTorch mediante `train.py` (entrenamiento, reanudación y evaluación). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Enfoque de simetría | Licencia | Disponibilidad |
|---|---|---|---|---|
| CliffordIP | Potencial interatómico con álgebra de Clifford | Equivarianza rotacional explícita | MIT | Hugging Face + GitHub |
| Líneas base de OC20/OC22 | Potenciales interatómicos de referencia | Variable según modelo | no disponible | Protocolos enlazados en el paper |
| Modelos de potencial interatómico equivariantes (familia general) | Redes equivariantes | Equivarianza E(3) o SO(3) | no disponible | no disponible |

La información disponible solo identifica de forma genérica a "la siguiente mejor línea base" en los subconjuntos de OC20/OC22, sin nombrarla. No se dispone de datos de parámetros, contexto ni rendimiento de alternativas concretas en la información proporcionada, por lo que la comparativa detallada figura como no disponible.

## Limitaciones y advertencias

- Los diez ejemplos sintéticos incluidos (enlace en extensión en un sistema de tres átomos) solo prueban el flujo de software; sus errores no tienen interpretación científica.
- El ejemplo compacto usa dos capas de interacción y datos no periódicos de tamaño fijo; para datos catalíticos periódicos hay que usar la implementación completa con los cargadores de OC20 u OC22.
- El cargador incluido divide los datos en 80 % entrenamiento y 20 % validación; la model card recomienda organizar grupos independientes antes de exportar y reservar un conjunto de test separado.
- Las comparaciones de benchmarks solo son válidas entre ejecuciones con unidades, definiciones de objetivo y particiones de datos compatibles.
- Se recomienda validar el comportamiento físico en configuraciones retenidas antes de usar las predicciones en simulación.
- No se especifican sesgos conocidos, riesgos de alucinación ni limitaciones de idioma, que no aplican a un modelo numérico de potencial interatómico.
- La licencia MIT permite uso comercial, pero se solicita citar el paper original y registrar la revisión de código `7191d8e95698` en los experimentos.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, lo que indica un nivel de adopción muy bajo y ausencia de validación comunitaria extensa.

## Enlaces

- Hugging Face: https://huggingface.co/kurbanintelligencelab/CliffordIP
- Paper en npj Computational Materials: https://www.nature.com/articles/s41524-026-02259-8
- DOI del paper: https://doi.org/10.1038/s41524-026-02259-8
- Código fuente y protocolos de benchmark: https://github.com/KurbanIntelligenceLab/CliffordIP/tree/7191d8e95698e80a5323bbe550d726378fd4f9d8
