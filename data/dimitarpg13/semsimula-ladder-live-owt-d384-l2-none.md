# dimitarpg13/semsimula-ladder-live-owt-d384-l2-none

## Resumen

`semsimula-ladder-live-owt-d384-l2-none` es un modelo de lenguaje experimental de 76,8 millones de parametros desarrollado por el usuario de Hugging Face `dimitarpg13` dentro del programa de investigacion SemSimula. No es un transformer: se trata de un modelo de lenguaje conservativo basado en un potencial escalar y en mecanica lagrangiana (etiquetado como Fock-PARFLM), con una formulacion fisica de espacio de Fock, registros virtuales, canal inverso y un potencial gaussiano anisotropo integrado mediante el esquema BAOAB. La variante `l2-none` corresponde a una profundidad L=2 sin campo de intercambio, entrenada sobre OpenWebText en ingles.

Su relevancia es fundamentalmente metodologica: forma parte de un estudio escalonado ("ladder study") pre-registrado que compara ablaciones de mecanismo con presupuesto de tokens estrictamente igualado (532,48 millones de tokens para todos los brazos). Esta es la generacion 3 ("Gen 3"), en la que todos los caminos de gradiente aplicables estan activos: a diferencia de su gemelo de Gen 2, el gradiente de la perdida llega a tokens anteriores a traves de Vφ y de ξ. El resultado publicado es una perplejidad de validacion de 53,12 en el bloque 512.

El modelo es de investigacion, sin atencion clásica y con licencia CC-BY-4.0. Su interes para desarrolladores e investigadores reside en ofrecer un punto de comparacion reproducible frente a GPT-2 con presupuesto de datos identico, no en su uso como modelo de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Fock-PARFLM: modelo de lenguaje conservativo (energy-based, potencial escalar lagrangiano), no transformer, sin bloque de atencion; integracion con esquema cFC/BAOAB, metrica de Jacobi (geometria riemanniana) |
| Parametros totales | 76,8 M |
| Parametros activos | no disponible (no es un MoE en el sentido convencional; el termino "Fock-space" no implica mezcla de expertos dispersa) |
| Longitud de contexto | no disponible explicitamente; las evaluaciones se realizan en bloques de 512 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en PyTorch; no se documentan versiones GGUF ni cuantizaciones) |
| Idiomas soportados | ingles (`en`) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | PyTorch (`library_name: pytorch`); tamano del repositorio 0,6 GB |
| Profundidad | L=2 |
| Variante de mecanismo | `none` (sin campo de intercambio, sin potencial de atencion) |
| Presupuesto de entrenamiento | 532.480.000 tokens (32.500 pasos x 32 x 512) |

## Arquitectura y entrenamiento

El modelo sustituye el bloque de atencion por una formulacion fisica: cada token evoluciona bajo una fuerza que es el gradiente de un potencial escalar Vθ(ξ, h) + Vφ en sus propias coordenadas, con el contexto fijado, mas la fuerza registro-a-token del canal inverso. La dinamica se integra con el esquema BAOAB sobre una metrica de Jacobi, dentro de un formalismo de espacio de Fock con registros virtuales. La arquitectura se describe como "conservative language model" y "physics-informed", sin atencion.

En esta generacion 3 el cambio respecto al gemelo de Gen 2 reside exclusivamente en la pasada hacia atras: los interruptores `vphi_grad_path='live'` y `xi_grad_path='live'` del fichero `model_parf_multixi.py` hacen que las fuentes de Vφ y los canales de contexto ξ sean tensores vivos, de modo que el gradiente alcanza tokens anteriores. El autor verifico que la pasada hacia delante es bit-identica (max |Δlogit| = 0) y que el gradiente desde un paso de capa hacia tokens anteriores pasa de exactamente 0 a distinto de cero. El recuento de parametros es identico al del gemelo de Gen 2.

El entrenamiento se realizo sobre OpenWebText (`Skylion007/openwebtext`) en una unica sesion de Colab, con 32.500 pasos, tamano de lote 32 y secuencia de 512, a 1,64 s/paso. El autor reporta 0 eventos de watchdog, 0 picos de perdida y una tasa de activacion de recorte de gradiente del 0,2 % (1 de 650 pasos registrados, norma maxima 1,01). El estudio estaba pre-registrado con un punto objetivo de 53 y una banda de 50-57. No se menciona RLHF, DPO ni ajuste por instrucciones.

