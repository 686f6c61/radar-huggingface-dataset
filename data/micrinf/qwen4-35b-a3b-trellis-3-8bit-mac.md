# Micrinf/Qwen4-35B-A3B-Trellis-3.8bit-Mac

## Resumen

Qwen4-35B-A3B-Trellis-3.8bit-Mac es una cuantizacion especializada del modelo Qwen/Qwen4-35B-A3B, un transformer de tipo mezcla de expertos (MoE) desarrollado originalmente por el equipo Qwen de Alibaba. Esta version, publicada por el usuario Micrinf, comprime los pesos del modelo base a una media de aproximadamente 3,8 bits por peso de experto mediante un esquema propio de cuantizacion por capas, con el objetivo de que el modelo quepa y funcione en un Mac con chip Apple M5 y 32 GB de memoria unificada.

El modelo resuelve un problema muy concreto: ejecutar localmente un MoE de gran tamano en hardware de consumo de Apple Silicon sin depender de la nube. Para ello combina una politica de gestion de memoria que mantiene en RAM solo las partes necesarias y lee el resto desde el SSD, logrando un consumo de unos 22 GB con la ventana de contexto por defecto de 64K, una velocidad de aproximadamente 50 tokens por segundo y un arranque en torno a 5 segundos.

Es relevante ahora porque demuestra que la cuantizacion agresiva y especifica por hardware permite llevar modelos MoE de decenas de miles de millones de parametros a portatiles. No obstante, el modelo esta atado a la aplicacion propietaria Micrinf (v0.1.0 o superior) y no se puede abrir en LM Studio, Ollama u otros runners convencionales, lo que limita mucho su portabilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), basado en Qwen4-35B-A3B |
| Parametros totales | 35B (segun denominacion del modelo base) |
| Parametros activos | A3B (aproximadamente 3B activos por token, segun denominacion) |
| Longitud de contexto | 64K por defecto; ampliable hasta aproximadamente 240K en Mac de 32 GB |
| Tipos de cuantizacion | Cuantizacion por capas propia, media de aproximadamente 3,8 bits por peso de experto |
| Idiomas soportados | Coreano (ko) e ingles (en); tokens de chino y japones bloqueados en la salida |
| Licencia | Apache 2.0 |
| Formato de pesos | Formato propietario de la libreria `trellis` (no compatible con safetensors, GGUF ni otros formatos estandar) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del Qwen4-35B-A3B, un transformer con arquitectura de mezcla de expertos en el que solo una fraccion de los parametros (los expertos activados) se computa por token, lo que reduce el coste de inferencia frente a un modelo denso del mismo tamano total. Micrinf no entrena el modelo desde cero: parte de los pesos del modelo base y aplica un esquema de cuantizacion jerarquica o por capas calibrado especificamente para coreano, ingles y codigo, con una media de aproximadamente 3,8 bits por peso de experto.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base uso RLHF o DPO. La model card indica que la diferencia respecto al modelo original en BF16, medida como divergencia KL, es de 0,048 para coreano, 0,029 para ingles y 0,012 para codigo, lo que sugiere una degradacion moderada en coreano y baja en codigo. La innovacion tecnica destacable no esta en la arquitectura del modelo sino en la gestion de memoria: el runtime mantiene en RAM solo los expertos necesarios y lee el resto desde el SSD, lo que permite operar con 22 GB de memoria en lugar de cargar los aproximadamente 42 GB del repositorio.

## Capacidades

- Generacion de texto y razonamiento en coreano e ingles, con un modo de pensamiento (thinking) opcional; por defecto el modo rapido tiene el pensamiento desactivado y el modo con pensamiento mejora la precision en preguntas dificiles.
- Generacion de codigo, con optimizacion explicita del esquema de cuantizacion para codigo (divergencia KL de 0,012 respecto a BF16).
- Conversaciones de contexto largo: 64K tokens por defecto, con resumen automatico al superar el limite o ampliacion en caliente hasta aproximadamente 240K sin reiniciar.
- Integracion como backend de herramientas de desarrollo: Claude Code y Zed pueden usar el modelo como IA local mediante un clic en la aplicacion Micrinf.
- Capacidades multilingues limitadas a coreano e ingles; los tokens de chino y japones se bloquean en la salida para evitar mezcla de idiomas.
- Modelo exclusivamente de texto: no acepta entrada de imagenes.
- No se dispone de informacion sobre soporte de tool calling o function calling, razonamiento multi-paso para agentes ni otras capacidades especiales mas alla de las indicadas.

## Casos de uso

