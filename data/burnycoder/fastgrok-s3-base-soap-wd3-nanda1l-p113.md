# BurnyCoder/fastgrok-s3-base-soap-wd3-nanda1l-p113

## Resumen

`fastgrok-s3-base-soap-wd3-nanda1l-p113` es un checkpoint de investigación de un transformer de juguete (toy transformer) entrenado para resolver sumas modulares (aritmética módulo 113) sobre una fracción reducida del espacio de pares (30 % de los pares de entrenamiento). Lo publica el autor Libor "Burny" Burian (Hypercurious Lab) dentro del proyecto *Faster Grokking of Modular Addition in Toy Transformers*, cuyo objetivo es acelerar el fenómeno de grokking (la generalización abrupta que aparece mucho después de que la pérdida de entrenamiento se haya estancado) mediante optimizadores y funciones de pérdida alternativos.

El modelo tiene una arquitectura mínima de una sola capa, `d_model=128` y 4 cabezas de atención, con 226.048 parámetros en total, y se entrenó con SOAP (lr=3e-3, weight decay=3.0, aux_wd=3.0) y una pérdida `log1p_ce`. Alcanza el 100,00 % de precisión en entrenamiento y el 99,98 % en test, con un tiempo de reloj hasta el 99 % sostenido de 65,88 s (56,300 ms/paso).

Su relevancia es exclusivamente científica: no es un modelo de propósito general ni un LLM utilizable, sino un artefacto reproducible para interpretabilidad mecanicista. Permite estudiar el circuito interno que implementa la suma modular (análisis de Fourier de los embeddings, formación de un algoritmo de suma con trigonometría) y comparar cómo distintos regímenes de optimización afectan a la velocidad de grokking.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de 1 capa (`nanda_1l`), `d_model=128`, 4 cabezas de atención |
| Parametros totales | 226.048 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (tarea de entrada fija de suma modular) |
| Tipos de cuantizacion | no disponible (checkpoint PyTorch de precisión completa de entrenamiento) |
| Idiomas soportados | no disponible (solo símbolos numéricos del dominio aritmético) |
| Licencia | MIT |
| Formato de pesos | no disponible explícitamente; el proyecto se distribuye como código PyTorch (`pytorch` en los tags) |

## Arquitectura y entrenamiento

Arquitectura de transformer de una sola capa con dimensión de modelo 128 y 4 cabezas, 226.048 parámetros en total. La tarea es `mod_add_nanda` con módulo 113 y `train_fraction=0.3`, es decir, el modelo ve solo el 30 % de los pares posibles y debe generalizar al 70 % restante. El batch size se registra como `None`, lo que sugiere entrenamiento de época completa o un valor no especificado en la configuración exportada.

El método de entrenamiento combina el optimizador SOAP con `lr=3e-3`, `wd=3.0` y `aux_wd=3.0`, más una pérdida `log1p-CE` (con función log1p sobre la entropía cruzada). La nota de procedencia lo describe como la celda de rejilla "Goldilocks-matched WD=3.0 SOAP fair grid cell" dentro de la revisión #4 M2 del proyecto. Semilla 101. El checkpoint se identifica como `S3-00_base_soap_lr3e-3_wd3.0_s101`, etapa `stage3`, track `1A`. No se documentan en la información disponible el número de tokens procesados, la composición del dataset (más allá de los pares de suma módulo 113) ni el uso de RLHF o DPO, técnicas que no tienen sentido en este dominio.

Los números clave de convergencia: `T_train99=70` pasos hasta el 99 % de precisión de entrenamiento, `T_first95=1140` y `T_first99=1200` pasos hasta el primer 95 % y 99 % de precisión de test, y `T_sustained95=1140` / `T_sustained99=1200` para precisión sostenida. El tiempo de reloj hasta el 99 % sostenido es de 65,88 s a 56,300 ms por paso. El registro de colapsos posteriores al cruce de la precisión es 0, con un mínimo de precisión de test del 99,14 % tras el cruce, lo que indica que no se produce olvido catastrófico tras el grokking en esta configuración.

