# dad-vibes/NemoSand-Nano-KTQ_H385-Q8_0-Radiance

## Resumen

NemoSand-Nano-KTQ_H385-Q8_0-Radiance es una adaptación comunitaria, experimental y solo de texto, publicada por el usuario dad-vibes en Hugging Face. Combina el backbone de lenguaje Mistral NemoChonk Nano 95B-A7B Preview (convertido a KTQ v1 H385 G128 con cabeza MTP de 2 bits) con una tabla de memoria Engram procedente de DeepSeek V4.1 Flash 1214, almacenada en Q8_0, y un adaptador disperso de RNA4219 (M4-Sparse v0.1.0). El objetivo declarado es la evaluación de memoria condicional de n-gramas y de decodificación especulativa, no el uso general en producción.

El punto diferencial es el tamaño y la naturaleza del artefacto: el repositorio ocupa 263,8 GB y el archivo unido pesa exactamente 263.769.780.560 bytes (245,65 GiB), repartido en 25 partes `.part-00` a `.part-24` que deben unirse y verificarse por SHA-256 antes de cargarlo. La tabla Engram contiene unos 196.600 millones de valores (768.022.850 filas de 256 valores en Q8_0) y solo se leen filas seleccionadas en cada paso; no añade un segundo modelo de lenguaje ni un servicio de recuperación.

Es relevante ahora como caso de estudio de arquitecturas híbridas backbone + memoria n-grama y de cuantización KTQ, pero su uso práctico está muy restringido: requiere un plugin experimental para Radiance 2.12.0 en Linux (o Brilliance v2026.12.22 en Windows con dos tarjetas), y el propio autor advierte de que las versiones estándar de Radiance con los plugins KTQ habituales no pueden cargar esta arquitectura. No se realizó entrenamiento nuevo en esta build.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: transformer NemoChonk Nano (backbone) + tabla de memoria Engram (lookup condicional de n-gramas) + adaptador disperso M4-Sparse |
| Parametros totales | Backbone 95B (designación 95B-A7B); tabla Engram con ~196,6 mil millones de valores (768.022.850 filas x 256); total efectivo no disponible |
| Parametros activos | 7B (designación A7B del backbone) |
| Longitud de contexto | 98.304 tokens (shortlist S98K); en pruebas, hasta 8 slots independientes de 4.096 tokens, sin pooling entre slots |
| Tipos de cuantizacion | Backbone KTQ v1 H385 G128 MTP2B S98K; tabla Engram Q8_0; adaptador con proyección FP16 y puerta FP32 |
| Idiomas soportados | No disponible (la model card no declara lista de idiomas) |
| Licencia | other, nombre `mistral-5-ecosystem-mit-mitnc-1.0` (enlace a LICENSE en el repo) |
| Formato de pesos | Contenedor `.rad` (Radiance RAD2, ID de arquitectura `nemosand`, ID de cuantización `ktq`), dividido en 25 partes `.part-00` a `.part-24` |

## Arquitectura y entrenamiento

La arquitectura combina tres componentes. El backbone es Mistral NemoChonk Nano 95B-A7B Preview, en su conversión KTQ v1 con etiqueta H385 G128 MTP2B S98K (proyecciones G128, cabeza de borrador MTP de 2 bits y shortlist de 98.304 tokens), que aporta el modelo de lenguaje y el tokenizador de chat. La memoria Engram proviene de DeepSeek V4.1 Flash 1214 en su tabla Q8_0 de Unsloth, con 768.022.850 filas de 256 valores; es una tabla de búsqueda interna con su propio tokenizador (donante Pearcenator) y solo se leen filas seleccionadas en cada paso. El adaptador disperso M4-Sparse v0.1.0 de RNA4219 aporta proyecciones FP16 con acumulación FP32 y una puerta FP32; sus 129.280 entradas de token-map coinciden con las del donante.

No hubo reentrenamiento: el backbone cuantizado y la tabla original se copiaron sin recuantizar. La build sustituye el destinatario MXFP4 original del adaptador por el backbone KTQ H385 con proyecciones G128, cabeza MTP de 2 bits y shortlist de 98.304 tokens, conservando la tabla Q8_0. El contenedor RAD2 incluye entradas adicionales `nemosand.table_q8_0`, `nemosand.vocab`, `nemosand.hash`, `nemosand.map`, `nemosand.gate`, `nemosand.kv`, `nemosand.license` y `nemosand.manifest`. El pipeline de ejecución retokeniza la entrada para consultar la memoria Engram. No se dispone de datos sobre volumen de tokens de entrenamiento, composición del dataset ni uso de RLHF o DPO.

