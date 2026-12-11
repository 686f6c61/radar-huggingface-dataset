# CaryPalmer/Kintsugi-27B

## Resumen

Kintsugi-27B es una cuantización extrema del modelo Qwen3.8-27B (desarrollado originalmente por el equipo Qwen de Alibaba) publicada por el usuario independiente CaryPalmer. El modelo comprime los pesos del original a 2,47 bits por peso, lo que permite ejecutar un modelo de 27.000 millones de parámetros con una ventana de contexto completa de 262.144 tokens en una única GPU de 12 GB. La relevancia de esta ficha radica en que demuestra que es posible mantener el rendimiento de un modelo grande en tareas de agente, uso de herramientas y contexto largo con una huella de memoria muy reducida.

La model card reporta resultados que igualan el BF16 de referencia en tareas de agente de AppWorld (294/336 frente a 293/336, p = 0,88) y superan ligeramente al BF16 en BFCL v3 multi-turno (507/800 frente a 461/800). También documenta pruebas de recuperación de información a 245.000 tokens y de persistencia de reglas de sistema tras trazas de agente de hasta 237.000 tokens. El modelo se distribuye bajo licencia Apache-2.0 y está pensado para despliegue local en GPUs de consumo y Apple Silicon.

El repositorio ocupa 22,2 GB e incluye pesos en formato GGUF. El dato de parámetros totales en safetensors que figura en Hugging Face (6.758.409.216) no coincide con el tamaño nominal de 27B del modelo base, por lo que se indica como no disponible en la tabla de especificaciones para evitar confusiones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.8-27B); no se detalla en la informacion disponible |
| Parametros totales | 27B (nominal, segun el nombre y el modelo base); el dato de safetensors (6.758.409.216) no es coherente con el nominal |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | 2,47 bits por peso (mezcla de matrices a 2 y 3 bits, asignacion L0xRE-V2); cabeza de salida a 8 bits; formato GGUF |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (`Kintsugi-27B-12G.gguf`); repositorio de 22,2 GB |

## Arquitectura y entrenamiento

El modelo es una cuantización post-entrenamiento de Qwen3.8-27B, no un modelo entrenado desde cero. Cada matriz de pesos se ajustó de forma independiente a partir de los pesos BF16 originales, con ajustes fijos y sin muestreo de semillas. La selección del ajuste se hizo exclusivamente minimizando la divergencia KL respecto al BF16, nunca optimizando una puntuación de tarea. La cabeza de salida se cuantizó a 8 bits, también elegida por KL. La asignación de bits (qué matrices reciben 2 bits y cuáles 3) proviene de la asignación publicada L0xRE-V2 de YourHighnessLA, usada tal cual.

La model card declara un protocolo explícito contra el sobreajuste: cada parte del archivo se fijó antes de ejecutar las pruebas de tarea, y se marcan qué conjuntos se usaron para tomar decisiones ("held-out", "fresh seeds" o "gate/development"). No se documenta en la información disponible el número de tokens de entrenamiento del modelo base, la composición del dataset ni si hubo RLHF/DPO, ya que esos datos corresponden al Qwen3.8-27B original y no se reproducen aquí. Como innovaciones del empaquetado se mencionan decodificación especulativa (MTP), mecanismo de lookup y un proyector opcional para imágenes compatible con llama.cpp.

## Capacidades

