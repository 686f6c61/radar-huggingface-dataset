# mark-0207/iteron-pauliwave-0.1

## Resumen

Iteron PauliWave 0.1 es una red neuronal de 17.730.218 parametros que aprende una funcion de onda neural antisimetrica universal para sistemas atomicos y moleculares. Lo desarrolla el usuario mark-0207 y se publica bajo licencia Apache 2.0. No es un modelo de lenguaje: es un modelo cientifico de aprendizaje automatico que aproxima la solucion de la ecuacion de Schrodinger electronica directamente desde el hamiltoniano ab initio, sin depender de etiquetas DFT o CCSD(T) precalculadas.

La innovacion central es el entrenamiento mediante Monte Carlo Variacional con cero conjuntos de datos (Zero-Dataset VMC): un generador procedural crea sistemas atomicos y moleculares infinitos (atomos, iones, diatomicos y clusters, con Z de 1 a 36 en el diseno, aunque el curriculum entregado cubre hasta Z = 18) y el modelo aprende a minimizar la energia variacional de cada uno. La arquitectura combina un Graph-Transformer bipartito con equivarianza E(3), determinantes de Slater dinamicos condicionados por los nucleos y condiciones de cusp de Kato analiticas.

El modelo es relevante porque propone una unica red universal que generaliza a sistemas no vistos en lugar de reentrenar por sistema, con un error relativo medio absoluto del 2,50% en una reevaluacion verificada sobre diez sistemas (H, He, H2, Li, Be, LiH, B, C, N, O). Su tamano reducido (0,3 GB de repositorio) y su naturaleza fisica lo alejan de los LLM, pero lo sitúan como herramienta de investigacion en quimica cuantica computacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Graph-Transformer bipartito con equivarianza E(3), atencion cruzada electron-nucleo y autoatencion electron-electron con espin; cabezal de determinantes de Slater dinamicos condicionados por nucleos con cusp de Kato analitico |
| Parametros totales | 17.730.218 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de contexto textual; opera sobre numeros de electrones y nucleos) |
| Tipos de cuantizacion | no disponible; el autor indica que se requiere fp32 para el laplaciano exacto de segundo orden |
| Idiomas soportados | ingles (documentacion y model card); el modelo no procesa lenguaje natural |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (solo pesos, inferencia) y best.pt (checkpoint completo con modelo, optimizador AdamW y estado RNG) |

Ajustes internos declarados: dimension oculta 512, 4 capas, 8 cabezas, 16 caracteristicas RBF, 16 determinantes, max_z = 36, maximo de 24 orbitales por espin, precision fp32, paso de checkpoint 7400.

## Arquitectura y entrenamiento

El modelo es un Graph-Transformer bipartito con equivarianza E(3) que mantiene atencion cruzada entre electrones y nucleos y autoatencion electron-electron sensible al espin. La cabeza de funcion de onda usa un determinante de Slater en dominio logaritmico con `slogdet` multideterminante, exponentes orbitales segun reglas de Slater y condiciones de cusp de Kato exactas para electron-electron (1/4 y 1/2) y electron-nucleo (-Z_I). La salida es una funcion de onda antisimetrica Psi_theta(r_1, ..., r_N | {(Z_I, R_I)}) que se evalua con muestreo de Metropolis-Hastings.

El entrenamiento es Zero-Dataset VMC: no se usan etiquetas DFT ni CCSD(T). Un generador procedural (pauliwave.data.universe) muestrea cada pocos pasos atomos, iones, diatomicos estirados o comprimidos y clusters 3D no vistos, y el modelo minimiza la energia del hamiltoniano de Schrodinger mediante el estimador local H Psi / Psi. Se aplica un balanceo de energia tipo Thomas-Fermi (suma de Z_I^2.4) para que atomos ligeros (H, He) y pesados (Ne, Ar) compartan gradientes equilibrados. No se menciona RLHF ni DPO, propios de modelos de lenguaje y ajenos a este dominio.

## Capacidades

- Calculo de energias de estado fundamental en cero disparo (zero-shot) para atomos, iones y moleculas pequenas no vistos, mediante VMC con muestreo de Metropolis-Hastings.
- Generacion de curvas de disociacion diatomica: superficies de energia potencial E(R) sobre longitudes de enlace R en bohr.
- Exportacion de configuraciones electronicas muestreadas de |Psi_theta|^2 en formato .xyz (instantaneas 3D).
- Entrenamiento con cero conjuntos de datos sobre sistemas procedurales infinitos con balanceo Z^2.4.
- Generalizacion a numeros atomicos hasta Z = 36 en el diseno (curriculum entregado hasta Z = 18).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso textual ni capacidades multilingues: no es un modelo de lenguaje.

## Casos de uso

- Calculo de energias de estado fundamental de atomos y iones ligeros: el modelo evalua E_0 en hartree para sistemas no vistos sin reentrenar, util como estimacion rapida en exploracion de espacio quimico.
- Generacion de curvas de disociacion de moleculas diatomicas: el comando `pauliwave dissociate` produce E(R) sobre longitudes de enlace, aplicable a estudios de equilibrio y estabilidad de enlaces.
- Visualizacion de densidades electronicas: la exportacion .xyz de configuraciones muestreadas de |Psi|^2 permite inspeccionar la distribucion electronica en 3D.
- Prototipado de funciones de onda neurales: el codigo y los pesos sirven de base para experimentar con VMC, determinantes de Slater y condiciones de cusp en investigacion.
- Docencia en quimica cuantica computacional: el modelo ilustra el flujo completo hamiltoniano-VMC-energia con un coste computacional modesto (CPU viable para sistemas pequenos).
- Filtrado previo en pipelines de simulacion: dado su bajo coste, puede generar estimaciones iniciales de energia antes de lanzar calculos CCSD(T) o DFT mas caros.
- Pruebas de generalizacion fisica: el curriculum procedural permite estudiar como escala la precision con Z y con el numero de electrones.

