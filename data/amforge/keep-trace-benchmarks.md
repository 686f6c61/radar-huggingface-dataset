# AMFORGE/KEEP-TRACE-Benchmarks

## Resumen

KEEP TRACE es un motor de analisis forense y de amenazas desarrollado por Ameforge, un estudio independiente de investigacion en IA, construido sobre la arquitectura propietaria KEEP (*Keep what Endures under Environmental Perturbation*). No se trata de un modelo de lenguaje generativo, sino de un sistema de clasificacion y localizacion de anomalias a nivel de byte orientado a ciberseguridad: deteccion de ransomware en cabeceras PE de Windows, clasificacion de malware en binarios, analisis de inyecciones de codigo y deteccion de bit-flips. Su propuesta tecnica central es prescindir de self-attention, de convoluciones y de tokenizador, operando directamente sobre secuencias de bytes con complejidad lineal O(N·k).

El repositorio de Hugging Face no publica pesos del modelo: solo contiene resultados reproducibles de benchmarks y la metodologia. Los pesos propietarios y el nucleo de la arquitectura permanecen privados en servidores de Ameforge. Por tanto, lo que se evalua aqui es el conjunto de resultados publicados, no un artefacto descargable.

La relevancia actual reside en su huella extremadamente reducida (entre 177 KB y 255 KB en equivalentes int8) combinada con un AUC de 0,9988 en clasificacion supervisada de ransomware sobre cabeceras PE crudas de 1.024 bytes, ademas de capacidades de localizacion forense sin firmas que apuntan a reducir la fatiga de alertas en centros de operaciones de seguridad (SOC).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | KEEP (propietaria): sin self-attention, sin CNN, sin tokenizador; complejidad lineal O(N·k) |
| Parametros totales | No disponible (huella reportada de 177 KB a 255 KB en equivalentes int8) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (opera sobre ventanas de 1.024 bytes en cabeceras PE y secuencias de bytes) |
| Tipos de cuantizacion | int8 (referencia de comparacion en los benchmarks) |
| Idiomas soportados | No disponible (procesamiento a nivel de byte, no linguistico) |
| Licencia | ameforge-proprietary (licencia "other") |
| Formato de pesos | No disponible (pesos no publicados; el repositorio solo contiene benchmarks y metodologia) |

## Arquitectura y entrenamiento

KEEP es una arquitectura propietaria que elimina tres componentes habituales: la self-attention (el producto Q·Kᵀ), las capas convolucionales y el tokenizador. El modelo consume bytes crudos y presenta una complejidad lineal O(N·k), lo que explica su huella sub-megabyte y su capacidad de operar sobre secuencias binarias sin las limitaciones cuadraticas de un transformer. La model card la describe como una arquitectura orientada a la persistencia bajo perturbacion ambiental, de ahi el acronimo.

Los datos de entrenamiento y evaluacion provienen de tres conjuntos publicos: `cycloevan/Ransomware_PE_Header_Feature_Dataset` (2.157 ejecutables PE reales de Windows, goodware frente a 25 familias de ransomware, particion estratificada 80/20), `mjbommar/binary-30k` (3.577 binarios PE reales, 2.456 de entrenamiento y 1.121 de test con fuerte desbalance de clases) y `cw1521/ember2018-malware` (16.000 muestras con 2.381 caracteristicas tabulares PE, 12.800 de entrenamiento y 3.200 de test). No se detalla el numero de tokens ni la composicion exacta del dataset de preentrenamiento, ni si hubo RLHF o DPO, dado que no es un modelo generativo. La innovacion destacable es la localizacion de anomalias a nivel de byte sin firmas, que devuelve rangos de offset exactos y permite triaje de artefactos benignos.

## Capacidades

- Clasificacion supervisada de ransomware a partir de cabeceras PE crudas de 1.024 bytes (AUC 0,9988 en el benchmark de referencia).
- Clasificacion de malware en binarios PE con cambio de distribucion entre entrenamiento y test (AUC 0,9493).
- Clasificacion tabular sobre caracteristicas PE de EMBER-2018 (AUC 0,9686).
- Localizacion forense de anomalias a nivel de byte sin firmas, con devolucion de rangos de offset exactos.
- Deteccion de inyeccion de payload cifrado o empaquetado en secciones `.text` de x86-64 (AUC 0,9986).
- Deteccion de inyeccion de NOP-sled (`0x90`) para desbordamiento de buffer (AUC 0,9650).
- Deteccion de inyeccion de payload en bytecode compilado (AUC 1,0000; sorpresa latente nativa AUC 0,9812).
- Deteccion de bit-flips individuales en RAM y bytecode (AUC 0,9588–1,0000).
- Modo no supervisado con cero muestras de malware vistas (AUC 0,5537), util como linea base de triaje.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues: no es un modelo de lenguaje.

