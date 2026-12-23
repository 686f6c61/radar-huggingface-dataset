# Kangshiqi/preamble

## Resumen

Preamble es una familia de decodificadores causales disenada especificamente para clasificacion de trafico de red. El modelo lee bytes en orden de llegada y predice el siguiente token, primero dentro de un paquete y despues entre paquetes de un mismo flujo. Lo desarrolla el usuario Kangshiqi y se publica bajo el identificador `Kangshiqi/preamble` en Hugging Face.

La familia consta de cinco tamanos (1M, 3M, 10M, 25M y 64M parametros) que comparten un tokenizador byte-pair de 3.000 entradas, un corpus de preentrenamiento y un mismo objetivo. El repositorio raiz aloja Preamble-10M, con 9.949.888 parametros y arquitectura de 4 capas de anchura 448, 14 cabezas de consulta y 7 cabezas clave-valor.

El interes actual reside en su enfoque: en lugar de tratar el trafico como una senal tabular, lo modela como una secuencia de bytes con un decoder causal y despues aplica LoRA de rango 8 para tareas de clasificacion. Los resultados declarados por el autor alcanzan un macro-F1 del 98,12 % en VPN6 y del 99,98 % en USTC Benign, con latencias de 0,73 ms por flujo en una RTX 3090.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder causal tipo transformer con atencion agrupada (GQA), embeddings rotatorios (RoPE, base 1.000.000), normalizacion RMS y embeddings de entrada/salida compartidos |
| Parametros totales | 9.949.888 (Preamble-10M, version raiz); familia de 999.808 a 64.252.288 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 64 tokens en etapa de paquete; 1.024 tokens en etapa de flujo; 512 bytes de entrada en clasificacion |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (etiqueta de la model card); el contenido real son bytes de trafico, no texto natural |
| Licencia | no disponible |
| Formato de pesos | safetensors (`stage1.safetensors`, `stage2.safetensors`) y `config.json` |

## Arquitectura y entrenamiento

Preamble-10M tiene 4 capas de anchura 448, 14 cabezas de consulta, 7 cabezas clave-valor, dimension de cabeza 32 y una anchura de feed-forward con compuerta de 1.152. El entrenamiento se divide en dos etapas: una etapa de paquete sobre ventanas de hasta 64 tokens y una etapa de flujo que continua desde ese checkpoint sobre ventanas de hasta 1.024 tokens. El tokenizador es un byte-pair de 3.000 entradas compartido por los cinco tamanos.

Para clasificacion, los bytes de los paquetes se concatenan en orden de captura y se recortan a los primeros 512 bytes de como maximo cuatro paquetes. Una cabeza lineal lee el ultimo token visible y se aplica LoRA de rango 8 sobre las proyecciones de atencion y feed-forward, actualizando menos de 216.000 parametros de Preamble-10M. El corpus de preentrenamiento no se ha publicado. A igualdad de presupuesto en la etapa de flujo, la perdida de validacion baja de 0,758 en el modelo de 1M a 0,503 en el de 64M.

## Capacidades

- Clasificacion de trafico de red a partir de bytes crudos de paquetes en orden de captura.
- Modelado autoregresivo de secuencias de bytes (prediccion del siguiente token dentro y entre paquetes).
- Extraccion de caracteristicas de flujo: `encode` devuelve el estado del ultimo token con forma (1, 448) tras procesar hasta 512 bytes.
- Adaptacion eficiente por tarea mediante LoRA de rango 8 sobre atencion y feed-forward.
- Inferencia por lotes con reordenacion por longitud de token para mejorar el rendimiento.
- Soporte de CUDA Graph replay para reducir latencia en produccion.
- No dispone de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Deteccion de malware en red: el modelo clasifica flujos a partir de los primeros 512 bytes de hasta cuatro paquetes, alcanzando un macro-F1 del 98,64 % en USTC Malware, lo que permite filtrar trafico sospechoso en puntos de inspeccion sin extraer caracteristicas manuales.
- Clasificacion de trafico cifrado por VPN: con un macro-F1 del 98,12 % en VPN6, puede integrarse en un IDS para distinguir categorias de aplicaciones dentro de tuneles cifrados donde la inspeccion profunda de paquetes no funciona.
- Monitorizacion de seguridad perimetral: el modelo procesa flujos en 0,73 ms de latencia mediana en una RTX 3090, lo que permite clasificar trafico en linea a velocidades de miles de flujos por segundo (2.534 flujos/s sin ordenar, 3.970 flujos/s ordenando por longitud).
- Analisis forense de capturas: al trabajar sobre bytes en orden de llegada, puede aplicarse a ficheros PCAP ya capturados para etiquetar flujos de forma retroactiva, por ejemplo en investigaciones de incidentes con trafico de botnets como CTU-13.
- Investigacion academica en clasificacion de trafico: la familia de cinco tamanos con el mismo tokenizador y objetivo permite estudiar el escalado de modelos de lenguaje aplicados a trafico, comparando perdida de validacion (0,758 a 0,503) y rendimiento entre tamanos.
- Despliegue en entornos con recursos limitados: las variantes de 1M y 3M parametros (999.808 y 3.523.072 parametros) pueden ejecutarse en CPU o en GPU de consumo para tareas de clasificacion binaria o de pocas clases en dispositivos de borde.