## Capacidades

- Generación de texto solo texto (pipeline `text-generation`); no hay visión, audio ni multimodalidad declarada.
- Memoria condicional de n-gramas mediante la tabla Engram, con lectura selectiva de filas en cada paso.
- Decodificación especulativa mediante la cabeza de borrador MTP de 2 bits del backbone KTQ.
- Cuantización KTQ v1 con shortlist de 98.304 tokens para el backbone.
- Plantilla de chat y tokenizador de Nano para prompts y generación; segundo tokenizador interno para la consulta Engram.
- Hasta 8 slots independientes de 4.096 tokens en las pruebas realizadas, sin pooling de slots para una sola petición.
- Soporte de tool calling, agentes, razonamiento multi-paso o modo thinking: no disponible; el autor recomienda usar otro modelo y runtime si se necesita un agente con tool calling validado.

## Casos de uso

- Investigación sobre memoria condicional de n-gramas: el modelo permite medir cómo influye una tabla Engram de ~196,6 mil millones de valores en la predicción del siguiente token, comparando con el backbone sin tabla y aislando el efecto de la lectura selectiva de filas.
- Evaluación de decodificación especulativa: la cabeza MTP de 2 bits y el shortlist de 98.304 tokens permiten estudiar tasas de aceptación del borrador y ganancia de throughput frente a decodificación autoregresiva estándar.
- Estudio de cuantización KTQ: sirve para analizar el comportamiento de la representación H385 G128 frente a otras cuantizaciones del mismo backbone (por ejemplo, la conversión MXFP4 original del adaptador).
- Benchmarking de runtimes Radiance: el contenedor RAD2 con arquitectura `nemosand` y cuantización `ktq` es un caso de prueba para validar plugins experimentales y la carga de contenedores con múltiples vocabularios y tablas auxiliares.
- Procesamiento por lotes de hasta 8 secuencias de 4.096 tokens: en dos GPU, el modelo puede atender peticiones independientes en paralelo, útil para experimentos comparativos con prompts cortos y reproducibles.
- Reproducción de artefactos: el flujo de descarga en 25 partes con SHA256SUMS y verificación del archivo unido permite auditar la integridad de un contenedor de 245,65 GiB en entornos de laboratorio.
- No es adecuado para atención al cliente, generación de código en producción, agentes con tool calling ni prompts de 70K tokens con reutilización de prefijo: el propio autor remite a modelos y runtimes ya probados para esas cargas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Almacenamiento: 263.769.780.560 bytes (245,65 GiB) para el archivo unido; unos 492 GiB libres si se conservan las 25 partes junto al archivo unido. Cada una de las primeras 24 partes pesa 10 GiB; la parte 24 contiene 6.071.742.800 bytes. Se requiere un sistema de archivos que soporte archivos grandes.
- VRAM para inferencia: no disponible de forma explícita; el autor indica que se probó en dos GPU y que la vista previa de Brilliance v2026.12.22 para Windows usa dos tarjetas. Con 245,65 GiB de pesos, el peso en memoria excede cualquier GPU individual de consumo.
- GPU recomendadas: no disponibles en la información proporcionada; no se especifican modelos concretos (A100, H100, RTX 4090, etc.).
- GPU de consumo: no cabe en GPU de consumo individuales según el tamaño del artefacto; no se indica ninguna compatible.
- Opciones de despliegue: Radiance 2.12.0 con plugin experimental construido localmente en Linux; Brilliance v2026.12.22 en Windows (vista previa con dos tarjetas). Las versiones estándar de Radiance con los plugins KTQ habituales no cargan esta arquitectura. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; solo se documenta la capacidad de hasta 8 slots independientes de 4.096 tokens en dos GPU, sin pooling entre slots.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoSand-Nano-KTQ_H385-Q8_0-Radiance | Backbone 95B-A7B + tabla Engram de ~196,6 mil millones de valores | 98.304 tokens (shortlist); 8 slots de 4.096 en pruebas | Backbone transformer + memoria n-grama + adaptador disperso, cuantización KTQ/Q8_0 | other (`mistral-5-ecosystem-mit-mitnc-1.0`) | Hugging Face, 0 descargas, 0 likes, experimental |
| Mistral NemoChonk Nano 95B-A7B Preview | 95B totales, 7B activos | No disponible | Backbone transformer MoE (designación A7B) | No disponible | Hugging Face (modelo base) |
| DeepSeek V4.1 Flash 1214 | No disponible | No disponible | Modelo donante de la tabla Engram | No disponible | Hugging Face (modelo base) |
| RNA4219 NemoSand (M4-Sparse v0.1.0) | No disponible | No disponible | Adaptación comunitaria original con adaptador disperso para destinatario MXFP4 | No disponible | GitHub, release v0.1.0 |

