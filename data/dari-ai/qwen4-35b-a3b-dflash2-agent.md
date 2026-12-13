# dari-ai/Qwen4-35B-A3B-DFlash2-Agent

## Resumen

Qwen4-35B-A3B-DFlash2-Agent es un modelo borrador (draft model) de decodificacion especulativa DFlash 2, disenado para acelerar la inferencia del modelo objetivo Qwen/Qwen4-35B-A3B. No es un modelo generativo autonomo, sino un componente auxiliar que propone varios tokens por paso que el modelo objetivo verifica en paralelo, reduciendo la latencia de decodificacion sin alterar la salida final. Lo desarrolla el usuario dari-ai y deriva por fine-tuning de RadixArk/Qwen4-35B-A3B-Dflash2.

El modelo comparte arquitectura, configuracion y nombres de tensores con el borrador publicado, por lo que funciona como reemplazo directo donde este se cargue. Se ha especializado en texto generado por el propio Qwen4-35B-A3B, con peso hacia turnos de agentes de codigo y llamadas a herramientas.

Su relevancia practica es la mejora de velocidad en cargas de trabajo de agentes: sobre 430 secuencias retenidas, eleva los tokens aceptados por ronda de 3,41 a 5,58 en turnos de agente y de 3,20 a 5,25 en llamadas a herramientas respecto al borrador publicado originalmente. El repo pesa 1,6 GB y la licencia es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DFlash 2 (modelo borrador de decodificacion especulativa); 7 borradores por bloque |
| Parametros totales | 395.158.784 (segun safetensors) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un borrador DFlash 2 entrenado con SpecForge, con 7 borradores por bloque y un termino KL hacia las probabilidades top-32 del siguiente token del modelo objetivo. La proyeccion de las caracteristicas del objetivo y su norma permanecen congeladas durante el entrenamiento. Comparte arquitectura, configuracion y nombres de tensores con el borrador publicado, lo que garantiza compatibilidad directa.

Los datos son texto on-policy generado por Qwen4-35B-A3B: bucles de agente sobre repositorios de codigo abierto con tres conjuntos de herramientas, llamadas a herramienta individuales, codigo, ediciones y chat. En total, 19.724 secuencias y 24,7 millones de tokens. El entrenamiento consta de 6.000 pasos en una sola H100, con una media movil exponencial (EMA) de los pesos y una ligera atraccion hacia los pesos iniciales. El codigo de entrenamiento esta en `training/qwen4_dflash` del repositorio Dari Inference.

## Capacidades

- Propuesta especulativa de tokens para acelerar la decodificacion del modelo objetivo Qwen4-35B-A3B.
- Especializacion en turnos de agente de codigo y llamadas a herramientas (tool calls).
- Cobertura de codigo, ediciones de codigo y conversacion general.
- Salida identica al texto greedy del modelo objetivo (la verificacion la realiza el modelo objetivo).
- Compatible como reemplazo directo del borrador publicado (mismos tensores y configuracion).
- No genera texto de forma autonoma: requiere el modelo objetivo y un motor de decodificacion especulativa (Dari Inference).

## Casos de uso

- Aceleracion de agentes de codigo: integrado en Dari Inference, reduce la latencia de bucles multi-turno de agentes sobre repositorios; en un bucle de 12 turnos en un M5 Pro se obtienen 9,4 ms por token frente a 10,6 ms con el borrador publicado.
- Servidores de inferencia interactiva: al aumentar los tokens aceptados por ronda (5,58 en turnos de agente), disminuye el tiempo hasta la respuesta completa en asistentes conversacionales que usan Qwen4-35B-A3B.
- Pipelines de generacion de codigo: mejora el throughput en tareas de escritura y edicion de codigo (4,44 y 5,91 tokens aceptados por ronda respectivamente), adecuado para herramientas de autocompletado o refactorizacion.
- Despliegue en hardware Apple Silicon: en un M4 Pro se alcanzan 121,5 tokens por segundo de media en siete prompts de codigo, prosa, listas y turnos de agente, frente a 106,8 con el borrador publicado.
- Entornos con presupuesto de GPU limitado: al ser un borrador pequeno (395 M parametros, 1,6 GB), se puede alojar junto al modelo objetivo en la misma GPU sin un coste de memoria elevado.
- Sustitucion directa en infraestructuras existentes: cualquier motor que cargue el borrador publicado puede cargar este modelo sin cambios de configuracion.

