# gastonmorixe/Qwen4-35B-A3B-MTPLX-Optimized-Speed-FP16

## Resumen

Qwen4-35B-A3B-MTPLX-Optimized-Speed-FP16 es una cuantizacion mixta de 4 y 8 bits del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario gastonmorixe y empaquetada para el motor de inferencia MTPLX (Multi-Token Prediction) sobre Apple Silicon. El paquete esta disenado especificamente para Macs con chip M1 y M2, con los tensores de punto flotante convertidos de BF16 a FP16 para aprovechar el soporte nativo de FP16 en esas generaciones de GPU de Apple.

El modelo base es un Mixture of Experts (MoE) de Qwen con 35.000 millones de parametros totales y 3.000 millones activos por token, con capacidad multimodal image-text-to-text. Este paquete concreto anade una cabeza MTP (Multi-Token Prediction) de una capa y una tabla de n-gramas de 20B para decodificacion especulativa, lo que permite generar varios tokens por paso de verificacion. El resultado es un incremento medido del 45,5% en velocidad de generacion (MTP depth 3: 86,0 tok/s frente a 59,1 tok/s del paquete oficial) y del 20,1% en modo DFlash2 (95,0 tok/s frente a 79,1 tok/s), en un Mac Studio M1 Ultra de 64 GB.

Es relevante porque demuestra que es posible acelerar de forma sustancial la inferencia de un MoE de 35B en hardware de consumo de Apple sin degradar la calidad de prediccion (dNLL de -0,00629 nats/token, etiquetado como "OURS NOT WORSE" frente al paquete oficial). El paquete ocupa 38 GB en disco y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer multimodal (image-text-to-text) con cabeza MTP de 1 capa y torre de vision de 333 tensores |
| Parametros totales | 35B (segun nombre del modelo base) |
| Parametros activos | 3B (segun nombre del modelo base, A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4/g32 afina + Q8/g64, con cast de BF16 a FP16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria mtplx) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de tipo Mixture of Experts con 35B parametros totales y 3B activos, con soporte multimodal (image-text-to-text). Este paquete no reentrena el modelo: aplica una receta de cuantizacion mixta (Q4 con grupo de 32 y Q8 con grupo de 64) sobre el cuerpo del modelo, convierte los tensores flotantes de BF16 a FP16 y sustituye la cabeza MTP por una version del 7 de diciembre de 2026 (sha256 `4194f2e3...`) procedente de otra revision del modelo base (`e45bb952`). El cuerpo proviene de la revision `849378c8` del 4 de diciembre de 2026.

La innovacion tecnica principal es la decodificacion especulativa mediante Multi-Token Prediction (MTP) combinada con una tabla de n-gramas de 20B que se lee en streaming desde SSD. El motor MTPLX verifica varios tokens por paso (3,33 tokens por verificacion en modo MTP frente a 2,75 del paquete oficial; 32,8 ms por verificacion frente a 39,3 ms). El paquete tambien conserva la torre de vision completa (333 tensores) para mantener las capacidades multimodales. No se dispone de informacion sobre los datos de entrenamiento del modelo base, el numero de tokens vistos ni si se aplico RLHF o DPO.

## Capacidades

- Generacion de texto conversacional y multimodal (image-text-to-text).
- Razonamiento y generacion de codigo (heredados del modelo base Qwen4-35B-A3B).
- Capacidad de vision: el paquete conserva la torre de vision de 333 tensores, por lo que acepta imagenes como entrada junto a texto.
- Decodificacion especulativa con MTP: genera varios tokens por paso de verificacion, acelerando la inferencia.
- Soporte de tool calling segun la rama del motor MTPLX utilizada (`exp/qwen4-xml-strict-tools`, que implementa herramientas XML estrictas).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo de razonamiento extendido: no disponible en la informacion proporcionada.

## Casos de uso