## Benchmarks y rendimiento

Resultados declarados por el autor (macro-F1 en %, media de las semillas 0, 1 y 2, ventana de cuatro paquetes y 512 bytes):

| Conjunto | Todos los flujos de test | Flujos naturalmente cortos |
|---|---:|---:|
| VPN6 | 98,12 | 98,71 |
| USTC Benign | 99,98 | 99,49 |
| USTC Malware | 98,64 | 87,87 |
| CTU-13 | 95,10 | 85,80 |

Rendimiento de inferencia de Preamble-10M (clasificador VPN6 de seis clases con LoRA fusionado y CUDA Graph, RTX 3090, PyTorch 2.4.1, BF16, 256 flujos de validacion):

| Tamano de lote | Medicion | Resultado |
|---:|---|---:|
| 1 | Latencia mediana | 0,73 ms |
| 1 | Latencia percentil 95 | 0,83 ms |
| 32 | Throughput en orden original | 2.534 flujos/s |
| 32 | Throughput tras ordenar por numero de tokens | 3.970 flujos/s |

En capturas y regiones no vistas, el mejor tamano preentrenado alcanza un 26,40 % de macro-F1 en PARROT y un 29,68 % en ITC. Preamble-64M lidera las tres tareas entre entornos y la media de las cuatro tareas en flujos completos; Preamble-10M lidera en flujos cortos.

## Requisitos de hardware

- Preamble-10M ocupa aproximadamente 0,8 GB en el repositorio, por lo que la inferencia en BF16 cabe holgadamente en cualquier GPU de consumo; las variantes de 1M y 3M pueden ejecutarse en CPU.
- GPU recomendadas: RTX 3090 para las mediciones publicadas; cualquier GPU con soporte CUDA y BF16 es suficiente para el modelo de 10M. Para Preamble-64M se recomienda al menos una GPU de 16 GB.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060, RTX 4060, RTX 4090 o superiores para el modelo de 10M.
- Opciones de despliegue: el repositorio proporciona `inference.py` con `load_backbone`, `encode` y `ClassifierRunner`, y requiere PyTorch 2.4 o superior, `safetensors`, `tokenizers` y NumPy. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 0,73 ms de latencia mediana por flujo (lote 1) y hasta 3.970 flujos/s (lote 32, ordenado por tokens) en RTX 3090. Las mediciones excluyen recogida de paquetes, tokenizacion, transferencias host y fusion de pesos.

## Comparativa con modelos similares

No se han publicado comparativas con modelos alternativos en la informacion disponible. El autor indica que Preamble-10M supera al mismo decoder entrenado desde cero en las cuatro tareas, pero no se proporcionan nombres ni cifras de esos modelos base. Tampoco se dispone de datos de clasificadores de trafico clasicos (arboles de decision, redes convolucionales sobre paquetes) en la documentacion.

## Limitaciones y advertencias

- El corpus de preentrenamiento no se ha publicado, lo que impide auditar la composicion de los datos y reproducir el entrenamiento.
- La licencia no esta disponible: no se puede confirmar si el uso comercial esta permitido, por lo que debe consultarse con el autor antes de desplegarlo en produccion.
- El rendimiento cae notablemente en entornos no vistos: 26,40 % de macro-F1 en PARROT y 29,68 % en ITC, muy por debajo de los resultados en los conjuntos de evaluacion principales.
- Los flujos naturalmente cortos (uno o dos paquetes) degradan el rendimiento en USTC Malware (87,87 %) y CTU-13 (85,80 %).
- La ventana de clasificacion se limita a 512 bytes de como maximo cuatro paquetes, por lo que el modelo no ve el flujo completo.
- Los resultados de benchmarks estan declarados por el autor y no estan verificados (`verified: false`).
- La model card esta incompleta (el codigo de ejemplo aparece truncado) y no documenta sesgos conocidos ni tasas de alucinacion; al ser un modelo de clasificacion sobre bytes, el riesgo de alucinacion en el sentido habitual no aplica, pero si el de falsos positivos y negativos en la clasificacion.
- Las mediciones de latencia excluyen tokenizacion y transferencias, por lo que el coste real en produccion sera mayor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Kangshiqi/preamble
- Codigo de entrenamiento y evaluacion: https://github.com/TrafficClassification/preamble