- Asistencia de programacion local en Mac: integrado en Zed o Claude Code como IA local, el modelo permite autocompletado, explicacion y refactorizacion de codigo sin enviar el codigo a servicios en la nube, gracias a su cuantizacion optimizada para codigo y a su contexto de 64K.
- Chat de larga duracion en portatil: con 64K tokens por defecto y ampliacion hasta 240K, sirve para mantener conversaciones o analisis de documentos extensos en un Mac de 32 GB, con resumen automatico cuando el contexto crece.
- Atencion al cliente en coreano e ingles: el modelo puede gestionar conversaciones multi-turno con contexto largo y sin mezcla de idiomas, adecuado para empresas que operan en ambos mercados y quieren desplegar localmente sin exponer datos.
- Analisis y resumen de documentacion tecnica: la ventana de contexto ampliable permite procesar manuales, especificaciones o bases de codigo extensas y generar resumenes o respuestas sobre su contenido.
- Prototipado y evaluacion de modelos MoE en Apple Silicon: investigadores pueden probar el comportamiento de un MoE de 35B en hardware de consumo para validar flujos de trabajo antes de escalar a infraestructura mayor.
- Desarrollo de aplicaciones de escritorio con IA integrada: la aplicacion Micrinf y su integracion con herramientas externas permiten incorporar un asistente local a entornos de desarrollo en macOS 26 sin infraestructura de servidores.
- Uso educativo y experimentacion sin conexion: al ejecutarse totalmente en local, es util para entornos con requisitos de privacidad o sin acceso a internet, siempre que se acepte la dependencia de la aplicacion Micrinf.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son los siguientes. La model card advierte que la precision se midio en una compilacion anterior del mismo modelo con todos los expertos a 4 bits o mas, no en esta version de 3,8 bits.

| Benchmark | Este modelo | Modelo original (BF16) |
|---|---|---|
| KMMLU-Pro | 68,4% | 67,8% |
| MMLU-Pro | 81,0% | 81,2% |

| Metrica de fidelidad | Coreano | Ingles | Codigo |
|---|---|---|---|
| Divergencia KL respecto a BF16 | 0,048 | 0,029 | 0,012 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM o memoria unificada estimada: aproximadamente 22 GB con contexto de 64K; el repositorio ocupa 41,8 GB en disco.
- Hardware minimo: Apple M5 o posterior, 32 GB de memoria unificada, macOS 26 y unos 42 GB de espacio libre en disco.
- GPU recomendadas: exclusivamente Apple Silicon (M5 o superior); no hay soporte para GPU NVIDIA, AMD ni otras plataformas.
- Cabe en GPU de consumo: si, en Mac con chip M5 y 32 GB; no se contemplan otros equipos.
- Opciones de despliegue: unicamente la aplicacion Micrinf v0.1.0 o superior, instalable via Homebrew (`brew install --cask micrinf`) o desde GitHub Releases. No es compatible con vLLM, llama.cpp, Ollama, LM Studio ni TGI.
- Latencia y throughput: aproximadamente 50 tokens por segundo y arranque en torno a 5 segundos en el hardware de referencia.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada, mas alla del propio modelo base Qwen4-35B-A3B. La comparacion mas directa es con ese original:

| Modelo | Parametros | Contexto | Precisión (MMLU-Pro) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Trellis-3.8bit-Mac | 35B totales, ~3B activos | 64K por defecto, hasta ~240K | 81,0% (medido en build de 4 bits) | Apache 2.0 | Solo app Micrinf en Apple Silicon |
| Qwen4-35B-A3B (BF16) | 35B totales, ~3B activos | No disponible en la informacion | 81,2% | Apache 2.0 | Estandar, runners convencionales |

Para el resto de alternativas de la misma categoria, no disponible.

## Limitaciones y advertencias

- Dependencia total de la aplicacion Micrinf: el formato `trellis` no es compatible con LM Studio, Ollama, llama.cpp, vLLM ni otros runners, lo que impide reutilizar el modelo fuera de ese ecosistema.
- Restriccion de hardware severa: requiere Apple M5 o superior, 32 GB de memoria y macOS 26; no funciona en Intel, en Macs con menos memoria ni en otras plataformas.
- Cobertura idiomatica limitada a coreano e ingles, con bloqueo explicito de tokens de chino y japones, lo que lo inutiliza para esos idiomas y para castellano.
- Modelo solo de texto: no admite imagenes ni audio.
- Los benchmarks publicados corresponden a una compilacion anterior con expertos a 4 bits o mas, no a esta version de 3,8 bits, por lo que el rendimiento real puede ser inferior.
- La divergencia KL en coreano (0,048) es notablemente mayor que en ingles y codigo, lo que sugiere mayor degradacion en ese idioma.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se han publicado evaluaciones de sesgo ni de seguridad.
- Aunque la licencia es Apache 2.0, el uso comercial practico esta condicionado por la dependencia de la aplicacion Micrinf y sus propios terminos.
- El modo de pensamiento esta desactivado por defecto; las preguntas dificiles requieren activarlo manualmente para mayor precision.
- Modelo con cero descargas y cero likes en el momento de la consulta, sin validacion externa de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Micrinf/Qwen4-35B-A3B-Trellis-3.8bit-Mac
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio GitHub de Micrinf: https://github.com/Micrinf/micrinf
- Perfil del autor: https://github.com/guswns531
- Releases de la aplicacion: https://github.com/Micrinf/micrinf/releases
