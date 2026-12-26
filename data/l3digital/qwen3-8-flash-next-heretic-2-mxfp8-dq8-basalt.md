# L3Digital/Qwen3.8-Flash-Next-Heretic-2-MXFP8-DQ8-Basalt

## Resumen

Qwen3.8-Flash-Next-Heretic-2-MXFP8-DQ8-Basalt es un paquete de pesos cuantizados para el motor de inferencia Basalt, publicado por L3Digital el 22 de diciembre de 2026. Se trata de una conversión independiente del modelo Qwen3.8-Flash-Next (un mixto de expertos de la familia Qwen con capacidad de lectura de texto e imagen) tras la edición "descencerada" realizada por trohrbaugh mediante la técnica Heretic. El paquete empaqueta los pesos BF16 originales en un único archivo de 176,9 GiB (189,9 GB) con los expertos enrutados en MXFP8 y el resto de matrices grandes en Q8_0.

El modelo emplea una arquitectura de mezcla de expertos (MoE) con 125.000 millones de parámetros totales y 6.000 millones activos, más una tabla n-gram de 51.000 millones, distribuida en 48 capas con 512 expertos por capa. Su ventana de contexto nativa alcanza los 262.144 tokens y conserva el pipeline image-text-to-text, el modo de razonamiento (thinking) y el soporte de herramientas.

La relevancia de este paquete radica en que ofrece una alternativa de despliegue comprimida para hardware Blackwell: no cabe íntegramente en una tarjeta de 96 GB, por lo que Basalt mantiene parte de los expertos en RAM del sistema. Los tests del autor reportan un 90,9% en GPQA Diamond, un 97,0% en GSM8K y un 98,2% en HumanEval en la versión con expertos MXFP8, aunque persisten rechazos en un 58% de las solicitudes de prueba. La licencia es qwen-community-1.0 y el uso comercial está sujeto a sus términos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE) con codificador de visión y tabla n-gram; 48 capas, 512 expertos por capa |
| Parametros totales | 125.000 millones (más 51.000 millones en tabla n-gram) |
| Parametros activos | 6.000 millones |
| Longitud de contexto | 262.144 tokens nativos |
| Tipos de cuantizacion | Expertos enrutados en MXFP8; resto de matrices grandes en Q8_0 |
| Idiomas soportados | Inglés, chino, multilingüe |
| Licencia | qwen-community-1.0 (etiquetada como "other") |
| Formato de pesos | Paquete Basalt (un único archivo, 176,9 GiB / 189,9 GB) |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-Flash-Next es un transformer de mezcla de expertos de la familia Qwen con 48 capas y 512 expertos por capa. De sus 125.000 millones de parámetros totales, solo 6.000 millones se activan por token, lo que reduce el coste de inferencia frente a un modelo denso de tamaño comparable. Incorpora además una tabla n-gram de 51.000 millones de parámetros, presumiblemente utilizada para decodificación especulativa o predicción auxiliar. El modelo es multimodal (image-text-to-text), con codificador de visión incluido en el paquete.

Sobre esta base, trohrbaugh aplicó una edición "descencerada" con Heretic (técnica de abliteración orientada a eliminar mecanismos de rechazo), y L3Digital convirtió los pesos BF16 resultantes a formato Basalt. La cuantización de expertos a MXFP8 y el resto a Q8_0 introduce una divergencia media KL de 0,0257 respecto a los pesos BF16 (intervalo de confianza del 95%: 0,0238 a 0,0277), con el mismo token más probable en el 94,6% de las posiciones. El autor no detalla el número de tokens de entrenamiento, la composición del dataset ni si se empleó RLHF o DPO sobre el modelo original.

## Capacidades

