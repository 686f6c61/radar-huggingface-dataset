# maternion/MiniCPM5-15B-A2.5B-GGUF

## Resumen

MiniCPM5-15B-A2.5B-GGUF es la version cuantizada en formato GGUF del modelo MiniCPM5-15B-A2.5B, desarrollado por OpenBMB (ModelBest). Se trata de un modelo de lenguaje de tipo Mixture-of-Experts (MoE) disperso con 15.002.556.640 parametros totales y 2.500 millones de parametros activos por token, disenado especificamente para agentes que se ejecutan en dispositivo (on-device): telefonos moviles, PCs y entornos edge. Esta version GGUF, publicada por el usuario maternion, emplea cuantizacion dinamica con precision mixta por tensor para su uso con llama.cpp.

El modelo resuelve el problema de ejecutar agentes de codigo y de proposito general en local sin depender de la nube, manteniendo los datos privados en el dispositivo. Segun la model card, es compatible con harness de agentes como Codex, Claude Code, DeepSeek Harness y WorkBuddy, y alcanza 52 tokens/s en un iPhone 18 Pro Max sin restricciones de memoria (30 tokens/s con unos 3 GB de uso de memoria).

Su relevancia actual radica en su densidad de capacidad: la model card afirma que supera a Qwen3.6-35B-A3B en capacidad global con menos de la mitad de parametros totales, y que ocupa el primer puesto entre modelos de menos de 20B en el benchmark AA-Index con una puntuacion de 11. Ademas, la model card reporta nivel de medalla de oro en razonamiento matematico (CMO 2026 con 123/126 e IMO 2026 con 32 puntos, por encima del corte de oro de 29).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) disperso, transformer |
| Parametros totales | 15.002.556.640 (~15B) |
| Parametros activos | ~2.5B (A2.5B) |
| Longitud de contexto | no disponible (etiquetado como long-context en tags) |
| Tipos de cuantizacion | GGUF dinamico con precision mixta por tensor: IQ2_S, IQ2_M, IQ3_XXS, IQ3_S, IQ3_M, Q3_K_XL, IQ4_XS, IQ4_NL, Q4_K_M, Q4_K_XL, Q5_K_S, Q5_K_M, Q6_K, Q6_K_XL, Q8_K_XL (rango 2.84 a 8.50 bpw) |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

MiniCPM5-15B-A2.5B es un modelo MoE disperso de la serie MiniCPM5, disenado para agentes on-device. La model card indica que se apoya en LES 1.0 e introduce entrenamiento nativo de prefetch-routing, que mejora la precision de prediccion de prefetch de expertos en torno a un 11% de media, lo que permite reducir el uso de memoria (unos 3 GB) manteniendo 30 tokens/s en un iPhone 18 Pro Max. La arquitectura combina atencion, expertos compartidos y un bloque denso; en la cuantizacion Q8_K_XL de este repo, atencion, expertos compartidos y bloque denso se mantienen en bf16 mientras los expertos enrutados usan q8_0/q6_k.

Los datasets de entrenamiento listados en los metadatos son openbmb/Ultra-FineWeb, openbmb/UltraX-Preview, openbmb/Ultra-FineWeb-L3, openbmb/UltraData-Math, openbmb/UltraData-Code, openbmb/UltraData-SFT-2605, openbmb/UltraData-SFT-Agent-2609 y openbmb/UltraData-RL-2609, lo que indica etapas de preentrenamiento, SFT, SFT orientado a agentes y RL. El numero exacto de tokens de entrenamiento y la composicion detallada del dataset no estan disponibles en la informacion proporcionada.

## Capacidades

