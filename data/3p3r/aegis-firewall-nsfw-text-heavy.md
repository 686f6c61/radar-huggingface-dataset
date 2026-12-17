# 3p3r/aegis-firewall-nsfw-text-heavy

## Resumen

Aegis Firewall NSFW Text Heavy es un modelo de clasificación de texto en inglés obtenido mediante ajuste fino con LoRA sobre Qwen/Qwen2-1.5B-Instruct. Lo publica el usuario 3p3r en Hugging Face y su propósito declarado es actuar como filtro de contenido sensible (NSFW) en texto, entrenado con una mezcla de datasets de toxicidad y lenguaje ofensivo: google/civil_comments, toxigen/toxigen-data, christophsonntag/OLID y cardiffnlp/x_sensitive.

El modelo se distribuye en formato safetensors con un tamaño de repositorio de 2,4 GB, coherente con los 1.500 millones de parámetros del modelo base en precisión de 16 bits. La ficha incluye etiquetas de Hailo (hailo, hailo-10h), lo que sugiere que el autor lo orienta a despliegue en aceleradores de borde, aunque no se documenta en la información disponible el procedimiento de compilación ni el formato final para dichos dispositivos.

Su relevancia es limitada y experimental: no registra descargas ni likes en el momento de la consulta, el acceso está restringido mediante gating y la licencia CC-BY-NC-SA-4.0 impide el uso comercial. Debe tratarse como un artefacto de investigación o prototipo, no como un filtro listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) con adaptador LoRA sobre el modelo base |
| Parametros totales | 1.500 millones (modelo base Qwen2-1.5B-Instruct) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; el modelo base admite cuantizaciones estándar de Qwen2, pero no se documentan para este artefacto) |
| Idiomas soportados | Inglés (en) |
| Licencia | CC-BY-NC-SA-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2-1.5B-Instruct, un transformer decoder-only de 1.500 millones de parámetros, y se ajusta mediante LoRA para la tarea de clasificación de texto (pipeline text-classification). La información disponible no detalla el rango del adaptador, la fracción de capas adaptadas, la tasa de aprendizaje, el número de pasos ni la composición exacta de las muestras por dataset.

Los datos de entrenamiento declarados en las etiquetas son cuatro conjuntos públicos orientados a toxicidad y contenido ofensivo: google/civil_comments, toxigen/toxigen-data, christophsonntag/OLID y cardiffnlp/x_sensitive. No se documenta si hubo etapas de RLHF, DPO, calibración de umbrales ni evaluación de falsos positivos. La etiqueta hailo-10h indica una orientación a compilación para el acelerador Hailo-10H, pero no se aporta información sobre el pipeline de conversión, el formato de salida ni las métricas en dicho hardware.

## Capacidades

- Clasificación de texto en inglés orientada a detección de contenido NSFW y lenguaje sensible u ofensivo.
- Aprovecha las capacidades del modelo base Qwen2-1.5B-Instruct, que incluye generación de texto e instrucciones, aunque la cabeza de clasificación es el uso previsto.
- Soporte de tool calling y function calling: no disponible de forma específica para este ajuste; el modelo base lo soporta parcialmente, pero no se documenta en este artefacto.
- Soporte de agentes y razonamiento multi-paso: no disponible; el ajuste está orientado a clasificación, no a razonamiento agéntico.
- Capacidades multilingües: limitadas al inglés según la etiqueta de idioma.
- Capacidades especiales: no se documentan modo de razonamiento, visión ni audio.

## Casos de uso