- Generación de texto y razonamiento con modo thinking activable y desactivable.
- Comprensión de imágenes (entrada image-text-to-text) con el codificador de visión incluido en el paquete.
- Generación de código: 98,2% en HumanEval (161 de 164) en la versión MXFP8.
- Matemáticas: 97,0% en los primeros 200 problemas de GSM8K (194 de 200) en la versión MXFP8.
- Razonamiento científico: 90,9% en GPQA Diamond (180 de 198 preguntas).
- Tool calling / function calling: 91,0 sobre 100 (media de tres ejecuciones en ToolEval Bench) en la versión MXFP8.
- Soporte multilingüe (inglés, chino y otros idiomas).
- Decodificación especulativa con dos drafters: el MTP propio del modelo y DFlash 2 de Inco AI (este último requiere una compilación de Basalt desde fuente con el pull request #4251).
- Capacidad de manejo de contexto largo: el autor encontró tres hechos ocultos en prompts de hasta 257.474 tokens.
- Vídeo: no probado.

## Casos de uso

- **Atención al cliente automatizada**: con 262.144 tokens de contexto nativo, el modelo puede mantener conversaciones multi-turno extensas con historial completo y documentación adjunta sin truncar, y el soporte de tool calling permite consultar sistemas de CRM o bases de conocimiento durante la conversación.
- **Análisis de documentos técnicos con imágenes**: el pipeline image-text-to-text permite procesar capturas, diagramas y páginas escaneadas junto a texto, por ejemplo para extraer especificaciones de fichas técnicas o revisar documentación de ingeniería.
- **Generación de código en producción**: el 98,2% en HumanEval y el soporte de function calling permiten integrarlo en pipelines de CI/CD para revisión automática, generación de tests o asistencia en completado de código.
- **Razonamiento científico asistido**: el 90,9% en GPQA Diamond lo hace adecuado para tareas de respuesta a preguntas de nivel universitario en ciencias, con el modo thinking activado para problemas que requieren cadenas de razonamiento largas.
- **Agentes multi-paso con herramientas**: el soporte de tool calling (91,0/100) y el contexto largo permiten construir agentes que planifiquen, invoquen APIs externas y mantengan estado a lo largo de muchas llamadas.
- **Análisis de corpus extensos**: la capacidad verificada de localizar hechos ocultos en niveles cercanos a 257.000 tokens lo hace útil para resumen o extracción sobre libros completos, expedientes legales o registros de proyectos.
- **Aplicaciones multilingües para mercados chino e inglés**: el soporte nativo de chino e inglés, junto con la etiqueta multilingüe, permite usarlo en producto orientado a ambos idiomas sin modelos separados.
- **Investigación en seguridad de modelos**: al ser una versión abliterada, puede servir para estudiar la eficacia de técnicas de eliminación de rechazos y su impacto en capacidades, aunque con las advertencias de la sección de limitaciones.

## Benchmarks y rendimiento

Los datos siguientes proceden de la model card del autor, medidos sobre Basalt 0.10.0 con la versión MXFP8 (este paquete) y comparados con la versión Q8_0 publicada por el mismo autor.

| Benchmark | MXFP8 (este paquete) | Q8_0 (referencia del autor) |
|---|---|---|
| GPQA Diamond (198 preguntas) | 90,9% (180/198, una ejecución) | 181/198 |
| GSM8K (primeras 200) | 97,0% (194/200) | 194/200 |
| HumanEval (164 problemas) | 98,2% (161/164) | 159/164 |
| Tool calling (ToolEval Bench, media de 3 ejecuciones, sobre 100) | 91,0 | 92,0 |
| Rechazos servidos (sobre 100, juez 1 / juez 2) | 58 / 61 | 58 / 59 |
| Divergencia KL media respecto a BF16 | 0,0257 (IC 95%: 0,0238-0,0277) | 0,0202 |
| Mismo token más probable que el padre | 94,6% | 95,4% |

| Métrica de rendimiento | Valor |
|---|---|
| Velocidad de escritura con MTP, tras 0 tokens | 248 tokens/s (MXFP8); 240 tokens/s (Q8_0) |
| Velocidad de escritura con MTP, tras 131.072 tokens | 219 tokens/s (MXFP8); 199 tokens/s (Q8_0) |
| VRAM en pico (262.144 tokens, caché FP16, una petición) | 96.498 MiB |
| Pesos en RAM junto a tarjeta de 96 GB | 58,6 GiB (MXFP8); 55,3 GiB (Q8_0) |

No se han publicado resultados de benchmarks sobre el modelo original Qwen3.8-Flash-Next en la información disponible.

## Requisitos de hardware

- **GPU**: el autor indica que se necesita una GPU NVIDIA Blackwell y "mucha RAM de sistema". No cabe en una tarjeta de 96 GB, por lo que parte de los expertos residen en RAM.
- **Medición real**: RTX PRO 6000 Blackwell (96 GB) con 125 GiB de RAM, Basalt 0.10.0, configurado para 262.144 tokens y una petición simultánea: 96.498 MiB de VRAM en pico, 58,6 GiB de pesos en RAM y 49.983 MiB de RAM libres tras la carga. Basalt llena la tarjeta disponible, así que no es un mínimo.
- **Tarjetas más pequeñas y menos RAM**: no probadas por el autor.
- **Uso en GPU de consumo**: no disponible en la información facilitada; el requisito explícito de Blackwell y la necesidad de RAM adicional sugieren que no es viable en GPUs de consumo convencionales.
- **Opciones de despliegue**: el paquete está en formato Basalt, por lo que se ejecuta con el motor Basalt 0.10.0 (con `--drafter mtp`). No se mencionan soportes para vLLM, llama.cpp, Ollama o TGI.
- **Compilación desde fuente**: el drafter DFlash 2 requiere una build de Basalt que incluya el pull request #4251 (integrado en main el 24 de diciembre de 2026 pero no presente en ninguna release aún). Sin `--drafter mtp` ni `--spec 0`, Basalt 0.10.0 falla con `dflash2: meta.dflash2 lacks a setting`.
- **Latencia y throughput**: 248 tokens/s con MTP tras 0 tokens y 219 tokens/s tras 131.072 tokens (una petición, GPU de 96 GB). No se facilitan latencias de primera token ni throughput con concurrencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Parámetros activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-Heretic-2 MXFP8 (este) | 125.000 M + 51.000 M tabla n-gram | 6.000 M | 262.144 | qwen-community-1.0 | Basalt (176,9 GiB) |
| Qwen3.8-Flash-Next-Heretic-2 Q8_0 | 125.000 M + 51.000 M tabla n-gram | 6.000 M | 262.144 | qwen-community-1.0 | Basalt (180,4 GiB) |
| Qwen3.8-Flash-Next-Basalt (original, jesdga) | no disponible | no disponible | no disponible | no disponible | Basalt (desde 65,6 GiB) |
| Qwen3.8-Flash-Next (original Qwen) | 125.000 M | 6.000 M | 262.144 | qwen-community-1.0 | BF16 |

La comparativa detallada con modelos de otros fabricantes de la misma categoría no está disponible en la información facilitada.

## Limitaciones y advertencias

- **Rechazos persistentes**: pese a la edición abliterada, el modelo sigue rechazando muchas solicitudes: 58 de 100 con thinking activado según un juez, 61 según un segundo juez. La abliteración no elimina por completo los mecanismos de seguridad.
- **Dependencia de hardware y versión del motor**: requiere GPU NVIDIA Blackwell, RAM de sistema sustancial y una versión concreta de Basalt (0.10.0 con `--drafter mtp`). El uso de DFlash 2 exige una build desde fuente aún no publicada en release.
- **Sin pruebas en hardware más modesto**: el autor no ha validado el funcionamiento en tarjetas por debajo de 96 GB ni con menos RAM; sus cifras de memoria no deben interpretarse como mínimos.
- **Divergencia por cuantización**: la cuantización MXFP8+Q8_0 introduce una divergencia media KL de 0,0257 respecto al BF16 y puede alterar decisiones en tareas sensibles; la variante Q8_0 es más fiel (KL 0,0202).
- **Riesgo de alucinación**: no se proporcionan tasas de alucinación medidas. Al ser un modelo editado para eliminar controles de rechazo, el riesgo de respuestas erróneas o inapropiadas en dominios sensibles aumenta.
- **Vídeo**: no probado.
- **Restricciones de licencia**: la licencia es qwen-community-1.0. No se detallan en la información disponible las condiciones concretas para uso comercial; deben revisarse antes de desplegarlo en producción.
- **Origen no oficial**: es una conversión independiente de L3Digital, no avalada por el equipo Qwen, trohrbaugh, Inco AI ni el autor de Basalt. Los resultados reportados son del autor y no han sido replicados por terceros.
- **Contexto largo**: la capacidad de manejo de contexto se verificó con hechos ocultos hasta 257.474 tokens, pero el comportamiento en extremos del contexto puede degradarse.
- **Idiomas**: el soporte nativo confirmado es inglés y chino; el resto de idiomas figuran como "multilingüe" pero sin evaluación detallada.

## Enlaces

- Hugging Face: https://huggingface.co/L3Digital/Qwen3.8-Flash-Next-Heretic-2-MXFP8-DQ8-Basalt
- Modelo base (heretic-2): https://huggingface.co/trohrbaugh/Qwen3.8-Flash-Next-heretic-2
- Variante Q8_0 del mismo autor: https://huggingface.co/L3Digital/Qwen3.8-Flash-Next-Heretic-2-Q8_0-Basalt
- Versión original Basalt de jesdga: https://huggingface.co/jesdga/Qwen3.8-Flash-Next-Basalt
- Colección de paquetes Basalt de L3Digital: https://huggingface.co/collections/L3Digital/l3digital-basalt-model-packs-6b26c418c84a04a63bc61e29
- Motor Basalt: https://github.com/jesdga95/basalt
- Pull request #4251 (soporte DFlash 2): https://github.com/jesdga95/basalt/pull/4251
