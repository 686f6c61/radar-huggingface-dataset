# dendriteholdings/Ingot-XLIV-27B-Q2

## Resumen

Ingot-XLIV-27B-Q2 es un modelo de lenguaje de 26.896 millones de parametros publicado por dendriteholdings como espejo publico de una submission ganadora en Ingot, una subred de Bittensor en la que los mineros cuantizan un modelo profesor fijo y el validador premia la copia que mas se aproxima a el. El modelo parte de prism-ml/Ternary-Bonsai-2-27B-gguf, conserva sus codigos ternarios y reajusta el resto de pesos para acercarse a Qwen3.8-27B, que actua como referencia de evaluacion.

La relevancia del modelo es doble: por un lado demuestra el estado del arte en cuantizacion extrema (1,75 y 2,125 bits por peso para un modelo de 27B), y por otro documenta un pipeline de evaluacion basado en divergencia KL frente al profesor BF16 en lugar de benchmarks convencionales. Los ficheros ocupan entre 5,95 GB y 7,21 GB, lo que permite ejecutar un 27B en GPUs de consumo y en Apple Silicon con velocidades de decodificacion de decenas de tokens por segundo.

Tecnicamente es un transformer hibrido con atencion lineal y rotacion de Hadamard, empaquetado en formato GGUF para llama.cpp. Requiere un fork especifico de llama.cpp (DendriteLabs) en el commit 61c84bc, ya que el llama.cpp estandar no ejecuta este layout. La licencia no esta declarada en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con atencion lineal y rotacion de Hadamard (familia Ternary Bonsai 2) |
| Parametros totales | 26.895.998.464 (26,9B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Ternaria a 1,75 bpw (PTQ1_0) y 2,125 bpw (PQ2_0, mismos pesos ternarios en contenedor de 2 bits) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Ternary Bonsai 2 27B de Prism ML: un transformer hibrido que combina atencion lineal con rotacion de Hadamard aplicada sobre los pesos ternarios. Los pesos se almacenan como codigos ternarios (valores -1, 0, +1) con una escala fp16 por bloque de 128 pesos, lo que permite decodificar cada peso a su valor original de forma determinista. El fichero PTQ1_0 es un reempaquetado sin perdida del fichero PQ2_0 del minero, y el mismo proceso aplicado al PQ2_0 de Bonsai 2 reproduce byte a byte el PTQ1_0 publicado por Prism.

El entrenamiento combina dos fases: la cuantizacion ternaria del profesor (Bonsai 2) y un ajuste fino posterior por parte del minero (hotkey 5Dhr8cedsU9XpPCoKaEgyTJDJk6BmvqUr2FEDFRibuniPr5L, uid 183) para reducir la divergencia respecto a Qwen3.8-27B. No se dispone de informacion sobre el volumen de tokens, la composicion del dataset ni el uso de RLHF o DPO. La evaluacion se realiza midiendo la divergencia KL entre las distribuciones del siguiente token del modelo y las del profesor BF16 sobre los tokens de respuesta de cada dominio, ponderadas por la cuota de muestras de cada dominio.

## Capacidades

- Generacion de texto conversacional en modo chat, con soporte del template Jinja (`--jinja`).
- Razonamiento y generacion de codigo heredados del modelo base, si bien no se han publicado evaluaciones especificas.
- Capacidad multimodal opcional: acepta entrada de imagenes si se le anade el proyector `Ternary-Bonsai-2-27B-mmproj-Q8_0.gguf` o `Ternary-Bonsai-2-27B-mmproj-BF16.gguf`, aunque el autor advierte que el proyector se diseno para genesis y la calidad de imagen no esta verificada.
- Decodificacion especulativa mediante el drafter `Ingot-27B-DFlash2`, que acelera la generacion aproximadamente 1,8x en modo greedy y 1,3-1,4x con sampling.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue de un 27B en GPU de consumo: gracias a sus 5,95-7,21 GB de pesos, cabe en tarjetas con 8-12 GB de VRAM y permite ejecutar un modelo de escala 27B en equipos domesticos con llama.cpp y el fork de Dendrite.
- Inferencia en Apple Silicon: en un Mac Studio M3 Ultra alcanza 56,4 tok/s de decodificacion con el fork de Dendrite, lo que lo hace viable para asistentes locales en estaciones de trabajo Mac.
- Servicio de chat conversacional de bajo coste: con 137-145 tok/s de decodificacion en una RTX PRO 6000 Blackwell, puede atender sesiones interactivas single-stream con latencia baja.
- Aceleracion mediante decodificacion especulativa: integrando el drafter DFlash2 se obtiene un 1,8x de mejora en modo greedy, adecuado para pipelines de generacion por lotes donde el throughput importa.
- Investigacion en cuantizacion extrema: sirve como referencia reproducible para estudiar el impacto de la cuantizacion ternaria en la fidelidad respecto al profesor, con metricas KL publicadas (0,08572 frente a 0,08825 del rey anterior).
- Experimentacion con modelos hibridos de atencion lineal: util para investigadores que quieran evaluar arquitecturas con atencion lineal y rotacion de Hadamard en tareas de generacion de texto.
- Base para fine-tuning sobre pesos ternarios: el formato PTQ1_0 con escalas fp16 por bloque facilita experimentos de ajuste sobre codigos ternarios sin perder la estructura del contenedor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks convencionales (MMLU, HumanEval, GSM8K) en la informacion disponible. La unica metrica de calidad publicada es la divergencia KL frente al profesor BF16:

| Metrica | Valor |
|---|---|
| KL de este modelo en su evaluacion ganadora | 0,08572 |
| KL del rey al que supero, misma evaluacion | 0,08825 |

Rendimiento de inferencia medido por el autor:

| Hardware | Fichero | Decodificacion (tok/s) | Prompt (tok/s) |
|---|---|---|---|
| RTX PRO 6000 Blackwell 96 GB | PQ2_0 | 137 | 3.865 |
| RTX PRO 6000 Blackwell 96 GB | PTQ1_0 | 145 | 3.865 |
| Mac Studio M3 Ultra, fork PrismML stock | PQ2_0 | 44,5 | 432 |
| Mac Studio M3 Ultra, fork PrismML stock | PTQ1_0 | 43,1 | 368 |
| Mac Studio M3 Ultra, fork Dendrite | PQ2_0 | 56,4 | 432 |
| Mac Studio M3 Ultra, fork Dendrite | PTQ1_0 | 52,8 | 368 |

Prism ML reporta 142 tok/s para Bonsai 2 PQ2_0 en una RTX 5090, dato no verificado por el autor de este modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 6-8 GB para los pesos, mas overhead de contexto y cache KV. El fichero PTQ1_0 ocupa 5,95 GB y el PQ2_0 7,21 GB.
- GPU recomendadas: RTX PRO 6000 Blackwell (96 GB) para maximo throughput; RTX 5090 reportada por Prism ML a 142 tok/s; cualquier GPU con 8-12 GB de VRAM puede ejecutar el modelo con `-ngl 99`.
- Cabe en GPU de consumo: si, con 8 GB o mas de VRAM para el fichero PTQ1_0 y margen para contexto.
- Opciones de despliegue: llama.cpp mediante el fork DendriteLabs en el commit 61c84bc9aed0f84a59abdedf13bc964fef36b22b, compilado con `-DGGML_CUDA=ON` o Metal. El llama.cpp estandar no ejecuta este layout. No se menciona soporte para vLLM, TGI u Ollama.
- Decodificacion especulativa: el drafter DFlash2 anade aproximadamente 6 GB de VRAM y acelera 1,8x en greedy y 1,3-1,4x con sampling.
- Latencia y throughput: ver tabla de benchmarks. En Mac con el fork Dendrite se obtienen 56,4 tok/s de decodificacion y 432 tok/s de prompt.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ingot-XLIV-27B-Q2 | 26,9B | no disponible | KL 0,08572 frente a profesor | no disponible | GGUF, fork Dendrite |
| prism-ml/Ternary-Bonsai-2-27B-gguf | 27B | no disponible | profesor de referencia | no disponible | GGUF, fork PrismML |
| dendriteholdings/Ingot-genesis-27B-Q2 | 27B | no disponible | no disponible | no disponible | GGUF, fork Dendrite |

La comparativa se limita a los modelos de la misma familia presentes en la informacion disponible. No se dispone de datos de benchmarks estandar que permitan comparar con alternativas de otros autores.

## Limitaciones y advertencias

- La licencia no esta declarada, por lo que no se puede confirmar el uso comercial sin consultar al autor.
- El modelo requiere un fork especifico de llama.cpp; no funciona con llama.cpp estandar ni, presumiblemente, con otros runners habituales como vLLM u Ollama.
- La cuantizacion ternaria a 1,75-2,125 bpw introduce perdida de fidelidad respecto al profesor BF16; la KL publicada (0,08572) cuantifica esa brecha pero no se traduce en benchmarks convencionales.
- Riesgo de alucinacion: no evaluado en la informacion disponible; la cuantizacion extrema puede amplificar errores en tareas de razonamiento largo.
- La capacidad multimodal es experimental: el proyector se diseno para genesis y la calidad de imagen no esta verificada por el autor.
- El modelo no ha sido evaluado por el autor en tareas de codigo, matematicas o tool calling; no hay garantias de rendimiento en esos dominios.
- Idiomas soportados no documentados; se desconoce el comportamiento fuera del ingles o de los idiomas del modelo base.
- Longitud de contexto no documentada; el rendimiento a contextos largos con atencion lineal puede degradarse de forma distinta a la atencion cuadratica estandar.
- El modelo es un espejo de una submission de Bittensor; su procedencia y proceso de seleccion dependen de las reglas de la subred Ingot, no de una validacion independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dendriteholdings/Ingot-XLIV-27B-Q2
- Modelo base: https://huggingface.co/prism-ml/Ternary-Bonsai-2-27B-gguf
- Proyector multimodal Q8_0: https://huggingface.co/prism-ml/Ternary-Bonsai-2-27B-gguf/blob/b072e1d3b35a0a630cece372c2127528e0994386/Ternary-Bonsai-2-27B-mmproj-Q8_0.gguf
- Proyector multimodal BF16: https://huggingface.co/prism-ml/Ternary-Bonsai-2-27B-gguf/blob/b072e1d3b35a0a630cece372c2127528e0994386/Ternary-Bonsai-2-27B-mmproj-BF16.gguf
- Drafter especulativo: https://huggingface.co/dendriteholdings/Ingot-27B-DFlash2
- Modelo genesis relacionado: https://huggingface.co/dendriteholdings/Ingot-genesis-27B-Q2
- Fork de llama.cpp: https://github.com/DendriteLabs/llama.cpp
- Commit del fork usado en la evaluacion: https://github.com/DendriteLabs/llama.cpp/commit/61c84bc9aed0f84a59abdedf13bc964fef36b22b
