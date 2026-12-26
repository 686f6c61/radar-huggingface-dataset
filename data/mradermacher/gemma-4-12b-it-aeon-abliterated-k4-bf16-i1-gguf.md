# mradermacher/Gemma-4-12B-it-AEON-Abliterated-K4-BF16-i1-GGUF

## Resumen

Gemma-4-12B-it-AEON-Abliterated-K4-BF16-i1-GGUF es una cuantización en formato GGUF, generada por mradermacher, del modelo AEON-7/Gemma-4-12B-it-AEON-Abliterated-K4-BF16. Se trata de una variante "abliterated" (eliminación de mecanismos de rechazo) del modelo instructivo Gemma 4 de 12B parámetros de Google, orientada a casos de uso sin filtros de contenido y con capacidades de razonamiento, código, tool calling y visión. La relevancia actual radica en que combina un modelo multimodal de 12B con cuantizaciones de baja precisión (desde IQ1_S hasta Q6_K) que permiten su ejecución en hardware de consumo y en plataformas ARM64/NVIDIA Grace Blackwell.

La arquitectura es un transformer denso (no MoE) con 11.907.350.576 parámetros, tipo `gemma4_unified`, y soporte declarado para contexto largo, razonamiento con modo "thinking", llamadas a funciones y procesamiento de visión. El repo incluye cuantizaciones con imatrix ponderado, optimizadas para reducir la deriva de capacidades tras el proceso de abliteración.

