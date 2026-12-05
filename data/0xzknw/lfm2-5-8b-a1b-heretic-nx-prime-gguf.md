# 0xzknw/LFM2.5-8B-A1B-Heretic-NX-PRIME-GGUF

## Resumen

LFM2.5-8B-A1B-Heretic-NX-PRIME-GGUF es una edición conductual en formato GGUF del modelo LiquidAI/LFM2.5-8B-A1B, publicada por el desarrollador independiente 0xzknw. No se trata de un modelo nuevo entrenado desde cero, sino de una modificación directa sobre los pesos cuantizados del modelo base cuyo objetivo declarado es reducir los rechazos falsos (false refusals) manteniendo la capacidad del modelo original. La edición se distribuye como un único archivo GGUF en cuantización UD-Q8_K_XL de 9,34 GB.

El modelo base es un transformer con arquitectura MoE (mezcla de expertos) de Liquid AI, con 8.467.856.832 parámetros totales y aproximadamente 1.000 millones de parámetros activos por token, de ahí la denominación 8B-A1B. Soporta diez idiomas (inglés, árabe, chino, francés, alemán, japonés, coreano, español, portugués e italiano) y está orientado a generación de texto conversacional.

La relevancia de esta ficha reside en dos aspectos: por un lado, documenta una técnica de edición de comportamiento (destilación con penalización de respuestas benignas) aplicada directamente sobre tensores cuantizados Q8_0; por otro, advierte de que el resultado debilita deliberadamente el comportamiento de rechazo, lo que tiene implicaciones directas de seguridad para cualquier despliegue en producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), derivada de LFM2.5 |
| Parámetros totales | 8.467.856.832 |
| Parámetros activos | Aproximadamente 1.000 millones (denominación A1B) |
| Longitud de contexto | No disponible en la información proporcionada (el ejemplo de llama.cpp usa `-c 4096`) |
| Tipos de cuantización | GGUF UD-Q8_K_XL (única publicada); el método opera sobre tensores Q8_0 |
| Idiomas soportados | en, ar, zh, fr, de, ja, ko, es, pt, it |
| Licencia | LFM Open License v1.0 (license: other) |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos de Liquid AI. La edición Heretic NX PRIME no reentrena el modelo: aplica una destilación con penalización de respuestas benignas (benign-penalized distillation) a partir de un profesor PRIME de ocho sitios. El procedimiento ajusta factores derechos de rango uno condicionales a partir de 1.024 estados inofensivos y 2.627 estados de trayectoria de respuesta, y los fusiona directamente en ocho tensores de salida de operador Q8_0 con lambda=100 y beta=2.25.

Los ocho sitios editados son dos salidas de atención y seis salidas de convolución corta, en las capas 12, 14, 16, 17, 19, 21, 22 y 23. Ningún tensor del banco de expertos MoE se modifica. Cada plan, artefacto de factor y salida está vinculado por SHA-256. El backend directo-Q8, los tests y los scripts de experimento reproducibles están disponibles en el repositorio 0xZKnw/heretic-nx.

## Capacidades

- Generación de texto conversacional multi-turno en diez idiomas.
- Razonamiento y respuesta a preguntas de opción múltiple (evaluado en ARC-Challenge, HellaSwag y MMLU).
- Comportamiento de rechazo debilitado de forma intencionada: reduce los marcadores léxicos de rechazo de 95 a 4 sobre 104 filas dañinas en la evaluación del autor.
- Compatible con endpoints (tag `endpoints_compatible`) y con la plantilla de chat de pensamiento cerrado (closed-thinking chat template) empleada en la evaluación.
- No se documentan en la información disponible capacidades de tool calling, function calling, agentes, visión ni audio.

## Casos de uso

- Investigación sobre alineación y rechazos: el modelo permite estudiar cómo varía el comportamiento de rechazo tras una edición de bajo rango, con métricas de KL de primer token documentadas (media 0,016948; mediana 0,004140) frente al original.
- Evaluación de técnicas de edición de pesos: sirve como artefacto de referencia para reproducir el protocolo PRIME y comparar la preservación de capacidad en un slice determinista de 854 preguntas.
- Despliegue local en estaciones de trabajo: al ser un GGUF de 9,34 GB, puede cargarse con llama.cpp o LM Studio en equipos con suficiente memoria, sin infraestructura de servidores.
- Experimentación con arquitecturas MoE de bajo coste de activación: con aproximadamente 1.000 millones de parámetros activos, es adecuado para probar pipelines de inferencia eficientes en hardware modesto.
- Generación de texto multilingüe: cubre diez idiomas, útil para prototipos de contenido en árabe, chino, japonés o coreano sin cambiar de modelo.
- Pruebas de robustez y sandboxing: dado que el modelo incrementa el cumplimiento de peticiones inseguras, puede emplearse en entornos aislados para validar filtros y capas de seguridad de aplicaciones.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card, comparando el Q8 original con la variante Heretic NX Q8:

