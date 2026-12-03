# mradermacher/Kimi-Linear-48B-A3B-Think-i1-GGUF

## Resumen

Kimi-Linear-48B-A3B-Think-i1-GGUF es la versión cuantizada en formato GGUF del modelo Kimi-Linear-48B-A3B-Think, un modelo de lenguaje de tipo Mixture of Experts (MoE) con 49.122.681.728 parámetros totales y aproximadamente 3.000 millones de parámetros activos por token (de ahí el sufijo A3B). El modelo base fue publicado por el usuario ossiaCadenza y esta versión ha sido generada por mradermacher mediante cuantización con imatrix, orientada a inferencia local en CPU y GPU de consumo.

El modelo está especializado en razonamiento (reasoning), modo "thinking" y uso de herramientas (tool-use), y según sus etiquetas se trata de un modelo destilado. La licencia MIT facilita su uso comercial y su modificación, lo que lo hace atractivo para despliegues en producción sin las restricciones típicas de otros modelos abiertos.

Esta ficha describe principalmente la versión GGUF cuantizada, que ofrece un abanico amplio de niveles de cuantización (desde IQ1_S de 10,2 GB hasta Q6_K de 40,5 GB), permitiendo ajustar el equilibrio entre calidad y requisitos de memoria según el hardware disponible. El repositorio ocupa 518,7 GB en total por incluir todas las variantes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) tipo transformer (según etiquetas del modelo base; detalles internos no disponibles) |
| Parametros totales | 49.122.681.728 (49,1 B) |
| Parametros activos | Aproximadamente 3 B por token (según el sufijo A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, IQ3_XS, IQ3_S, Q3_K_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_K_S, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K (todas con imatrix) |
| Idiomas soportados | en (inglés) |
| Licencia | MIT |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base Kimi-Linear-48B-A3B-Think emplea una arquitectura Mixture of Experts con 49,1 mil millones de parámetros totales y aproximadamente 3 mil millones activos por token, lo que reduce el coste computacional de inferencia frente a un modelo denso de tamaño equivalente. Las etiquetas del modelo indican que se trata de un modelo destilado, orientado específicamente a razonamiento, modo thinking y uso de herramientas.

No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO en la información proporcionada. La versión aquí descrita es una cuantización con imatrix (importance matrix) realizada por mradermacher sobre los pesos del modelo base, que preserva mejor la calidad que las cuantizaciones estáticas equivalentes al ponderar la importancia de cada tensor durante la compresión.

## Capacidades

- Generación de texto conversacional en inglés.
- Razonamiento multi-paso con modo "thinking" explícito.
- Uso de herramientas y function calling (tool-use).
- Capacidades de destilación orientadas a tareas de razonamiento.
- No se ha confirmado soporte de visión, audio ni otras modalidades en la información disponible.
- Capacidades multilingües limitadas al inglés según la etiqueta de idioma.

## Casos de uso

- Asistentes de razonamiento local: el modelo puede ejecutarse en estaciones de trabajo con GPU de consumo usando cuantizaciones Q4_K_M (29,8 GB) o IQ4_XS (26,4 GB), ofreciendo razonamiento multi-paso sin depender de la nube.
- Agentes con tool calling: gracias a su soporte de tool-use, puede integrarse en pipelines de agentes que invocan APIs, bases de datos o funciones externas en flujos automatizados.
- Prototipado de investigación en razonamiento: el modo thinking permite estudiar cadenas de razonamiento y evaluar estrategias de decodificación en entornos controlados.
- Despliegue en hardware limitado: las cuantizaciones IQ2 e IQ3 (13-21 GB) permiten ejecutar el modelo en GPUs de 16-24 GB de VRAM con pérdida de calidad controlada.
- Generación de documentación técnica en inglés: el modelo puede redactar explicaciones y resúmenes técnicos con razonamiento estructurado.
- Fine-tuning y experimentación: al tener licencia MIT, puede usarse como base para ajuste fino o destilación en proyectos comerciales sin restricciones de licencia.
- Evaluación comparativa de cuantizaciones: el amplio abanico de variantes permite medir el impacto de la compresión en tareas de razonamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada según cuantización: IQ1_S ~10,2 GB; IQ2_M ~16,2 GB; IQ3_M ~21,6 GB; IQ4_XS ~26,4 GB; Q4_K_M ~29,8 GB; Q5_K_M ~35,0 GB; Q6_K ~40,5 GB.
- GPU recomendadas: RTX 4090 (24 GB) para cuantizaciones IQ3 e inferiores; A100 40 GB o H100 para Q4_K_M en adelante; configuraciones multi-GPU para Q5 y Q6.
- Cabe en GPU de consumo: sí, en RTX 3090/4090 (24 GB) con cuantizaciones IQ3_M o IQ4_XS; en GPUs de 16 GB solo con IQ2.
- Opciones de despliegue: llama.cpp, Ollama, y otros runners compatibles con GGUF; el modelo base es compatible con transformers.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| Kimi-Linear-48B-A3B-Think-i1-GGUF | 49,1 B (≈3 B activos) | no disponible | MIT | GGUF |
| Modelo base ossiaCadenza/Kimi-Linear-48B-A3B-Think | 49,1 B (≈3 B activos) | no disponible | MIT | safetensors |
| Versión estática mradermacher/Kimi-Linear-48B-A3B-Think-GGUF | 49,1 B (≈3 B activos) | no disponible | MIT | GGUF |

No se dispone de datos de rendimiento comparativo con otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta inglés según la etiqueta de idioma; no se ha confirmado soporte multilingüe.
- Riesgo de alucinación inherente a los modelos de lenguaje; el modo thinking no elimina este riesgo.
- Las cuantizaciones de baja precisión (IQ1, IQ2, Q2_K) degradan notablemente la calidad; el autor advierte que IQ1_S es "para desesperados" y Q2_K_S es de "calidad muy baja".
- No se dispone de información sobre sesgos conocidos ni sobre el dataset de entrenamiento.
- La licencia MIT permite uso comercial, pero el modelo base podría tener condiciones adicionales no reflejadas en esta ficha; conviene verificar el repositorio original.
- El tamaño del repositorio (518,7 GB) requiere planificación de almacenamiento si se descargan múltiples cuantizaciones.
- No hay datos publicados de benchmarks que permitan validar el rendimiento real en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Kimi-Linear-48B-A3B-Think-i1-GGUF
- Modelo base: https://huggingface.co/ossiaCadenza/Kimi-Linear-48B-A3B-Think
- Versión estática GGUF: https://huggingface.co/mradermacher/Kimi-Linear-48B-A3B-Think-GGUF
- Página de descargas del autor: https://hf.tst.eu/model#Kimi-Linear-48B-A3B-Think-i1-GGUF
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Análisis de cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests
