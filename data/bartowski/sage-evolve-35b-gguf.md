# bartowski/Sage-Evolve-35B-GGUF

## Resumen

Sage-Evolve-35B es un modelo de lenguaje conversacional de tipo mezcla de expertos (MoE) desarrollado por el grupo InternLM, construido sobre la arquitectura Qwen3.5 y afinado mediante un proceso automatizado de post-entrenamiento por auto-evolución orientado a comprensión de contexto largo, seguimiento de instrucciones, programación y escritura. El checkpoint original cuenta con 36B parámetros (35.505.251.456 según los safetensors publicados) y se distribuye bajo licencia MIT, lo que facilita su uso comercial sin restricciones adicionales.

La ficha que nos ocupa corresponde a la cuantización GGUF realizada por bartowski mediante llama.cpp (release b13019) con calibración imatrix, lo que permite ejecutar el modelo en hardware de consumo y en entornos de servidor con llama.cpp, Ollama o interfaces compatibles. El modelo soporta entrada de texto e imagen (requiere el archivo mmproj), decodificación especulativa mediante MTP y un formato de prompt estilo ChatML con etiquetas think para el razonamiento.

Su relevancia actual radica en la combinación de tres factores poco habituales en modelos abiertos de este tamaño: licencia MIT permisiva, capacidades multimodales (image-text-to-text) y un pipeline de auto-mejora que busca reducir la dependencia de anotación humana en el post-entrenamiento. La disponibilidad de cuantizaciones desde IQ4_XS (20,36 GB) hasta bf16 (71,07 GB) lo hace desplegable en un espectro amplio de configuraciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) basada en Qwen3.5; transformer con decodificacion especulativa MTP |
| Parametros totales | 35.505.251.456 (36B en el checkpoint fuente) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el modelo se describe como de contexto largo, sin cifra concreta) |
| Tipos de cuantizacion | bf16, Q8_0, Q6_K_L, Q6_K, Q6_K_S, Q5_K_M, Q5_K_S, IQ4_NL, Q4_1, Q4_K_L, Q4_K_M, Q4_K_S, Q4_0, IQ4_XS |
| Idiomas soportados | ingles (en), chino (zh) |
| Licencia | MIT |
| Formato de pesos | GGUF (cuantizaciones de llama.cpp); safetensors en el modelo base |
| Tamano del repo | 573,9 GB |
| Entrada multimodal | texto e imagen (requiere archivo mmproj) |
| Decodificacion especulativa | si (MTP) |
| Calibracion | imatrix |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura de mezcla de expertos (MoE) construida sobre Qwen3.5, según indica la model card del cuantizador. La naturaleza MoE implica que, aunque el checkpoint completo contiene 36B parámetros, solo una fracción se activa por token, lo que reduce el coste computacional de inferencia respecto a un modelo denso del mismo tamaño; no obstante, la información proporcionada no detalla el número de parámetros activos ni el número de expertos. El modelo incorpora decodificación especulativa mediante MTP (multi-token prediction), una técnica que permite proponer varios tokens por paso y verificar su aceptación, acelerando la generación en implementaciones compatibles.

El entrenamiento parte de un proceso de post-entrenamiento por auto-evolución (self-evolution post-training) automatizado, orientado explícitamente a comprensión de contexto largo, seguimiento de instrucciones, programación y escritura. La información disponible no especifica el volumen de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas concretas de RLHF o DPO; la model card solo caracteriza el proceso como automatizado y de auto-mejora. Tampoco se detallan innovaciones adicionales de atención más allá de la base Qwen3.5 y el soporte MTP.

## Capacidades

- Generación de texto conversacional multi-turno con formato de prompt ChatML.
- Razonamiento explícito mediante etiquetas think en el turno del asistente.
- Comprensión de contexto largo, según el objetivo declarado del post-entrenamiento.
- Programación y escritura técnica, ámbitos destacados en el proceso de afinado.
- Seguimiento de instrucciones complejas.
- Soporte de tool calling / function calling con un formato XML específico (bloques tool_call y function con parámetros).
- Entrada de imagen en modo image-text-to-text, siempre que se cargue el archivo mmproj junto con los pesos.
- Capacidades multilingües limitadas a inglés y chino.
- Decodificación especulativa MTP para acelerar la inferencia.

## Casos de uso

