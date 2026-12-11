# Micrinf/Qwen4-35B-A3B-Trellis-4bit-Mac

## Resumen

Qwen4-35B-A3B-Trellis-4bit-Mac es una cuantizacion de 4 bits del modelo Qwen/Qwen4-35B-A3B, un transformer de tipo mezcla de expertos (MoE) con 35.000 millones de parametros totales y 3.000 millones activos por token. La publica el desarrollador independiente Micrinf (usuario guswns531) y esta disenada especificamente para ejecutarse en local sobre Macs con Apple Silicon, concretamente en un Apple M5 con 32 GB de memoria unificada y macOS 26.

El objetivo del modelo es ofrecer un LLM de 35B en un equipo de sobremesa sin costes de nube, con un enfoque particular en coreano, ingles y codigo, y con bloqueo explicito de tokens en chino y japones para evitar contaminacion linguistica en las respuestas. El autor reporta un uso de memoria de aproximadamente 23,5 GB con la ventana de contexto por defecto de 64K, unos 50 tokens por segundo y un arranque de unos 5 segundos.

La relevancia de esta ficha es doble: por un lado ilustra las tecnicas de cuantizacion por capas (expertos a 4 y 6 bits) aplicadas a arquitecturas MoE; por otro, muestra un formato propietario (trellis) atado a una aplicacion concreta (Micrinf), lo que limita su portabilidad frente a formatos abiertos como GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) basada en Qwen4-35B-A3B |
| Parametros totales | 35.000 millones (aproximado, segun nomenclatura del modelo base) |
| Parametros activos | 3.000 millones (aproximado, segun nomenclatura del modelo base) |
| Longitud de contexto | 64K por defecto; ampliable hasta unos 144K en Mac de 32 GB |
| Tipos de cuantizacion | 4 bits por capas (expertos a 4 y 6 bits); existe variante 3,8 bits |
| Idiomas soportados | Coreano (ko), ingles (en); salida de chino y japones bloqueada |
| Licencia | Apache 2.0 |
| Formato de pesos | Trellis (propietario de Micrinf; no compatible con GGUF, safetensors estandar, LM Studio ni Ollama) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen4-35B-A3B original: un transformer con capas de mezcla de expertos en las que solo se activan aproximadamente 3.000 millones de parametros por token, lo que reduce el coste computacional en inferencia frente a un modelo denso del mismo tamano total. Micrinf no ha reentrenado el modelo base, sino que ha aplicado una cuantizacion por capas: los expertos se cuantizan a 4 o 6 bits segun su sensibilidad, buscando un equilibrio entre compresion y fidelidad al modelo original en BF16.

No se dispone de informacion sobre el dataset de entrenamiento del modelo base en la documentacion proporcionada, ni sobre si hubo fases de RLHF o DPO. El autor si reporta una metrica de divergencia respecto al original BF16 medida como KL: 0,042 para coreano, 0,027 para ingles y 0,011 para codigo, lo que indica una degradacion moderada en coreano y muy baja en codigo. La innovacion tecnica principal es el formato trellis combinado con una gestion de memoria que mantiene en RAM solo las partes necesarias y lee el resto desde el SSD, lo que permite cargar un modelo de 43,5 GB en un equipo de 32 GB.

## Capacidades

- Generacion de texto en coreano e ingles con bloqueo de tokens en chino y japones en la salida.
- Razonamiento y respuesta a preguntas de conocimiento general y especializado (MMLU-Pro, KMMLU-Pro).
- Generacion de codigo, con soporte para su uso como backend local de herramientas como Claude Code y Zed.
- Modo de razonamiento ("thinking") desactivable: por defecto opera en modo rapido y puede activarse para preguntas dificiles.
- Conversaciones multi-turno con contexto largo de 64K por defecto, ampliable a unos 144K sin reiniciar.
- Resumen automatico de contexto cuando la conversacion excede la ventana configurada.
- Solo texto: no admite entrada de imagenes ni audio.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente de programacion local: integrado en Zed o Claude Code como modelo de autocompletado y generacion de codigo, aprovechando que la divergencia KL en codigo es la mas baja (0,011) y que no requiere conexion a la nube.
- Chat de productividad en coreano e ingles: la cuantizacion esta ajustada especificamente para estos dos idiomas, con KMMLU-Pro del 68,4 %, lo que lo hace adecuado para tareas de redaccion y consulta en entornos coreano-parlantes.
- Procesamiento de documentos largos: con 64K de contexto por defecto y hasta 144K en un Mac de 32 GB, permite resumir o extraer informacion de contratos, informes o transcripciones extensas sin fragmentar.
- Desarrollo en entornos con requisitos de privacidad: al ejecutarse completamente en local y leer pesos desde el SSD, los datos no salen del equipo, lo que encaja en sectores regulados.
- Prototipado rapido de aplicaciones LLM: el arranque en unos 5 segundos y los 50 tokens/s permiten iterar sobre prompts y flujos conversacionales sin latencia de red.
- Educacion y experimentacion con modelos MoE: util para investigadores que quieran estudiar el comportamiento de un MoE de 35B cuantizado por capas en hardware de consumo, comparando con la variante de 3,8 bits.
- Atencion al cliente automatizada en coreano: el bloqueo de tokens en chino y japones reduce el riesgo de respuestas con caracteres no deseados, un problema frecuente en modelos multilingues.

