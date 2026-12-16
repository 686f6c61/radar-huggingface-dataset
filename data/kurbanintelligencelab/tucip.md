# kurbanintelligencelab/TUCIP

## Resumen

TUCIP (Tunable Unbound Clouds for Interatomic Potentials) es un modelo de potencial interatomico para ciencia de materiales y quimica computacional, desarrollado por Kurban Intelligence Lab. A diferencia de los modelos de lenguaje, TUCIP predice energia total y fuerzas atomicas de sistemas moleculares representando cada atomo mediante una nube gaussiana anclada y nubes de valencia moviles, lo que permite que las cargas aprendidas ocupen posiciones distintas de los nucleos.

El modelo se distribuye como un repositorio de entrenamiento en PyTorch (no como pesos preentrenados listos para inferencia), con scripts para entrenar y evaluar sobre datos moleculares propios en formato NumPy. Su relevancia radica en la innovacion arquitectonica: segun el paper asociado, colocar las cargas aprendidas en posiciones moviles reduce el error absoluto medio del dipolo un 15,5 % frente a anclarlas en los nucleos, y con una nube movil por atomo alcanza precision estado del arte en energia y fuerzas en benchmarks moleculares y de proteinas.

La licencia es MIT y el codigo es abierto, lo que facilita su reproduccion y extension en flujos de simulacion atomistica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de potencial interatomico con nubes gaussianas ancladas y nubes de valencia moviles (una nube movil por atomo en el ejemplo) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo sobre grafos moleculares de tamano fijo, no secuencial) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo numerico sobre coordenadas atomicas) |
| Licencia | MIT |
| Formato de pesos | checkpoint PyTorch (`run.pt` generado por el script de entrenamiento); no se distribuyen pesos preentrenados |

## Arquitectura y entrenamiento

TUCIP representa cada atomo con una nube gaussiana anclada al nucleo y una o mas nubes de valencia moviles. La energia se obtiene como salida del modelo y las fuerzas se calculan como el gradiente negativo de la energia respecto a las coordenadas, por lo que es imprescindible mantener los gradientes activados durante la evaluacion. El ejemplo incluido usa una nube movil por atomo.

El entrenamiento se realiza con Adam, tasa de aprendizaje constante, recorte de gradiente a norma unitaria y una funcion objetivo que suma el error cuadratico medio de la energia y el error cuadratico medio ponderado de las componentes de fuerza. El cargador de datos divide las filas en un 80 % de entrenamiento y el resto de validacion (redondeando hacia abajo), y el script guarda estado del optimizador, parametros, huella de datos y estado aleatorio para permitir reanudacion. Los datos de entrada son archivos NumPy con posiciones (B x N x 3, en angstrom), numeros atomicos (B x N, enteros de 1 a 18 en el ejemplo), energia total (B, en eV) y fuerzas (B x N x 3, en eV/angstrom). No se especifica en la informacion disponible el numero de tokens ni la composicion completa del dataset de entrenamiento a gran escala; el paper enlaza a protocolos de benchmark y archivos de experimentos originales.

## Capacidades

- Prediccion de energia total de sistemas moleculares no periodicos de tamano fijo.
- Calculo de fuerzas atomicas mediante diferenciacion automatica (gradiente negativo de la energia).
- Modelado de cargas aprendidas en posiciones moviles (nubes de valencia), con mejora reportada del 15,5 % en MAE de dipolo frente a cargas ancladas en nucleos.
- Entrenamiento y evaluacion reproducibles sobre datos moleculares propios en formato `.npz`.
- Soporte de reanudacion de entrenamiento con estado completo (optimizador, parametros, huella de datos, estado aleatorio).
- No dispone de generacion de texto, razonamiento, codigo, vision, tool calling, agentes ni capacidades multilingues.

## Casos de uso

