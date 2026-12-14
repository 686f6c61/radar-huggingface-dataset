# AnyuLabs/Qwen4-35B-A3B-AnyuLabsCanary-KO-MLX-3bit

## Resumen

Qwen4-35B-A3B-AnyuLabsCanary-KO-MLX-3bit es un checkpoint experimental en formato MLX de 3 bits del modelo base Qwen/Qwen4-35B-A3B, publicado por AnyuLabs dentro de su canal de publicacion rodante "Canary". Sobre el modelo base se ha aplicado un post-entrenamiento en coreano mediante aprendizaje por refuerzo online continuo (1.281 pasos acumulados, 20.496 trayectorias on-policy), orientado a mejorar el estilo natural en coreano, la consistencia de tono formal/informal, la explicacion tecnica en coreano y el razonamiento puro en coreano.

El modelo es multimodal (image-text-to-text) y se distribuye como un unico repositorio que funciona con dos motores: `mlx-vlm` (vision + texto, con el codificador visual original en BF16 sin perdida) y `mlx-lm` (solo texto, sin cargar el codificador visual). La cuantizacion propietaria AnyuLabs-KLC Ultra 3-bit reduce el peso total a 26,67 GiB, con una memoria residente medida de 25,81 GiB en modo texto y 26,64 GiB en modo multimodal (pico de 28,83 GiB con imagenes 1080p). Esta pensado exclusivamente para Apple Silicon y para un publico hispanohablante resulta relevante como referencia de tecnicas de cuantizacion agresiva y de post-entrenamiento continuo en idiomas distintos del ingles, aunque su uso en produccion no esta recomendado por el propio autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) transformer multimodal, segun tags `qwen4_moe` y `moe`; detalles internos no disponibles |
| Parametros totales | 35B (segun el nombre del modelo; recuento no verificado) |
| Parametros activos | 3B (segun el nombre del modelo; no verificado) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | AnyuLabs-KLC Ultra 3-bit (pesos del transformer); codificador visual en BF16 original; existe variante GGUF `IQ2_XS` en otro repositorio |
| Idiomas soportados | Coreano (`ko`); el modelo base Qwen4-35B-A3B es multilingue, pero esta ficha solo declara coreano |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (6 shards, libreria `mlx`), 26,67 GiB |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B, un modelo MoE multimodal de la familia Qwen4. No se dispone de informacion detallada sobre la arquitectura interna (numero de capas, dimension de atencion, tipo de atencion, mecanismo de enrutamiento de expertos) ni sobre el dataset de preentrenamiento del modelo base. Los tags indican soporte de vision, conversacion, codigo y tool-use.

El post-entrenamiento de AnyuLabs se realizo mediante un pipeline de aprendizaje por refuerzo online continuo (AnyuSDK) con 1.281 pasos y 20.496 trayectorias on-policy. El autor publica metricas internas de validacion automatica (no benchmarks externos): el indice de mezcla de caracteres no coreanos baja de 107,0 a 11,6 (-89,2%), la tasa de aprobacion en validaciones de codigo/matematicas/formato sube del 90,5% al 96,3%, la retencion de estado y memoria multi-turno pasa del 56,8% al 70,5%, y la coherencia de tono y razonamiento puro en coreano sube del 86,8% al 97,1%. La tasa de cumplimiento de criterios de seguridad objetivos se mantiene en el 100%.

La cuantizacion AnyuLabs-KLC (Kullback-Leibler Calibration) es una tecnica propietaria de calibracion para cuantizacion de 3 bits que el autor aplica tras el post-entrenamiento. No se publican detalles del algoritmo.

## Capacidades

- Generacion de texto conversacional en coreano con control de tono (formal/informal).
- Razonamiento en modo "thinking" activable o desactivable (`enable_thinking`, `reasoning_effort` con niveles `low`, `high`, `xhigh`).
- Comprension de imagenes y texto (image-text-to-text) mediante `mlx-vlm`; el autor reporta OCR en coreano sobre imagenes 1080p a 59,2 tok/s.
- Generacion y ejecucion asistida de codigo; el autor reporta tests unitarios de Python ejecutados correctamente en validacion.
- Tool calling / function calling (segun tags `tool-use`).
- Razonamiento multi-turno con retencion de estado (70,5% en la metrica interna del autor).
- Capacidades multilingues del modelo base, aunque el post-entrenamiento se centra en coreano.

## Casos de uso