## Benchmarks y rendimiento

Reevaluacion verificada del autor con el checkpoint entregado (paso 7400), ejecutada en CPU con `pauliwave eval --ckpt checkpoints/best.pt --systems H He H2 Li Be LiH B C N O --walkers 64`. Energias variacionales en hartree; +- es el error estandar de la media. Error relativo medio absoluto sobre los 10 sistemas: 2,50%.

| Sistema | PauliWave 0.1 (Ha) | Exacto / Ref (Ha) | Error rel. |
|---|---|---|---|
| H | -0,4962 +- 0,0023 | -0,5000 | +0,77% |
| He | -2,9452 +- 0,0264 | -2,9037 | -1,43% |
| H2 | -1,1334 +- 0,0304 | -1,1745 | +3,50% |
| Li | -7,2231 +- 0,0932 | -7,4781 | +3,41% |
| Be | -14,9009 +- 0,0965 | -14,6674 | -1,59% |
| LiH | -7,2426 +- 0,1222 | -8,0705 | +10,26% |
| B | -24,9343 +- 0,2060 | -24,6539 | -1,14% |
| C | -37,3519 +- 0,3741 | -37,8450 | +1,30% |
| N | -54,8016 +- 0,4885 | -54,5892 | -0,39% |
| O | -74,1495 +- 0,5644 | -75,0673 | +1,22% |

El entrenador reporta internamente un `best_rel_err = 2,14%` sobre 6 sistemas con 32 walkers, evaluacion separada de la anterior. La curva de disociacion H-H muestra un minimo de aproximadamente -1,11 Ha cerca de R = 1,4 bohr (equilibrio H2 en el codigo: 1,4011 bohr; referencia -1,174476 Ha), ascendiendo a aproximadamente -0,85 Ha en R = 4,5 bohr. No se han publicado comparaciones con otros modelos de funcion de onda neural en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el modelo tiene 17,7 M de parametros en fp32, lo que supone aproximadamente 71 MB de pesos; la memoria adicional la consume el muestreo VMC (walkers y grafo de computo), no los pesos.
- GPU recomendadas: cualquier GPU con soporte CUDA es suficiente; el autor ejecuta la evaluacion de referencia en CPU. No se requieren A100 ni H100.
- Cabe en GPU de consumo: si, en cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) e incluso en CPU para sistemas pequenos.
- Opciones de despliegue: el paquete `pauliwave` (comandos `eval`, `dissociate`, `xyz`, `train`) con PyTorch; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles de forma cuantitativa; la evaluacion de 10 sistemas con 64 walkers se ejecuta en CPU, lo que sugiere tiempos del orden de segundos a minutos por sistema segun walkers y burn-in.

## Comparativa con modelos similares

| Modelo | Parametros | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|
| Iteron PauliWave 0.1 | 17,7 M | VMC universal con cero datos, Z hasta 36 | Apache 2.0 | Hugging Face |
| FermiNet (DeepMind) | no disponible en la informacion | Funcion de onda neural ab initio por sistema | no disponible en la informacion | Codigo abierto, no en este repositorio |
| Psiformer (DeepMind) | no disponible en la informacion | Transformer para funciones de onda, por sistema | no disponible en la informacion | Codigo abierto, no en este repositorio |

No se dispone de datos de benchmarks comparativos directos en la informacion proporcionada; la comparacion se limita al enfoque arquitectonico y la licencia. FermiNet y Psiformer se entrenan tipicamente por sistema, mientras que PauliWave 0.1 apunta a una unica red universal.

## Limitaciones y advertencias

- Regimen fiable limitado: la precision verificada cubre hasta oxigeno (Z = 8); el rango Z = 11-18 es exploratorio y queda fuera del regimen fiable de la version 0.1.
- Error alto en moleculas: LiH presenta un error relativo del 10,26%, muy superior al de atomos, lo que indica dificultades con sistemas moleculares.
- Varianza MCMC: el muestreo es estocastico y sin semilla; una ejecucion anterior de 64 walkers difirio hasta 2,8 veces el error estandar interno en Li, LiH y C, de modo que los valores de una sola ejecucion deben tratarse como estimaciones.
- Precision fp32 obligatoria: el laplaciano exacto de segundo orden no admite cuantizacion ni precision reducida, lo que limita optimizaciones de memoria.
- No es un modelo de lenguaje: no procesa texto, no soporta tool calling, agentes ni capacidades multilingues; su uso esta restringido a calculo fisico.
- Riesgo de extrapolacion: fuera del curriculum entrenado (Z > 18 o geometrias muy alejadas), la validez de las energias no esta garantizada.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias de precision para produccion cientifica; los resultados deben validarse contra referencias.
- Documentacion solo en ingles y proyecto con 0 descargas y 0 likes en el momento de la consulta, lo que implica ausencia de validacion independiente.

## Enlaces

- Hugging Face: https://huggingface.co/mark-0207/iteron-pauliwave-0.1
- Documentacion de checkpoint y pesos: docs/CHECKPOINT_AND_WEIGHTS.md (en el repositorio)
- Formas de parametros: docs/parameter_shapes.csv (en el repositorio)
- Puntos digitalizados de la curva de disociacion H2: docs/h2_dissociation_curve_from_model_png.csv (en el repositorio)
- Grafico de precision por sistema: docs/benchmark_chart.png (en el repositorio)
- Demo interactiva (Space): en rediseno como demo de inferencia en vivo, segun la model card; URL no disponible.
