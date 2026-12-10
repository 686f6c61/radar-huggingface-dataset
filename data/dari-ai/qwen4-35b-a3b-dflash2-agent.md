# dari-ai/Qwen4-35B-A3B-DFlash2-Agent

## Resumen

Qwen4-35B-A3B-DFlash2-Agent es un modelo borrador (draft model) para decodificación especulativa del tipo DFlash 2, diseñado para acelerar la inferencia del modelo objetivo Qwen/Qwen4-35B-A3B. Lo desarrolla el usuario dari-ai y se obtiene por fine-tuning del borrador publicado RadixArk/Qwen4-35B-A3B-Dflash2 sobre texto generado por el propio Qwen4-35B-A3B, con un sesgo deliberado hacia turnos de agentes de código y llamadas a herramientas. No es un modelo de chat autónomo: es un componente de aceleración que predice varios tokens por paso para que el modelo objetivo los verifique en paralelo.

La relevancia del modelo está en su especialización: mantiene la misma arquitectura, configuración y nombres de tensores que el borrador publicado, por lo que es un reemplazo directo (drop-in) en cualquier motor que ya cargue aquel. Según la model card, mejora la tasa de aceptación de tokens en turnos de agente (de 3,41 a 5,53 tokens aceptados por ronda sobre siete borradores) y en llamadas a herramientas (de 3,20 a 5,05), con mejoras marginales en chat, código y ediciones.

