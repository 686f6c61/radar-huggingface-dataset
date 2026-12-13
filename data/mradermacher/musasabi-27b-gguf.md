# mradermacher/Musasabi-27B-GGUF

## Resumen

Musasabi-27B es un modelo de lenguaje de 27.320.697.856 parámetros (aproximadamente 27,3 mil millones) desarrollado por yuu1ch13 y distribuido en formato GGUF por mradermacher. Está orientado a tareas de programación y uso como agente, y según las etiquetas de su model card deriva de la familia Qwen3.5, con un proceso de ajuste fino que emplea LoRA, QLoRA y GRPO (optimización de política relativa a grupos). Se publica bajo licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales.

El modelo base es yuu1ch13/Musasabi-27B, un checkpoint en bf16 y safetensors. Esta ficha cubre la versión cuantizada publicada por mradermacher, que ofrece un conjunto de cuantizaciones estáticas en formato GGUF (desde Q2_K hasta Q8_0) junto con dos ficheros mmproj para un complemento multimodal. La disponibilidad de estos cuantos permite ejecutar el modelo en hardware de consumo, algo inviable con los pesos en bf16 (más de 50 GB).

La relevancia de esta ficha es doble: por un lado, documenta un modelo especializado en código y agentes con licencia permisiva; por otro, advierte de que la información publicada es escasa (sin pipeline declarado, sin benchmarks, sin model card detallada del autor original) y de que el repositorio es muy reciente y sin descargas ni valoraciones en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de Qwen3.5, según etiquetas del autor) |
| Parametros totales | 27.320.697.856 (27,3 B) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, mmproj-Q8_0, mmproj-f16 |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones); el modelo base en safetensors/bf16 |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna más allá de las etiquetas de la model card, que apuntan a un transformer decoder-only de la familia Qwen3.5. El modelo base se distribuye en bf16 y safetensors, y el proceso de ajuste descrito en las etiquetas incluye LoRA y QLoRA (ajuste eficiente en parámetros) junto con GRPO, un algoritmo de optimización por refuerzo que se emplea habitualmente para mejorar el razonamiento y el cumplimiento de instrucciones. No se especifican el número de tokens de entrenamiento, la composición del dataset ni si hubo una fase de DPO o RLHF adicional.

El repositorio cuantizado por mradermacher incluye dos ficheros mmproj (Q8_0 y f16), lo que sugiere que el modelo base incorpora un proyector multimodal, probablemente para entrada de imágenes. No obstante, la model card no confirma oficialmente capacidades de visión ni describe el codificador visual asociado, por lo que este extremo debe tratarse como no verificado. Tampoco se documentan innovaciones técnicas como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional en inglés, con etiquetas que indican uso orientado a código y agentes.
- Programación: el modelo está etiquetado como "coding", lo que sugiere entrenamiento específico para generación y edición de código.
- Uso como agente: la etiqueta "agent" indica soporte previsto para flujos multi-paso, aunque no se detalla el soporte concreto de tool calling o function calling.
- Razonamiento: el uso de GRPO en el ajuste apunta a mejoras en tareas de razonamiento, sin datos públicos que lo cuantifiquen.
- Multimodalidad: los ficheros mmproj incluidos en el repo GGUF apuntan a un complemento multimodal (probablemente visión), no confirmado en la model card.
- Idiomas: únicamente inglés declarado; no se garantiza calidad en castellano ni en otros idiomas.
- Compatibilidad con endpoints: la etiqueta "endpoints_compatible" indica que puede servirse a través de infraestructura compatible con la API de Hugging Face.

## Casos de uso

