# Maximilian228/Geode-Qwen3.5-2B

## Resumen

Geode-Qwen3.5-2B es un paquete de pesos cuantizados del modelo Qwen/Qwen3.5-2B, empaquetado por Maximilian228 para Geode, una aplicacion Android que ejecuta modelos de lenguaje completamente en el dispositivo, sin nube ni cuenta de usuario. El modelo base es un modelo denso pequeno de la familia Qwen3.5 que comparte con el Qwen3.6-35B-A3B la misma arquitectura hibrida Gated DeltaNet + atencion, el mismo vocabulario y capacidad de comprension de imagenes, pero con un coste de memoria y computo mucho menor.

El paquete esta disenado especificamente para telefonos de 64 bits con 4-6 GB de RAM o mas, y aprovecha la NPU Hexagon de los Snapdragon 8 Gen 2 y posteriores para leer el prompt. Incluye un unico pack Q4 de 2,0 GB (1,86 GiB) con todas las matrices en 4 bits (GPTQ), embeddings y codificador de vision en 8 bits, y un add-on opcional de decodificacion especulativa (MTP) integrado en el propio pack.

La relevancia actual del modelo radica en su enfoque de despliegue local en movil: no es un modelo nuevo, sino una distribucion optimizada de un modelo existente, con cuantizacion calibrada por capas, soporte multimodal (image-text-to-text) y un formato propio de Geode que no es GGUF ni carga en otros runtimes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida Gated DeltaNet + atencion (familia Qwen3.5) |
| Parametros totales | 24.576 (dato de safetensors del repo) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4: matrices 4-bit GPTQ, embeddings 8-bit, codificador de vision 8-bit, capa MTP 4-bit |
| Idiomas soportados | no disponible (la model card menciona calibracion en 30 idiomas y pruebas en ingles y ucraniano) |
| Licencia | Apache-2.0 |
| Formato de pesos | Formato propio de Geode (`geode.json` describe los ficheros); no es GGUF |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-2B emplea una arquitectura hibrida que combina capas Gated DeltaNet con capas de atencion, un diseno compartido con el Qwen3.6-35B-A3B de la misma familia. El paquete Geode no introduce cambios en la arquitectura: es una cuantizacion del modelo original en BF16. La cuantizacion se realizo con GPTQ capa por capa, donde cada capa se calibra sobre la salida que producen las capas cuantizadas anteriores, usando un dataset de calibracion compuesto por chat, codigo, texto en ingles y ucraniano, conversaciones de agente con tool calls, el propio razonamiento del modelo y 30 idiomas.

El pack incluye una capa MTP (multi-token prediction) cuantizada a 4 bits que actua como drafter de decodificacion especulativa: propone borradores que el modelo verifica en un solo lote, manteniendo la misma respuesta final y acelerando la generacion. Ademas, se ofrece un add-on opcional de DFlash2 (263 MB) basado en rasyosef/Qwen3.5-2B-DFlash2, con seis taps que leen las capas 0, 4, 8, 12, 16 y 20, y un vocabulario de borrador de 49.152 token ids. No se menciona en la informacion disponible si hubo RLHF, DPO u otras fases de alineamiento en el modelo base.

## Capacidades

- Generacion de texto y razonamiento en modo normal y con modo thinking (etiquetas think).
- Comprension de imagenes (pipeline image-text-to-text), con lectura de texto pequeno en imagenes inferior a la del modelo de 35B.
- Soporte de tool calling y function calling, con calibracion especifica para sesiones de agente.
- Razonamiento multi-paso y sesiones de agente.
- Capacidades multilingues: calibracion y evaluacion en 30 idiomas, con pruebas documentadas en ingles y ucraniano.
- Decodificacion especulativa integrada (capa MTP) y opcional (DFlash2).
- Add-on opcional de "menos rechazos" (refusal) que modifica las activaciones en las capas 10-21 para reducir negativas del modelo.
- API local de Geode con opcion `fewer_refusals`.

## Casos de uso

- Asistente personal offline en Android: el modelo se ejecuta integramente en el telefono sin conexion ni cuenta, adecuado para consultas de texto y razonamiento general con 4-6 GB de RAM.
- Descripcion y analisis de imagenes en el dispositivo: gracias al codificador de vision incluido en el pack, se pueden procesar fotos y capturas sin enviar datos a la nube, util para accesibilidad o extraccion de informacion de documentos fotografiados.
- Automatizacion de tareas con tool calling en movil: el modelo soporta function calling y sesiones de agente, lo que permite integrarlo en flujos locales que invoquen APIs del sistema o aplicaciones.
- Traduccion y asistencia multilingue ligera: la calibracion en 30 idiomas y las pruebas en ucraniano e ingles lo hacen util para traduccion basica en despliegues moviles.
- Prototipado de agentes locales: con la decodificacion especulativa MTP y la opcion de DFlash2, se pueden probar pipelines de agente con latencias de 42-54 tokens/s en Snapdragon 8 Elite.
- Investigacion sobre cuantizacion y alineacion: el add-on de refusal, con direccion calculada a partir de 320 prompts daninos y 320 inofensivos, sirve para estudiar la modificacion de comportamiento por activaciones (formato control-vector de llama.cpp).
- Uso en dispositivos de gama alta como banco de pruebas: modos NPU + GPU y NPU + CPU alcanzan ~734 y ~701 tokens/s de prompt en un RedMagic 10 Pro, lo que permite evaluar latencia de lectura de contexto largo en movil.

