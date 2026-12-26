# fengye404/FlashCUA-Qwen3.5-2B-GGUF

## Resumen
FlashCUA-Qwen3.5-2B-GGUF es la version cuantizada en formato GGUF de FlashCUA-Qwen3.5-2B, un modelo vision-language compacto especializado en computer use (operacion de interfaces graficas) desarrollado por el usuario fengye404. Parte del modelo base Qwen/Qwen3.5-2B y se ha sometido a post-entrenamiento sobre el dataset propio fengye404/FlashCUA-GUI-RIL-Dataset para emitir comandos de accion en un lenguaje de instrucciones reducido (RIL) sin cadena de pensamiento: `«click!X,Y»`, `«type!"..."»`, `«noop!»` y `«done!"..."»`.

El modelo resuelve un problema concreto: la ejecucion de acciones sobre GUIs locales (macOS, Windows y Linux) con latencia de milisegundos, a partir de capturas de pantalla de 1280x736 y coordenadas normalizadas en el rango 0..999. Su relevancia radica en que un modelo de unos 1.880 millones de parametros ofrece grounding de elementos de interfaz y planificacion multi-paso sin depender de servicios en la nube, con cuantizaciones de 1,29 GB (Q4_K_M) que caben en equipos de consumo.

La ficha se centra en la variante GGUF, publicada junto a un proyector de vision mmproj en F16. La licencia es Apache 2.0 y los idiomas declarados son chino e ingles.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language transformer (base Qwen/Qwen3.5-2B, backbone de lenguaje + torre de vision con proyector mmproj); detalles internos de capas no disponibles |
| Parametros totales | 1.881.825.088 (pesos completos segun metadatos del Hub); el total incluye el proyector de vision |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la model card; el ejemplo de inferencia usa `-c 4096` |
| Tipos de cuantizacion | F16, Q8_0, Q5_K_M, Q4_K_M; el proyector mmproj se distribuye solo en F16 |
| Idiomas soportados | Zh (chino), en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp / LM Studio) + mmproj-F16.gguf; BF16 en el repositorio universal y MLX 4-bit en el repositorio MLX |

Pesos publicados en el repositorio GGUF:

| Fichero | Tamano | Uso |
|---|---|---|
| FlashCUA-Qwen3.5-2B-Q4_K_M.gguf | 1,29 GB | Cuantizacion por defecto: menor RAM y mayor velocidad |
| FlashCUA-Qwen3.5-2B-Q5_K_M.gguf | 1,42 GB | 5 bits, margen extra en etiquetas densas de interfaz |
| FlashCUA-Qwen3.5-2B-Q8_0.gguf | 2,01 GB | Cuantizacion de 8 bits casi sin perdida |
| FlashCUA-Qwen3.5-2B-F16.gguf | 3,78 GB | Referencia completa en 16 bits del backbone de lenguaje |
| mmproj-FlashCUA-Qwen3.5-2B-F16.gguf | 0,67 GB | Proyector de torre de vision obligatorio, sin cuantizar |

## Arquitectura y entrenamiento
El modelo hereda la arquitectura multimodal de Qwen3.5-2B: un backbone de lenguaje de aproximadamente 1.880 millones de parametros combinado con una torre de vision acoplada mediante un proyector (mmproj). Sobre esa base se aplica post-entrenamiento en dos fases: Stage 1 con SFT sobre 10.360 transiciones auditadas visualmente a resolucion 1280x736, y Stage 2 con RL en linea DR-GRPO sobre 5.160 prompts verificables. El conjunto total abarca 9.479 capturas de pantalla unicas, con coordenadas unificadas en el rango 0..999 y sin solapamiento lexical ni de diseno declarado con el holdout ni con 12306.cn.

La innovacion principal es el Reduced Instruction Language (RIL) con razonamiento cero: el modelo no genera cadena de pensamiento y responde con un unico comando atomico, lo que reduce la longitud de salida a unos pocos tokens y habilita latencias por paso de milisegundos. El proyector de vision se mantiene en F16 para no degradar bordes finos ni texto de 11 px en las capturas. Todos los prompts de post-entrenamiento y evaluacion unifican las coordenadas de pantalla en el rango 0..999. No se detalla en la informacion disponible el numero de tokens de entrenamiento del modelo base ni el uso de RLHF o DPO adicionales.

## Capacidades
- Generacion de comandos GUI en RIL: `«click!X,Y»`, `«type!"..."»`, `«noop!»` y `«done!"..."»` con coordenadas normalizadas 0..999.
- Grounding de elementos de interfaz a partir de vision pura sobre capturas de 1280x736.
- Ejecucion de flujos de trabajo GUI multi-paso en bucle cerrado (5-8 pasos) con autocorreccion visual en la variante 4B; la variante 2B reporta 4/8 episodios completados con un 79,6 % de progreso por hitos.
- Soporte de los tres sistemas operativos de escritorio: macOS, Windows y Linux.
- Modo de razonamiento cero (zero-CoT): una accion atomica por turno sin texto explicativo.
- Capacidad de reflex clicking continuo (10 objetivos consecutivos en 2,31 s en la variante 2B sobre Apple M5 Max).
- Conversacional, con pipeline image-text-to-text; compatibilidad con la API de llama-server mediante endpoints compatibles.
- Tool calling / function calling explicito: no disponible en la model card.
- Capacidades de audio: no disponibles.
- Capacidades generales de codigo, matematicas o razonamiento abierto: no evaluadas en la informacion disponible.

