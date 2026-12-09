# maternion/MiniCPM5-15B-A2.5B-GGUF

## Resumen

MiniCPM5-15B-A2.5B es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) disperso desarrollado por OpenBMB dentro de la serie MiniCPM5, disenado especificamente para agentes que se ejecutan en dispositivo (on-device). Cuenta con 15.002.556.640 parametros totales y activa aproximadamente 2.500 millones por token, lo que le permite ofrecer un equilibrio poco habitual entre capacidad y coste de inferencia en hardware de consumo. Esta ficha concreta, publicada por el usuario maternion, contiene las cuantizaciones GGUF dinamicas del modelo base para su uso con llama.cpp.

El modelo se posiciona como una base eficiente para agentes locales en telefonos y PCs, compatible con arneses de agente como Codex, Claude Code, DeepSeek Harness y WorkBuddy. Segun la model card, alcanza 52 tokens/s en un iPhone 18 Pro Max sin restriccion de memoria y 30 tokens/s con unos 3 GB de uso de memoria, lo que lo convierte en una opcion realista para inferencia en el borde.

La relevancia actual del modelo radica en su densidad de capacidad: la model card afirma que supera a Qwen3.6-35B-A3B en capacidad global con menos de la mitad de parametros totales, y que obtiene 11 en el indice AA-Index, liderando entre modelos de menos de 20B. Ademas, se presenta como el primer modelo on-device en alcanzar nivel de medalla de oro en la Olimpiada Internacional de Matematicas (IMO 2026), con una puntuacion de 32 frente al corte de oro de 29.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) disperso, transformer |
| Parametros totales | 15.002.556.640 (15B) |
| Parametros activos | ~2.500 millones por token (A2.5B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ2_S, IQ2_M, IQ3_XXS, IQ3_S, IQ3_M, Q3_K_XL, IQ4_XS, IQ4_NL (slot), Q4_K_M, Q4_K_XL, Q5_K_S, Q5_K_M, Q6_K, Q6_K_XL, Q8_K_XL |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

MiniCPM5-15B-A2.5B es un transformer con capas de mezcla de expertos dispersa: de los 15B parametros totales solo se activan unos 2.500 millones por token, lo que reduce el coste computacional por paso de decodificacion manteniendo una capacidad de representacion alta. La model card menciona que, sobre la base de LES 1.0, el modelo incorpora entrenamiento nativo de prefetch-routing, una tecnica que mejora la precision de prediccion del experto a precargar en aproximadamente un 11% de media, lo que resulta clave para la inferencia eficiente en dispositivo.

El modelo base se entreno con los datasets de la familia UltraData de OpenBMB: Ultra-FineWeb, UltraX-Preview, Ultra-FineWeb-L3, UltraData-Math, UltraData-Code, UltraData-SFT-2605, UltraData-SFT-Agent-2609 y UltraData-RL-2609. Esta composicion indica un pipeline que cubre preentrenamiento web de alta calidad, datos matematicos y de codigo, ajuste supervisado orientado a agentes y una fase de aprendizaje por refuerzo. No se especifica en la informacion disponible el numero total de tokens de entrenamiento ni los detalles de la fase de RLHF/DPO.

Las cuantizaciones de esta ficha emplean una asignacion dinamica de precision por tensor (mixed per-tensor precision), con tamanos que van de 5,33 GB (IQ2_S, 2,84 bpw) a 15,93 GB (Q8_K_XL, 8,50 bpw). El autor documenta la divergencia KL media y el acuerdo top-1 frente al modelo BF16 sobre wikitext-2 (100 fragmentos, contexto 512), lo que permite elegir el nivel de cuantizacion segun el compromiso entre tamano y fidelidad.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Razonamiento matematico de alto nivel: certificacion de medalla de oro en CMO 2026 (123/126) y puntuacion de 32 en IMO 2026, por encima del corte de oro de 29.
- Capacidades de agente de codigo y de trabajo general, compatible con arneses como Codex, Claude Code, DeepSeek Harness y WorkBuddy.
- Soporte de tool calling / function calling (segun los tags del repositorio).
- Razonamiento multi-paso y uso de agentes.
- Capacidades multilingues limitadas a en y zh.
- Inferencia on-device con soporte de prefetch-routing de expertos para acelerar la decodificacion.

## Casos de uso

- Agente de codigo en local: el modelo puede integrarse en arneses tipo Codex o Claude Code para asistir en tareas de programacion sin enviar codigo a la nube, gracias a sus capacidades de agente y tool calling.
- Asistente personal en telefono: con 30 tokens/s y unos 3 GB de memoria en un iPhone 18 Pro Max, puede gestionar conversaciones multi-turno y tareas de agente manteniendo los datos privados en el dispositivo.
- Razonamiento matematico asistido: su rendimiento a nivel de medalla de oro en IMO/CMO lo hace adecuado para tutoria matematica, verificacion de demostraciones y resolucion de problemas competitivos.
- Automatizacion de flujos de trabajo en PC: como work-agent local, puede orquestar herramientas y APIs mediante function calling en entornos de escritorio.
- Despliegue en el borde con llama.cpp: las cuantizaciones desde 5,33 GB permiten ejecutarlo en equipos con recursos limitados, eligiendo el nivel de bpw segun la memoria disponible.
- Procesamiento de documentos en chino e ingles: su soporte bilingue permite resumir, extraer y generar contenido en ambos idiomas en pipelines locales.
- Prototipado de agentes con presupuesto de hardware reducido: al activar solo ~2,5B parametros por token, es viable para experimentacion en GPUs de consumo.

## Benchmarks y rendimiento

| Benchmark | Resultado | Referencia |
|---|---|---|
| AA-Index | 11 | Primero entre modelos de menos de 20B |
| CMO 2026 (final oficial) | 123/126 | Medalla de oro |
| IMO 2026 (autoevaluacion) | 32 | Corte de oro: 29 |
| Comparacion global | Supera a Qwen3.6-35B-A3B | Con menos de la mitad de parametros totales |
| Decodificacion (iPhone 18 Pro Max, sin limite de memoria) | 52 tokens/s | — |
| Decodificacion (iPhone 18 Pro Max, ~3 GB) | 30 tokens/s | — |
| Precision de prefetch-routing | +11% medio | Frente a LES 1.0 |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: desde ~5,3 GB (IQ2_S) hasta ~15,9 GB (Q8_K_XL), segun la cuantizacion elegida.
- GPU recomendadas: RTX 4090 (24 GB) para cuantizaciones altas; GPUs de 8-12 GB para cuantizaciones IQ3/IQ4; A100/H100 para despliegues de mayor throughput.
- Cabe en GPU de consumo: si, practicamente todas las cuantizaciones por debajo de Q6_K caben en GPUs de 8-12 GB; las de 15,9 GB requieren 16 GB o mas.
- Opciones de despliegue: llama.cpp (formato nativo de esta ficha), Ollama y otros runners compatibles con GGUF; el modelo base puede servirse con vLLM o TGI en formato safetensors.
- Latencia y throughput: 52 tokens/s en iPhone 18 Pro Max sin restriccion de memoria y 30 tokens/s con ~3 GB de uso; no se dispone de cifras para GPU.

## Comparativa con modelos similares

| Modelo | Parametros totales | Activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| MiniCPM5-15B-A2.5B | 15B | ~2,5B | no disponible | Apache 2.0 | Lider en AA-Index entre <20B; oro en IMO/CMO |
| Qwen3.6-35B-A3B | 35B | ~3B | no disponible | no disponible | Superado por MiniCPM5 en capacidad global segun la model card |
| Alternativas <20B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos detallados en la informacion proporcionada |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; al entrenarse con datos web (Ultra-FineWeb) es previsible que herede sesgos de esas fuentes.
- Riesgo de alucinacion: no cuantificado en la model card; como todo LLM, puede generar contenido plausible pero incorrecto, especialmente fuera de dominios bien representados.
- Limitaciones de contexto o idioma: solo se declaran ingles y chino; no se especifica la longitud de contexto, lo que impide garantizar ventanas largas en produccion.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base y de los datasets empleados.
- Caveat de cuantizacion: las etiquetas de tamano de los archivos no coinciden con los tipos ggml internos; el bpw del nombre es el dato fiable. Las cuantizaciones bajas (IQ2_S, IQ2_M) presentan divergencia KL elevada (0,22 y 0,15) y pueden degradar tareas de razonamiento.
- Compatibilidad: esta ficha es una cuantizacion de terceros (maternion); para produccion critica conviene validar frente al modelo BF16 original.

## Enlaces

- Repositorio GGUF: https://huggingface.co/maternion/MiniCPM5-15B-A2.5B-GGUF
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- MiniCPM Tech Report: https://arxiv.org/pdf/2506.07900
- Paper adicional (arxiv 2602.09003): https://arxiv.org/abs/2602.09003
- Wiki MiniCPM (chino): https://modelbest.feishu.cn/wiki/UtWxwcERfiRIpIkBOjuc3h9tn1D
- Repositorio GitHub: https://github.com/OpenBMB/MiniCPM
- UltraData: https://openbmb.cn/ultradata/
- Demo online: https://huggingface.co/spaces/openbmb/MiniCPM5-15B-A2.5B-Demo
