# ggufvault/Qwen3.5-2B-MedVL-i1-GGUF

## Resumen
ggufvault/Qwen3.5-2B-MedVL-i1-GGUF es una version cuantizada en formato GGUF del modelo multimodal OpenMed/Qwen3.5-2B-MedVL, un ajuste concreto del modelo base Qwen/Qwen3.5-2B orientado a tareas medicas de pregunta-respuesta sobre imagenes (VQA clinico). ggufvault, el autor de esta publicacion, genera las conversiones con pesos ponderados mediante iMatrix y las distribuye listas para su ejecucion en llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

El modelo resuelve el problema de desplegar en local un asistente visual especializado en dominios medicos con una huella de memoria minima: los pesos completos rondan los 1.880 millones de parametros (2,21B segun la model card) y el repositorio ocupa 2,7 GB en total con cuantizaciones IQ4_NL e IQ4_XS. La relevancia principal es practica: permite inferencia imagen-texto en hardware de consumo sin depender de APIs externas, y el ajuste fino sobre SLAKE, PathVQA y VQA-RAD mejora sustancialmente las metricas del modelo base en dichos conjuntos.

La arquitectura declarada es Qwen3_5ForConditionalGeneration, multimodal con torre de vision (mmproj) y decodificador tipo transformer; el chat template embebido es ChatML con soporte de etiquetas think (modo pensamiento). El repositorio incluye tambien los ficheros de proyeccion multimodal (mmproj) necesarios para procesar imagenes.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (multimodal, vision + transformer de decodificador), con mmproj |
| Parametros totales | 1.881.825.088 (1,88B) segun metadatos del Hub; 2,21B declarados en la model card |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS (cuantizacion ponderada con iMatrix) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (con mmproj para la parte de vision) |

## Arquitectura y entrenamiento
El modelo base es OpenMed/Qwen3.5-2B-MedVL, un ajuste de Qwen/Qwen3.5-2B. La arquitectura es Qwen3_5ForConditionalGeneration, lo que implica un modelo de lenguaje autorregresivo con capacidades multimodales imagen-texto: la imagen se codifica mediante un modulo de vision y se inyecta en el decodificador a traves de tokens de vision (`vision_pad`). La model card del cuantizador no documenta detalles tecnicos adicionales sobre atencion, capas, numero de cabezas ni tipo de posiciones, y no se indica si el ajuste empleo RLHF o DPO.

Los datos de entrenamiento del ajuste no se detallan en la informacion proporcionada, pero las evaluaciones reportadas hacen referencia a tres conjuntos clinicos de VQA: VQA-RAD, PathVQA y SLAKE. La contribucion principal de ggufvault en este repositorio es la cuantizacion: aplica iMatrix (ponderacion importante de tensores) sobre los pesos del modelo y genera los ficheros GGUF junto con el mmproj. Los ficheros GGUF incluyen el chat template incrustado (7.755 caracteres, formato ChatML, con soporte para etiquetas think) y tokenizacion compatible con llama.cpp.

## Capacidades
- Generacion de texto conversacional multi-turno via ChatML.
- Visual question answering (VQA) sobre imagenes: preguntas de dominio clinico sobre radiografias, histologia, radiologia y estudios medicos genericos.
- Razonamiento con modo pensamiento (etiquetas think soportadas por el chat template).
- Tool calling / function calling mediante `tool_call` embebido en el chat template.
- Capacidades multilingues: solo ingles (tag `en`), no se declaran otros idiomas.
- Soporte de imagenes y videos en la plantilla de chat (token `video_pad` presente en el template), aunque el alcance real de video no documenta.
- Integracion con runtimes locales de llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

## Casos de uso
- Asistencia clinica en entornos con restricciones de datos: el modelo procesa imagenes medicas y responde preguntas del personal mediante inferencia local en hardware de consumo, sin enviar datos a la nube (cumple con requisitos de privacidad de centros sanitarios).
- Formacion medica y simulacion: estudiantes pueden subir imagenes de patologia o radiologia y formular preguntas en ingles sobre hallazgos, apoyandose en el ajuste especifico sobre SLAKE y PathVQA.
- Pipelines de VQA automatizado: procesamiento masivo de imagenes para preguntas de control de calidad (verificar presencia de lesiones/estructuras) en estudios retrospectivos, siempre con revision posterior por humanos.
- Asistentes de soporte en aplicaciones de escritorio: integracion via Ollama o LM Studio en una UI tipo chat para uso profesional individual, con tool calling para invocar APIs internas (bases de conocimiento, guias clinicas).
- Prototipado de investigacion multimodal: modelo de 2B con licencia Apache-2.0 utilizable como base para experimentos academicos de VQA y ajustes ligeros.
- Evaluacion de pipeline completo de vision-lenguaje: dado el tamano reducido y cuantizacion IQ4_XS, permite correr inferencia en latops y medir throughput para dimensionar futuros despliegues en produccion.
- Generacion de informes tecnicos asistidos: transcripcion de imagenes a texto estructurado con plantilla ChatML en ingles (limitado a personas que trabajen en dicho idioma).