- Asistente conversacional multi-turno: el modelo mantiene diálogos prolongados con formato ChatML y contexto largo, adecuado para atención al cliente o soporte técnico donde la conversación acumula historial extenso.
- Generación de código en producción: su afinado en programación y el soporte de tool calling permiten integrarlo en pipelines que invocan funciones externas (compiladores, linters, APIs de CI/CD) mediante el formato XML documentado.
- Agentes con razonamiento multi-paso: las etiquetas think permiten separar el razonamiento interno de la respuesta final, útil en orquestadores de agentes que necesitan trazas de decisión auditables.
- Análisis de documentos extensos: la orientación a contexto largo lo hace apto para resumir o extraer información de contratos, informes o bases de conocimiento de gran tamaño.
- Procesamiento de documentos con imagen: al aceptar entrada image-text-to-text con el archivo mmproj, puede extraer información de capturas, formularios escaneados o diagramas combinados con texto.
- Despliegue local en estaciones de trabajo: las cuantizaciones Q4_K_M (21,62 GB) e IQ4_XS (20,36 GB) permiten ejecución en GPUs de consumo de gama alta con llama.cpp u Ollama, sin depender de servicios en la nube.
- Generación de contenido en inglés y chino: útil para equipos que producen documentación o material de marketing bilingüe en esos dos idiomas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (pesos + overhead de contexto, aproximada):
  - bf16: ~71 GB de pesos; requiere múltiples GPU o GPU de 80 GB con margen limitado.
  - Q8_0: ~38 GB; viable en A100 40 GB o H100.
  - Q6_K: ~31 GB; cabe en A100 40 GB y en RTX 5090 (32 GB) con contexto reducido.
  - Q5_K_M: ~26 GB; viable en RTX 4090 (24 GB) solo con contexto corto o descarga parcial a RAM; más cómodo en GPUs de 32 GB o superiores.
  - Q4_K_M: ~21,6 GB; cabe en RTX 4090 (24 GB) con contexto moderado; también en RTX 3090.
  - IQ4_XS: ~20,4 GB; la opción más ajustada para GPUs de 24 GB.
- GPU recomendadas: A100 40/80 GB y H100 para bf16 y Q8_0; RTX 4090, RTX 3090 y RTX 5090 para cuantizaciones Q4 y Q5; configuraciones multi-GPU para precisión alta.
- Cabe en GPU de consumo: sí, con cuantizaciones Q4 (aproximadamente 20-22 GB) en tarjetas de 24 GB o más; en tarjetas de 16 GB requeriría descarga parcial de capas a RAM y penalización de velocidad.
- Opciones de despliegue: llama.cpp (versión b13019 o superior, usada para la cuantización), Ollama, interfaces compatibles con GGUF; el modelo base en safetensors puede servirse con vLLM o TGI si se dispone de hardware suficiente.
- Latencia y throughput: no disponible. La decodificación especulativa MTP puede mejorar el throughput en implementaciones que la soporten, pero no se han publicado cifras.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones completas de modelos comparables en la información proporcionada, por lo que la comparación cuantitativa no es posible. A modo orientativo, se indica la relación con alternativas de la misma categoría:

| Modelo | Parametros | Contexto | Licencia | Formato disponible | Notas |
|---|---|---|---|---|---|
| Sage-Evolve-35B (esta ficha) | 36B (MoE) | no disponible | MIT | GGUF, safetensors | Multimodal, tool calling, MTP |
| Qwen3.5 (arquitectura base) | no disponible | no disponible | no disponible | no disponible | Base sobre la que se construye Sage-Evolve |
| Alternativas MoE abiertas de tamano similar | no disponible | no disponible | no disponible | no disponible | Sin datos verificables en la informacion disponible |

## Limitaciones y advertencias

- Idiomas: solo se declaran inglés y chino; el rendimiento en castellano no está garantizado y probablemente sea inferior.
- Contexto: aunque se describe como modelo de contexto largo, no se publica la cifra exacta de tokens, lo que impide dimensionar correctamente el despliegue.
- Parámetros activos: al ser MoE, el coste real de inferencia depende de los expertos activados, dato no disponible; las estimaciones de VRAM deben validarse empíricamente.
- Alucinación: no se han publicado evaluaciones de fidelidad ni tasas de alucinación; en tareas de alto riesgo debe aplicarse verificación externa.
- Sesgos: no se documentan análisis de sesgo; al entrenarse principalmente en inglés y chino, puede reflejar sesgos culturales de esos corpus.
- Tool calling: el formato XML es específico y requiere un parser dedicado; un formateo incorrecto del prompt puede degradar la calidad de las llamadas a funciones.
- Multimodalidad: la entrada de imagen exige cargar el archivo mmproj; sin él, el modelo opera solo con texto.
- Licencia MIT: permisiva para uso comercial, pero conviene revisar las condiciones del modelo base y de los datos de entrenamiento originales, no detalladas en la información disponible.
- Madurez: el repositorio GGUF registra 0 descargas y 0 likes en el momento de la consulta, por lo que carece de validación comunitaria amplia.
- Producción: sin benchmarks publicados ni cifras de latencia, no se recomienda su adopción en producción sin una evaluación propia previa.

## Enlaces

- Repositorio GGUF: https://huggingface.co/bartowski/Sage-Evolve-35B-GGUF
- Modelo base: https://huggingface.co/internlm/Sage-Evolve-35B
- llama.cpp (release usada para cuantizar): https://github.com/ggml-org/llama.cpp/releases/tag/b13019
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp/
- Cuantización Q4_K_M recomendada: https://huggingface.co/bartowski/Sage-Evolve-35B-GGUF/blob/main/Sage-Evolve-35B-Q4_K_M.gguf
- Pesos bf16: https://huggingface.co/bartowski/Sage-Evolve-35B-GGUF/tree/main/Sage-Evolve-35B-bf16
