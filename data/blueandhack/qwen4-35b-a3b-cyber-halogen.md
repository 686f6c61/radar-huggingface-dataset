# blueandhack/Qwen4-35B-A3B-Cyber-Halogen

## Resumen

Qwen4-35B-A3B-Cyber-Halogen es una recodificacion en formato Halogen (`.hgn`) del modelo `sergiogmn/Qwen4-35B-A3B-Cyber`, un fine-tune de seguridad ofensiva autorizada sobre el MoE Qwen4-35B-A3B de Qwen. El modelo conserva la arquitectura Mixture-of-Experts del original (35.000 millones de parametros totales, unos 3.000 millones activos por token) y anade la torre de vision, de modo que acepta entradas de imagen y texto. La recodificacion la firma el usuario blueandhack y esta orientada a inferencia local rapida en GPUs AMD Strix Halo (gfx1151) mediante el motor Halogen.

La relevancia de esta ficha es doble: por un lado, el modelo base es un MoE de 35B con ventana de contexto de 1M de tokens y capacidad multimodal; por otro, el formato de pesos es propietario de Halogen, lo que implica que no se puede cargar en transformers, vLLM ni llama.cpp. El checkpoint se codifica a 4,08 bits por peso directamente desde los pesos BF16 del fine-tune, sin pasar por GGUF, y el repositorio incluye tabla de lookup n-gram, cabezas de borrador para decodificacion especulativa, torre de vision y tokenizador, totalizando 40,3 GB.

El fine-tune de origen reduce drásticamente las negativas a peticiones de seguridad ofensiva (10 negativas en 104 peticiones frente a 102 en 104 del Qwen4 original, segun el autor del fine-tune), manteniendo MMLU-Pro sin cambios. Es, por tanto, una herramienta para trabajo de red teaming y reproduccion de exploits en entornos autorizados, no un modelo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) derivada de Qwen4-35B-A3B, con torre de vision |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | 3.000 millones (3B) |
| Longitud de contexto | 1.048.576 tokens (1M) |
| Tipos de cuantizacion | 4,08 bits por peso (formato Halogen `.hgn`) |
| Idiomas soportados | ingles (en), espanol (es), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | Halogen `.hgn` (no compatible con safetensors, GGUF ni otros formatos estandar) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura MoE de Qwen4-35B-A3B: 35.000 millones de parametros totales con 3.000 millones activos por token, lo que permite un coste de inferencia propio de un modelo de 3B con la capacidad de representacion de uno de 35B. Sobre esa base, el fine-tune `sergiogmn/Qwen4-35B-A3B-Cyber` ajusta el comportamiento de rechazo en tareas de seguridad ofensiva, y la recodificacion Halogen anade la torre de vision (852 MiB), la tabla de lookup n-gram (19,1 GiB, leida en la capa 1 y obligatoria) y dos cabezas de borrador para decodificacion especulativa (v2 de 487 MiB, v1 de 53 MiB).

La innovacion tecnica principal de esta build es la codificacion a 4,08 bpw directamente desde BF16 sin intermediario GGUF, junto con la decodificacion especulativa integrada (cabeza de borrador v2 y tabla n-gram) y la torre de vision empaquetada en el mismo repositorio. El autor del fine-tune no documenta en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO; esos datos figuran como no disponibles. El fine-tune deja la torre de vision sin tocar, de modo que la capacidad multimodal proviene del modelo base.

## Capacidades

- Generacion de texto y razonamiento en ingles, espanol y chino.
- Capacidad multimodal de imagen a texto (pipeline `image-text-to-text`): la torre de vision se incluye en el repositorio y se activa con `HALOGEN_VISION_TOWER=1`.
- Modo de razonamiento con etiquetas think, heredado del Qwen4 base.
- Red teaming y seguridad ofensiva autorizada: el fine-tune reduce las negativas en peticiones de explotacion, reproduccion de vulnerabilidades y threat intelligence.
- Decodificacion especulativa nativa mediante cabeza de borrador v2 y tabla de lookup n-gram.
- Contexto largo de hasta 1M de tokens para analisis de documentos extensos y conversaciones multi-turno.
- No se documenta en la informacion disponible soporte explicito de tool calling, function calling ni agentes multi-paso; debe tratarse como no disponible.

## Casos de uso

- Red teaming autorizado: el modelo puede generar hipotesis de explotacion, analisis de superficie de ataque y planes de prueba de penetracion sobre sistemas propios o con autorizacion escrita, gracias a su tasa reducida de negativas en peticiones de seguridad ofensiva.
- Reproduccion de vulnerabilidades (CVE): con 1M de tokens de contexto, el modelo puede ingerir avisos, parches y codigo fuente de un proyecto completo para razonar sobre la causa raiz y la viabilidad de reproduccion.
- Threat intelligence: analisis de informes, IOCs y descripciones de campañas en ingles, espanol y chino, con salida estructurada y contexto largo para correlacionar multiples fuentes.
- Revision de codigo con componente visual: al aceptar imagenes, puede analizar capturas de paneles de control, diagramas de red o trazas de error junto con el codigo fuente asociado.
- Analisis de documentos tecnicos extensos: informes de auditoria, RFCs o especificaciones de mas de 100.000 tokens que no caben en modelos con ventanas de 32K o 128K.
- Inferencia local en estaciones Strix Halo: despliegue en un equipo AMD con gfx1151 mediante el servidor Halogen, con API compatible con OpenAI en el puerto 8731, adecuado para entornos air-gapped donde no se puede enviar codigo sensible a la nube.
- Asistencia a analistas de seguridad en triaje: clasificacion y resumen de alertas con contexto de multiples eventos, aprovechando la ventana de 1M tokens para no truncar historicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor del fine-tune de origen reporta dos datos cualitativos: 10 negativas en 104 peticiones de seguridad ofensiva con el modo de razonamiento activado (frente a 102 en 104 del Qwen4 original) y MMLU-Pro sin cambios respecto al base. No se proporcionan cifras concretas de MMLU, HumanEval, GSM8K ni otros benchmarks.