## Benchmarks y rendimiento

Calidad del pack Q4 frente al modelo BF16 (divergencia KL / coincidencia del token top-1):

| Tipo de texto | KL vs BF16 | Top-1 |
|---|---|---|
| Codigo | 0.023 | 93.6% |
| Documentos | 0.038 | 87.5% |
| Ingles | 0.042 | 87.0% |
| Otros idiomas | 0.034 | 92.5% |
| Sesion de agente | 0.158 | 89.9% |
| Tool use | 0.055 | 88.9% |
| Razonamiento | 0.035 | 90.3% |
| 30 idiomas | 0.058 | 90.6% |

Rendimiento en RedMagic 10 Pro (Snapdragon 8 Elite, 16 GB), prompt de 1.300 tokens y respuesta de 48 tokens con borradores MTP, una ejecucion por modo:

| Modo de ejecucion | Prompt (tokens/s) | Respuesta (tokens/s) |
|---|---|---|
| CPU | 159 | 53.1 |
| GPU | 225 | 48.6 |
| NPU | 366 | 44.0 |
| CPU + GPU | 228 | 50.4 |
| NPU + GPU | 734 | 53.0 |
| NPU + CPU | 701 | 54.5 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el pack Q4 ocupa 2,0 GB (1,86 GiB); se recomienda un telefono de 64 bits con 4-6 GB de RAM o mas.
- Aceleracion: NPU Hexagon en Snapdragon 8 Gen 2 y posteriores para lectura de prompt; GPU Adreno 7xx+ para escritura de respuesta; otros telefonos ejecutan en CPU.
- No cabe en GPU de consumidor de escritorio en el sentido habitual: el formato es propio de Geode y no carga en otros runtimes.
- Despliegue: exclusivamente mediante la aplicacion Geode para Android; no es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 42-54 tokens/s de respuesta y 155-734 tokens/s de prompt segun modo en Snapdragon 8 Elite; los numeros varian ~15% con la temperatura del telefono.
- Add-ons opcionales: refusal (108 KB) y DFlash2 (263 MB), no incluidos en la descarga base.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Geode-Qwen3.5-2B (este) | 24.576 | no disponible | Apache-2.0 | Solo Geode Android | Pack Q4 de 2,0 GB, multimodal, formato propio |
| Qwen/Qwen3.5-2B (base) | 2B (dato de safetensors no disponible en la informacion) | no disponible | Apache-2.0 | Hugging Face, BF16 | Modelo original sin cuantizar |
| Geode-Qwen3.6-35B-A3B | 35B (A3B) | no disponible | Apache-2.0 | Solo Geode Android | Misma familia, mayor calidad y memoria |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo base es pequeno (2B) y "sabe y razona mucho menos" que el Qwen3.6-35B-A3B, segun la propia model card.
- La lectura de texto pequeno en imagenes es peor que la del modelo de 35B.
- El pack esta en formato propio de Geode: no es GGUF y no carga en otros runtimes, lo que limita su portabilidad.
- El add-on de refusal elimina un comportamiento de seguridad del modelo; el usuario es responsable del contenido generado con el interruptor activado.
- La calibracion de cuantizacion incluye ucraniano e ingles, pero no se detalla la cobertura completa de los 30 idiomas ni el rendimiento por idioma.
- No se han publicado resultados de benchmarks estandar en la informacion disponible, por lo que la evaluacion de capacidades se basa en metricas de fidelidad de cuantizacion.
- Las velocidades medidas corresponden a un unico dispositivo (RedMagic 10 Pro) y varian con la temperatura.
- No se especifica la longitud de contexto soportada.

## Enlaces

- Hugging Face: https://huggingface.co/Maximilian228/Geode-Qwen3.5-2B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.5-2B/blob/main/LICENSE
- Aplicacion Geode: https://geode.tifu.xyz
- Modelo hermano Geode-Qwen3.6-35B-A3B: https://huggingface.co/Maximilian228/Geode-Qwen3.6-35B-A3B
- Drafter DFlash2: https://huggingface.co/rasyosef/Qwen3.5-2B-DFlash2