- Asistente conversacional en coreano: el modelo esta ajustado para mantener tono formal/informal consistente y estilo natural en coreano, lo que lo hace adecuado para chatbots de atencion al cliente en ese idioma desplegados localmente en Mac con Apple Silicon.
- Procesamiento de documentos con OCR en coreano: con `mlx-vlm` puede extraer texto de imagenes y responder preguntas sobre ellas, util para digitalizacion de facturas, formularios o capturas en entornos donde no se quiere enviar datos a la nube.
- Generacion de codigo en local para desarrolladores en Mac: soporta tool calling y validacion de tests unitarios de Python, por lo que puede integrarse en flujos de desarrollo con ejecucion local de pruebas.
- Razonamiento multi-turno con memoria de estado: el autor reporta un 70,5% de retencion de estado en conversaciones largas, lo que permite usarlo en sesiones de soporte tecnico o tutoria con contexto acumulado.
- Prototipado de agentes con tool calling: los tags `tool-use` y el soporte de modo thinking permiten construir agentes de varios pasos que invocan funciones locales en un entorno controlado.
- Evaluacion de tecnicas de cuantizacion: el modelo sirve como caso de estudio para investigadores que quieran medir el impacto de cuantizacion 3-bit con calibracion KL sobre un MoE multimodal de 35B en hardware de consumo Apple.
- Generacion de texto tecnico en coreano: el autor reporta mejora en explicaciones tecnicas en coreano, util para documentacion o traduccion tecnica asistida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks externos (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor solo publica metricas internas de su propia validacion automatica durante el entrenamiento por refuerzo:

| Metrica interna (ventana de 100 pasos) | Inicio (Step 1-100) | Snapshot actual (Step 1.182-1.281) |
|---|---:|---:|
| Indice de mezcla de caracteres no coreanos | 107,0 (base) | 11,6 (-89,2%) |
| Aprobacion en validacion de codigo/matematicas/formato | 90,5% | 96,3% (+5,8 pp) |
| Retencion de estado y memoria multi-turno | 56,8% | 70,5% (+13,7 pp) |
| Coherencia de tono y razonamiento puro en coreano | 86,8% | 97,1% (+10,3 pp) |
| Cumplimiento de criterios de seguridad objetivos | 99,1% | 100,0% |

Estas cifras provienen de validadores deterministas internos del pipeline de RL del autor, no de benchmarks publicos comparables, por lo que no deben interpretarse como rendimiento estandarizado frente a otros modelos.

## Requisitos de hardware

- Memoria unificada recomendada: 36 GB o mas en Apple Silicon; el autor indica que con 48 GB o mas hay margen para contexto largo y multimodal.
- Memoria residente medida: 25,81 GiB en modo texto (`mlx-lm`) y 26,64 GiB en modo multimodal (`mlx-vlm`); pico de 28,83 GiB con imagenes 1080p.
- En equipos con 32 GB o menos se recomienda la variante GGUF `IQ2_XS` del mismo autor.
- Hardware objetivo: Apple Silicon con Apple GPU Family 9 (verificado por el autor en `mlx-lm` y `mlx-vlm`). No es compatible con GPU NVIDIA ni CUDA.
- Opciones de despliegue: `mlx-vlm >= 0.8.4` para multimodal, `mlx-lm` para texto (incluye `mlx_lm.server` con API compatible con OpenAI) y `oMLX`.
- Rendimiento reportado: OCR en coreano sobre imagen 1080p a 59,2 tok/s en Apple GPU Family 9. No se publican latencias ni throughput para texto puro.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / hardware | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-AnyuLabsCanary-KO-MLX-3bit | 35B MoE (3B activos, no verificado) | No disponible | Apache-2.0 | MLX 3-bit, Apple Silicon | Checkpoint experimental rodante, post-entrenamiento en coreano |
| Qwen/Qwen4-35B-A3B (base) | 35B MoE (3B activos, no verificado) | No disponible | Apache-2.0 | Safetensors BF16, generico | Modelo base sin post-entrenamiento en coreano |
| AnyuLabs/Qwen4-35B-A3B-AnyuLabsEdition1.0 | 35B MoE (3B activos, no verificado) | No disponible | Apache-2.0 | BF16, MLX | Version mainline estable del mismo autor |
| AnyuLabs/Qwen4-35B-A3B-AnyuLabsEdition1.0-MLX-3bit | 35B MoE (3B activos, no verificado) | No disponible | Apache-2.0 | MLX 3-bit | Version mainline en 3-bit, recomendada para uso estable |
| AnyuLabs/Qwen4-35B-A3B-AnyuLabsCanary-KO-GGUF | 35B MoE (3B activos, no verificado) | No disponible | Apache-2.0 | GGUF (`IQ2_XS`) | Variante para equipos con 32 GB o menos |

No se dispone de datos de benchmarks comparativos entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Checkpoint experimental del canal Canary: el autor advierte explicitamente de que la calidad puede variar entre snapshots y degradarse temporalmente respecto al anterior. Para uso estable recomienda la version mainline.
- El autor desaconseja su uso en produccion, en ambitos medicos, legales, financieros o de seguridad critica, y en sistemas automatizados sin supervision humana.
- Mezcla residual de caracteres no coreanos: el propio autor reporta que en algunos parrafos creativos o respuestas de rechazo de seguridad aparecen ocasionalmente fragmentos en ingles o tokens en hanja.
- La variante `MLX-2bit-24GB` de este snapshot no se publico porque no supero los tests unitarios de Python ni los criterios de repeticion en textos largos.
- El modelo esta entrenado y ajustado para coreano; el soporte de otros idiomas depende del modelo base y no esta garantizado ni evaluado.
- Riesgo de alucinacion y de codigo defectuoso: la licencia Apache-2.0 no incluye garantias y el autor declina toda responsabilidad sobre las salidas.
- Requiere Apple Silicon; no es desplegable en GPU NVIDIA ni CUDA, lo que limita su uso en infraestructura convencional.
- La licencia Apache-2.0 permite uso comercial, pero el autor recomienda no usar esta version experimental en produccion.
- No se publican datos de longitud de contexto, por lo que no se puede garantizar el comportamiento en ventanas largas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/AnyuLabs/Qwen4-35B-A3B-AnyuLabsCanary-KO-MLX-3bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Version mainline BF16: https://huggingface.co/AnyuLabs/Qwen4-35B-A3B-AnyuLabsEdition1.0
- Version mainline MLX-3bit: https://huggingface.co/AnyuLabs/Qwen4-35B-A3B-AnyuLabsEdition1.0-MLX-3bit
- Variante Canary-KO-GGUF: https://huggingface.co/AnyuLabs/Qwen4-35B-A3B-AnyuLabsCanary-KO-GGUF
- Variante Canary-JA-MLX-3bit: https://huggingface.co/AnyuLabs/Qwen4-35B-A3B-AnyuLabsCanary-JA-MLX-3bit
- Discusiones del repositorio: https://huggingface.co/AnyuLabs/Qwen4-35B-A3B-AnyuLabsCanary-KO-MLX-3bit/discussions