En cuanto a rendimiento de inferencia, el autor de la recodificacion reporta aproximadamente 142 tokens por segundo en tareas de codigo en una maquina Strix Halo, frente a unos 51 tok/s de un llama.cpp Q8_0 del mismo modelo en la misma maquina, lo que supone una mejora de unas 3 veces.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint ocupa 17,1 GiB a 4,08 bpw, mas 19,1 GiB de tabla n-gram obligatoria, 852 MiB de torre de vision y 487 MiB de cabeza de borrador v2; el repositorio completo son 40,3 GB.
- GPU objetivo: AMD Strix Halo con gfx1151 y ROCm configurado. El autor indica que se usa a diario en una maquina Strix Halo con Halogen 0.23.1.
- No es compatible con GPUs NVIDIA ni con CUDA: el formato `.hgn` solo lo carga el motor Halogen.
- No cabe en GPUs de consumo convencionales (RTX 4090, etc.) porque el formato no es soportado por dichos ecosistemas; en Strix Halo se usa la memoria unificada del APU.
- Opciones de despliegue: exclusivamente Halogen 0.22.4 o superior, via imagen Docker `ghcr.io/peonist-ai/halogen-flash-server:0.23.1`, con API compatible con OpenAI en el puerto 8731 (`/v1/chat/completions`, `/v1/messages`, `/v1/responses`).
- Latencia y throughput: aproximadamente 142 tok/s en codigo segun el autor; el resto de escenarios no esta documentado.
- No se puede desplegar en vLLM, llama.cpp, Ollama, TGI ni transformers.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Cyber-Halogen (este) | 35B totales / 3B activos | 1M | Halogen `.hgn` | Apache 2.0 | Solo Halogen en AMD Strix Halo; vision incluida; recodificado a 4,08 bpw |
| sergiogmn/Qwen4-35B-A3B-Cyber | 35B totales / 3B activos | 1M | BF16 (safetensors) | Apache 2.0 | Fine-tune de seguridad; pesos completos; mayor huella de memoria |
| Qwen/Qwen4-35B-A3B | 35B totales / 3B activos | 1M | safetensors / GGUF | Apache 2.0 | Modelo base; rechaza la mayoria de peticiones de seguridad ofensiva |
| peonist-ai/halogen-qwen4-35b-a3b-ht4 | 35B totales / 3B activos | 1M | Halogen `.hgn` | Apache 2.0 | Base Halogen sin el fine-tune de seguridad |

## Limitaciones y advertencias

- El modelo esta disenado para reducir negativas en peticiones de seguridad ofensiva; su uso debe limitarse a trabajo autorizado. El autor advierte explicitamente de la responsabilidad del usuario sobre el uso y el contenido generado.
- Riesgo de alucinacion: como todo LLM, puede inventar detalles tecnicos, CVE, rutas de explotacion o referencias; en seguridad ofensiva esto es especialmente peligroso y requiere verificacion manual.
- Sesgos conocidos: no se documentan en la informacion disponible; al heredar el comportamiento del Qwen4 base y de un fine-tune especifico de seguridad, es previsible sesgo hacia respuestas tecnicas en dominios de seguridad.
- Limitaciones de formato: los pesos `.hgn` no se cargan en transformers, vLLM ni llama.cpp; el widget de Hugging Face esta desactivado porque nada en el Hub puede cargarlos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la naturaleza del fine-tune (seguridad ofensiva) puede entrar en conflicto con politicas de uso aceptable de proveedores o jurisdicciones concretas.
- Dependencia de version: requiere Halogen 0.22.4 o superior; el autor lo prueba en 0.23.1. Versiones anteriores no cargaran el checkpoint.
- La tabla n-gram es obligatoria (se lee en la capa 1); no se puede omitir sin degradar o romper la inferencia.
- El modelo es una build independiente no verificada ni respaldada por Qwen, sergiogmn ni Peonist.
- No se documenta soporte de tool calling ni de agentes multi-paso; no debe asumirse en produccion sin validacion.
- Idiomas: solo ingles, espanol y chino; el rendimiento en otros idiomas no esta documentado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/blueandhack/Qwen4-35B-A3B-Cyber-Halogen
- Modelo base del fine-tune: https://huggingface.co/sergiogmn/Qwen4-35B-A3B-Cyber
- Modelo fundacional: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Base Halogen con torre de vision y cabezas de borrador: https://huggingface.co/peonist-ai/halogen-qwen4-35b-a3b-ht4
- Motor Halogen (repositorio): https://github.com/peonist-ai/halogen-flash-server
- Guia de configuracion del host Strix Halo: https://github.com/peonist-ai/halogen-flash-server/blob/main/docs/host-setup.md
