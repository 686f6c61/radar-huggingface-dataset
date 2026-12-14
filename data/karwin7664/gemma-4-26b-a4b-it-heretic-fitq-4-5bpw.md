# karwin7664/gemma-4-26b-a4b-it-heretic-FITQ-4.5bpw

## Resumen

Este repositorio contiene una cuantizacion del checkpoint `ynaru1203/gemma-4-26b-a4b-it-heretic`, un modelo multimodal de tipo image-text-to-text de la familia Gemma 4, con arquitectura MoE (26B parametros totales, 4B activos segun el identificador) y ajustado para reducir rechazos y comportamientos de alineacion excesiva ("heretic"). El autor de la cuantizacion es karwin7664, que lo publica en formato FITQ 1.0 (Fewest-Instruction Trellis Quantization), un esquema de cuantizacion orientado a portabilidad de hardware.

La relevancia de esta ficha es acotada: se trata de un derivado cuantizado, no de un modelo original, y su interes tecnico reside en el formato FITQ y en el objetivo de despliegue en 16 GiB de VRAM con contexto de 256k y KV cache en `q8`. El checkpoint ocupa 15,94 GB con una tasa efectiva de 4,50 bits por peso.

No se dispone de informacion sobre el proceso de entrenamiento del modelo base, los datos utilizados ni los resultados de evaluacion. La model card del derivado solo documenta el proceso de conversion y verificacion de integridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (segun identificador del modelo base; detalles no disponibles) |
| Parametros totales | 26B (segun identificador) |
| Parametros activos | 4B (segun identificador) |
| Longitud de contexto | 256k (objetivo de configuracion de la cuantizacion) |
| Tipos de cuantizacion | FITQ 1.0, 4,50 bpw; KV cache en `q8` |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | `.fitq` (FITQ 1.0), portable en CUDA `sm_70+` / `sm_80+` / Metal |

## Arquitectura y entrenamiento

El modelo base es un Gemma 4 de tipo MoE con 26B parametros totales y 4B activos, segun el identificador `gemma-4-26b-a4b-it-heretic`. La variante "heretic" indica un ajuste orientado a eliminar rechazos y respuestas excesivamente cautelosas, aunque no se documenta la metodologia concreta (fine-tuning, DPO u otra) ni el volumen de datos empleados.

La cuantizacion FITQ 1.0 produce un checkpoint determinista y neutral respecto al hardware: el mismo fichero `.fitq` funciona en runtimes CUDA `sm_80`, `sm_86`, `sm_89`, `sm_90`, `sm_100` y `sm_120`, asi como en Apple Metal, sin reconversion especifica por arquitectura. La asignacion de cuantizacion se deriva de tres parametros: presupuesto de VRAM (16 GiB), contexto (256k) y dtype de KV (`q8`). La conversion se realizo en una maquina EPYC2 con 3x Tesla V100 (`sm_70`) usando el fork publico `wjsghk7664/fitq-Volta`, derivado de `Morrowmake/fitq` y compatible bit a bit con la especificacion FITQ 1.0. Se verifico integridad mediante `fitq verify PASS` con SHA-256.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline `image-text-to-text`, tag `conversational`).
- Procesamiento de imagen y texto combinados, segun el pipeline declarado.
- Razonamiento y codigo: no confirmado en la informacion disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Modo thinking, vision o audio: solo vision implicita por el pipeline; el resto no disponible.

## Casos de uso

- Procesamiento de documentos con imagen y texto: el pipeline `image-text-to-text` permite extraer y resumir informacion de capturas, formularios o diagramas junto con instrucciones textuales, aprovechando el contexto de 256k para lotes grandes.
- Asistencia conversacional de contexto largo: con 256k tokens de ventana, el modelo puede mantener historiales extensos de conversacion o analizar transcripciones completas sin truncar.
- Despliegue en hardware legacy: el objetivo de 16 GiB de VRAM y la compatibilidad con `sm_70` permiten ejecutarlo en Tesla V100, GPUs habituales en infraestructura on-premise antigua.
- Inferencia en estaciones de trabajo Apple: el soporte Metal del formato `.fitq` habilita su uso en equipos Mac sin reconversion.
- Prototipado de aplicaciones multimodales: al ser un checkpoint cuantizado portable, sirve para validar pipelines de vision-lenguaje antes de pasar a pesos completos.
- Investigacion sobre alineacion y rechazos: la variante "heretic" es util para estudiar el comportamiento del modelo ante peticiones que el modelo original rechazaria, siempre con las cautelas eticas y legales correspondientes.
- Evaluacion comparativa de cuantizacion: permite medir la perdida de calidad de FITQ 4,50 bpw frente al modelo base en tareas de vision y texto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 16 GiB (presupuesto objetivo de la cuantizacion), con KV cache en `q8` y contexto de 256k.
- GPU compatibles: CUDA `sm_70` (Tesla V100), `sm_80` (A100), `sm_86` (RTX 3090/A6000), `sm_89` (RTX 4090/L40S), `sm_90` (H100), `sm_100` y `sm_120`; tambien Apple Metal.
- Cabe en GPU de consumo: si, en tarjetas con al menos 16 GiB (RTX 4080, RTX 4090, RTX 5080/5090 segun disponibilidad).
- Despliegue: runtime FITQ (`fitq`); para inferencia nativa rapida en Tesla V100 se recomienda el formato VoltaXceed FITQ-128 GGUF. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| gemma-4-26b-a4b-it-heretic-FITQ-4.5bpw | 26B (4B activos) | 256k | `.fitq` | apache-2.0 | Cuantizacion portable 16 GiB |
| ynaru1203/gemma-4-26b-a4b-it-heretic (base) | 26B (4B activos) | no disponible | safetensors (presumible) | apache-2.0 | Modelo sin cuantizar |
| Otros derivados Gemma 4 cuantizados | 26B (4B activos) | variable | GGUF / otros | apache-2.0 | No disponibles en la informacion |

## Limitaciones y advertencias

- Es un derivado cuantizado, no un modelo original: la calidad puede degradarse respecto al base, especialmente en tareas de razonamiento fino o vision detallada.
- El ajuste "heretic" reduce los rechazos del modelo, lo que incrementa el riesgo de generar contenido inapropiado, sesgado o danino; requiere filtros y politicas de uso en produccion.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se documenta mitigacion especifica.
- Idiomas soportados no declarados: no se puede garantizar un rendimiento correcto fuera del ingles o de los idiomas del modelo base.
- La licencia apache-2.0 se hereda del modelo base, pero conviene verificar los terminos de Gemma en el repositorio upstream antes de uso comercial.
- El formato `.fitq` requiere un runtime especifico; no es compatible con ecosistemas estandar como llama.cpp o vLLM sin conversion.
- La model card mezcla coreano e ingles y contiene referencias a forks de terceros; la trazabilidad de la conversion depende de esos repositorios.
- Cero descargas y cero likes en el momento de la consulta: sin validacion comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/karwin7664/gemma-4-26b-a4b-it-heretic-FITQ-4.5bpw
- Modelo base: https://huggingface.co/ynaru1203/gemma-4-26b-a4b-it-heretic
- Especificacion FITQ 1.0: https://github.com/Morrowmake/fitq/blob/main/FORMAT.md
- Repositorio FITQ: https://github.com/Morrowmake/fitq
- Fork Volta de FITQ: https://github.com/wjsghk7664/fitq-Volta