- Asistente de programación en local: con la cuantización Q4_K_M (17,1 GB) el modelo cabe en una GPU de consumo de 24 GB y puede integrarse en editores o terminales para autocompletado y generación de código sin enviar datos a la nube.
- Agente de automatización de tareas de desarrollo: su etiqueta "agent" y el ajuste con GRPO lo hacen adecuado para pipelines que encadenan pasos (leer un repositorio, proponer un parche, ejecutar tests), siempre que se valide el soporte real de tool calling.
- Generación de código en CI/CD: puede desplegarse con llama.cpp u Ollama en servidores con GPU para tareas de revisión automática de código y generación de tests, gracias a la licencia Apache 2.0 que permite uso comercial.
- Prototipado de asistentes conversacionales en inglés: su formato GGUF y su compatibilidad con endpoints facilitan el despliegue rápido en entornos de prueba con presupuesto limitado.
- Investigación sobre ajuste con GRPO: al ser un modelo derivado de Qwen3.5 ajustado con refuerzo, sirve como caso de estudio para reproducir experimentos de alineación en modelos de ~27 B.
- Evaluación de cuantizaciones: el repositorio ofrece un espectro amplio de cuantos (de Q2_K a Q8_0) que permite medir el impacto de la compresión en calidad y latencia sobre un mismo modelo base.
- Procesamiento multimodal experimental: si se confirma la funcionalidad del proyector mmproj, podría emplearse para tareas de descripción de imágenes o extracción de información de capturas, aunque sin garantías documentadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (según tamaño de cuantización):
  - Q2_K: ~11,4 GB.
  - Q3_K_M: ~13,8 GB.
  - IQ4_XS: ~15,8 GB.
  - Q4_K_M: ~17,1 GB.
  - Q5_K_M: ~19,8 GB.
  - Q6_K: ~22,6 GB.
  - Q8_0: ~29,2 GB.
  - Pesos bf16 del modelo base: superior a 50 GB (no cabe en GPU de consumo).
- GPU recomendadas: RTX 4090 (24 GB) para Q4_K_M y Q5_K_M; RTX 3090 (24 GB) para cuantizaciones medias; A100 40/80 GB o H100 para Q8_0 y bf16; configuraciones multi-GPU para el modelo sin cuantizar.
- Cabe en GPU de consumo: sí, en tarjetas de 16 GB con Q3_K_S o IQ4_XS (con riesgo de desbordamiento a RAM si el contexto es largo) y en tarjetas de 24 GB con Q4_K_M o Q5_K_M.
- Opciones de despliegue: llama.cpp, Ollama, y servidores compatibles con la API de Hugging Face (etiqueta "endpoints_compatible"). No se confirma soporte de vLLM o TGI para el formato GGUF.
- Latencia y throughput: no disponibles; dependen del hardware y de la cuantización elegida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Musasabi-27B (esta ficha) | 27,3 B | no disponible | Apache 2.0 | GGUF, safetensors | Especializado en código y agentes, sin benchmarks publicados |
| Qwen2.5-Coder-32B | 32,5 B | 128 K (según familia) | Apache 2.0 | safetensors, GGUF | Referencia consolidada en código, con benchmarks públicos |
| Gemma 2 27B | 27 B | 8 K | Gemma license | safetensors, GGUF | Mismo orden de tamaño, licencia menos permisiva para uso comercial |
| CodeLlama-34B | 34 B | 16 K | Llama 2 license | safetensors, GGUF | Enfocado a código, licencia con restricciones |

La comparación es orientativa: no se dispone de datos de rendimiento de Musasabi-27B que permitan una comparación cuantitativa con estas alternativas.

## Limitaciones y advertencias

- Ausencia total de benchmarks y de model card detallada del autor original: no es posible verificar la calidad real del modelo ni su rendimiento en código o agentes.
- Idiomas: solo se declara inglés; el rendimiento en castellano es desconocido y probablemente deficiente.
- Riesgo de alucinación: inherente a los modelos de 27 B sin datos de evaluación públicos; en tareas de código puede generar APIs o funciones inexistentes.
- Contexto: se desconoce la longitud de ventana, lo que impide planificar su uso en repositorios o documentos largos.
- Multimodalidad no confirmada: los ficheros mmproj sugieren visión, pero la model card no lo documenta; no debe asumirse en producción.
- Licencia Apache 2.0: permisiva para uso comercial, pero conviene revisar las obligaciones de atribución y las posibles licencias de los datos de entrenamiento del modelo base.
- Repositorio sin descargas ni valoraciones y creado recientemente: no hay evidencia de comunidad ni de mantenimiento continuado.
- Las cuantizaciones de baja precisión (Q2_K, Q3_K_M) degradan la calidad; para uso en producción se recomienda Q4_K_M o superior.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Musasabi-27B-GGUF
- Modelo base: https://huggingface.co/yuu1ch13/Musasabi-27B
- Página de descargas del cuantizador: https://hf.tst.eu/model#Musasabi-27B-GGUF
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantización de mradermacher: https://huggingface.co/mradermacher/model_requests
- Comparativa de cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Empresa del cuantizador: https://www.nethype.de/