## Casos de uso

- Triaje de alertas en SOC: el motor clasifica cabeceras PE en milisegundos (65,5 ms en el benchmark) y devuelve offsets exactos de la anomalia, lo que permite priorizar alertas y reducir la fatiga del analista antes de la revision manual.
- Deteccion de ransomware en pasarelas de correo y filtros de adjuntos: con 254 KB en int8, puede desplegarse en el propio endpoint o en un proxy sin infraestructura GPU dedicada, clasificando ejecutables PE entrantes con AUC 0,9988.
- Analisis forense post-incidente: la localizacion de inyecciones cifradas y NOP-sleds en secciones `.text` de binarios x86-64 permite reconstruir el vector de ataque y senalar los rangos de bytes manipulados.
- Monitorizacion de integridad en memoria: la deteccion de bit-flips individuales (AUC 0,9588–1,0000) sirve para vigilar corrupcion o manipulacion de regiones de RAM y bytecode en sistemas criticos.
- Escaneo de artefactos en pipelines CI/CD: al ser un modelo de 249–255 KB con inferencia en CPU/GPU de gama baja, puede integrarse como paso de validacion de binarios compilados (`.dll`, `.pyd`) antes de su despliegue.
- Investigacion de malware desconocido: el modo no supervisado (cero firmas, cero etiquetas de ataque) permite senalar anomalias en binarios nunca vistos, aunque con precision limitada (AUC 0,5537) que lo hace apto solo como primera capa de triaje.
- Clasificacion masiva de muestras en repositorios de malware: sobre EMBER-2018 procesa 16.000 muestras con AUC 0,9686, util para etiquetado preliminar de corpus antes de analisis con GBDT o herramientas especializadas.

## Benchmarks y rendimiento

Deteccion de ransomware en cabeceras PE crudas (1.024 bytes), dataset `cycloevan/Ransomware_PE_Header_Feature_Dataset`, NVIDIA RTX 3050, CUDA 12.6:

| Modelo | Tamano (int8 eq.) | ROC AUC | Accuracy | F1 | Inferencia |
|---|---|---|---|---|---|
| KEEP TRACE Classifier (0 attn, 0 CNN) | 254 KB | 0,9988 (1.º) | 98,1% | 0,980 | 65,5 ms |
| MalConv (Gated CNN baseline) | 74 KB | 0,9982 | 99,1% | 0,990 | 5,5 ms |
| Transformer Encoder (3L, 4H) | 605 KB | 0,9905 | 97,5% | 0,973 | 129,8 ms |
| KEEP TRACE no supervisado (0 malware visto) | 177 KB | 0,5537 | 61,1% | 0,472 | 53,3 ms |

Malware PE con cambio de distribucion, dataset `mjbommar/binary-30k`:

| Modelo | Tamano (int8 eq.) | ROC AUC | Accuracy | F1 | Inferencia |
|---|---|---|---|---|---|
| CNN 1D (MalConv-style) | 102 KB | 0,9870 | 94,9% | 0,932 | 96,9 ms |
| KEEP TRACE (0 attn, 0 CNN) | 249 KB | 0,9493 | 88,3% | 0,857 | 301,0 ms |
| Transformer Encoder (3L, 4H) | 599 KB | 0,9252 | 80,6% | 0,773 | 110,6 ms |

Benchmark tabular EMBER-2018, dataset `cw1521/ember2018-malware`:

| Modelo | Tamano (int8 eq.) | ROC AUC | Accuracy | F1 | Inferencia |
|---|---|---|---|---|---|
| HistGBDT (LightGBM-equivalent) | GBDT | 0,9948 | 96,7% | 0,965 | 457,0 ms |
| Tabular MLP (256→128) | 629 KB | 0,9824 | 94,5% | 0,942 | 6,3 ms |
| KEEP TRACE (0 attn) | 255 KB | 0,9686 | 91,0% | 0,905 | 223,4 ms |

Deteccion sin firmas en binarios x86-64 `.text` y bytecode compilado (sin etiquetas de ataque):

| Escenario | AUC |
|---|---|
| Inyeccion de payload cifrado o empaquetado (x86-64 `.text`) | 0,9986 |
| Inyeccion de NOP-sled (`0x90`) para desbordamiento de buffer | 0,9650 |
| Inyeccion de payload en bytecode compilado | 1,0000 (sorpresa latente nativa 0,9812) |
| Deteccion de bit-flip individual (RAM / bytecode) | 0,9588–1,0000 |