- **Asistente local en Mac con vision**: un desarrollador puede ejecutar el modelo en un Mac Studio M1 Ultra de 64 GB para procesar capturas de pantalla, diagramas o documentos escaneados junto con preguntas en texto, aprovechando la torre de vision conservada y la ventana de contexto del modelo base.
- **Generacion de codigo asistida en local**: con tool calling XML estricto en la rama `exp/qwen4-xml-strict-tools`, el modelo puede integrarse en un flujo de edicion de codigo donde el agente invoca herramientas (leer ficheros, ejecutar tests) sin salir del Mac del desarrollador, manteniendo la privacidad del codigo.
- **Prototipado rapido de agentes multi-paso**: la decodificacion especulativa con MTP reduce la latencia por token a 86 tok/s en modo MTP depth 3, lo que hace viable iterar sobre bucles de razonamiento multi-paso en un portatil o sobremesa Apple sin GPU dedicada.
- **Procesamiento de documentos con imagen y texto**: para pipelines de extraccion de informacion de facturas, formularios o articulos con figuras, el modelo puede recibir la imagen y el texto asociado y devolver respuestas estructuradas, siempre que se disponga de memoria suficiente (38 GB de pesos).
- **Evaluacion comparativa de recetas de cuantizacion**: investigadores que estudian el impacto de Q4/g32 + Q8/g64 frente a otras recetas pueden usar este paquete como referencia reproducible, ya que el autor publica dNLL por grupo (codigo, prosa, chat) y deltas con intervalos de confianza del 95%.
- **Chat conversacional de baja latencia en Apple Silicon**: con 563 descargas y un perfil `sustained` en el motor MTPLX, el paquete esta pensado para sesiones de chat interactivas donde la latencia percibida importa, aunque no se han publicado datos de latencia por turno completo.

## Benchmarks y rendimiento

Datos publicados por el autor en Mac Studio M1 Ultra de 64 GB, perfil `sustained`, 15 de diciembre de 2026, motor MTPLX v3.1.0 stock (commit `e7d32597`), comparados con el paquete oficial `Youssofal/Qwen4-35B-A3B-MTPLX-Optimized-Speed-FP16`:

| Modo | Paquete oficial (tok/s) | Este paquete (tok/s) | Delta | IC 95% | K |
|---|---:|---:|---:|---|---:|
| MTP depth 3 | 59,1 | 86,0 | +45,5% | +34,5 a +57,4 | 2 (parcial) |
| DFlash2 | 79,1 | 95,0 | +20,1% | +17,2 a +23,1 | 2 (parcial) |

Metricas adicionales: 3,33 tokens por verificacion en MTP frente a 2,75 del paquete oficial; 32,8 ms por verificacion frente a 39,3 ms. El autor desglosa la ganancia en +23,5% por la cabeza MTP del 7 de diciembre y +17,8% por el formato de cuantizacion del cuerpo.

Calidad (NLL emparejado, 98 textos humanos fijos, 112 ventanas, 103.506 tokens puntuados, greedy): dNLL de este paquete menos el oficial = -0,00629 nats/token (IC 95% -0,01684 a +0,00331), etiquetado como "OURS NOT WORSE". Por grupo: codigo +0,00288 (IC +0,00073 a +0,00522, misma calidad); prosa +0,00499 (IC +0,00028 a +0,00950, misma calidad); chat -0,03584 (IC -0,08412 a +0,00164, no peor).

