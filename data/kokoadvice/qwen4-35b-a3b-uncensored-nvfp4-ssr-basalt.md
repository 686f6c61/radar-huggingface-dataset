# KokoAdvice/Qwen4-35B-A3B-Uncensored-NVFP4-SSR-Basalt

## Resumen

Qwen4-35B-A3B-Uncensored-NVFP4-SSR-Basalt es un empaquetado cuantizado del modelo Qwen4-35B-A3B, un transformer de tipo mezcla de expertos (MoE) de 35 mil millones de parametros totales y 3 mil millones activos por token, desarrollado originalmente por Alibaba Qwen. Esta version concreta la publica el usuario KokoAdvice y parte del checkpoint BF16 abliterado de benthecarman (Qwen4-35B-A3B-uncensored), sobre el que se aplica una cuantizacion NVFP4 en una sola etapa con redondeo por busqueda de escala (SSR) y se empaqueta en formato `.basalt` para el motor de inferencia Basalt.

El paquete incluye la torre de vision, mantiene el tokenizador y la plantilla de chat identicos al modelo original, y anade cabezales de decodificacion especulativa: el MTP oficial de Qwen (refresco de pesos del 7 de diciembre de 2026) y DFlash2 de RadixArk. Su relevancia actual radica en que permite ejecutar un modelo MoE de 35B con capacidades multimodales en una GPU de consumo de 16 GB, dejando los expertos en RAM del sistema y transmitiendolos por PCIe, con una tasa de decodificacion medida de 245 a 249 tokens por segundo en una RTX 5070 Ti.

La publicacion tiene cero descargas y cero likes en el momento de la ficha, y el modelo base declarado (Qwen4-35B-A3B) no cuenta con documentacion publica verificable en la informacion proporcionada, por lo que varios datos tecnicos se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), con torre de vision y cabezales de decodificacion especulativa MTP y DFlash2 |
| Parametros totales | 35B (aproximado, segun nomenclatura del modelo base) |
| Parametros activos | 3B (aproximado, segun nomenclatura del modelo base) |
| Longitud de contexto | 262.144 tokens configurados en el comando de servicio (`--max-context 262144`) |
| Tipos de cuantizacion | NVFP4 en expertos con redondeo SSR; densas en Q8_0; PLE en q8_0; cabeza en i8; KV cache int8 en servicio |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (heredada de Qwen4-35B-A3B) |
| Formato de pesos | `.basalt` (pack propietario del motor Basalt); tamano del repo 46,8 GB |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer de mezcla de expertos con 35B parametros totales y 3B activos, segun la nomenclatura A3B. Sobre el checkpoint BF16 abliterado de benthecarman se aplica una cuantizacion directa BF16 a NVFP4 en una unica etapa, sin checkpoint intermedio. Los expertos usan NVFP4 con redondeo por busqueda de escala (SSR, scale-search rounding), mientras que las capas densas se cuantizan a Q8_0, las PLE a q8_0 y la cabeza de salida a i8.

El autor reporta un error de peso del 8,13% para este pack, frente al 8,56% de los codigos de checkpoint de RadixArk, el 9,13% de los de NVIDIA, el 9,4-9,7% de packs comunitarios, el 9,88% del redondeo ingenuo y el 9,06% de NVFP4 con GPTQ y estadisticas de activacion. El pack hermano en MXFP8 presenta un error de 2,66%, lo que da una referencia de la perdida de precision asumida a cambio del menor tamano. No se detalla la composicion del dataset de entrenamiento original ni si hubo fases de RLHF o DPO; el proceso de abliteracion de benthecarman no se documenta en la informacion disponible.

La innovacion tecnica destacable es el empaquetado para el motor Basalt: los expertos se transmiten por PCIe desde la RAM del sistema, lo que permite servir el modelo con una GPU de 16 GB. Se incluyen dos drafters de decodificacion especulativa (MTP oficial y DFlash2) para acelerar la generacion.

## Capacidades

- Generacion de texto y razonamiento general, heredados del modelo base Qwen4-35B-A3B.
- Procesamiento de imagen y texto (pipeline `image-text-to-text`), con torre de vision incluida en el pack.
- Function calling y tool calling: el autor verifica que se emite una llamada a herramienta ante una peticion de function calling.
- Razonamiento multi-paso y uso en agentes, aunque no se documentan pruebas especificas mas alla del tool calling.
- Modo sin censura (abliterated): el autor reporta ausencia de rechazos en escenas romanticas explicitas, descripciones graficas de heridas y roleplay hostil.
- Capacidad de autodefensa sin colapso de matices ("capability self-defense, no hedging collapse").
- Conteo fiable de 1 a 200 sin bucles, segun la prueba del autor.
- Decodificacion especulativa integrada mediante MTP y DFlash2.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Roleplay y narrativa sin filtros: el modelo esta abliterado y el autor verifica ausencia de rechazos en escenas romanticas y roleplay hostil, lo que lo hace adecuado para escritura creativa adulta o simulaciones de personaje sin bloqueos.
- Asistente multimodal en local: con la torre de vision incluida y 262.144 tokens de contexto, permite analizar documentos escaneados o imagenes junto a texto largo en un equipo de sobremesa con GPU de 16 GB.
- Agentes con function calling: la verificacion de emision de tool calls y el contexto largo permiten construir agentes que encadenan llamadas a APIs con historial extenso.
- Despliegue en estacion de trabajo con GPU de consumo: los expertos se transmiten por PCIe desde 64 GB de RAM, con 245-249 tok/s de decodificacion medidos en una RTX 5070 Ti, suficiente para uso interactivo individual.
- Generacion de codigo en pipelines locales: el modelo base Qwen4 esta orientado a codigo (segun la familia Qwen), y el empaquetado permite integrarlo en entornos sin conexion donde la licencia Apache-2.0 facilita el uso comercial.
- Investigacion sobre cuantizacion: el pack documenta errores de peso comparados entre metodos (SSR, RadixArk, NVIDIA, GPTQ, redondeo ingenuo), lo que lo convierte en material de referencia para estudiar el impacto de NVFP4 en modelos MoE.
- Fine-tuning o evaluacion de comportamiento sin censura: util para estudiar sesgos y comportamientos de modelos abliterated en entornos controlados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible (MMLU, HumanEval, GSM8K u otros). El autor solo reporta metricas internas de cuantizacion y de inferencia:

