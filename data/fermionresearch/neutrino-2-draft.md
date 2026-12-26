# FermionResearch/Neutrino-2-Draft

## Resumen

Neutrino-2-Draft es una cabeza de decodificacion especulativa de 131 MB desarrollada por FermionResearch para acelerar la inferencia de su modelo base Neurino-2. No es un modelo autonomo: actua como borrador que propone tokens candidatos que Neutrino-2 verifica antes de aceptarlos, manteniendo la salida identica a la del modelo base bajo decodificacion greedy y por muestreo.

Su relevancia practica es notable en hardware de consumo: en un MacBook Air M5 de 16 GB sin ventilador, eleva el rendimiento de Neutrino-2 de 50,3 tok/s a 102,1 tok/s sostenidos (picos de hasta 150 tok/s) en tareas de salida estructurada, con una aceptacion media de 3,27 tokens por paso. La cabeza se retira automaticamente por encima de 32.768 tokens de contexto, de modo que una sesion completa de 131K tokens permanece en 6,3-6,5 GB de RAM.

Publicada el 23 de diciembre de 2026, acumula 5.570 descargas en sus primeros dias. Se distribuye bajo la Fermion Community License 1.1, con pesos en formato propietario `.weights` (no safetensors ni GGUF) y soporte para Apple Silicon y NVIDIA GPUs mediante la CLI `fermion`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cabeza de decodificacion especulativa (draft head) sobre modelo transformer base Neutrino-2 |
| Parametros totales | no disponible (pesos de 131-137 MB; numero de parametros no declarado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Hasta 32.768 tokens como cabeza activa; se desactiva por encima de 32.768 tokens (el modelo base soporta hasta 131K) |
| Tipos de cuantizacion | no disponible (pesos propietarios `.weights`, no se documentan cuantizaciones) |
| Idiomas soportados | no disponible |
| Licencia | Fermion Community License 1.1 (`other`) |
| Formato de pesos | Propietario `.weights` (tres ficheros: mac-v4, mac y server) |

## Arquitectura y entrenamiento

Neutrino-2-Draft es una cabeza de decodificacion especulativa disenada para emparejarse con FermionResearch/Neutrino-2. Opera generando borradores de tokens que el modelo target verifica de forma sin perdidas (lossless) en todas las longitudes de borrador probadas (M=1..16), garantizando que la salida final permanezca inalterada tanto en decodificacion greedy como por muestreo. En ejecuciones reales alcanza una aceptacion media de 3,27 tokens por paso.

Los detalles de entrenamiento del borrador (datos, tokens, procedimiento de destilacion o alineacion) no estan disponibles en la informacion proporcionada. Se documenta que la cabeza coopera con Fermion-KV, el mecanismo de gestion de cache del ecosistema Fermion, y que se desactiva por encima de 32.768 tokens de contexto para evitar sobrecoste de memoria en sesiones largas.

## Capacidades

- Aceleracion de inferencia mediante decodificacion especulativa con verificacion sin perdidas del modelo target.
- Mantenimiento de la salida identica bajo decodificacion greedy y por muestreo (M=1..16 longitudes de borrador).
- Aceptacion media de 3,27 tokens por paso en ejecuciones reales.
- Desactivacion automatica por encima de 32.768 tokens para preservar el presupuesto de memoria (6,3-6,5 GB en sesiones de 131K).
- Compatibilidad con Apple Silicon (MacBook Air M5, 16 GB, sin ventilador) y NVIDIA GPUs (fichero `server`).
- Integracion con el ecosistema Fermion: CLI `fermion` y Collider.
- No soporta tool calling, vision, audio ni modos de razonamiento propios: su funcion es exclusivamente acelerar al modelo base.

## Casos de uso

- Aceleracion de inferencia en portatiles Apple Silicon: en un MacBook Air M5 de 16 GB sin ventilador, la cabeza eleva Neutrino-2 de 50,3 a 102,1 tok/s en salida estructurada, lo que hace viable la generacion interactiva en equipos de consumo sin sacrificar calidad.
- Generacion de salida estructurada (JSON, esquemas) en produccion: el caso de mayor rendimiento documentado (102,1 tok/s), adecuado para pipelines que requieren respuestas con formato estricto y baja latencia.
- Razonamiento matematico asistido: 80,5 tok/s en tareas de matematicas con la cabeza activa, util para tutoria o resolucion de problemas en local.
- Sesiones de contexto largo en memoria contenida: con Fermion-KV a 32K mantiene 98,9 tok/s y la cabeza se retira por encima de 32.768 tokens, permitiendo sesiones de 131K en 6,3-6,5 GB de RAM.
- Despliegue en servidor NVIDIA: el fichero `neutrino-2-draft-server.weights` habilita la aceleracion en GPUs NVIDIA con la version 0.3.25 o posterior de `fermion-research`, para una conversacion simultanea.
- Evaluacion comparativa A/B de latencia: la CLI permite alternar `--no-spec` y modo con cabeza para medir el impacto real de la decodificacion especulativa en el propio flujo de trabajo.
- Investigacion en decodificacion especulativa: al ser una cabeza pequena (131 MB) con verificacion sin perdidas documentada, sirve como referencia reproducible para estudiar aceptacion de borradores y trade-offs de memoria.

## Benchmarks y rendimiento

Rendimiento medido en un MacBook Air M5 (16 GB, sin ventilador) con Neutrino-2:

| Tarea | Con la cabeza (tok/s) | Sin la cabeza (tok/s) |
|---|---:|---:|
| Salida estructurada | 102,1 | 50,3 |
| Salida estructurada con Fermion-KV a 32K | 98,9 | no disponible |
| Matematicas | 80,5 | no disponible |
| Picos (bursts) | hasta 150 | no disponible |

Metricas adicionales documentadas: aceptacion media de 3,27 tokens por paso; verificacion sin perdidas para M=1..16; memoria de 6,3-6,5 GB en sesiones de 131K tokens. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM: la cabeza pesa 131-137 MB; el consumo total depende de Neutrino-2. En MacBook Air M5 de 16 GB, una sesion de 131K tokens ocupa 6,3-6,5 GB de RAM.
- GPU Apple Silicon: soportada de forma nativa (`neutrino-2-draft-mac-v4.weights` para `fermion-research` 0.3.23+, `neutrino-2-draft-mac.weights` para 0.3.22 y anteriores).
- GPU NVIDIA: soportada mediante `neutrino-2-draft-server.weights` con `fermion-research` 0.3.25+ (una conversacion a la vez). Modelos concretos de GPU no disponibles.
- Cabe en GPU de consumo: si, documentado en MacBook Air M5 de 16 GB sin ventilador.
- Opciones de despliegue: CLI `fermion` (`fermion chat neutrino-2` con cabeza, `--no-spec` sin ella) y Collider. No se mencionan vLLM, llama.cpp, Ollama ni TGI; los pesos `.weights` son propietarios.
- Latencia y throughput: 102,1 tok/s sostenidos y picos de 150 tok/s en salida estructurada en M5; 98,9 tok/s con Fermion-KV a 32K; 80,5 tok/s en matematicas.

## Comparativa con modelos similares

No se dispone de datos de cabezas de decodificacion especulativa comparables en la informacion proporcionada. La comparacion natural es con Neutrino-2 sin la cabeza, unica alternativa documentada:

| Modelo | Parametros | Contexto | Rendimiento (M5, salida estructurada) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Neutrino-2 + Neutrino-2-Draft | Cabeza de 131 MB sobre base | 131K (cabeza activa hasta 32K) | 102,1 tok/s | Fermion Community License 1.1 | Hugging Face + CLI `fermion` |
| Neutrino-2 sin cabeza | Base | 131K | 50,3 tok/s | Fermion Community License 1.1 | Hugging Face + CLI `fermion` |

Otros borradores especulativos (p. ej. EAGLE, Medusa) no aparecen en la informacion disponible.

## Limitaciones y advertencias

- Licencia restrictiva: Fermion Community License 1.1 es gratuita solo para investigacion, educacion, uso personal y organizaciones con ingresos inferiores a 1 millon de USD y financiacion captada inferior a 1 millon de USD; por encima se requiere licencia comercial.
- Dependencia total del modelo base: no funciona de forma autonoma; requiere Neutrino-2 y la version adecuada de `fermion-research` segun el fichero de pesos.
- Contexto efectivo de aceleracion limitado a 32.768 tokens: por encima de ese umbral la cabeza se desactiva y el rendimiento vuelve al del modelo base.
- Un solo conversation a la vez en el fichero `server` para NVIDIA GPUs.
- Formato de pesos propietario `.weights`: no es compatible con ecosistemas estandar como GGUF, safetensors, vLLM o llama.cpp, lo que limita la portabilidad.
- Idiomas soportados no declarados en la informacion disponible.
- Riesgo de alucinacion y sesgos: no documentados para la cabeza; la verificacion sin perdidas garantiza que la salida coincide con la del modelo base, por lo que los sesgos y alucinaciones heredados de Neutrino-2 no se corrigen.
- Los datos de rendimiento provienen de un unico entorno (MacBook Air M5, 16 GB); el rendimiento en NVIDIA GPUs no esta cuantificado.

## Enlaces

- Hugging Face: https://huggingface.co/FermionResearch/Neutrino-2-Draft
- Modelo base: https://huggingface.co/FermionResearch/Neutrino-2
- Licencia comercial y despliegue: https://www.fermionresearch.com/deploy
- Fichero LICENSE.md y NOTICE: incluidos en el repositorio de Hugging Face
- Paquete Python: `pip install -U fermion-research`
