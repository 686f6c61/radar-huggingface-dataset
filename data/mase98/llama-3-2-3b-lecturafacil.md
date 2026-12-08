# MASE98/Llama-3.2-3B-LecturaFacil

## Resumen
Llama-3.2-3B-LecturaFacil es un ajuste fino del modelo meta-llama/Llama-3.2-3B-Instruct orientado a la adaptación de textos informativos en español a Lectura Fácil, siguiendo las pautas de la norma UNE 153101 EX. Lo desarrolla Marco Sánchez Escudero, del grupo HULAT de la Universidad Carlos III de Madrid, en el marco de la microcredencial «Más allá de ChatGPT» (UC3M, 2026). El modelo resuelve un problema concreto de accesibilidad cognitiva: transformar noticias, avisos municipales y comunicaciones de servicios públicos en versiones comprensibles para personas con dificultades lectoras.

Técnicamente es un transformer decoder-only de 3.200 millones de parámetros, entrenado mediante SFT con LoRA sobre el corpus de la subtarea 2 de CLEARS @ IberLEF 2025, con el adaptador ya fusionado en los pesos finales. El contexto heredado de Llama 3.2 es de 128.000 tokens, aunque el entrenamiento se realizó con noticias completas de unas 400 palabras. Se distribuye en safetensors (transformers) y en versiones GGUF Q4_K_M y Q8_0 para uso local.

Su relevancia es doble: por un lado, aplica un caso de uso socialmente útil (accesibilidad) a un modelo pequeño y desplegable en hardware modesto; por otro, documenta con transparencia sus limitaciones (resume además de simplificar, alucina con entradas cortas, hereda ruido del corpus), lo que lo convierte en un ejemplo de ficha honesta para evaluación rápida.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama 3.2) |
| Parámetros totales | 3.212.749.824 (3,2 mil millones) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 128.000 tokens (heredado de Llama 3.2 3B Instruct; no confirmado explícitamente en la model card) |
| Tipos de cuantización | GGUF Q4_K_M y Q8_0 (repositorio separado); bfloat16 en safetensors |
| Idiomas soportados | Español (es-ES) |
| Licencia | Llama 3.2 Community License (heredada del modelo base) |
| Formato de pesos | safetensors (transformers); GGUF en el repositorio GGUF |

## Arquitectura y entrenamiento
El modelo parte de Llama-3.2-3B-Instruct, un transformer decoder-only de 3.200 millones de parámetros con atención causal estándar y tokenizador de Llama 3. Sobre él se aplicó un ajuste supervisado (SFT) con LoRA, fusionando posteriormente el adaptador en los pesos base, de modo que el checkpoint distribuido es un modelo completo listo para inferencia directa.

El entrenamiento se realizó sobre el corpus de la subtarea 2 de CLEARS @ IberLEF 2025, compuesto por noticias municipales de la provincia de Alicante (deportes, cultura, ocio y fiestas) con sus correspondientes adaptaciones a Lectura Fácil. Las adaptaciones de referencia tienen aproximadamente el 45 % de la longitud del original, lo que explica que el modelo aprenda a resumir además de simplificar. El fine-tuning se ejecutó en una única GPU NVIDIA L4 de 24 GB, con unas emisiones estimadas de 40 kg de CO2 equivalente (CodeCarbon, Madrid, España). No se documenta en la información disponible el uso de RLHF o DPO posteriores, ni el número exacto de tokens de entrenamiento.

## Capacidades
- Generación de texto en español con registro adaptado a Lectura Fácil: frases cortas, una idea por frase, voz activa y léxico frecuente.
- Simplificación léxica y sintáctica de textos informativos (noticias, avisos municipales, comunicaciones de servicios públicos).
- Producción de recursos propios de Lectura Fácil, como el glosario final «Palabras difíciles», que el modelo base no genera.
- Seguimiento de instrucciones mediante plantilla de chat conversacional (system + user), heredado de Llama 3.2 Instruct.
- Formato de salida controlado: responde solo con el texto adaptado cuando así se le indica en el system prompt.
- Capacidades multilingües: limitadas al español; el modelo no está entrenado para otros idiomas.
- Tool calling y function calling: no documentado en la información disponible; no se garantiza.
- Modo thinking, visión o audio: no disponible; el modelo es solo texto.