- Entrenamiento de potenciales interatomicos especificos de dominio: un grupo de investigacion puede exportar sus configuraciones moleculares a `.npz` y entrenar TUCIP con `train.py` para obtener un potencial ajustado a su sistema quimico concreto, partiendo de la implementacion de referencia.
- Prediccion de propiedades dipolares: gracias a las nubes de valencia moviles, el modelo es adecuado para estimar momentos dipolares y propiedades electrostaticas donde la posicion de las cargas importa, con la mejora del 15,5 % en MAE de dipolo reportada en el paper.
- Simulacion atomistica con fuerzas derivadas: al calcular fuerzas como gradiente negativo de la energia, el modelo puede integrarse en dinamica molecular o relajacion estructural una vez validado en configuraciones retenidas.
- Reproduccion de benchmarks cientificos: el repositorio incluye protocolos de benchmark y archivos de evaluacion (por ejemplo, evaluacion archivada en SPICE y `panel_results.json`), util para comparar resultados con unidades y splits compatibles.
- Prototipado rapido en CPU: los diez ejemplos sinteticos de enlace estirado en un sistema de tres atomos permiten verificar el flujo de software (entrenamiento, reanudacion y evaluacion) sin GPU ni datos reales.
- Docencia e investigacion metodologica: el cuaderno `quickstart.ipynb` y el script `train.py` sirven para ensenar como las nubes de carga moviles entran en un modelo de energia y como se deriva la fuerza.
- Extension a nuevos sistemas: al ser codigo abierto con licencia MIT, puede adaptarse a otros rangos de numeros atomicos o a arquitecturas con mas de una nube movil por atomo.

## Benchmarks y rendimiento

| Benchmark | Resultado | Comparacion |
|---|---|---|
| QM7-X probe (25 grafos moleculares no vistos) | Reduccion del 15,5 % en MAE de dipolo | Cargas aprendidas en posiciones moviles frente a cargas ancladas en nucleos |
| Benchmarks moleculares y de proteinas (paper) | Precision estado del arte en energia y fuerzas con una nube movil por atomo | Segun el resumen del paper en arXiv |
| Ejemplos sinteticos (3 atomos, enlace estirado) | Errores sin interpretacion cientifica | Prueban solo la ruta de software |

No se han publicado en la informacion disponible cifras numericas detalladas (MAE de energia y fuerza por benchmark) mas alla de la mejora relativa del 15,5 % en dipolo y la afirmacion de estado del arte del paper.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; el modelo de ejemplo (una nube movil por atomo) esta pensado para ejecutarse en CPU con los diez ejemplos sinteticos.
- GPU recomendadas: no disponible; el flujo de primera ejecucion documentado es en CPU.
- Cabe en GPU consumer: no disponible; no se especifica huella de memoria.
- Opciones de despliegue: script propio de PyTorch (`train.py` con `--evaluate`); no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos concretos de modelos comparables (como potenciales interatomicos tipo MACE, NequIP o SchNet) para construir una tabla con parametros, contexto, rendimiento y licencia. El paper afirma precision estado del arte en energia y fuerzas frente a alternativas en benchmarks moleculares y de proteinas, pero no se incluyen cifras comparativas en el material disponible.

## Limitaciones y advertencias

- El repositorio es un ejemplo de entrenamiento, no un modelo preentrenado listo para produccion: no se distribuyen pesos entrenados a gran escala.
- Los diez ejemplos sinteticos incluidos solo validan la ruta de software; sus errores no tienen interpretacion cientifica.
- El ejemplo cubre numeros atomicos de 1 a 18 y moleculas no periodicas de tamano fijo con orden atomico consistente; no se documenta soporte para sistemas periodicos ni para elementos mas alla del argón en el ejemplo.
- Las fuerzas requieren gradientes activados durante la evaluacion; desactivarlos produce resultados incorrectos.
- El split de entrenamiento/validacion es fijo al 80/20 y el script no reserva conjunto de test: el usuario debe organizar grupos independientes y reservar un test separado antes de exportar.
- Riesgo de extrapolacion: el propio autor recomienda probar el comportamiento fisico en configuraciones retenidas antes de usar las predicciones en simulacion.
- No hay informacion sobre sesgos, alucinacion o comportamiento multilingue porque el modelo no procesa texto.
- La licencia MIT permite uso comercial, pero el autor pide citar el paper original y registrar la revision de codigo `2a088b80ee6b` en los experimentos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/kurbanintelligencelab/TUCIP
- Paper (arXiv): https://arxiv.org/abs/2612.21153
- Version HTML del paper: https://arxiv.org/html/2612.21153v1
- Codigo fuente y protocolos de benchmark: https://github.com/KurbanIntelligenceLab/TUCIP/tree/2a088b80ee6b1692becbdaee377770d931b6c274
- Archivos del experimento SPICE: https://github.com/KurbanIntelligenceLab/TUCIP/tree/2a088b80ee6b1692becbdaee377770d931b6c274/results/spice/k1_ep64/spice_full951k_seed0
- Cuaderno de inicio rapido: `./quickstart.ipynb` (incluido en el repositorio)
- Script de entrenamiento: `./train.py` (incluido en el repositorio)
- Evaluacion SPICE archivada: `./panel_results.json` (incluido en el repositorio)