- Generacion de texto, razonamiento y matematicas: la model card reporta nivel de medalla de oro en CMO 2026 (123/126) y 32 puntos en autoevaluacion de IMO 2026.
- Codigo y agentes de programacion: capacidades de coding-agent y work-agent, compatible con harness como Codex, Claude Code, DeepSeek Harness y WorkBuddy.
- Tool calling / function calling: etiquetado explicitamente en tags y datasets de SFT de agentes.
- Razonamiento multi-paso y agentes: disenado para flujos agenticos en dispositivo.
- Contexto largo: etiquetado como long-context (longitud exacta no disponible).
- Capacidades multilingues: ingles y chino (en, zh).
- Ejecucion on-device: optimizado para inferencia local en telefonos y PCs con bajo uso de memoria.
- Capacidad especial: prefetch-routing nativo para acelerar la inferencia MoE en hardware limitado.

## Casos de uso

- Agentes de programacion locales: el modelo puede integrarse en harness tipo Claude Code o Codex para asistir en tareas de codigo sin enviar el codigo a la nube, gracias a su soporte de tool calling y su entrenamiento con datasets de agentes (UltraData-SFT-Agent-2609).
- Asistente personal en movil: con 30 tokens/s y ~3 GB de memoria en un iPhone 18 Pro Max, puede gestionar conversaciones multi-turno y tareas de agente en el propio dispositivo manteniendo la privacidad.
- Automatizacion de tareas de oficina (work-agent): redaccion, resumen y gestion de flujos de trabajo en PC local, aprovechando su compatibilidad con harness de agentes.
- Razonamiento matematico asistido: resolucion de problemas de competicion y explicaciones paso a paso, respaldado por su rendimiento reportado en CMO/IMO 2026.
- Atencion al cliente en edge: despliegue en kioscos o dispositivos sin conexion con tool calling para consultar sistemas locales, en ingles o chino.
- Prototipado y evaluacion en local con llama.cpp: gracias a las 15 cuantizaciones desde 5.33 GB, permite probar el modelo en portatiles y GPUs de consumo antes de desplegar en produccion.
- Generacion de codigo en pipelines CI/CD: integrable via llama.cpp en entornos con recursos limitados para revisiones o generacion de fragmentos de codigo.

## Benchmarks y rendimiento

La model card no incluye una tabla de benchmarks estandar (MMLU, HumanEval, GSM8K). Los datos de rendimiento reportados son:

| Metrica | Resultado |
|---|---|
| AA-Index | 11 (primer puesto entre modelos <20B, segun la model card) |
| Comparativa declarada | Supera a Qwen3.6-35B-A3B en capacidad global con menos de la mitad de parametros totales |
| CMO 2026 | 123/126, certificacion de medalla de oro |
| IMO 2026 (autoevaluacion) | 32 puntos (corte de oro: 29) |
| Velocidad en iPhone 18 Pro Max | 52 tokens/s sin restricciones de memoria; 30 tokens/s con ~3 GB |
| Prefetch-routing | +11% de precision media frente a LES 1.0 |

Para las cuantizaciones GGUF, el autor publica KLD media y top-1 agreement frente al modelo BF16 (wikitext-2, 100 chunks, contexto 512):

| Fichero | Tamano (GB) | bpw | KLD |
|---|---:|---:|---:|
| IQ2_S | 5.33 | 2.84 | 0.224746 |
| IQ2_M | 5.94 | 3.17 | 0.153115 |
| IQ3_XXS | 6.56 | 3.50 | 0.096432 |
| IQ3_S | 7.04 | 3.75 | 0.074170 |
| IQ3_M | 7.61 | 4.06 | 0.052397 |
| Q3_K_XL | 8.12 | 4.33 | 0.036510 |
| IQ4_XS | 8.63 | 4.60 | 0.027499 |
| IQ4_NL | 9.45 | 5.04 | 0.019198 |
| Q4_K_M | 9.95 | 5.31 | 0.015724 |
| Q4_K_XL | 10.53 | 5.62 | 0.012513 |
| Q5_K_S | 11.25 | 6.00 | 0.009387 |
| Q5_K_M | 11.69 | 6.24 | 0.008361 |
| Q6_K | 12.36 | 6.59 | 0.006854 |
| Q6_K_XL | 13.16 | 7.02 | 0.005023 |
| Q8_K_XL | 15.93 | 8.50 | 0.003188 |

## Requisitos de hardware