Es importante señalar que este repositorio es una cuantización GGUF de terceros; no es el modelo original de Google ni el modelo base de AEON-7. La licencia declarada es Apache 2.0, aunque el modelo subyacente Gemma 4 tiene su propia licencia y condiciones de uso que deben verificarse antes de cualquier despliegue comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (model_type: gemma4_unified) |
| Parametros totales | 11.907.350.576 (~12B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | Contexto largo declarado en tags; valor numérico no disponible |
| Tipos de cuantizacion | GGUF: IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, IQ3_XS, IQ3_S, Q3_K_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, IQ4_NL, IQ4_NL (prefer IQ4_XS), Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q4_0, Q4_1 |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 (según metadatos del repo; verificar licencia del modelo base Gemma 4) |
| Formato de pesos | GGUF (cuantizado con imatrix); el modelo base está en safetensors/BF16 |

## Arquitectura y entrenamiento

El modelo base es Gemma 4 12B Instruct en arquitectura transformer densa, con 11.907.350.576 parámetros y capacidades multimodales (visión-lenguaje) y de razonamiento extendido. La variante AEON-7 aplica una técnica de "abliteración" K4 con biproyección multidireccional (multi-direction biprojection) y enfoque en preservación de capacidades ("capability-preserving", "low-drift"), que busca eliminar los comportamientos de rechazo del modelo instructivo original minimizando la degradación de sus habilidades. Los tags también mencionan "heretic" y "refusal-removed", términos asociados a este tipo de intervenciones.

Las cuantizaciones de este repositorio se generan con imatrix ponderado (weighted/imatrix quants) sobre el modelo BF16, lo que suele mejorar la calidad de las cuantizaciones de baja precisión. Los detalles concretos de entrenamiento (número de tokens, composición del dataset, uso de RLHF/DPO) del modelo base Gemma 4 no están disponibles en la información proporcionada. Tampoco se especifica la metodología exacta de la abliteración K4 más allá de lo indicado en los tags.

## Capacidades

- Generación de texto conversacional en inglés, con modo instructivo.
- Razonamiento de múltiples pasos con modo "thinking" (etiquetas think).
- Generación de código y tareas de programación.
- Tool calling / function calling, con soporte declarado para agentes.
- Capacidades multimodales de visión (vision-language), con soporte de archivos mmproj en el repositorio estático.
- Contexto largo y chunked-prefill para procesar entradas extensas.
- Comportamiento sin filtros de rechazo (refusal-removed), orientado a respuestas directas.
- Compatible con APIs OpenAI y despliegue en vLLM.

## Casos de uso

- Agentes autónomos con herramientas: el soporte de tool calling y razonamiento multi-paso permite construir agentes que encadenen llamadas a funciones y decidan el siguiente paso en tareas de automatización.
- Asistencia de código en pipelines locales: al ejecutarse como GGUF en hardware de consumo, puede integrarse en flujos de revisión o generación de código sin depender de servicios en la nube.
- Análisis de documentos e imágenes: sus capacidades de visión permiten extraer información de capturas, diagramas o documentos escaneados en aplicaciones de extracción de datos.
- Chat de atención al cliente con contexto largo: el soporte de ventana extensa y chunked-prefill lo hace adecuado para conversaciones multi-turno con historial amplio.
- Investigación sobre seguridad y alineación: la variante abliterated es útil para estudiar el comportamiento de modelos sin mecanismos de rechazo y evaluar riesgos.
- Despliegue en nodos ARM64 / Grace Blackwell: los tags específicos (aarch64, sm_121a, dgx-spark) indican optimización para entornos de cómputo ARM y GPU Blackwell, útil en infraestructura de borde o servidores compactos.
- Generación creativa sin restricciones: para casos donde se requiere contenido sin filtrado, aunque con las advertencias legales y éticas correspondientes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada según cuantización: IQ1_S ~3.1 GB; IQ2_M ~4.5 GB; IQ3_M ~5.8 GB; IQ4_XS ~6.7 GB; Q4_K_M ~7-8 GB (estimación por tamaño de archivo); Q6_K ~10-11 GB; BF16 base ~24 GB.
- GPU recomendadas: para cuantizaciones Q4_K_M o inferiores, una RTX 4090 (24 GB) o RTX 3090 es suficiente; para BF16 completo se requiere A100 40GB/80GB o H100.
- Consumer GPU: sí, cabe en GPUs de 8 GB con cuantizaciones IQ3/IQ4, y en 12-16 GB con Q4_K_M o Q5.
- Opciones de despliegue: llama.cpp, Ollama, vLLM (soporte declarado), servidores compatibles con API OpenAI.
- Latencia y throughput: no disponibles.
- Nota: el repositorio incluye archivos mmproj para visión en el repositorio estático, que deben descargarse por separado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Gemma-4-12B-it-AEON-Abliterated-K4-BF16-i1-GGUF (este) | ~12B | Contexto largo (valor no disponible) | Apache 2.0 | GGUF en HF, 3133 descargas |
| Gemma-4-12B-it (original Google) | ~12B | No disponible en esta ficha | Licencia Gemma | HF oficial |
| AEON-7/Gemma-4-12B-it-AEON-Abliterated-K4-BF16 (base) | ~12B | No disponible | Apache 2.0 (según repo) | Safetensors/BF16 en HF |
| Gemma-4-12B-it-AEON-Abliterated-K4-BF16-GGUF (static quants) | ~12B | No disponible | Apache 2.0 | GGUF estático en HF |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Al ser una variante "abliterated" con rechazos eliminados, puede generar contenido inapropiado, dañino o legalmente problemático; no debe desplegarse en aplicaciones de cara al público sin moderación adicional.
- Sesgos conocidos: no disponibles en la información proporcionada, pero los modelos Gemma de Google tienen sesgos documentados en sus fichas oficiales.
- Riesgo de alucinación: presente en modelos de 12B, especialmente en cuantizaciones de baja precisión (IQ1/IQ2).
- Idioma: solo inglés declarado; el rendimiento en castellano no está garantizado.
- Licencia: aunque el repo declara Apache 2.0, el modelo base Gemma 4 tiene su propia licencia y términos de uso que deben revisarse; la abliteración puede incumplir los términos de uso del modelo original.
- Las cuantizaciones IQ1/IQ2 tienen calidad degradada según las notas del propio autor ("for the desperate", "very low quality").
- El repositorio tiene 140.3 GB por incluir múltiples cuantizaciones; descargar solo el archivo necesario.
- No se han publicado benchmarks que validen la preservación de capacidades tras la abliteración.

## Enlaces

- Hugging Face (este repo): https://huggingface.co/mradermacher/Gemma-4-12B-it-AEON-Abliterated-K4-BF16-i1-GGUF
- Modelo base AEON-7: https://huggingface.co/AEON-7/Gemma-4-12B-it-AEON-Abliterated-K4-BF16
- Repositorio de cuantizaciones estáticas: https://huggingface.co/mradermacher/Gemma-4-12B-it-AEON-Abliterated-K4-BF16-GGUF
- Página de descarga del autor: https://hf.tst.eu/model#Gemma-4-12B-it-AEON-Abliterated-K4-BF16-i1-GGUF
- README de referencia de TheBloke para uso de GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