## Capacidades

- Generacion de texto autoregresiva en ingles, en el pipeline `text-generation`.
- Modelado de lenguaje y estimacion de perplejidad sobre corpus en ingles.
- Razonamiento y codigo: no se documentan capacidades especificas ni evaluaciones al respecto, por lo que no se puede afirmar que las tenga.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Multilingue: solo ingles.
- Capacidades especiales: no hay modo de razonamiento (*thinking*), vision ni audio. La unica peculiaridad tecnica es la formulacion fisica del modelo (potencial escalar, canales de contexto ξ, registros virtuales, canal inverso) y su utilidad como sujeto de ablaciones de mecanismo.

## Casos de uso

- Investigacion en arquitecturas no-transformer: el modelo sirve como brazo controlado en un estudio escalonado pre-registrado para medir el efecto de la profundidad (L=2 frente a L=4) con presupuesto de tokens identico (532,48 M en todos los brazos).
- Ablacion de mecanismos: al compartir tokenizador, corpus, lotes de validacion y presupuesto con los demas brazos (conservative-only, attention_potential, routing endurecido, GPT-2 emparejado), permite aislar la contribucion del canal de registro y del campo de intercambio.
- Verificacion de convenciones de gradiente: comparar esta Gen 3 con su gemelo Gen 2 (66,98 de perplejidad) cuantifica el efecto de mantener vivas las fuentes de Vφ y ξ (53,12, un 20,7 % mejor) sin cambiar la pasada hacia delante.
- Reproduccion de lineas base energéticas: sirve para validar implementaciones de modelos de lenguaje conservativos con potenciales gaussianos anisotropos y un integrador BAOAB especifico.
- Estudio de escalado de profundidad: el autor reporta que L=4 alcanza 50,10 con un coste de 1,9 veces por paso (3,12 s/paso frente a 1,64 s/paso), lo que permite analizar el compromiso entre calidad y coste computacional.
- Docencia y formacion: como ejemplo trabajado de dinamica hamiltoniana/lagrangiana aplicada a modelado de lenguaje, con codigo PyTorch abierto y documentacion de pre-registro.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados) en la model card. La perplejidad "settled" es la media de las ultimas tres evaluaciones de 500 pasos en el bloque 512 (53,01; 53,29; 53,07); mejor valor 51,27 en el paso 31.000 y final 53,07.

| Modelo | Perplejidad (OpenWebText, bloque 512) | Relacion con este modelo | Parametros |
|---|---:|---:|---:|
| **Este modelo** (Gen 3, L=2, live gradients, sin intercambio) | **53,12** | — | 76,8 M |
| Gen 3, L=4, sin intercambio, live gradients | 50,10 | +6,0 % mejor | 76,8 M |
| Gen 3, L=2, attention_potential, live | 54,21 | -2,0 % | 77,4 M |
| Gen 3, L=2, attention_potential con routing endurecido, live | 52,90 | +0,4 % mejor | 77,4 M |
| Gen 3, L=2, conservative-only, live | 57,76 | -8,0 % | 76,6 M |
| Gen 2, L=2, attention_potential, campo de intercambio live | 61,11 | -13,1 % | 77,4 M |
| Gen 2, L=2, attention | 63,51 | -16,4 % | 77,4 M |
| Gen 2, L=2, sin intercambio (gemelo con fuentes desacopladas) | 66,98 | -20,7 % | 76,8 M |
| GPT-2 emparejado (L=8) | 49,81 | +6,6 % mejor | 33,7 M |

