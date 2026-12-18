# itlabsofficial/frankenstein-35b-hybrid

## Resumen

Frankenstein 35B Hybrid es un modelo de generacion de texto y codigo publicado por itlabsofficial (IT Labs AI) bajo el identificador `itlabsofficial/frankenstein-35b-hybrid`. La model card lo presenta como un modelo de 35.000 millones de parametros orientado a programacion y razonamiento, construido mediante una tecnica propia denominada MoE-SynapSuture, que el autor describe como una fusion en el espacio de pesos sin entrenamiento adicional a partir de expertos de Qwen 3.8 180B, Qwen 3.6-35B-A3B y Korpus AI. El resultado se distribuye en un contenedor propietario `.gazi` de 16,76 GiB con firma criptografica Ed25519, que requiere el IDE de escritorio Gazi AI para su carga.

La propuesta de valor declarada es ejecutar un modelo de escala 35B en GPU de consumo con 6 GB de VRAM (RTX 3050 Laptop), con velocidades de decodificacion de hasta 83,7 tok/s en generacion de codigo y 69,0 tok/s en conversacion en turco. Incluye vision multimodal nativa y decodificacion especulativa mediante Multi-Token Prediction (MTP). El modelo declara soporte para ingles, turco, aleman, ruso y chino, y se publica bajo licencia Apache 2.0.

Es relevante ahora porque propone una via alternativa a la inferencia en la nube para modelos de gran tamano en hardware modesto, aunque con caveats importantes: no se publican detalles de arquitectura interna, el formato de pesos no es estandar (no hay safetensors ni GGUF), y las cifras de rendimiento proceden unicamente de mediciones del propio autor con su motor propietario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (la model card menciona "MoE-SynapSuture", fusion en espacio de pesos de expertos; no se detalla la arquitectura interna) |
| Parametros totales | 35B (segun el nombre del modelo; no se desglosa) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (se distribuye un unico contenedor `.gazi` de 16,76 GiB; no se documentan niveles de cuantizacion) |
| Idiomas soportados | Ingles (en), turco (tr), aleman (de), ruso (ru), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | Contenedor propietario `.gazi` con firma Ed25519; no se ofrecen safetensors ni GGUF |

## Arquitectura y entrenamiento

La model card describe el enfoque como MoE-SynapSuture, definido por el autor como una arquitectura de fusion en el espacio de pesos sin entrenamiento adicional ("zero-training weight-space fusion"). Segun esa descripcion, el modelo combina expertos de codigo y razonamiento procedentes de Qwen 3.8 180B, Qwen 3.6-35B-A3B y Korpus AI dentro de un unico contenedor de 16,76 GiB. No se especifica el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF o DPO; tampoco se detalla el mecanismo exacto de fusion de pesos ni como se seleccionan los expertos.

Como innovaciones tecnicas declaradas, el modelo incorpora vision multimodal nativa (el autor afirma que con 0 MB de VRAM adicional) y Multi-Token Prediction (MTP) para decodificacion especulativa. La carga del contenedor verifica una firma Ed25519 contra la clave publica de IT Labs AI para garantizar integridad. No hay informacion publicada sobre atencion lineal, ventana deslizante u otras optimizaciones de atencion.

## Capacidades

- Generacion de texto y codigo en cinco idiomas declarados: ingles, turco, aleman, ruso y chino.
- Razonamiento y resolucion de problemas de programacion: la model card reporta 68,0% en SWE-bench Verified Mini y 97,6% en HumanEval Pass@1.
- Vision multimodal nativa, integrada en el contenedor sin VRAM adicional declarada.
- Decodificacion especulativa mediante Multi-Token Prediction (MTP).
- Ejecucion local y offline dentro del IDE de escritorio Gazi AI, con herramientas de agente (codigo, depuracion, busqueda) segun la model card.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente multi-paso: la model card menciona "full agent tools" en el IDE, pero no detalla el protocolo ni el formato de llamadas a herramientas.
- Modo de razonamiento explicito (etiquetas think): no disponible en la informacion proporcionada.

