# mradermacher/OpenThai2.2-Qwen4-35b-a3b-i1-GGUF

## Resumen

OpenThai2.2-Qwen4-35b-a3b es un modelo de lenguaje de tipo mezcla de expertos (MoE) desarrollado por el equipo iapp, orientado al idioma tailandés y al inglés, con capacidades declaradas de visión, razonamiento y tool calling. La ficha que nos ocupa no es el modelo original, sino la cuantización GGUF publicada por mradermacher bajo el esquema i1 (imatrix), que permite ejecutar el modelo en hardware de consumo mediante llama.cpp y derivados.

El modelo parte de una arquitectura Qwen4 con 56.376.690.560 parámetros totales (unos 56,4 mil millones), de los cuales solo una fracción se activa por token al tratarse de un MoE con 35b-a3b en la nomenclatura (aproximadamente 35 mil millones de parámetros y 3 mil millones activos, según la convención de nombres del autor; el dato exacto de parámetros activos no se detalla en la información disponible). El repositorio GGUF ocupa 697,8 GB e incluye 24 cuantizaciones distintas, desde IQ1_S (20,8 GB) hasta Q6_K (52,0 GB).

La relevancia de esta ficha radica en que ofrece una vía práctica para desplegar un modelo tailandés de gran tamaño con visión y razonamiento en entornos locales, algo poco habitual en el ecosistema open source, donde los modelos centrados en tailandés suelen ser de menor escala. La licencia Apache 2.0 facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) basada en Qwen4, con módulo de visión (vision-language) |
| Parametros totales | 56.376.690.560 (≈56,4 mil millones) |
| Parametros activos | ≈3 mil millones (según nomenclatura 35b-a3b; dato exacto no disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K_S, i1-Q2_K, i1-IQ3_XXS, i1-IQ3_XS, i1-IQ3_M, i1-Q3_K_S, i1-IQ3_S, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-Q4_K_S, i1-Q4_1, i1-Q4_K_M, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K (más fichero imatrix) |
| Idiomas soportados | Tailandés (th) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones i1 con imatrix); el modelo base en safetensors |

## Arquitectura y entrenamiento

La información disponible no detalla la composición del dataset de entrenamiento ni el número de tokens utilizados. La arquitectura se describe como MoE basada en Qwen4, con un total de 56,4 mil millones de parámetros y aproximadamente 3 mil millones activos por token, lo que reduce el coste computacional de inferencia frente a un modelo denso del mismo tamaño. El modelo incorpora un módulo de visión (vision-language) y capacidades de razonamiento y tool calling, según las etiquetas del repositorio.

La cuantización i1 de mradermacher emplea un fichero imatrix (0,5 GB) para ponderar la importancia de los tensores durante la cuantización, lo que mejora la calidad de las cuantizaciones de baja precisión respecto a las estáticas. El repositorio incluye además una versión estática de las cuantizaciones en un repositorio separado y advierte de que los ficheros mmproj para la parte de visión, si existen, se encuentran en el repositorio estático, no en el i1.

## Capacidades

- Generación de texto conversacional en tailandés e inglés.
- Razonamiento multi-paso, con soporte de etiquetas think para modos de pensamiento explícito.
- Tool calling y function calling, orientado a integración con agentes.
- Capacidades de visión (vision-language), con módulo mmproj disponible en el repositorio estático.
- Soporte multilingüe limitado a tailandés e inglés.
- Compatible con endpoints de inferencia (etiqueta endpoints_compatible).

## Casos de uso