En terminos de la comparacion principal, este modelo queda un 6,6 % por encima de la perplejidad del GPT-2 emparejado (ratio 1,066x). El autor indica que el bucle medio ω·dt fue de 3,40 (criterio pre-registrado [3,3; 4,2]), que Vφ resulto inerte con |share| < 0,05 (valor -0,0002) y que los 7 auditorias del monitor de fugas SCAF fueron limpias. No se publican resultados de MMLU, HumanEval, GSM8K ni similares.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Con 76,8 M de parametros y pesos en punto flotante de 32 bits, el peso del modelo ocuparia aproximadamente 0,3 GB; el repositorio completo mide 0,6 GB, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: el autor entrenó en una unica sesion de Colab (GPU consumer de perfil T4, aunque no se explicita el modelo). No hay datos de rendimiento en A100, H100 ni RTX 4090.
- GPU consumer: si, cabe en practicamente cualquier GPU consumer con al menos unos pocos GB de VRAM.
- Opciones de despliegue: el modelo se publica como PyTorch (`library_name: pytorch`) y depende de codigo propio (`model_parf_multixi.py` y el resto del paquete de investigacion). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, y al no haber pesos GGUF ni compatibilidad con transformers convencional, estas opciones no son directamente aplicables.
- Latencia y throughput: no hay datos de inferencia. Como referencia de entrenamiento, el autor registra 1,64 s/paso para este brazo y 3,12 s/paso para L=4.

## Comparativa con modelos similares

| Modelo | Parametros | Profundidad | Perplejidad (OpenWebText, bloque 512) | Presupuesto de tokens | Licencia | Estado |
|---|---:|---:|---:|---|---|---|
| Este modelo (Gen 3, L=2, sin intercambio) | 76,8 M | 2 | 53,12 | 532,48 M | CC-BY-4.0 | Publicado |
| Gen 3, L=4, sin intercambio | 76,8 M | 4 | 50,10 | 532,48 M | CC-BY-4.0 | Publicado |
| Gen 3, L=2, conservative-only | 76,6 M | 2 | 57,76 | 532,48 M | no disponible | Publicado |
| GPT-2 emparejado | 33,7 M | 8 | 49,81 | 532,48 M | no disponible | Referencia del estudio |

Los tres primeros son variantes del mismo programa experimental con identico tokenizador, corpus y presupuesto; la comparativa con el GPT-2 emparejado procede de la tabla del autor y no hay enlace directo a ese modelo en la informacion disponible.

## Limitaciones y advertencias

- Modelo de investigacion: no esta destinado a produccion, aplicaciones de usuario ni uso general; la propia model card lo etiqueta como `research`.
- Unicamente ingles; no hay soporte multilingue.
- No se documentan capacidades de instrucciones, tool calling, agentes ni razonamiento multi-paso, por lo que no debe usarse en esos escenarios sin validacion adicional.
- Riesgo de alucinacion: como cualquier modelo de lenguaje autoregresivo de este tamano, es esperable, aunque no hay evaluaciones publicadas en la informacion disponible.
- Sesgos: OpenWebText procede de enlaces de Reddit, con los sesgos demograficos y tematicos conocidos de esa fuente; no se aportan analisis de sesgo.
- Rendimiento: la perplejidad de validacion (53,12) es un 6,6 % peor que la de un GPT-2 emparejado y las metricas declaradas no estan verificadas (`verified: false`).
- Dependencia de codigo propio: no se publican pesos GGUF ni integracion estandar en transformers; la reproduccion exige el codigo de la familia PARFLM.
- Estado del mecanismo: el propio autor indica que Vφ resulto inerte (|share| < 0,05), por lo que su contribucion al modelo es practicamente nula en esta configuracion.
- Licencia CC-BY-4.0: permite uso comercial con atribucion, pero el autor no ofrece garantias ni soporte, y el modelo no ha sido evaluado fuera del protocolo de investigacion.
- No hay datos de latencia ni throughput de inferencia publicados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none
- Gemelo Gen 2 (sin intercambio, fuentes desacopladas): https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-none
- Gen 3 recuperado, L=4, sin intercambio: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l4-none
- Gen 3, L=2, attention_potential: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-attention-potential
- Gen 3, L=2, attention_potential con routing endurecido: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-attention-potential-rfqk
- Gen 3, L=2, conservative-only: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc
- Gen 2, L=2, attention_potential con intercambio live: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-attention-potential-rglive
- Gen 2, L=2, atencion: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-attention
- GPT-2 emparejado (L=8): https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-gpt2-matched
- Coleccion Gen 3 (cFC, BAOAB, live gradients): https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-cfc-baoab-live-gradients-6abf371ea3c83f127057020c
- Dataset OpenWebText: https://huggingface.co/datasets/Skylion007/openwebtext