## Capacidades

- Suma modular módulo 113 sobre pares `(a, b)` con `a, b ∈ [0, 112]`, prediciendo el resultado `(a + b) mod 113`.
- Generalización a pares no vistos en entrenamiento (70 % del espacio de pares): precisión final de test del 99,98 %.
- Confianza calibrada en el dominio: las probabilidades top-1 de los ejemplos held-out van de 0,9977 a 1,0000.
- No tiene capacidades de generación de texto libre, razonamiento general, código, matemáticas no modulares, visión, audio, tool calling ni comportamiento de agente.
- No dispone de modo de pensamiento (thinking) ni de etiquetas think.
- No es multilingüe: opera sobre un espacio de símbolos numéricos ligado a la tarea de suma modular.

## Casos de uso

- **Investigación sobre grokking**: reproducir el experimento S3-00 y analizar la curva de precisión frente a pasos de entrenamiento para validar que SOAP con weight decay 3.0 acelera la transición de generalización. El checkpoint permite inspeccionar el punto exacto de cruce en `T_first95=1140`.
- **Interpretabilidad mecanicista**: extraer los pesos de la capa de atención y del MLP y proyectar los embeddings en la base de Fourier del módulo 113 para localizar los círculos trigonométricos que implementan la suma modular, comparándolos con los hallazgos de Nanda et al.
- **Benchmarking de optimizadores**: usar las métricas `T_sustained95` y `T_sustained99` como referencia fija para comparar SOAP frente a AdamW u otros optimizadores bajo condiciones controladas (mismo módulo, misma fracción de entrenamiento, misma semilla).
- **Estudio de estabilidad tras el cruce**: el registro de 0 colapsos posteriores al cruce con mínimo del 99,14 % lo convierte en una línea base para probar si otras configuraciones de regularización pierden precisión después de grokking.
- **Validación educativa de pérdidas alternativas**: comparar `log1p_ce` frente a entropía cruzada estándar en una tarea pequeña y determinista, con entrenamiento de ~66 s en hardware de consumo, ideal para prácticas de laboratorio.
- **Análisis de calibración en dominios discretos**: con probabilidades top-1 de 0,9977 a 1,0000, sirve para estudiar la calibración de modelos pequeños cuando la tarea es cerrada y determinista.
- **Reproducibilidad y verificación de código**: el repositorio de código asociado contiene la configuración completa, de modo que el checkpoint funciona como referencia de "verdad" para comprobar que una reimplementación del pipeline SOAP + log1p-CE alcanza los mismos `T_sustained99`.

## Benchmarks y rendimiento

Los únicos datos publicados corresponden a la propia tarea de suma modular módulo 113. No hay comparativas con modelos similares en la información disponible.

| Metrica | Valor |
|---|---|
| Precision de entrenamiento final | 100,00 % |
| Precision de test final | 99,98 % |
| `T_train99` (pasos) | 70 |
| `T_first95` (pasos) | 1.140 |
| `T_first99` (pasos) | 1.200 |
| `T_sustained95` (pasos) | 1.140 |
| `T_sustained99` (pasos) | 1.200 |
| Tiempo de reloj hasta 95 % sostenido | 62,79 s |
| Tiempo de reloj hasta 99 % sostenido | 65,88 s |
| Tiempo por paso | 56,300 ms |
| Colapsos posteriores al cruce (<95 %) | 0 |
| Precision de test minima tras el cruce | 99,14 % |

Ejemplos held-out verificados (predicción frente a verdad):