- Generación de texto conversacional multi-turno.
- Razonamiento con niveles de esfuerzo configurables: `medium` (por defecto), `xhigh` y `low` mediante la variable `KINTSUGI_EFFORT`.
- Uso de herramientas y function calling multi-turno, validado en BFCL v3 (507/800).
- Tareas de agente multi-paso, validado en AppWorld (294/336).
- Contexto largo: recuperación de agujas y copia exacta de código a 245.000 tokens (24/24 y 20/20).
- Persistencia de reglas de sistema tras trazas de agente largas (5/5 reglas mantenidas hasta 237.000 tokens).
- Generación de código, con HumanEval en modo de pensamiento medio (161/164).
- Capacidad de visión opcional mediante un proyector externo (19/20 en el conjunto de prueba de imágenes).
- Compatibilidad con harnesses de codificación: Claude Code, OpenAI Codex, Pi y OpenCode (5/6 tareas cada uno, sin llamadas a herramientas malformadas).
- API compatible con OpenAI en `http://127.0.0.1:8080/v1`.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Agentes autónomos en local: el modelo puede ejecutar tareas de agente multi-paso (estilo AppWorld) en una sola GPU de 12 GB, lo que permite montar entornos de agente sin depender de la nube y con la ventana de 262.144 tokens para mantener trazas largas.
- Asistentes de codificación integrados en el IDE: al funcionar con Claude Code, Codex, Pi y OpenCode y exponer una API compatible con OpenAI, se puede apuntar cualquier harness de programación a `http://127.0.0.1:8080/v1` y usarlo para autocompletar, refactorizar y revisar código en local.
- Análisis de repositorios y documentos extensos: con 262.144 tokens de contexto y buena recuperación a 245.000 tokens, es adecuado para resumir codebases, contratos o informes largos en una sola pasada sin trocear.
- Atención al cliente automatizada con reglas de negocio: la prueba de persistencia de reglas (5/5 hasta 237.000 tokens) indica que puede mantener instrucciones de sistema estables en conversaciones muy largas, útil para soporte multi-turno con políticas fijas.
- Procesamiento de imágenes con el proyector opcional: para tareas de descripción, extracción de datos de capturas o clasificación visual ligera, usando el proyector Q8_0 de Qwen con llama.cpp.
- Despliegue en estaciones de trabajo con GPU de consumo: en RTX 20/30/40/50 de 12 GB o más, permite servir un modelo de 27B con contexto completo para prototipado y pruebas internas sin infraestructura dedicada.
- Restauración de conversaciones largas: la recuperación de una conversación guardada de 245.000 tokens en 2,8 s facilita sesiones persistentes de agente con estado reanudable.

## Benchmarks y rendimiento

| Prueba | Resultado | Conjunto |
|---|---|---|
| AppWorld, tareas de agente (semillas 102 y 103) | 294/336 (BF16 en su propio setup: 293; p = 0,88) | Semillas nuevas |
| BFCL v3, uso de herramientas multi-turno, 800 entradas | 507/800 frente a BF16 461 en el mismo setup (+46, p = 0,0006) | Segundo pase sobre las mismas entradas |
| Persistencia de reglas tras hasta 237k tokens de traza | 5/5 mantenidas, sin degradación | Sí (held-out) |
| HumanEval (pensamiento medio) | 161/164 | Puerta de release (>= 158) |
| Agujas + copias exactas de código a 245k tokens | 24/24 y 20/20 | Puerta de release |
| Fidelidad a BF16 (golden set público, primera mitad) | top-1 90,8 %, KL media 0,058, ratio PPL 1,035 | No (ajustes elegidos en esta mitad) |
| Decodificación en RTX 4070 a 64k / 117k / 200k / 245k (MTP + lookup) | 67 / 59 / 49 / 31 tokens por segundo | Velocidad |
| Restauración de conversación guardada de 245k tokens | 2,8 s | Velocidad |
| Claude Code, OpenAI Codex, Pi, OpenCode | 5/6 tareas cada uno, sin llamadas malformadas | No (conjunto de desarrollo) |
| Imágenes (proyector opcional) | 19/20 (llama.cpp stock con Q8_0 de Qwen y el mismo proyector: 19/20) | No (conjunto de la función de imagen) |

## Requisitos de hardware