## Casos de uso

- Asistencia de programacion en local sin conexion: el modelo puede generar y completar codigo en un IDE de escritorio con GPU de 6 GB, lo que permite trabajar con repositorios privados sin enviar codigo a servicios en la nube. Es adecuado por su tamano comprimido en el contenedor `.gazi` y por las cifras de HumanEval declaradas por el autor.
- Correccion de bugs en repositorios multiarchivo: la model card reporta 68,0% en SWE-bench Verified Mini y 76,0% en el subconjunto de Django, lo que lo orienta a parcheo de codigo Python en proyectos reales, siempre que se valide con pruebas propias.
- Atencion y soporte en turco: con 69,0 tok/s declarados en conversacion en turco sobre una RTX 3050 de 6 GB, puede usarse para chat de soporte o asistentes internos en turco con baja latencia y sin dependencia de API externa.
- Analisis de imagenes en flujos de desarrollo: la vision multimodal integrada permite adjuntar capturas de pantalla, diagramas o errores visuales en el IDE para que el modelo los interprete junto con el codigo.
- Generacion de codigo en pipelines de integracion: al ejecutarse localmente y aceptar entradas de texto, puede integrarse en scripts de pre-revision o generacion de pruebas, aunque el formato `.gazi` obliga a usar el motor Gazi CUDA y no servidores estandar como vLLM.
- Documentacion y traduccion tecnica multilingue: con soporte declarado de ingles, turco, aleman, ruso y chino, puede emplearse para traducir documentacion tecnica o comentarios de codigo entre esos idiomas.
- Prototipado de agentes locales: el IDE incluye herramientas de agente (busqueda, edicion, depuracion) que permiten construir flujos multi-paso completamente offline en equipos de desarrollo con 16 GB de RAM.

## Benchmarks y rendimiento

Los datos proceden exclusivamente de la model card del autor, medidos en una NVIDIA GeForce RTX 3050 6 GB Laptop GPU con 16 GB de RAM y SSD NVMe, usando el motor propietario Gazi CUDA 12.8. No hay comparacion con modelos de terceros en la informacion disponible.

| Metrica | Resultado | Hardware |
|---|---|---|
| SWE-bench Verified Mini | 68,0% (34/50) | RTX 3050 6 GB |
| SWE-bench Django (subconjunto) | 76,0% | RTX 3050 6 GB |
| HumanEval (Pass@1) | 97,6% | RTX 3050 6 GB |
| HumanEval+ (Pass@1) | 91,5% | RTX 3050 6 GB |
| Velocidad pico de decodificacion en codigo | 83,7 tok/s | RTX 3050 6 GB (5,1 GB VRAM) |
| Velocidad en chat en turco | 69,0 tok/s | RTX 3050 6 GB (5,1 GB VRAM) |
| Vision multimodal | Integrada (0 MB VRAM declarados) | RTX 3050 6 GB |

No se han publicado resultados de MMLU, GSM8K, GPQA ni otros benchmarks de razonamiento general en la informacion disponible.

## Requisitos de hardware