| Entrada | Prediccion | Verdad | Probabilidad top-1 |
|---|---|---|---|
| 41 + 81 (mod 113) | 9 | 9 | 1,0000 |
| 16 + 33 (mod 113) | 49 | 49 | 0,9994 |
| 94 + 13 (mod 113) | 107 | 107 | 0,9995 |
| 39 + 21 (mod 113) | 60 | 60 | 0,9977 |
| 45 + 18 (mod 113) | 63 | 63 | 1,0000 |
| 29 + 41 (mod 113) | 70 | 70 | 0,9985 |
| 37 + 53 (mod 113) | 90 | 90 | 1,0000 |
| 109 + 26 (mod 113) | 22 | 22 | 1,0000 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita, pero con 226.048 parámetros en float32 el checkpoint ocupa del orden de 0,9 MB, por lo que cabe en cualquier GPU, CPU o incluso memoria de proceso.
- GPU recomendadas: no se especifican en la información proporcionada. El tiempo de entrenamiento registrado (56,300 ms por paso, ~66 s hasta el 99 % sostenido) indica que la ejecución es viable en hardware de consumo, aunque el fabricante y modelo de GPU no se documentan.
- Compatibilidad con GPU de consumo: sí, previsiblemente en cualquier tarjeta actual e incluso en CPU, dado el tamaño del modelo.
- Opciones de despliegue: no se documentan servidores de inferencia como vLLM, TGI, llama.cpp u Ollama (no aplican a un transformer de juguete con vocabulario numérico). El despliegue es directamente mediante PyTorch, cargando el checkpoint con el código del repositorio.
- Latencia y throughput: se conoce el coste de entrenamiento (56,300 ms por paso); la latencia de inferencia no está documentada.

## Comparativa con modelos similares

No hay datos comparativos en la información disponible frente a otros checkpoints del mismo proyecto ni frente a los modelos de referencia de la literatura de grokking (por ejemplo, las configuraciones de Nanda et al. con módulo 113 y fracción de entrenamiento 0,3). Lo que sí se puede situar es su posición dentro del propio sweep de hypercurious:

| Modelo | Parametros | Contexto | Precisión de test | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| fastgrok-s3-base-soap-wd3-nanda1l-p113 | 226.048 | no disponible | 99,98 % | MIT | Hugging Face |
| Otras celdas del sweep SOAP/AdamW del proyecto | no disponible | no disponible | no disponible | MIT (proyecto) | Repositorio de código |
| Configuraciones de grokking de la literatura | no disponible en la información dada | no disponible | no disponible | distintas | publicaciones académicas |

## Limitaciones y advertencias

- Dominio extremadamente restringido: solo resuelve `(a + b) mod 113`. No puede usarse para ninguna tarea fuera de esa aritmética.
- Los fallos pueden aparecer en pares concretos del 0,02 % restante (precisión de test 99,98 %, no 100 %); al ser solo 113 resultados posibles, cualquier aplicación seria requeriría verificación externa.
- No hay idiomas, formato de chat ni tokenizador de texto general: los "idiomas soportados" no aplican y no está documentado el esquema de tokens del prompt de entrada.
- Las etiquetas de la model card mencionan `mechanistic-interpretability` y `toy-transformer`; no debe interpretarse como un modelo de producción ni como base para fine-tuning.
- Riesgo de alucinación: irrelevante en el sentido habitual (no genera texto libre), pero el modelo puede emitir un resultado incorrecto con alta confianza si se le presenta un par fuera de la distribución o un módulo distinto de 113.
- Restricciones de licencia: MIT, sin restricciones conocidas para uso comercial o académico, pero el uso comercial no tendría sentido práctico por el dominio.
- Caveat de reproducibilidad: la nota de procedencia indica que este checkpoint es la "celda de rejilla justa" de la revisión #4 M2; los resultados pueden depender de la semilla 101 y de la configuración exacta del código del repositorio, no de un paquete distribuido.
- El repositorio en Hugging Face tiene 0 GB de tamaño declarado y 0 descargas, lo que sugiere que el almacenamiento de los pesos podría depender del repositorio de código en lugar de los archivos del propio repo.

## Enlaces

- Hugging Face: https://huggingface.co/BurnyCoder/fastgrok-s3-base-soap-wd3-nanda1l-p113
- Repositorio de código: https://github.com/BurnyCoder/faster-grokking-of-modular-addition-in-toy-transformer
- No se han encontrado otros enlaces (papers, blogs, demos) en la información disponible.
