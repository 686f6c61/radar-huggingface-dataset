# MSA545/Reinav5-bonsai2-27b

## Resumen

Reinav5-bonsai2-27b es una distribución empaquetada de un modelo multimodal de tipo image-text-to-text, publicada por el usuario MSA545 sobre los pesos del modelo base prism-ml/Ternary-Bonsai-2-27B-gguf, desarrollado por PrismML. No se trata de un modelo entrenado desde cero, sino de una configuración lista para desplegar que combina los pesos cuantizados del modelo base con un proyector multimodal, un preset de llama-server (Reinav5.ini) y un system prompt de persona (Reina.md). El objetivo del paquete es ofrecer un entorno de inferencia reproducible con parámetros de muestreo y concurrencia ya ajustados.

El modelo cuenta con 26.895.998.464 parámetros (aproximadamente 26,9 mil millones) y se distribuye en formato GGUF con cuantización ternaria Q2_0 para los pesos principales y Q8_0 para el proyector de visión, lo que reduce el repositorio a 8,3 GB. El preset declara una ventana de contexto de 262.144 tokens con cuatro ranuras paralelas y flash-attention activada, orientada a cargas conversacionales de contexto largo.

Su relevancia actual radica en la combinación de cuantización extrema (ternaria) con capacidades multimodales y contexto muy largo, un perfil poco habitual que permite ejecutar un modelo de casi 27B en hardware más modesto que su equivalente en precisión completa. La licencia Apache 2.0 del modelo base facilita su uso comercial, aunque el paquete en sí no documenta benchmarks ni detalles de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base multimodal image-text-to-text; arquitectura interna no documentada en la información proporcionada) |
| Parametros totales | 26.895.998.464 (~26,9B) |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens (según preset Reinav5.ini) |
| Tipos de cuantizacion | GGUF Q2_0 (pesos principales, ternaria), Q8_0 (proyector multimodal mmproj) |
| Idiomas soportados | inglés (en), indonesio (id) según la model card; campo de idiomas del repo: no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo base Ternary-Bonsai-2-27B más allá de su etiqueta de pipeline image-text-to-text, que implica un transformer multimodal con un proyector de visión separado (mmproj). El nombre "Ternary" sugiere pesos de precisión ternaria, coherente con la cuantización Q2_0 empleada en el GGUF distribuido, pero no se documenta el esquema exacto de cuantización ternaria ni el proceso de entrenamiento.

Tampoco se detallan el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF, DPO o ajuste por instrucciones. El paquete Reinav5 añade únicamente artefactos de configuración: un preset de llama-server con `ctx-size = 262144`, `parallel = 4`, `kv-unified = true` y `flash-attn = on`, y parámetros de muestreo (`temp = 1.0`, `top-p = 0.95`, `top-k = 20`, `min-p = 0.05`). No se documenta ninguna innovación técnica adicional (decodificación especulativa, atención lineal, etc.).

## Capacidades

- Generación de texto conversacional multi-turno, con soporte de contexto largo (hasta 262.144 tokens según el preset).
- Procesamiento de imagen y texto (pipeline image-text-to-text) mediante el proyector mmproj Q8_0.
- Idiomas: inglés e indonesio según la model card; cobertura multilingüe adicional no disponible.
- Despliegue en llama.cpp / llama-server con preset incluido y compatibilidad con endpoints.
- Persona configurable mediante system prompt (Reina.md).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo thinking, audio u otras capacidades especiales: no disponible.

## Casos de uso

- Asistente conversacional con contexto largo: el preset permite 262.144 tokens de ventana, adecuado para sesiones que acumulan historial extenso o documentos largos sin truncar.
- Procesamiento de documentos con imágenes: al ser image-text-to-text, puede extraer y razonar sobre contenido de capturas, diagramas o páginas escaneadas junto al texto asociado.
- Despliegue en hardware limitado: la cuantización ternaria Q2_0 reduce el modelo a 8,3 GB, lo que permite servirlo en GPUs de consumo medio-alto donde un 27B en FP16 no cabría.
- Servicio multi-usuario ligero: el preset configura `parallel = 4` con `kv-unified`, pensado para atender hasta cuatro peticiones concurrentes en un único servidor llama.cpp.
- Prototipado de asistentes con persona definida: el archivo Reina.md permite fijar el comportamiento del asistente de forma reproducible junto al preset de muestreo.
- Evaluación de modelos ternarios: útil como banco de pruebas para medir la calidad de la cuantización ternaria frente a cuantizaciones GGUF convencionales en tareas multimodales.
- Inferencia local en entornos sin conectividad: al ser un GGUF autónomo con llama.cpp, puede ejecutarse en estaciones de trabajo aisladas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 8,3 GB, por lo que los pesos caben en aproximadamente 9-10 GB de VRAM; la caché KV para 262.144 tokens con `parallel = 4` y `kv-unified` añade una demanda adicional significativa no cuantificada en la información disponible.
- GPU recomendadas: no disponible de forma explícita; por tamaño de pesos, una RTX 4090 (24 GB) o superior (A100, H100) permitiría margen para caché KV extensa.
- Cabe en GPU de consumo: sí, en tarjetas con al menos ~12 GB para pesos y caché reducida; con contexto completo de 262K se requiere bastante más memoria.
- Opciones de despliegue: llama.cpp / llama-server mediante `llama-server --models-preset Reinav5.ini`; compatible con endpoints según los tags del repo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de rendimiento ni especificaciones de modelos alternativos que permitan una comparación rigurosa.

## Limitaciones y advertencias

- No se documentan sesgos conocidos del modelo base ni del paquete.
- Riesgo de alucinación no evaluado; no hay benchmarks que permitan estimarlo.
- La cuantización ternaria Q2_0 puede degradar la calidad frente a cuantizaciones de mayor precisión; no se aportan métricas de dicha degradación.
- Cobertura de idiomas limitada a inglés e indonesio según la model card; el rendimiento en castellano no está documentado.
- El contexto de 262.144 tokens es una configuración del preset, no una garantía de calidad de atención en toda la ventana.
- Licencia Apache 2.0 en el modelo base, favorable para uso comercial; conviene verificar los términos de los artefactos adicionales (preset y system prompt) aportados por el autor del paquete.
- El paquete depende de llama.cpp y de su soporte para cuantización ternaria y proyector multimodal; la compatibilidad con otras herramientas (vLLM, TGI) no está documentada.
- Repositorio con 0 likes y 513 descargas: escasa validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MSA545/Reinav5-bonsai2-27b
- Modelo base: https://huggingface.co/prism-ml/Ternary-Bonsai-2-27B-gguf