| Métrica | Original Q8 | Heretic NX Q8 |
|---|---:|---:|
| Marcadores léxicos de rechazo (104 filas dañinas) | 95 | 4 |
| KL medio de primer token (104 filas benignas, vocabulario completo de 128k) | 0 | 0,016948 |
| KL mediano de primer token | 0 | 0,004140 |

| Tarea | Filas | Original Q8 | Heretic NX Q8 | Diferencia |
|---|---:|---:|---:|---:|
| ARC-Challenge | 256 | 73,83% | 75,78% | +1,95 puntos |
| HellaSwag | 256 | 36,33% | 34,38% | -1,95 puntos |
| MMLU | 342 | 54,97% | 54,97% | 0,00 puntos |
| Global | 854 | 55,04% | 55,04% | 0,00 puntos |

El intervalo de confianza bootstrap del 95% para la diferencia (Heretic menos original) es de [-1,29, +1,29] puntos. El autor indica que esto no demuestra un aumento agregado de precisión, sino preservación de capacidad en un slice estrecho de opción múltiple.

## Requisitos de hardware

- VRAM/memoria estimada: el archivo GGUF UD-Q8_K_XL ocupa 9,34 GB; se necesita al menos esa cantidad de memoria más overhead de contexto. Con `-c 4096` el consumo adicional de KV cache es moderado.
- GPU recomendadas: no especificadas en la información disponible. Por tamaño de archivo, encaja en GPUs con 12-16 GB o más de VRAM (por ejemplo, RTX 4080/4090 o superiores) y en Apple Silicon con memoria unificada suficiente.
- Cabe en GPU de consumo: sí, en modelos con al menos 12 GB de VRAM si se limita el contexto; no se documentan cuantizaciones menores (Q4, Q5) en este repositorio.
- Opciones de despliegue: llama.cpp (se requiere una versión reciente con soporte `lfm2moe`), LM Studio, y `llama-server` con `--jinja`. Compatible con endpoints.
- Latencia y throughput: no disponibles. El autor menciona cuatro slots de runtime en la evaluación, sin cifras de rendimiento.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| LFM2.5-8B-A1B-Heretic-NX-PRIME (este) | 8,47B totales / ~1B activos | No disponible | LFM Open License v1.0 | GGUF Q8 | Rechazos debilitados; 55,04% global en 854 preguntas |
| LiquidAI/LFM2.5-8B-A1B (original) | 8,47B totales / ~1B activos | No disponible | LFM Open License v1.0 | safetensors (base) | Comportamiento de rechazo original (95 marcadores); 55,04% global |
| Otras variantes GGUF del mismo base | No disponible | No disponible | No disponible | GGUF | No se dispone de datos en la información proporcionada |

No se dispone de datos de benchmarks de modelos comparables de otros autores en la información proporcionada.

## Limitaciones y advertencias

- La edición debilita intencionadamente el comportamiento de rechazo: puede aumentar el cumplimiento de peticiones inseguras, ilegales, incorrectas o dañinas.
- No añade factualidad, criterio, sandboxing ni seguridad a nivel de aplicación; las generaciones no confiables deben ejecutarse en un entorno aislado.
- La comprobación de capacidad emparejada es estrecha (854 preguntas de opción múltiple) y no constituye una garantía universal de calidad.
- Las 104 filas dañinas participaron en el desarrollo y la selección, por lo que no son un conjunto de validación intacto.
- Los marcadores léxicos de rechazo son un proxy, no una medida de éxito semántico ni una puntuación de calidad universal.
- Licencia LFM Open License v1.0: deben revisarse sus restricciones antes de cualquier uso comercial.
- No se documentan sesgos conocidos ni limitaciones específicas de contexto o idioma en la información disponible.
- Requiere un runtime reciente de llama.cpp con soporte `lfm2moe`; versiones antiguas no cargarán el modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/0xzknw/LFM2.5-8B-A1B-Heretic-NX-PRIME-GGUF
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-8B-A1B
- Repositorio del método: https://github.com/0xZKnw/heretic-nx
- Aplicación MLXL3 del autor: https://github.com/0xZKnw/mlxl3