## Requisitos de hardware

- VRAM estimada: inferior a 1 MB para los pesos en int8 (177–255 KB reportados); el cuello de botella es el buffer de la secuencia de entrada, no los parametros.
- GPU de referencia en los benchmarks: NVIDIA RTX 3050 con CUDA 12.6.
- Cabe en cualquier GPU consumer, incluida la gama de entrada, y previsiblemente en CPU, dado el tamano sub-megabyte.
- Opciones de despliegue: no disponibles. Los pesos no se publican, por lo que no hay integracion documentada con vLLM, llama.cpp, Ollama o TGI; el acceso es via servidores de Ameforge.
- Latencia observada: 65,5 ms en clasificacion de ransomware sobre cabeceras PE, 301,0 ms en binarios PE completos, 223,4 ms en el benchmark tabular y 53,3 ms en modo no supervisado.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros / tamano | Contexto | ROC AUC (ransomware PE) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KEEP TRACE | 254 KB (int8) | No disponible | 0,9988 | ameforge-proprietary | Solo via Ameforge; pesos privados |
| MalConv (Gated CNN) | 74 KB | No aplica (secuencia de bytes) | 0,9982 | No disponible | Baseline academico publico |
| Transformer Encoder (3L, 4H) | 605 KB | No disponible | 0,9905 | No disponible | Baseline reproducible |
| HistGBDT (LightGBM-equivalent) | GBDT | No aplica (tabular) | 0,9948 (EMBER) | No disponible | Libreria publica |

Frente a los baselines, KEEP TRACE gana en AUC en el benchmark de ransomware (0,9988) y en el de cambio de distribucion (0,9493 frente a 0,9252 del transformer), pero pierde frente al CNN 1D en `binary-30k` (0,9870) y frente a GBDT en EMBER (0,9948). El autor reconoce explicitamente que los arboles potenciados siguen siendo superiores en datos puramente tabulares y que los CNN 1D son muy competitivos en clasificacion estatica de byte-ngrams.

## Limitaciones y advertencias

- Pesos no publicados: el repositorio solo contiene benchmarks y metodologia; no es posible descargar ni ejecutar el modelo, lo que impide verificar de forma independiente los resultados.
- Licencia propietaria (`ameforge-proprietary`): restringe el uso comercial y la redistribucion; es necesario contactar con Ameforge para cualquier explotacion.
- Modo no supervisado con rendimiento bajo (AUC 0,5537, accuracy 61,1%): no es fiable como unico mecanismo de deteccion de malware desconocido.
- Inferior a GBDT en datos tabulares (EMBER: 0,9686 frente a 0,9948) y a CNN 1D en el benchmark de cambio de distribucion (0,9493 frente a 0,9870).
- Latencia superior a la de los baselines en varios escenarios: 301,0 ms frente a 96,9 ms del CNN 1D en `binary-30k` y 65,5 ms frente a 5,5 ms de MalConv en ransomware.
- Los benchmarks se ejecutaron en una unica GPU (RTX 3050, CUDA 12.6); no hay datos de reproducibilidad en otros entornos.
- Riesgo de falsos positivos y negativos en produccion no cuantificado fuera de los conjuntos de prueba publicados; los resultados en datos reales de una organizacion pueden diferir.
- Sesgos conocidos: no documentados. Al operar sobre bytes y no sobre lenguaje, no aplican sesgos linguisticos, pero si posibles sesgos de distribucion derivados de los datasets de entrenamiento (PE de Windows, familias de ransomware concretas).
- Ambito limitado a binarios PE de Windows, bytecode compilado y analisis de memoria; no cubre otros formatos (ELF, Mach-O) segun la informacion disponible.
- Fecha de creacion del repositorio (2026-11-20) y ausencia de descargas y likes: proyecto muy reciente y sin validacion de la comunidad.

## Enlaces

- Repositorio de benchmarks en Hugging Face: https://huggingface.co/AMFORGE/KEEP-TRACE-Benchmarks
- Pagina de producto: https://ameforge.tech/products/keep-trace
- Dataset de ransomware PE: https://huggingface.co/datasets/cycloevan/Ransomware_PE_Header_Feature_Dataset
- Dataset binary-30k: https://huggingface.co/datasets/mjbommar/binary-30k
- Dataset EMBER-2018: https://huggingface.co/datasets/cw1521/ember2018-malware