## Casos de uso
- Automatizacion de escritorio local: un demonio (flashcua serve) envia capturas de pantalla al modelo y ejecuta el comando RIL devuelto. La latencia de ~219 ms por paso en la variante 2B permite ciclos de reflex rapido sin salir del equipo.
- RPA de aplicaciones heredadas sin API: al operar por vision sobre coordenadas normalizadas, el modelo puede rellenar formularios y pulsar botones en aplicaciones de escritorio de Windows, macOS o Linux que no exponen interfaces programaticas.
- Agentes GUI para pruebas de regresion: integrar el modelo en un pipeline de CI/CD que lanza la aplicacion en una maquina virtual y verifica flujos de usuario de 5-8 pasos mediante el comando `«done!"..."»` como senal de finalizacion.
- Asistentes de accesibilidad: traducir instrucciones en lenguaje natural (por ejemplo, "pulsa el boton verde de exportar abajo a la derecha") a clics precisos sobre la pantalla, con errores medianos de 2,2 px en el grounding de botones de la variante 2B.
- Automatizacion de tareas repetitivas de back-office en maquinas sin GPU dedicada: la cuantizacion Q4_K_M de 1,29 GB cabe en portatiles y permite despliegue en CPU con llama.cpp.
- Prototipado de agentes de computer use en investigacion: el modelo sirve como politica de bajo coste para estudiar el bucle percepcion-accion y la autocorreccion visual antes de escalar a modelos de mayor tamano.
- Ejecucion de flujos web y de escritorio en entornos aislados (sandbox o VM) donde no se permite enviar capturas de pantalla a APIs externas.

## Benchmarks y rendimiento
Los datos publicados corresponden a evaluacion con vision pura a 1280x736, cuantizacion de 4 bits, sobre Apple M5 Max. La fila de FlashCUA-2B es la relevante para esta ficha; las demas se incluyen como comparacion de la matriz del autor.

| Modelo | Memoria activa | Mediana por paso | Grounding UI (24) | Flujos de 5-8 pasos (8) | 10 objetivos (aim) | 12306.cn en vivo (zero-shot) |
|---|---:|---:|---:|---:|---:|---:|
| Qwen4-35B-A3B (sin post-entrenar) | 34,71 GB | 690 ms | — | — | 5,43 s (10/10) | 7/7 (13,0 s) |
| Qwen3.5-4B (sin post-entrenar) | 3,03 GB | 388 ms | 14/24 (58,3 %) | 6/8 | 4,17 s (10/10) | 0/7 |
| FlashCUA-0.8B (post-entrenado) | 0,99 GB | 112 ms | 22/24 (91,7 %) | 0/8 | 1,31 s (10/10) | 0/7 |
| FlashCUA-2B (post-entrenado) | 2,45 GB | 219 ms | 23/24 (95,8 %) | 4/8 | 2,31 s (10/10) | 3/7 |
| FlashCUA-4B (post-entrenado) | 3,03 GB | 319 ms | 24/24 (100 %) | 8/8 (100 %) | 3,35 s (10/10) | 3/7 (autocorreccion visual) |

Metricas concretas de la variante 2B: error mediano de 2,2 px en grounding de botones sobre 24 objetivos, 79,6 % de progreso por hitos en 8 episodios multi-paso y 3 de 7 hitos en una consulta zero-shot de 12 pasos sobre kyfw.12306.cn. No se han publicado resultados de MMLU, HumanEval ni GSM8K en la informacion disponible.