El repositorio pesa 0,8 GB y contiene 395.158.784 parámetros en safetensors, coherente con un borrador pequeño frente a los 35B totales (3B activos) del modelo objetivo. La licencia es Apache-2.0, igual que la del modelo del que deriva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DFlash 2 (modelo borrador para decodificación especulativa); misma arquitectura que RadixArk/Qwen4-35B-A3B-Dflash2 |
| Parametros totales | 395.158.784 |
| Parametros activos | no disponible (el modelo objetivo Qwen4-35B-A3B es MoE con 3B activos; el borrador no declara parámetros activos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un borrador DFlash 2 que predice siete drafts por bloque; el modelo objetivo verifica esos borradores y acepta un subconjunto por ronda. Durante el entrenamiento se congela la proyección de las características del modelo objetivo y su normalización, de modo que el borrador se ajusta sobre representaciones fijas del objetivo. El fine-tuning parte de RadixArk/Qwen4-35B-A3B-Dflash2 y conserva arquitectura, configuración y nombres de tensores, lo que garantiza compatibilidad directa con los motores que ya cargan el borrador publicado.

Los datos de entrenamiento son texto on-policy generado por Qwen4-35B-A3B: bucles de agente sobre repositorios de código abierto con tres conjuntos de herramientas, llamadas a herramientas individuales, código, ediciones y chat, con un total de 7.224 secuencias. El entrenamiento se realizó con el objetivo DFlash 2 (SpecForge) durante 3.000 pasos en una única H100, en aproximadamente 50 minutos. El código de entrenamiento está en `training/qwen4_dflash` del repositorio Dari Inference.

## Capacidades

- Predicción especulativa de tokens para acelerar la decodificación del modelo objetivo Qwen4-35B-A3B.
- Especialización en turnos de agente de código y llamadas a herramientas, donde la tasa de aceptación mejora de forma notable.
- Rendimiento prácticamente equivalente al borrador publicado en chat, código y ediciones.
- Compatibilidad drop-in: mismos nombres de tensores y configuración que el borrador publicado.
- Integración por defecto en Dari Inference mediante `dari-inference pull qwen4-35b-a3b`.
- No genera texto de forma autónoma; su función es proponer tokens que el modelo objetivo valida.

## Casos de uso

- Aceleración de agentes de código en producción: el borrador eleva la aceptación media a 5,53 tokens por ronda en turnos de agente, lo que reduce el número de pasos de decodificación en bucles largos de edición y ejecución de herramientas.
- Servidores de inferencia con llamadas a herramientas frecuentes: con 5,05 tokens aceptados por ronda en tool calls, encaja en asistentes que consultan APIs o ejecutan funciones de forma iterativa.
- Despliegue en estaciones de trabajo con Apple Silicon: la model card reporta 9,3 ms por token frente a 10,3 ms del borrador publicado en un bucle de agente de 12 turnos sobre un M5 Pro, lo que lo hace útil para entornos de desarrollo locales.
- Sustitución directa en pipelines existentes: al conservar tensores y configuración, se puede reemplazar el borrador publicado sin cambios en el motor de inferencia.
- Reducción de coste en clústeres GPU: al aumentar los tokens aceptados por ronda, disminuye el número de pasos del modelo objetivo y, por tanto, el cómputo por respuesta en cargas de agente.
- Evaluación de decodificación especulativa: sirve como referencia para medir el impacto de un fine-tuning especializado en la tasa de aceptación frente a un borrador genérico.

## Benchmarks y rendimiento

Tokens aceptados por ronda sobre siete borradores, evaluados en 430 secuencias reservadas:

| Tipo | Borrador publicado | Este modelo |
|---|---|---|
| Turnos de agente | 3,41 | 5,53 |
| Llamadas a herramientas | 3,20 | 5,05 |
| Chat | 2,73 | 2,77 |
| Código | 4,39 | 4,42 |
| Ediciones | 5,79 | 5,85 |

Latencia reportada: en un M5 Pro, un bucle de agente de código de 12 turnos (primer prompt de 9.071 tokens, seguido de llamadas a herramientas y una respuesta de 650 tokens) tarda 9,3 ms por token con este borrador y 10,3 ms con el publicado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 395 millones de parámetros en safetensors y un repositorio de 0,8 GB, el borrador en precisión nativa ocupa menos de 1 GB, aunque hay que sumar la memoria del modelo objetivo Qwen4-35B-A3B.
- GPU recomendadas: no disponibles en la información proporcionada; el entrenamiento se realizó en una H100.
- Compatibilidad con GPU de consumo: no confirmada en la información disponible; el borrador por sí solo es pequeño, pero depende del modelo objetivo.
- Opciones de despliegue: Dari Inference (soporte por defecto); cualquier motor que cargue el borrador publicado RadixArk/Qwen4-35B-A3B-Dflash2 debería aceptarlo por compatibilidad de tensores.
- Latencia y throughput: 9,3 ms por token en M5 Pro en el escenario descrito; no hay datos de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Función | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dari-ai/Qwen4-35B-A3B-DFlash2-Agent | 395.158.784 | no disponible | Borrador DFlash 2 especializado en agentes | Apache-2.0 | Hugging Face |
| RadixArk/Qwen4-35B-A3B-Dflash2 | no disponible | no disponible | Borrador DFlash 2 genérico (modelo base) | no disponible | Hugging Face |
| Qwen/Qwen4-35B-A3B | 35B totales, 3B activos | no disponible | Modelo objetivo MoE | no disponible | Hugging Face |

## Limitaciones y advertencias

- No es un modelo de generación autónoma: sin el modelo objetivo Qwen4-35B-A3B no produce respuestas útiles.
- Los datos de entrenamiento se sesgan hacia turnos de agente y llamadas a herramientas; la mejora en chat es marginal (2,73 a 2,77) y podría no justificar el cambio en cargas puramente conversacionales.
- Las métricas de aceptación proceden de 430 secuencias reservadas y de un único escenario de latencia en M5 Pro; no hay datos de rendimiento en GPU ni en otros idiomas.
- No se declaran idiomas soportados ni longitud de contexto, lo que limita la planificación en despliegues multilingües o con ventanas largas.
- Al ser un fine-tuning sobre texto on-policy del propio modelo objetivo, puede heredar sesgos presentes en ese texto y en los repositorios de código utilizados.
- La licencia Apache-2.0 permite uso comercial, pero conviene verificar la licencia del modelo objetivo Qwen4-35B-A3B antes de desplegar el conjunto.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que la validación comunitaria es inexistente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dari-ai/Qwen4-35B-A3B-DFlash2-Agent
- Modelo base (borrador publicado): https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Modelo objetivo: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio Dari Inference: https://github.com/mupt-ai/dari-inference