## Benchmarks y rendimiento
Los datos provienen de la model card de ggufvault, que los copia de OpenMed/Qwen3.5-2B-MedVL (referencias prefijadas a la cuantizacion):

| Split | VQA-RAD | PathVQA | SLAKE | Avg EM |
|---|---|---|---|---|
| Base (Qwen3.5-2B) | 0.5477 | 0.3822 | 0.5617 | 0.4972 |
| Fine-tuned (MedVL) | 0.5521 | 0.4748 | 0.6880 | 0.5716 |
| Delta | +0.8% | +24.2% | +22.5% | +15.0% |

No se reportan resultados especificos de las versiones cuantizadas IQ4_NL e IQ4_XS en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: el repo ocupa 2,7 GB en total con IQ4_NL e IQ4_XS; la parte de texto de 1,88B en Q4 ocupa aproximadamente 1,1-1,2 GB y el mmproj anade unos pocos cientos de MB; en la practica, con contexto y memoria de trabajo se recomienda reservar entre 2 y 3 GB.
- GPU recomendadas (rango medio para este tamano): RTX 4090, RTX 4080, RTX 4070, RTX 3090, L4, A10G; incluso integradas modernas (Apple silicon, iGPU).
- Cabe en consumer GPU: si, cualquier GPU con 4 GB o mas de VRAM (GTX 1660, RTX 3050 en adelante) puede ejecutar el modelo con IQ4_XS.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; tambien compatible con transformers si se carga el modelo no cuantizado.
- Latencia y throughput estimados: no disponible (no se publican numeros).

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Rendimiento VQA | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ggufvault/Qwen3.5-2B-MedVL-i1-GGUF | 1,88B (2,21B declarados) | no disponible | Avg EM 0,5716 (VQA-RAD/PathVQA/SLAKE) | apache-2.0 | GGUF en HF |
| OpenMed/Qwen3.5-2B-MedVL (base sin cuantizar) | 2,21B | no disponible | Avg EM 0,5716 | apache-2.0 | HF transformers |
| Qwen/Qwen3.5-2B (modelo general) | ~2B | no disponible | Avg EM 0,4972 | no disponible | HF |
| Otros 2B VQA medicos cuantizados | no disponible | no disponible | no disponible | no disponible | no disponible |

La diferencia clave frente al base Qwen3.5-2B es el ajuste clinico (+24,2% en PathVQA y +22,5% en SLAKE segun el autor). Frente a alternativas de mayor tamano (por ejemplo modelos 7B+ especializados en medicina), el trade-off es una huella de memoria mucho menor a costa de una precision bruta inferior; no se aportan datos comparativos directos.

## Limitaciones y advertencias
- Solo idioma ingles: las etiquetas del modelo y la model card declaran `en`; el uso en castellano no esta garantizado.
- Uso medico: se presenta como modelo de dominio clinico, pero no se documenta certificacion ni validacion regulatoria; cualquier uso en contexto asistencial real requiere supervision humana y no debe usarse como herramienta diagnostica autonoma.
- Riesgo de alucinacion: como todo modelo generativo pequeño de 2B, puede producir afirmaciones incorrectas sobre imagenes, especialmente en estudios raros o de baja resolucion.
- La cuantizacion IQ4 reduce precision numerica; los benchmarks reportados corresponden al modelo base sin cuantizar, no a la version GGUF, por lo que es esperable una caida de rendimiento.
- Contexto: no se publica la longitud de contexto soportada; precaucion al procesar imagenes multiples o conversaciones largas.
- Licencia amigua: apache-2.0 permite uso comercial, pero el upstream Qwen/Qwen3.5-2B deberia consultar su propia licencia y condiciones; la model card del cuantizador no lo detalla.
- Sin telemetria de uso: el repositorio tiene 0 descargas y 0 likes; la calidad no ha sido validada por terceros.
- Restricciones del cuantizador: la particion de vision (mmproj) es necesaria para cargar imagenes; algunos runtimes pueden no soportarlo segun version.

## Enlaces
- https://huggingface.co/ggufvault/Qwen3.5-2B-MedVL-i1-GGUF
- https://huggingface.co/OpenMed/Qwen3.5-2B-MedVL
- https://huggingface.co/Qwen/Qwen3.5-2B
- https://huggingface.co/ggufvault
- https://github.com/ggml-org/llama.cpp