## Requisitos de hardware
- VRAM/RAM estimada para inferencia (pesos de lenguaje + mmproj F16 de 0,67 GB): aproximadamente 2,0 GB con Q4_K_M, 2,1 GB con Q5_K_M, 2,7 GB con Q8_0 y 4,5 GB con F16, mas el overhead de la ventana de contexto y de activaciones.
- Memoria activa medida por el autor en la variante 2B a 4 bits: 2,45 GB, con una mediana de 219 ms por paso en Apple M5 Max.
- GPU recomendadas: el autor mide en Apple Silicon (M5 Max). No se indican datos de A100, H100 ni RTX 4090 en la informacion disponible; por tamano de pesos, cualquier GPU con 4 GB o mas de VRAM puede ejecutar Q4_K_M, y 6 GB resultan holgados para Q8_0.
- Cabe en GPU de consumo: si, con Q4_K_M desde tarjetas de 4 GB (GTX 1650, RTX 3050) y con Q8_0 desde 6-8 GB (RTX 3060, RTX 4060). Con F16 conviene 8 GB o mas.
- Opciones de despliegue: llama.cpp (`llama-mtmd-cli` para multimodal directo y `llama-server` como demonio), LM Studio, el demonio `flashcua` (instalable con `pip install git+https://github.com/fengye404/flashcua-mlx.git`) y las versiones MLX 4-bit para Apple Silicon. vLLM y TGI no se mencionan en la model card.
- Latencia y throughput: ~150-350 ms por paso para el reflex atomico segun el autor; mediana de 219 ms por paso en M5 Max con 4 bits.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Grounding UI (24) | Flujos 5-8 pasos | Memoria activa | Licencia |
|---|---|---:|---:|---:|---:|---|
| FlashCUA-Qwen3.5-2B (esta ficha) | 1,88 B | no disponible | 23/24 (95,8 %) | 4/8 | 2,45 GB (4 bits) | Apache 2.0 |
| FlashCUA-Qwen3.5-0.8B | ~0,8 B | no disponible | 22/24 (91,7 %) | 0/8 | 0,99 GB (4 bits) | Apache 2.0 |
| FlashCUA-Qwen3.5-4B | ~4 B | no disponible | 24/24 (100 %) | 8/8 | 3,03 GB (4 bits) | Apache 2.0 |
| Qwen3.5-4B (base, sin post-entrenar) | ~4 B | no disponible | 14/24 (58,3 %) | 6/8 | 3,03 GB (4 bits) | no disponible en esta ficha |
| Qwen4-35B-A3B (sin post-entrenar) | 35 B (MoE) | no disponible | — | — | 34,71 GB | no disponible en esta ficha |

La comparativa muestra que el post-entrenamiento especifico para GUI es determinante: el Qwen3.5-4B sin post-entrenar obtiene 58,3 % de grounding frente al 100 % de la variante FlashCUA-4B. Entre las tres tallas de la familia, la 2B es el punto medio razonable: casi el grounding de la 4B con un 20 % menos de memoria activa, pero con la mitad de episodios multi-paso completados.

## Limitaciones y advertencias
- Idiomas declarados: solo chino e ingles. El uso con instrucciones en castellano no esta respaldado por la informacion disponible y requeriria validacion propia.
- El formato de salida RIL es estricto: cualquier uso fuera del protocolo `«click!X,Y»`, `«type!"..."»`, `«noop!»`, `«done!"..."»` no esta soportado y requiere prompts de sistema que fuercen el formato.
- El modelo asume capturas de 1280x736 y coordenadas normalizadas 0..999; otras resoluciones o relaciones de aspecto deben reescalarse en preprocesado.
- No se ha publicado longitud de contexto maxima en la model card; el ejemplo oficial usa `-c 4096`. No debe asumirse una ventana mayor sin pruebas.
- El rendimiento zero-shot en sitios web en vivo es bajo: 3 de 7 hitos en una consulta de 12 pasos sobre 12306.cn. El modelo no ha visto holdout ni solapamiento lexical con ese sitio, lo que sugiere poca generalizacion a paginas no representadas en el conjunto de entrenamiento.
- El error mediano de 2,2 px en el grounding se ha medido en el conjunto de evaluacion publicado por el mismo autor; puede degradarse con escalado de pantalla, DPI altos o temas de interfaz no vistos.
- Las cifras de latencia provienen de Apple M5 Max a 4 bits; en CPU x86 o GPUs de gama baja seran sensiblemente mayores.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin restricciones de campo, pero conviene revisar la licencia del modelo base Qwen/Qwen3.5-2B (no incluida en esta informacion).
- Actualmente el modelo registra 0 descargas y 0 likes en el Hub, y fue creado y actualizado el 26 de diciembre de 2026; es un lanzamiento muy reciente sin validacion independiente de terceros.
- El proyector mmproj debe mantenerse en F16; cuantizarlo degrada texto de 11 px e iconos y no esta respaldado por el autor.

## Enlaces
- Repositorio GGUF: https://huggingface.co/fengye404/FlashCUA-Qwen3.5-2B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/fengye404/FlashCUA-GUI-RIL-Dataset
- Version BF16 universal: https://huggingface.co/fengye404/FlashCUA-Qwen3.5-2B
- Version MLX 4-bit: https://huggingface.co/fengye404/FlashCUA-Qwen3.5-2B-MLX-4bit
- Variante 0.8B (BF16 / MLX / GGUF): https://huggingface.co/fengye404/FlashCUA-Qwen3.5-0.8B , https://huggingface.co/fengye404/FlashCUA-Qwen3.5-0.8B-MLX-4bit , https://huggingface.co/fengye404/FlashCUA-Qwen3.5-0.8B-GGUF
- Variante 4B (BF16 / MLX / GGUF): https://huggingface.co/fengye404/FlashCUA-Qwen3.5-4B , https://huggingface.co/fengye404/FlashCUA-Qwen3.5-4B-MLX-4bit , https://huggingface.co/fengye404/FlashCUA-Qwen3.5-4B-GGUF
- Repositorio del demonio flashcua: https://github.com/fengye404/flashcua-mlx.git
