# mradermacher/Web-Qwen3.5-9B-Uncensored-i1-GGUF

## Resumen

Web-Qwen3.5-9B-Uncensored-i1-GGUF es una cuantización en formato GGUF del modelo Web-Qwen3.5-9B-Uncensored, desarrollado originalmente por el usuario master-is-six y cuantizado por mradermacher. Se trata de un modelo multimodal (VLM) de aproximadamente 8.950 millones de parámetros, construido sobre la arquitectura Qwen 3.5 y especializado en desarrollo web (frontend, WebGL, Three.js). La variante "uncensored" indica que ha sido sometido a un proceso de abliteration para eliminar los mecanismos de rechazo, resultando en un modelo de "zero-refusal".

La relevancia de esta ficha radica en que combina tres características poco habituales en un mismo artefacto: capacidades de visión, especialización en código web y un post-entrenamiento orientado a eliminar restricciones de contenido. El repositorio i1-GGUF proporciona cuantizaciones con imatrix (importancia matricial) en un amplio rango de tipos, desde IQ1_S (3,0 GB) hasta Q6_K (7,5 GB), lo que permite desplegar el modelo en hardware muy diverso.

El modelo base declara licencia Apache 2.0 y soporte para inglés y chino. La información pública disponible es limitada: no se detallan la composición del dataset de entrenamiento, la longitud de contexto ni resultados de benchmarks, por lo que varios apartados de esta ficha se marcan como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (VLM) basada en Qwen 3.5; detalles internos no disponibles |
| Parametros totales | 8.953.803.264 (≈8,95 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1 (imatrix): IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, Q3_K_S, IQ3_XS, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_K_S, IQ4_NL, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K; también disponible fichero imatrix |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones i1); repositorio estático adicional con cuantizaciones estáticas y posibles ficheros mmproj |

## Arquitectura y entrenamiento

El modelo base es un transformer multimodal de tipo VLM construido sobre la familia Qwen 3.5, con aproximadamente 8,95 mil millones de parámetros. La model card del repositorio de cuantización no proporciona detalles sobre el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF o DPO. Los tags indican "post-trained", "abliterated" y "dual-mode-uncensored", lo que sugiere un proceso de abliteration (eliminación de direcciones de activación asociadas al rechazo) y un post-entrenamiento orientado a eliminar respuestas de negativa.

La innovación técnica destacable de este artefacto no está en la arquitectura, sino en el pipeline de cuantización: mradermacher ha generado cuantizaciones i1 (imatrix) a partir de un fichero de importancia matricial, lo que típicamente mejora la calidad frente a cuantizaciones estáticas del mismo tamaño. El repositorio incluye además un fichero `.imatrix.gguf` (0,1 GB) para que otros usuarios puedan generar sus propias cuantizaciones. Al ser un modelo de visión, los ficheros mmproj necesarios para el procesamiento de imágenes se alojan en el repositorio estático enlazado, no en este repositorio i1.

## Capacidades

- Generación de texto conversacional en inglés y chino.
- Procesamiento de imágenes (modelo de visión y lenguaje, VLM), siempre que se utilicen los ficheros mmproj del repositorio estático.
- Especialización en desarrollo web: frontend, WebGL y Three.js, según los tags del autor.
- Modo "zero-refusal" / "dual-mode-uncensored": el modelo ha sido abliterado para minimizar las respuestas de rechazo.
- Razonamiento multi-turno conversacional (tag "conversational").
- Compatibilidad con endpoints (tag "endpoints_compatible"), lo que facilita su integración en servicios de inferencia.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo de pensamiento explícito (etiquetas think): no disponible en la información proporcionada.

## Casos de uso

- Generación de componentes frontend: el modelo puede producir código HTML, CSS y JavaScript para interfaces de usuario, aprovechando su especialización declarada en desarrollo web. Adecuado para prototipado rápido de maquetas y componentes reutilizables.
- Creación de escenas WebGL y Three.js: dado su entrenamiento orientado a gráficos 3D en navegador, puede generar código de inicialización de escenas, materiales, luces y animaciones, lo que lo hace útil para demos interactivas y visualizaciones 3D.
- Asistente de revisión de código web: con capacidad multimodal, puede recibir capturas de pantalla de una interfaz y sugerir correcciones de maquetación o código asociado, integrándose en flujos de revisión de diseño.
- Despliegue local en estaciones de trabajo con GPU de consumo: las cuantizaciones Q4_K_M (5,8 GB) o Q5_K_M (6,6 GB) permiten ejecutar el modelo en GPUs con 8-12 GB de VRAM mediante llama.cpp u Ollama, útil para desarrolladores que necesitan privacidad y no quieren depender de APIs externas.
- Experimentación en investigación sobre alineación y abliteration: al ser un modelo "uncensored" con licencia Apache 2.0, sirve como objeto de estudio para analizar cómo la eliminación de direcciones de rechazo afecta a la calidad general y a los sesgos del modelo.
- Generación de contenido sin filtros en entornos controlados: para aplicaciones de escritura creativa o generación de escenarios donde las respuestas de rechazo resultan un obstáculo, siempre que el despliegue cumpla con la legislación aplicable y las políticas internas de la organización.
- Integración en pipelines de CI/CD para documentación de código web: el modelo puede generar documentación técnica o comentarios explicativos sobre fragmentos de código frontend, aunque no se dispone de datos sobre su fiabilidad en tareas de razonamiento complejo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (según tamaño de cuantización):
  - IQ1_S / IQ1_M: ~3,0-3,1 GB.
  - IQ2_XXS a IQ2_M: ~3,3-3,8 GB.
  - Q2_K / Q3_K_S / IQ3_XS: ~3,9-4,4 GB.
  - IQ3_S / IQ3_M / Q3_K_M: ~4,5-4,8 GB.
  - IQ4_XS / Q4_K_S / Q4_K_M: ~5,4-5,8 GB.
  - Q5_K_S / Q5_K_M: ~6,4-6,6 GB.
  - Q6_K: ~7,5 GB.