| Metrica | Valor |
|---|---|
| Error de peso NVFP4 SSR (este pack) | 8,13% |
| Error de peso NVFP4 RadixArk | 8,56% |
| Error de peso NVFP4 NVIDIA | 9,13% |
| Error de peso NVFP4 packs comunitarios | 9,4-9,7% |
| Error de peso NVFP4 redondeo ingenuo | 9,88% |
| Error de peso NVFP4 + GPTQ | 9,06% |
| Error de peso MXFP8 (pack hermano) | 2,66% |
| Decodificacion en RTX 5070 Ti (Basalt 0.7.2) | 245-249 tok/s |

## Requisitos de hardware

- VRAM estimada: 16 GB es suficiente para el pack completo segun el autor, que lo convierte y sirve en una GPU de 16 GB. Los expertos se transmiten por PCIe desde RAM.
- RAM del sistema: 64 GB recomendados; el autor indica que el pack de 43,6 GB mas la tabla de n-gramas cabe en 64 GB de RAM.
- Almacenamiento: 46,8 GB para el repositorio; el proceso de conversion requiere unos 150 GB libres de disco.
- GPU recomendadas: RTX 5070 Ti (medida por el autor); cualquier GPU con 16 GB o mas de VRAM deberia poder ejecutar el pack con el motor Basalt.
- Cabe en GPU de consumo: si, en tarjetas de 16 GB como la RTX 5070 Ti, con streaming de expertos por PCIe.
- Opciones de despliegue: exclusivamente el motor Basalt (`basalt.exe serve`), version 0.7.2. No hay soporte documentado para vLLM, llama.cpp, Ollama o TGI, ya que el formato `.basalt` es propietario.
- Latencia y throughput: 245-249 tok/s de decodificacion medidos en RTX 5070 Ti con Basalt 0.7.2.
- Tiempo de conversion: unos 15 minutos en una GPU de 16 GB o unas 2 horas en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-NVFP4-SSR-Basalt | 35B totales / 3B activos | 262.144 | NVFP4 + Q8_0 + i8 | Apache-2.0 | Motor Basalt exclusivamente |
| Qwen4-35B-A3B-Uncensored-MXFP8-Basalt (pack hermano) | 35B totales / 3B activos | no disponible | MXFP8 | Apache-2.0 | Motor Basalt exclusivamente |
| benthecarman/Qwen4-35B-A3B-uncensored (BF16) | 35B totales / 3B activos | no disponible | BF16 | no disponible | Pesos BF16, requiere mas VRAM |
| Qwen4-35B-A3B (base original) | 35B totales / 3B activos | no disponible | BF16 y otras | Apache-2.0 | Ecosistema estandar |

La comparativa se limita a variantes del mismo modelo base porque no se dispone de datos de benchmarks ni de especificaciones verificables de alternativas de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La abliteracion elimina los rechazos de seguridad, lo que implica que el modelo puede generar contenido explicito, violento u ofensivo sin filtros; no es adecuado para aplicaciones orientadas al publico general sin moderacion externa.
- La cuantizacion NVFP4 introduce un error de peso del 8,13%, notablemente superior al 2,66% del pack MXFP8 hermano; puede degradar tareas sensibles a la precision numerica.
- El formato `.basalt` es propietario y solo funciona con el motor Basalt, lo que limita la portabilidad y crea dependencia de un runtime de un unico desarrollador.
- El rendimiento de 245-249 tok/s depende del ancho de banda PCIe y de la RAM del sistema; en equipos con PCIe mas lento o menos RAM el rendimiento caera.
- No hay datos publicados de benchmarks estandar (MMLU, HumanEval, GSM8K), por lo que no se puede evaluar su calidad objetiva frente a alternativas.
- Los idiomas soportados no estan documentados.
- El modelo base Qwen4-35B-A3B no tiene documentacion verificable en la informacion proporcionada, lo que impide confirmar sus capacidades reales.
- El repositorio tiene cero descargas y cero likes, sin validacion de la comunidad.
- Riesgo de alucinacion inherente a los modelos de lenguaje; la abliteracion puede aumentar la confianza en respuestas incorrectas segun el autor del checkpoint base.
- La licencia Apache-2.0 permite uso comercial, pero el contenido generado sin filtros puede incumplir normativas locales o terminos de servicio de plataformas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/KokoAdvice/Qwen4-35B-A3B-Uncensored-NVFP4-SSR-Basalt
- Pack hermano MXFP8: https://huggingface.co/KokoAdvice/Qwen4-35B-A3B-Uncensored-MXFP8-Basalt
- Modelo base abliterado (BF16): https://huggingface.co/benthecarman/Qwen4-35B-A3B-uncensored
- Drafter DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Motor Basalt en GitHub: https://github.com/jesdga95/basalt