- VRAM minima: 4 GB en GPU NVIDIA Turing o superior (RTX 20xx en adelante), con perfil automatico de baja VRAM.
- VRAM recomendada: 6 GB (RTX 3050, 3060, 4050) para velocidad completa con vision y MTP activos; en las mediciones del autor se usan 5,1 GB de VRAM.
- VRAM optima: 8 GB o mas (RTX 3070, 4060, 4070 o superiores) para mayor tasa de acierto de cache y menor latencia.
- RAM del sistema: 16 GB minimo, 16-24 GB recomendado, 24-32 GB optimo.
- Almacenamiento: 20 GB en SSD NVMe; el contenedor `.gazi` ocupa 16,76 GiB.
- Despliegue: exclusivamente mediante Gazi AI Desktop IDE (Windows y Linux), que incluye el motor Gazi CUDA 12.8. No se documenta soporte para vLLM, llama.cpp, Ollama, TGI ni otros motores estandar, ni formatos GGUF o safetensors.
- Latencia y throughput: 83,7 tok/s en generacion de codigo y 69,0 tok/s en chat en turco sobre RTX 3050 6 GB, segun el autor. No hay datos de latencia por peticion ni de throughput en lote.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Frankenstein 35B Hybrid | 35B (total) | No disponible | Apache 2.0 | `.gazi` propietario | Hugging Face (repo de 18 GB); requiere IDE Gazi AI |
| Qwen 3.6-35B-A3B | 35B (MoE, activos no disponibles) | No disponible | No disponible en esta ficha | No disponible en esta ficha | Citado por el autor como fuente de expertos |
| Gazi Core - Qwen 4 35B MoE (`itlabsofficial/gazi-core-qwen4-35b`) | 35B MoE | 64K-1,5M (presets) | No disponible en esta ficha | `.gazi` propietario | Hugging Face; mismo ecosistema Gazi AI |

La comparativa con modelos de terceros no es posible con los datos disponibles: la model card no ofrece resultados de modelos externos en los mismos benchmarks ni detalles de arquitectura que permitan una comparacion tecnica rigurosa. El propio autor remite a Gazi Core - Qwen 4 35B MoE como alternativa para contextos largos de 64K a 1,5M, con 44,4-53,6 tok/s en 6 GB de VRAM.

## Limitaciones y advertencias

- Ausencia de datos de arquitectura: no se especifican capas, dimensiones, numero de expertos, parametros activos ni longitud de contexto, lo que impide evaluar el modelo con criterios tecnicos estandar.
- Formato de pesos propietario: el contenedor `.gazi` solo se carga con el motor Gazi CUDA y el IDE Gazi AI. No hay safetensors, GGUF ni compatibilidad con vLLM, llama.cpp, Ollama o TGI, lo que limita la integracion en infraestructura existente.
- Benchmarks no verificables de forma independiente: todas las cifras (HumanEval 97,6%, SWE-bench Mini 68,0%, 83,7 tok/s) proceden del autor y de su propio motor; no hay evaluaciones de terceros ni comparaciones publicadas con modelos similares.
- Riesgo de alucinacion: no se documentan tasas de alucinacion ni evaluaciones de fidelidad; como todo modelo generativo, requiere validacion en produccion.
- Sesgos: no se publica informacion sobre sesgos conocidos, composicion del dataset ni procesos de alineacion (RLHF/DPO no documentados).
- Licencia Apache 2.0: permite uso comercial, pero el contenedor firmado y el requisito de usar el IDE Gazi AI pueden introducir dependencias practicas no cubiertas por la licencia del modelo.
- Número de descargas y likes nulo en Hugging Face en el momento de la consulta, lo que indica ausencia de validacion comunitaria.
- Idiomas no disponibles en el campo de metadatos de Hugging Face, aunque la model card declara cinco idiomas; la cobertura real por idioma no esta cuantificada.
- El modelo se presenta como fusion de pesos de otros modelos; no se detalla el cumplimiento de las licencias de los modelos de origen (Qwen, Korpus AI), lo que es un caveat legal a revisar antes de uso comercial.

## Enlaces

- Hugging Face: https://huggingface.co/itlabsofficial/frankenstein-35b-hybrid
- IDE Gazi AI (mirror en Hugging Face): https://huggingface.co/itlabsofficial/gazi-ai
- Gazi Core - Qwen 4 35B MoE: https://huggingface.co/itlabsofficial/gazi-core-qwen4-35b
- Web del autor: https://itlabsai.com
- Paper (Zenodo DOI): https://doi.org/10.5281/zenodo.24791700
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