- GPU recomendadas: no disponible en la información proporcionada; por tamaño, las cuantizaciones Q4 y Q5 encajan en GPUs de consumo con 8-12 GB de VRAM (por ejemplo, RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070). Las cuantizaciones Q6_K requieren al menos 8 GB de VRAM libre.
- Cabe en GPU de consumo: sí, en la mayoría de cuantizaciones (Q4_K_M y superiores en GPUs de 8 GB o más; las cuantizaciones IQ1-IQ3 en GPUs de 4-6 GB).
- Opciones de despliegue: llama.cpp, Ollama y otros runners compatibles con GGUF. Para el procesamiento de imágenes es necesario cargar los ficheros mmproj del repositorio estático. vLLM y TGI no se mencionan en la información disponible para este formato.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Web-Qwen3.5-9B-Uncensored-i1-GGUF (este) | ~8,95 B | no disponible | Apache 2.0 | GGUF (i1) | VLM especializado en web, abliterado |
| Web-Qwen3.5-9B-Uncensored-GGUF (estático) | ~8,95 B | no disponible | Apache 2.0 | GGUF (estático) | Misma base, cuantizaciones estáticas y mmproj |
| Qwen 2.5 VL 7B | ~7 B | no disponible en esta ficha | Apache 2.0 | safetensors, GGUF | VLM generalista de referencia de la familia Qwen |
| Llama 3.2 11B Vision | ~11 B | no disponible en esta ficha | Llama 3.2 Community License | safetensors, GGUF | VLM generalista, licencia con restricciones |

La comparación con alternativas concretas se limita a la categoría (VLM de ~7-11 B). No se dispone de datos de rendimiento comparativo para este modelo.

## Limitaciones y advertencias

- Alucinación: no se han publicado evaluaciones de fidelidad; como todo modelo generativo, puede producir código o descripciones incorrectas, especialmente en APIs de Three.js o WebGL poco representadas en el entrenamiento.
- Sesgos: el proceso de abliteration elimina mecanismos de rechazo, lo que puede aumentar la probabilidad de generar contenido sesgado, ofensivo o inseguro sin advertencia. No se han publicado análisis de sesgo.
- Idiomas: solo se declaran inglés y chino; el rendimiento en castellano no está garantizado y probablemente sea inferior.
- Contexto: la longitud de contexto no está documentada, lo que impide planificar su uso en tareas de contexto largo.
- Licencia: Apache 2.0 permite uso comercial, pero el despliegue de un modelo "uncensored" puede entrar en conflicto con legislaciones sobre contenido y con las políticas de las plataformas de alojamiento; la responsabilidad recae en el desplegador.
- Visión: los ficheros mmproj no están en este repositorio i1, sino en el estático; un despliegue que solo descargue este repositorio no podrá procesar imágenes.
- Calidad de cuantizaciones extremas: las cuantizaciones IQ1 e IQ2 (3,0-3,8 GB) degradan notablemente la calidad; el propio autor las etiqueta como "for the desperate" o "very low quality".
- Datos de entrenamiento y benchmarks ausentes: no es posible verificar afirmaciones sobre capacidades de código web ni comparar su rendimiento con alternativas.

## Enlaces

- Repositorio Hugging Face (este modelo): https://huggingface.co/mradermacher/Web-Qwen3.5-9B-Uncensored-i1-GGUF
- Repositorio de cuantizaciones estáticas: https://huggingface.co/mradermacher/Web-Qwen3.5-9B-Uncensored-GGUF
- Modelo base: https://huggingface.co/master-is-six/Web-Qwen3.5-9B-Uncensored
- Página de descargas del cuantizador: https://hf.tst.eu/model#Web-Qwen3.5-9B-Uncensored-i1-GGUF
- README de referencia para uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