- Atención al cliente en tailandés: el modelo puede gestionar conversaciones multi-turno en tailandés con calidad superior a modelos pequeños, aprovechando su naturaleza MoE para mantener un coste de inferencia contenido pese al tamaño total.
- Asistente de documentación bilingüe th/en: traducción y resumen de documentos técnicos entre tailandés e inglés, con soporte de contexto conversacional.
- Análisis de imágenes con texto en tailandés: al incorporar visión, puede describir capturas, diagramas o documentos escaneados y responder preguntas sobre ellos en tailandés.
- Agentes automatizados con tool calling: integración en pipelines que requieran llamadas a funciones externas (APIs, bases de datos) con razonamiento intermedio.
- Despliegue local en estaciones de trabajo: con cuantizaciones Q4_K_M (37,0 GB) o IQ4_XS (32,0 GB) puede ejecutarse en GPUs de consumo de gama alta o en configuraciones multi-GPU.
- Investigación en modelos tailandeses: base para experimentos de ajuste fino o evaluación comparativa de modelos MoE centrados en lenguas de bajos recursos.
- Generación de código con comentarios en tailandés: útil para equipos de desarrollo en Tailandia que documentan en su idioma.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: desde ~21 GB para IQ1_S hasta ~52 GB para Q6_K; las cuantizaciones recomendadas Q4_K_M (37,0 GB) e IQ4_XS (32,0 GB) requieren al menos 32-40 GB de VRAM para caber completamente en GPU.
- GPU recomendadas: A100 80 GB o H100 para las cuantizaciones altas; RTX 4090 (24 GB) solo permite las cuantizaciones más bajas (IQ1-IQ2) o descarga parcial a CPU.
- En GPU de consumo: posible con IQ2_M (25,0 GB) o inferiores en RTX 4090/3090 con offloading parcial; las cuantizaciones Q4 requieren 2×RTX 4090 o una RTX 6000 Ada.
- Despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF; para la parte de visión se necesita el fichero mmproj del repositorio estático.
- Latencia y throughput: no disponibles; al ser MoE con ~3B activos, se espera un throughput notablemente superior al de un denso de 56B, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| OpenThai2.2-Qwen4-35b-a3b (i1 GGUF) | 56,4B totales / ~3B activos | no disponible | Apache 2.0 | GGUF | Enfoque tailandés, visión y tool calling |
| Qwen3-30B-A3B (abliterated, mradermacher) | 30B totales / ~3B activos | no disponible | según modelo base | GGUF | MoE generalista, sin enfoque tailandés específico |
| Modelos tailandeses densos de 7-13B | 7-13B | variable | variable | safetensors/GGUF | Menor calidad potencial, menor coste de hardware |

La comparación con alternativas tailandesas específicas no está disponible en la información proporcionada; los modelos citados son referencias del mismo autor de cuantizaciones, no equivalentes directos.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; al entrenarse con datos de web, es probable que herede sesgos de esos corpus.
- Riesgo de alucinación: inherente a los modelos generativos; las cuantizaciones de muy baja precisión (IQ1, IQ2) degradan la calidad y aumentan el riesgo.
- Limitaciones de idioma: solo tailandés e inglés declarados; el rendimiento en castellano no está garantizado.
- Longitud de contexto: no disponible; conviene verificarla antes de usarla en producción con documentos largos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero debe verificarse la licencia del modelo base iapp/OpenThai2.2-Qwen4-35b-a3b, que puede imponer condiciones adicionales.
- Caveat de producción: las cuantizaciones i1 de baja precisión pueden degradar tareas de razonamiento y tool calling; para producción se recomienda Q4_K_M o superior.
- El repositorio i1 no incluye los ficheros mmproj de visión; deben descargarse del repositorio estático.

## Enlaces

- Repositorio GGUF i1: https://huggingface.co/mradermacher/OpenThai2.2-Qwen4-35b-a3b-i1-GGUF
- Repositorio de cuantizaciones estáticas: https://huggingface.co/mradermacher/OpenThai2.2-Qwen4-35b-a3b-GGUF
- Modelo base: https://huggingface.co/iapp/OpenThai2.2-Qwen4-35b-a3b
- Página de descargas del autor: https://hf.tst.eu/model#OpenThai2.2-Qwen4-35b-a3b-i1-GGUF
- FAQ y solicitudes de modelos: https://huggingface.co/mradermacher/model
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Análisis de tipos de cuantización (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