## Benchmarks y rendimiento

Tokens aceptados por ronda sobre siete borradores, evaluados en 430 secuencias retenidas:

| Tipo | Publicado | Version anterior | Este modelo |
|---|---|---|---|
| Turnos de agente | 3,41 | 5,53 | 5,58 |
| Llamadas a herramienta | 3,20 | 5,05 | 5,25 |
| Chat | 2,73 | 2,77 | 2,79 |
| Codigo | 4,39 | 4,42 | 4,44 |
| Ediciones | 5,79 | 5,85 | 5,91 |

Rendimiento de decodificacion medido por el autor:

| Entorno | Metrica | Este modelo | Borrador publicado |
|---|---|---|---|
| M5 Pro, bucle de agente de 12 turnos | ms por token | 9,4 | 10,6 |
| M4 Pro, 7 prompts | tokens por segundo (media) | 121,5 | 106,8 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,6 GB en el formato safetensors del repo; debe sumarse la memoria del modelo objetivo Qwen4-35B-A3B.
- GPU de entrenamiento: una sola H100 para 6.000 pasos.
- GPU recomendadas: H100 para entrenamiento; para inferencia, cualquier GPU que aloje el modelo objetivo (A100, H100) mas el borrador.
- Consumer GPU: el borrador en si es ligero, pero depende de la viabilidad del modelo objetivo en la misma GPU.
- Apple Silicon: probado en M5 Pro (9,4 ms por token) y M4 Pro (121,5 tokens por segundo).
- Opciones de despliegue: Dari Inference (soporte nativo, descarga conjunta con `dari-inference pull qwen4-35b-a3b`); descarga manual con `hf download`. No se documenta soporte para vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput: ver tabla de benchmarks.

## Comparativa con modelos similares

| Modelo | Parametros | Funcion | Tokens aceptados (agente) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-DFlash2-Agent (este) | 395 M | Borrador DFlash 2 especializado en agentes | 5,58 | Apache-2.0 | Hugging Face |
| RadixArk/Qwen4-35B-A3B-Dflash2 (publicado) | no disponible | Borrador DFlash 2 general | 3,41 | Apache-2.0 | Hugging Face |
| Version anterior (revision 57c0159f) | no disponible | Borrador DFlash 2 previo | 5,53 | Apache-2.0 | Hugging Face |

No se dispone de datos sobre otros borradores de decodificacion especulativa comparables en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo generativo autonomo: solo funciona como borrador junto a Qwen4-35B-A3B y un motor de decodificacion especulativa compatible.
- Su utilidad esta acotada a la aceleracion; no aporta capacidades nuevas respecto al modelo objetivo.
- El sesgo esta condicionado por los datos on-policy generados por Qwen4-35B-A3B, con enfasis en agentes de codigo y llamadas a herramienta; el rendimiento en otros dominios (chat: 2,79 tokens aceptados por ronda) es menor.
- Las ganancias de velocidad dependen del hardware y del tipo de carga; las cifras publicadas son mediciones del autor en M4 Pro y M5 Pro.
- Idiomas y contexto no documentados: no se especifica cobertura multilingue ni longitud de contexto del borrador.
- Licencia Apache-2.0, permisiva para uso comercial, heredada del modelo del que deriva.
- No se documenta soporte en motores distintos de Dari Inference; la compatibilidad con vLLM, TGI u otros no esta confirmada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dari-ai/Qwen4-35B-A3B-DFlash2-Agent
- Modelo base (fine-tune): https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Revision concreta del modelo base: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2/tree/162f0a55c9d0649a91eaf7d4514df15f6c5c95c8
- Modelo objetivo: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio Dari Inference (codigo de entrenamiento `training/qwen4_dflash`): https://github.com/mupt-ai/dari-inference