## Casos de uso
- Adaptación de noticias municipales: el modelo transforma comunicados y notas de prensa de ayuntamientos en versiones de Lectura Fácil revisables por un adaptador profesional, aprovechando que fue entrenado precisamente con ese tipo de texto.
- Accesibilidad en servicios públicos: generación de borradores de avisos, instrucciones y formularios administrativos comprensibles para personas con discapacidad intelectual, siempre con validación humana posterior.
- Primer borrador en editoriales y gabinetes de comunicación: acelera el trabajo de adaptadores profesionales que luego revisan y validan el texto según la UNE 153101 EX.
- Investigación en simplificación de textos: sirve como baseline reproducible para la subtarea 2 de CLEARS @ IberLEF 2025 y para experimentos con MER-TRANS, dado que el repositorio incluye scripts de preparación, entrenamiento y evaluación.
- Despliegue local en entornos con recursos limitados: las versiones GGUF Q4_K_M y Q8_0 permiten ejecutarlo en portátiles o equipos sin GPU dedicada mediante llama.cpp u Ollama, útil para prototipos y demos.
- Docencia y formación en PLN: ejemplo didáctico de fine-tuning con LoRA, fusión de adaptadores y evaluación con métricas automáticas (SARI, índices de legibilidad) en un caso de accesibilidad real.
- Generación de material divulgativo para asociaciones: adaptación de textos culturales o de ocio a un registro sencillo, con revisión por parte de personas usuarias.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. La model card menciona el uso de SARI e índices de legibilidad en la evaluación interna y en MER-TRANS, pero no incluye cifras concretas comparativas.

## Requisitos de hardware
- VRAM estimada para inferencia en bfloat16: aproximadamente 6,4 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, entre 8 y 10 GB para contextos moderados.
- VRAM estimada en GGUF Q8_0: alrededor de 3,5 GB; en Q4_K_M: alrededor de 2 GB, con margen para contexto.
- GPU recomendadas: NVIDIA L4 (24 GB, usada en el entrenamiento), A100, H100 para despliegues concurrentes; RTX 4090, RTX 3090, RTX 4080 para inferencia individual en bfloat16.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 y superiores en bfloat16; en equipos con 4-8 GB de VRAM o CPU mediante las versiones GGUF.
- Opciones de despliegue: transformers (código de ejemplo en la model card), vLLM, TGI (el repo incluye el tag text-generation-inference y endpoints_compatible), llama.cpp y Ollama con los GGUF.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.2-3B-LecturaFacil | 3,2 mil millones | 128.000 (heredado) | Lectura Fácil en español | Llama 3.2 Community License | Hugging Face (safetensors + GGUF) |
| meta-llama/Llama-3.2-3B-Instruct | 3,2 mil millones | 128.000 | Instrucciones generales, multilingüe | Llama 3.2 Community License | Hugging Face |
| Modelos de simplificación en español de CLEARS @ IberLEF 2025 | variable | no disponible | Simplificación de textos en español | según participante | según participante |

El modelo base es la alternativa natural para tareas generales, pero no produce adaptaciones a Lectura Fácil ni el glosario de palabras difíciles. Frente a otros sistemas presentados en CLEARS @ IberLEF 2025, esta ficha no dispone de resultados comparativos publicados que permitan establecer una jerarquía de rendimiento.

## Limitaciones y advertencias
- Resume además de simplificar: las adaptaciones de referencia rondan el 45 % de la longitud del original, por lo que puede omitir información importante en textos donde cada dato cuenta.
- Dominio de entrenamiento estrecho: noticias municipales de la provincia de Alicante (deportes, cultura, ocio y fiestas); el rendimiento baja en otros ámbitos, como muestra la evaluación en MER-TRANS.
- Alucinaciones: puede cambiar fechas, cifras o nombres, o añadir información ausente en el original.
- Entradas cortas: con fragmentos sueltos (títulos, frases de tres palabras) inventa una noticia completa; en MER-TRANS, las 33 entradas de 10 palabras o menos se alargaron más del triple. Debe usarse con textos completos, no frase a frase.
- Errores de copia: se han observado fechas alteradas («29 de junio» a «29 de julio») y nombres mal escritos («Queseda» por «Quesada», «Pabellenos»), en parte atribuibles a la penalización por repetición de 1,05 usada en la generación.
- Hereda ruido del corpus CLEARS: algunas referencias no están bien alineadas con su original o añaden datos que el original no contiene.
- Las métricas automáticas (SARI, índices de legibilidad) no miden la comprensión real; no sustituyen la validación con lectores.
- Uso fuera de alcance: publicar sin revisión humana, textos médicos, legales, financieros o de seguridad, certificar el cumplimiento de la UNE 153101 EX, y cualquier idioma distinto del español.
- Licencia Llama 3.2 Community License: uso comercial permitido con condiciones (atribución «Built with Llama», restricciones de la licencia); conviene revisar los términos antes de integrarlo en producción.
- Recomendación del autor: usar siempre con revisión humana, comparar la salida con el original y validar los textos finales con personas usuarias.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/MASE98/Llama-3.2-3B-LecturaFacil
- Versión GGUF: https://huggingface.co/MASE98/Llama-3.2-3B-LecturaFacil-GGUF
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Licencia Llama 3.2: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct/blob/main/LICENSE.txt
- CLEARS @ IberLEF 2025: no disponible en la información proporcionada (enlace directo no incluido)
- Grupo HULAT, Universidad Carlos III de Madrid: no disponible en la información proporcionada (enlace directo no incluido)