- VRAM estimada para inferencia: entre ~5.3 GB (IQ2_S) y ~15.9 GB (Q8_K_XL) solo para pesos; anadir margen para KV cache segun longitud de contexto. La model card reporta ~3 GB de uso de memoria en iPhone 18 Pro Max con la configuracion optimizada.
- GPU recomendadas: no hay recomendaciones explicitas en la informacion disponible. Por tamano, las cuantizaciones Q4_K_M (9.95 GB) y Q4_K_XL (10.53 GB) encajan en GPUs de 12-16 GB; Q8_K_XL (15.93 GB) requiere ~16-24 GB.
- Cabe en GPU de consumo: si, en tarjetas de 12 GB o mas para cuantizaciones Q4; las variantes IQ2/IQ3 (5.3-7.6 GB) caben en GPUs de 8 GB.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), y por extension cualquier runtime compatible con GGUF (Ollama, LM Studio, etc., aunque no se mencionan explicitamente en la informacion).
- Latencia y throughput: 52 tokens/s en iPhone 18 Pro Max sin restricciones de memoria; 30 tokens/s con ~3 GB de memoria. No hay datos de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parametros totales | Activos | Contexto | Rendimiento | Licencia |
|---|---|---|---|---|---|
| MiniCPM5-15B-A2.5B | ~15B | ~2.5B | no disponible (long-context) | AA-Index 11; supera a Qwen3.6-35B-A3B segun model card | Apache 2.0 |
| Qwen3.6-35B-A3B | ~35B | ~3B | no disponible | Referencia de comparacion en la model card | no disponible |
| Otros modelos <20B | no disponible | no disponible | no disponible | MiniCPM5 lidera AA-Index <20B segun model card | no disponible |

La unica comparativa con datos concretos en la informacion proporcionada es frente a Qwen3.6-35B-A3B, donde la model card afirma superioridad en capacidad global con menos de la mitad de parametros totales. No hay datos detallados de otros modelos comparables.

## Limitaciones y advertencias

- Idiomas: solo ingles y chino; el rendimiento en castellano u otros idiomas no esta garantizado ni documentado.
- Sesgos conocidos: no disponibles en la informacion proporcionada; como todo modelo entrenado con datos web, es previsible que herede sesgos de sus datasets.
- Riesgo de alucinacion: no cuantificado; los benchmarks reportados son de matemáticas y agentes, no de fidelidad factual.
- Contexto: la longitud exacta de contexto no esta disponible, solo la etiqueta long-context.
- Licencia: Apache 2.0, permisiva para uso comercial, pero conviene verificar las condiciones del modelo base openbmb/MiniCPM5-15B-A2.5B.
- Cuantizacion: las variantes de baja precision (IQ2_S, IQ2_M, IQ3_XXS) tienen KLD elevada (0.15-0.22) frente al BF16, con degradacion notable de calidad; para produccion se recomienda Q4_K_M o superior (KLD <= 0.016).
- Nomenclatura de ficheros: los nombres siguen anclas de clase de tamano, no los tipos ggml internos; el bpw del nombre es el dato fiable. IQ4_NL-5.04bpw no contiene tensores iq4_nl.
- Repo de 181.5 GB: contiene las 15 cuantizaciones; descargar solo el fichero necesario.
- Rendimiento en GPU: los datos de velocidad son de iPhone; no hay mediciones publicadas en GPU.

## Enlaces

- Repositorio GGUF: https://huggingface.co/maternion/MiniCPM5-15B-A2.5B-GGUF
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- Informe tecnico MiniCPM (arXiv 2506.07900): https://arxiv.org/pdf/2506.07900
- arXiv 2602.09003: https://arxiv.org/abs/2602.09003
- Repositorio GitHub: https://github.com/OpenBMB/MiniCPM
- Wiki MiniCPM (chino): https://modelbest.feishu.cn/wiki/UtWxwcERfiRIpIkBOjuc3h9tn1D
- UltraData: https://openbmb.cn/ultradata/
- Demo online: https://huggingface.co/spaces/openbmb/MiniCPM5-15B-A2.5B-Demo