Los datos de rendimiento comparativo no están disponibles; la comparación se limita a procedencia, componentes y licencia.

## Limitaciones y advertencias

- Modelo experimental de investigación: el autor lo declara explícitamente como artefacto para evaluar memoria n-grama y decodificación especulativa, no para producción.
- Runtime frágil: las versiones estándar de Radiance con los plugins KTQ habituales no pueden cargar la arquitectura; se necesita un plugin experimental compilado localmente o Brilliance v2026.12.22 en Windows.
- Sin pooling de slots: una sola petición no puede usar los 8 slots de 4.096 tokens; no hay soporte validado para prompts de 70K tokens ni reutilización de prefijo.
- Tool calling y agentes: no validados; el autor recomienda otro modelo y runtime para esas cargas.
- Sesgos conocidos: no disponible.
- Riesgo de alucinación: no cuantificado en la información disponible; al ser una combinación de backbone y tabla de memoria n-grama sin evaluación publicada, no hay métricas de fiabilidad.
- Idiomas: no se declara lista de idiomas soportados; la model card no ofrece datos multilingües.
- Licencia: `mistral-5-ecosystem-mit-mitnc-1.0` (campo `license: other`); las condiciones de uso comercial no están detalladas en la información disponible y deben consultarse en el archivo LICENSE del repositorio.
- Integridad del artefacto: las 25 partes no son cargables de forma independiente; es obligatorio unirlas y verificar el SHA-256 completo (`4aaa3a0face14fc710a5811d09198007b748df032f70adfe1a2ff3e42b39e896`) antes de usarlo.
- Sin datos de benchmarks: no hay resultados publicados que permitan estimar calidad frente al backbone original.
- Repositorio sin tracción: 0 descargas y 0 likes en el momento de la consulta; no hay evidencia comunitaria de uso.
- Repositorio solo de pesos: no incluye código de inferencia; el contenedor RAD2 contiene pesos y vocabularios, no el runtime.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dad-vibes/NemoSand-Nano-KTQ_H385-Q8_0-Radiance
- Modelo base (backbone): https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Conversión KTQ del backbone (keptn): https://huggingface.co/keptn/nemochonk-nano-95B-a7b-preview-ktq/tree/65e6540f35e0cd196385f21a917ae71ea6d92256
- Modelo base (donante de la tabla Engram): https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Tabla Engram Q8_0 (Unsloth): https://huggingface.co/unsloth/DeepSeek-V4.1-Flash-1214-GGUF/tree/d84dcdef7b153330554f89c54070152486b12b8f/engram
- Tokenizador donante (Pearcenator): https://huggingface.co/Pearcenator/DeepSeek-V4.1-Flash-1214-YOCO-RCO-IQR-V4-RAD/tree/a6172de2f68768f8f8e53e359940e6ed6864fea9
- Adaptación original NemoSand (RNA4219): https://github.com/RNA4219/NemoSand/tree/35dce27f992ad457e1e25479c3fb25f7f99a99ab
- Release del adaptador M4-Sparse v0.1.0: https://github.com/RNA4219/NemoSand/releases/tag/v0.1.0
- Brilliance v2026.12.22 (soporte Windows, NemoSand-Nano-H385-Q8_0): https://github.com/adamczhang/Brilliance/blob/v2026.12.22/win/SUPPORT.md#nemosand-nano-h385-q8_0