- Moderación de comentarios en foros y secciones de noticias: el modelo puede puntuar cada comentario entrante y activar una cola de revisión humana por encima de un umbral, aprovechando que fue entrenado con google/civil_comments, un corpus de comentarios civiles y tóxicos.
- Filtrado previo de entradas de usuario en aplicaciones de chat: clasificar mensajes antes de mostrarlos a otros usuarios para reducir la exposición a contenido ofensivo, con la salvedad de que el acceso está restringido y la licencia no permite uso comercial.
- Investigación académica sobre detección de toxicidad: servir como línea base ajustada con LoRA sobre Qwen2-1.5B para comparar con clasificadores dedicados como los entrenados con OLID o ToxiGen.
- Evaluación de pipelines de seguridad en entornos de borde: gracias a las etiquetas hailo-10h, puede explorarse su compilación para aceleradores Hailo en prototipos de filtrado local, siempre que se valide el procedimiento de conversión, que no está documentado.
- Análisis de sesgos en clasificadores de toxicidad: al estar entrenado con datasets con anotaciones controvertidas (ToxiGen, OLID), puede usarse en estudios sobre falsos positivos en lenguaje identitario o dialectal.
- Prototipado de sistemas de seguridad en dos etapas: combinar este clasificador con un modelo generativo mayor que solo se invoque cuando la puntuación de riesgo sea baja, reduciendo coste computacional en despliegues con presupuesto limitado.
- Filtrado de datasets para entrenamiento: puntuar corpus en inglés y descartar muestras con alta probabilidad de contenido NSFW antes de usarlos en el ajuste de otros modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 3 GB en fp16 para los 1.500 millones de parámetros del modelo base; aproximadamente 1,5-2 GB con cuantización de 8 bits y alrededor de 1 GB con cuantización de 4 bits, si se aplican cuantizaciones estándar de Qwen2 (no documentadas para este artefacto).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para fp16, como RTX 3050, RTX 3060, RTX 4060 o superiores; A100 y H100 son innecesarias para este tamaño y solo tendrían sentido en despliegues por lotes a gran escala.
- Cabe en GPU de consumo: sí, en la mayoría de tarjetas con 4 GB o más de VRAM; también en CPU mediante llama.cpp u Ollama si se convierte a GGUF, conversión no documentada por el autor.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama o transformers con la librería PEFT para cargar el adaptador LoRA; para el acelerador Hailo-10H se requeriría el flujo de compilación del fabricante, no descrito.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Aegis Firewall NSFW Text Heavy | 1.500 M (Qwen2-1.5B + LoRA) | No disponible | Clasificación de texto NSFW en inglés | CC-BY-NC-SA-4.0 | Gated en Hugging Face |
| Qwen2-1.5B-Instruct | 1.500 M | 32.768 tokens (según documentación pública de Qwen2) | Generación e instrucciones | Apache 2.0 | Abierto |
| cardiffnlp/twitter-roberta-base-offensive | 125 M | 512 tokens | Clasificación de lenguaje ofensivo en inglés | No disponible en la información proporcionada | Abierto |
| unitary/toxic-bert | 110 M | 512 tokens | Clasificación de toxicidad en inglés | Apache 2.0 | Abierto |

La comparación con los clasificadores dedicados es aproximada: no hay métricas publicadas para este artefacto que permitan contrastar precisión, recall o F1 frente a ellos. Frente a Qwen2-1.5B-Instruct, el ajuste LoRA especializa el modelo en clasificación, pero pierde la licencia permisiva del base y añade la restricción de acceso.

## Limitaciones y advertencias

- Sesgos conocidos: los datasets de toxicidad empleados (civil_comments, ToxiGen, OLID, x_sensitive) tienen sesgos documentados en la literatura, especialmente hacia lenguaje identitario, dialectos y términos reclamados por comunidades; no se ha publicado una evaluación de sesgo para este ajuste.
- Riesgo de alucinación: al ser un clasificador, el riesgo se traslada a falsos positivos y falsos negativos; sin métricas publicadas no es posible calibrar umbrales de forma fiable.
- Limitaciones de contexto e idioma: solo inglés; la longitud de contexto no está documentada y el modelo base Qwen2-1.5B-Instruct está limitado a 32.768 tokens según su documentación pública, pero no se confirma para este artefacto.
- Restricciones de licencia: CC-BY-NC-SA-4.0 prohíbe el uso comercial y exige compartir bajo la misma licencia las obras derivadas; no es apta para productos o servicios comerciales.
- Acceso restringido: el repositorio está gated y requiere aceptar condiciones en Hugging Face, lo que complica la automatización de descargas en pipelines.
- Madurez: cero descargas y cero likes en el momento de la consulta; sin benchmarks, sin model card detallada y sin documentación del pipeline de compilación para Hailo, no debe desplegarse en producción sin una evaluación propia.
- Contenido sensible: el repositorio está marcado como not-for-all-audiences, lo que implica que los datos de entrenamiento y las salidas pueden contener material ofensivo.
- Etiquetas think: no se mencionan en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/3p3r/aegis-firewall-nsfw-text-heavy
- Modelo base Qwen2-1.5B-Instruct: https://huggingface.co/Qwen/Qwen2-1.5B-Instruct
- Dataset google/civil_comments: https://huggingface.co/datasets/google/civil_comments
- Dataset toxigen/toxigen-data: https://huggingface.co/datasets/toxigen/toxigen-data
- Dataset christophsonntag/OLID: https://huggingface.co/datasets/christophsonntag/OLID
- Dataset cardiffnlp/x_sensitive: https://huggingface.co/datasets/cardiffnlp/x_sensitive