- VRAM estimada: el archivo principal `Kintsugi-27B-12G.gguf` está diseñado para caber en 12 GB, incluyendo la ventana de 262.144 tokens con caché K/V en f16.
- GPUs recomendadas: NVIDIA RTX 20/30/40/50 con 12 GB o más; NVIDIA H100/H200 (Hopper) soportadas desde la versión 1.1.2 del bundle; Apple Silicon (probado en M5 Max de 48 GB; Macs de 16 GB y M1-M4 sin probar).
- Cabe en GPU de consumo: sí, en RTX 20/30/40/50 de 12 GB o más.
- Opciones de despliegue: bundle oficial con `start-server.ps1` (Windows) o `start-server.sh` (Linux) que expone API compatible con OpenAI; kit para Mac (`./run.sh serve`); llama.cpp (usado para el proyector de imágenes); no se mencionan vLLM, TGI ni Ollama en la información disponible.
- Requisitos de software: driver NVIDIA 580+ en Windows, 570+ en Linux, glibc 2.34+ (Ubuntu 22.04/24.04).
- Latencia y throughput: 67 tokens/s a 64k, 59 a 117k, 49 a 200k y 31 a 245k en una RTX 4070; restauración de una conversación de 245k tokens en 2,8 s.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kintsugi-27B | 27B (nominal) | 262.144 | 2,47 bits (GGUF) | Apache-2.0 | Hugging Face + GitHub Releases |
| Qwen3.8-27B (BF16) | 27B | 262.144 (según modelo base) | BF16 | Apache-2.0 (según modelo base) | Hugging Face |
| Kintsugi-27B (BF16 de referencia en sus pruebas) | 27B | 262.144 | BF16 | Apache-2.0 | No es un artefacto separado; se usa como referencia |

La comparación directa más relevante es con el Qwen3.8-27B en BF16: Kintsugi iguala el rendimiento en AppWorld, supera en BFCL v3 en el mismo setup y mantiene la fidelidad de distribución (KL 0,058, ratio PPL 1,035) a una fracción del tamaño. No se dispone en la información proporcionada de datos de otros modelos comparables de la misma categoría (por ejemplo, otras cuantizaciones de 2 bits de modelos de 27B) para ampliar la tabla.

## Limitaciones y advertencias

- La cuantización a 2,47 bits introduce una pérdida de fidelidad respecto al BF16 (top-1 90,8 % en el golden set); tareas sensibles a pequeños errores de pesos pueden degradarse.
- Los resultados de benchmarks son en gran parte conjuntos de puerta o desarrollo, no evaluaciones independientes en tareas nuevas; la propia model card advierte que demuestran que el archivo funciona, no que el resultado se traslade a tareas nuevas.
- El dato de parámetros en safetensors (6.758.409.216) no coincide con el tamaño nominal de 27B; conviene verificar el artefacto antes de desplegarlo en producción.
- Idiomas soportados no documentados; el comportamiento multilingüe no está validado en la información disponible.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se documentan mitigaciones específicas.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero se debe conservar el aviso de licencia y atribuir el modelo base Qwen3.8-27B y la asignación de bits L0xRE-V2 de YourHighnessLA.
- Soporte de hardware limitado: Macs de 16 GB y M1-M4 sin probar; se requiere driver NVIDIA reciente y glibc 2.34+ en Linux.
- La función de imágenes depende de un proyector externo (Q8_0 de Qwen) y de llama.cpp; no es una capacidad nativa del archivo GGUF.

## Enlaces

- Hugging Face: https://huggingface.co/CaryPalmer/Kintsugi-27B
- Repositorio GitHub: https://github.com/professorpalmer/Kintsugi-27B
- Releases (bundles Windows/Linux): https://github.com/professorpalmer/Kintsugi-27B/releases/latest
- Metodología de benchmarks: https://github.com/professorpalmer/Kintsugi-27B/blob/main/benchmarks/README.md
- Detalle BFCL: https://github.com/professorpalmer/Kintsugi-27B/blob/main/benchmarks/bfcl/README.md
- Estudio de persistencia en profundidad: https://github.com/professorpalmer/Kintsugi-27B/blob/main/research/persistence-at-depth/README.md
- Configuración de harnesses: https://github.com/professorpalmer/Kintsugi-27B/blob/main/harnesses/README.md
- Guía del bundle: https://github.com/professorpalmer/Kintsugi-27B/blob/main/bundle/README.md
- Guía para Mac: https://github.com/professorpalmer/Kintsugi-27B/blob/main/mac/README.md
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