Advertencia del autor: la medicion de velocidad es PARCIAL (12 de 30 celdas, K=2, por debajo del umbral K=6 del autor), por lo que los porcentajes deben tratarse como cifras preliminares. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- **VRAM/memoria unificada**: el paquete ocupa 38 GB en disco y el autor indica un tamano de 36 GB para los pesos; se necesita un Mac con al menos 64 GB de memoria unificada para cargarlo con holgura (el benchmark se ejecuto en un M1 Ultra de 64 GB).
- **GPU recomendadas**: Apple Silicon M1 y M2 (el paquete esta optimizado para FP16 en esas generaciones). No esta pensado para GPU NVIDIA, aunque el modelo base podria ejecutarse con otras herramientas no incluidas en este paquete.
- **Cabe en GPU de consumo**: si, en Macs con 64 GB o mas de memoria unificada (M1 Ultra, M2 Ultra, M1 Max de 64 GB). No cabe en Macs de 16 o 32 GB.
- **Opciones de despliegue**: motor MTPLX (fork del autor `gastonmorixe/MTPLX`, rama `exp/qwen4-xml-strict-tools`, o upstream `youssofal/MTPLX` v3.0.1 o superior que carga el paquete de forma nativa). No se mencionan vLLM, llama.cpp, Ollama ni TGI para este paquete.
- **Latencia y throughput**: 86,0 tok/s en MTP depth 3 y 95,0 tok/s en DFlash2 sobre M1 Ultra de 64 GB; 32,8 ms por verificacion en MTP. No hay datos de latencia por turno completo ni de consumo energetico (el autor indica que los logs de potencia se tomaron pero no se analizaron).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-MTPLX-Optimized-Speed-FP16 (este) | 35B totales / 3B activos | no disponible | 86,0 tok/s MTP depth 3; dNLL -0,00629 vs oficial | Apache 2.0 | Hugging Face, 563 descargas |
| Youssofal/Qwen4-35B-A3B-MTPLX-Optimized-Speed-FP16 (oficial) | 35B totales / 3B activos | no disponible | 59,1 tok/s MTP depth 3; 79,1 tok/s DFlash2 | Apache 2.0 (base) | Hugging Face |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | no disponible en la informacion | Apache 2.0 | Hugging Face |

La comparativa se limita a las tres variantes del mismo modelo base; no se dispone de datos de benchmarks estandar (MMLU, HumanEval, GSM8K) para comparar con alternativas de otros fabricantes.

## Limitaciones y advertencias

- **Medicion de velocidad preliminar**: los datos de throughput son PARCIALES (12 de 30 celdas, K=2) y el propio autor advierte de que estan por debajo de su umbral de confianza (K=6). No deben presentarse como cifras definitivas.
- **Calidad medida solo por NLL**: el dNLL sobre texto fijo mide la capacidad de predecir texto real, no la calidad de las respuestas. El conjunto de evaluacion esta sesgado: el codigo es aproximadamente 93% NetBSD (mayormente C de un solo proyecto), los correos de NetBSD se filtran solo con un escaneo de marcadores de IA y las respuestas de chat son correos de mantenedores, no turnos de asistente.
- **Riesgo de alucinacion**: no se han publicado evaluaciones de alucinacion ni de fidelidad factual para este paquete; al ser una cuantizacion de 4/8 bits, puede introducir degradaciones adicionales frente al modelo base en tareas de razonamiento largo.
- **Restriccion de hardware**: el paquete esta pensado exclusivamente para Apple Silicon M1/M2 con FP16 y motor MTPLX; no es portable a CUDA sin reconversion.
- **Dependencia de un fork**: la rama recomendada (`exp/qwen4-xml-strict-tools`) es un fork personal del autor con un PR abierto (youssofal/MTPLX#788); el soporte a largo plazo depende de que se integre en upstream.
- **Idiomas y contexto**: no se dispone de informacion sobre idiomas soportados ni longitud de contexto; no debe asumirse soporte multilingue ni ventanas largas sin verificar contra el modelo base.
- **Licencia**: Apache 2.0 en el modelo base y en MTPLX (con fichero `NOTICE` de atribucion); el uso comercial esta permitido siempre que se mantenga la atribucion a Qwen y a Youssof Altoukhi.
- **Reproducibilidad**: el autor advierte de que las cifras de comparacion entre motores no son comparables con las de este paquete (ejes independientes: eleccion de motor y eleccion de paquete).

## Enlaces

- Hugging Face: https://huggingface.co/gastonmorixe/Qwen4-35B-A3B-MTPLX-Optimized-Speed-FP16
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Paquete oficial de comparacion: https://huggingface.co/Youssofal/Qwen4-35B-A3B-MTPLX-Optimized-Speed-FP16
- Motor MTPLX upstream: https://github.com/youssofal/mtplx
- Fork del motor: https://github.com/gastonmorixe/MTPLX (rama `exp/qwen4-xml-strict-tools`)
- Pull request upstream: https://github.com/youssofal/MTPLX/pull/788