## Benchmarks y rendimiento

| Benchmark | Este modelo (4 bits) | Qwen4-35B-A3B original (BF16) |
|---|---|---|
| KMMLU-Pro | 68,4 % | 67,8 % |
| MMLU-Pro | 81,0 % | 81,2 % |

No se han publicado otros resultados de benchmarks (HumanEval, GSM8K, etc.) en la informacion disponible. El autor reporta ademas divergencia KL respecto al BF16 de 0,042 (coreano), 0,027 (ingles) y 0,011 (codigo).

## Requisitos de hardware

- Memoria: aproximadamente 23,5 GB con contexto de 64K; el repo ocupa 43,5 GB en disco y se recomiendan unos 44 GB libres.
- Hardware minimo: Apple M5 o posterior, 32 GB de memoria unificada, macOS 26.
- GPU dedicadas (NVIDIA): no soportadas por el formato trellis segun la informacion disponible.
- Consumer GPU: no aplica; el modelo esta atado a Apple Silicon.
- Despliegue: exclusivamente mediante la aplicacion Micrinf v0.1.0 o superior (instalable via Homebrew o DMG). No funciona en vLLM, llama.cpp, Ollama, LM Studio ni TGI.
- Rendimiento reportado: unos 50 tokens por segundo y arranque de aproximadamente 5 segundos.
- Contexto ampliable hasta unos 144K en Mac de 32 GB sin reiniciar la aplicacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Trellis-4bit-Mac | 35B totales / 3B activos | 64K (hasta 144K) | Apache 2.0 | Trellis (propietario) | Solo app Micrinf |
| Qwen4-35B-A3B-Trellis-3.8bit-Mac | 35B totales / 3B activos | 64K | Apache 2.0 | Trellis (propietario) | Solo app Micrinf |
| Qwen/Qwen4-35B-A3B (original) | 35B totales / 3B activos | no disponible | Apache 2.0 | Safetensors (BF16) | Hugging Face, multiples runtimes |

La comparativa con alternativas de otros autores no esta disponible en la informacion proporcionada. La variante de 3,8 bits del mismo autor usa aproximadamente 1,7 GB menos de memoria a costa de una mayor divergencia respecto al original.

## Limitaciones y advertencias

- Formato propietario: los pesos trellis solo se abren con la aplicacion Micrinf, lo que impide usarlos en ecosistemas estandar y crea dependencia de un unico desarrollador.
- Requisito de hardware muy restrictivo: Apple M5 o superior con 32 GB y macOS 26; no funciona en M1, M2, M3, M4 ni en GPUs NVIDIA.
- Solo texto: no admite vision ni audio.
- Solo dos idiomas efectivos (coreano e ingles); el bloqueo de tokens en chino y japones puede degradar tareas que requieran esos idiomas.
- Riesgo de alucinacion inherente a los LLM, no cuantificado en la informacion disponible.
- Sesgos conocidos del modelo base: no documentados en la informacion proporcionada.
- La cuantizacion introduce divergencia respecto al BF16, especialmente en coreano (KL 0,042), lo que puede afectar a tareas de alta precision.
- Licencia Apache 2.0 permite uso comercial, pero la practica esta limitada por la dependencia del runtime Micrinf y por las condiciones del modelo base.
- Modelo de nicho con 543 descargas y 0 likes en el momento de la consulta: comunidad pequena y poca validacion externa.
- El autor no documenta el proceso de cuantizacion con detalle reproducible, lo que dificulta auditar la fidelidad de los pesos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Micrinf/Qwen4-35B-A3B-Trellis-4bit-Mac
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante 3,8 bits: https://huggingface.co/Micrinf/Qwen4-35B-A3B-Trellis-3.8bit-Mac
- Repositorio de la aplicacion Micrinf: https://github.com/Micrinf/micrinf
- Releases de Micrinf: https://github.com/Micrinf/micrinf/releases
- Perfil del autor: https://github.com/guswns531
