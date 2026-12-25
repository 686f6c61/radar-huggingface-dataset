# hanzoai/zen6-nano-2b

## Resumen

Zen 6 Nano (2B) es un modelo de lenguaje multimodal y orientado a agentes, publicado por Hanzo AI en colaboración con Zen LM y Zoo Labs Foundation, distribuido bajo licencia Apache 2.0 y con pesos en formato GGUF. Su rasgo diferencial es el uso de pesos ternarios de 1,58 bits (cuantización extrema en el espacio de pesos), lo que reduce el modelo completo a entre 429 MB y 547 MB en disco según el formato, frente a los 1.881.825.088 parámetros nativos de los maestros en BF16.

El modelo está diseñado específicamente para ejecución local y en infraestructura de bajo coste: agentes con tool calling multi-paso sobre MCP, pipelines de CI/CD en CPU sin coste por token y despliegue en GPU de consumo. Soporta entrada de imagen y texto (`image-text-to-text`) mediante un proyector de visión separado (`mmproj`), y expone una API compatible con OpenAI.

Su relevancia actual radica en la combinación de tres factores poco habituales: pesos ternarios nativos obtenidos mediante QAT con STE, un backbone híbrido de atención lineal Gated-DeltaNet con atención completa agrupada, y una apuesta explícita por el ecosistema de agentes y herramientas. El estado declarado por el autor es de pre-lanzamiento, pendiente de certificación completa `hanzo-gate`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: bloques Gated-DeltaNet (atención lineal) intercalados 3x con bloques de atención completa Grouped-Query (1x), MLPs SwiGLU y proyector de visión multimodal |
| Parametros totales | 1.881.825.088 (tier 2B) |
| Parametros activos | No es MoE; no aplica |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | PQ2_0 (2,13 bpw, 517 MB), PTQ1_0 (1,75 bpw, 429 MB), Q2_0 (2,25 bpw, 547 MB), más exportaciones Q8_0, Q4_0 y MLX 4-bit/2-bit; proyector de visión en Q8_0 y BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (tipos GGML 142, 143 y 42) y paquetes MLX |

## Arquitectura y entrenamiento

El backbone es híbrido: tres bloques de Gated-DeltaNet (atención lineal con estado recurrente) por cada bloque de atención completa Grouped-Query, con MLPs SwiGLU. Los pesos lineales y los embeddings de tokens se almacenan en una base ortonormal Sylvester-Walsh-Hadamard, con vectores de signo ±1 por canal incrustados en los metadatos KV del GGUF (`prism.hadamard.*`). Esta rotación elimina los valores atípicos de activación, lo que permite que los pesos ternarios `{-d, 0, +d}` en grupos de 128 conserven precisión cercana a la densa.

El post-entrenamiento se realizó directamente en el espacio de pesos ternarios mediante Quantization-Aware Training con Straight-Through Estimator y un optimizador híbrido Muon + AdamW. Las ejecuciones de alineación principales se hicieron sobre maestros BF16 canónicos, seguidos de exportaciones Q8_0/Q4_0 y una recuperación QAT con profesor BF16 para los formatos ternarios extremos PTQ1_0 y PQ2_0, así como para la conversión exacta ternario a 2 bits en MLX. No se han facilitado en la ficha datos sobre el número de tokens de entrenamiento ni sobre la composición del dataset.

El soporte de visión se implementa mediante un proyector `mmproj` independiente, disponible en Q8_0 (365 MB) y BF16 (671 MB).

## Capacidades

- Generación de texto conversacional y razonamiento multi-paso.
- Tool calling y function calling con ejecución de etiquetas tool_call, síntesis de tool_response, recuperación de errores y abstención calibrada de herramientas.
- Integración con Hanzo MCP sobre herramientas `fs`, `exec`, `code`, `git`, `test`, `hanzo` y herramientas de dirección de motores de juego.
- Capacidad multimodal de imagen a texto (image-text-to-text) con proyector de visión.
- Identidad de pesos nativa sin sobrecarga de prompt de sistema, respetando personas personalizadas definidas por el desarrollador.
- Ejecución en `hanzo-engine` (CUDA, Metal, ROCm, Vulkan, CPU) con decodificación especulativa MTP, DFlash2, búsqueda por autómata de sufijos `SA_SPEC` y `GuardedDraft`.
- Compatibilidad con llama.cpp en el formato Q2_0 (upstream b11556 o superior) y con `mlx-lm` en Apple Silicon.
- API compatible con `/v1/chat/completions` de OpenAI.

## Casos de uso

- Agentes de automatización de repositorio: el modelo puede encadenar lecturas de ficheros con `fs`, ejecución de pruebas y análisis de resultados gracias al tool calling multi-paso y a la recuperación de errores en llamadas fallidas.
- CI/CD en CPU sin coste por token: cargando `zen6-nano-2b-PTQ1_0.gguf` (429 MB) en runners de GitHub Actions con `llama-server -ngl 0`, se pueden ejecutar pruebas de integración de LLM y tool calling sin claves de API.
- Atención al cliente en dispositivos de borde: su huella de 429-547 MB permite servirlo en hardware con poca RAM o VRAM, gestionando conversaciones multi-turno en local.
- Dirección de NPC en motores de juego: la ficha menciona herramientas de dirección de motores de juego y el respeto a personas personalizadas, adecuado para generar diálogo consistente en un proyecto Godot.
- Extracción estructurada de documentos con imagen: combinando el proyector de visión con un prompt de extracción JSON, se pueden procesar facturas o formularios escaneados sin salida a la nube.
- Despliegue local de bajo coste en portátiles: la combinación de GGUF Q2_0 y backend `hanzo-engine` en CPU cubre escenarios donde no hay GPU disponible.
- Prototipado de agentes MCP: el soporte nativo de ejecución de herramientas permite iterar sobre esquemas de herramientas en un entorno local a 127.0.0.1:36900 sin latencia de red externa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La ficha del autor indica que los recibos de evaluación (`eval_receipts/*.json`) y las sumas SHA256 se publicarán una vez completada la certificación `hanzo-gate` de 12 tests.

## Requisitos de hardware

- VRAM estimada para el modelo de texto: aproximadamente 0,5 GB en PTQ1_0, Q2_0 o PQ2_0; el proyector de visión añade 365 MB (Q8_0) o 671 MB (BF16).
- GPU recomendadas: cualquier GPU con 2 GB o más de VRAM; el autor menciona soporte para CUDA, Metal, ROCm y Vulkan mediante `hanzo-engine`.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060/4060 o superiores, y también en Apple Silicon vía MLX con paquetes de 2 y 4 bits.
- Opciones de despliegue: `hanzo engine serve` (endpoint compatible con OpenAI en http://127.0.0.1:36900/v1), `llama-server` con -ngl 0 para CPU (Q2_0 requiere b11556 o superior), `mlx-lm` en Apple Silicon.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización extrema | Licencia | Multimodal |
|---|---|---|---|---|---|
| Zen 6 Nano (2B) | 1,88 B | No disponible | Sí (GGUF, 1,58 bpw ternario) | Apache 2.0 | Sí (proyector separado) |
| Qwen2.5-1.5B | 1,54 B | 32 768 | Sí (GGUF) | Apache 2.0 | No |
| Llama 3.2 1B | 1,24 B | 131 072 | Sí (GGUF) | Llama 3.2 | Sí (visión en la familia) |
| Gemma 2 2B | 2,61 B | 8 192 | Sí (GGUF) | Gemma | No |

Los datos de contexto de modelos comparables corresponden a sus fichas públicas; no se dispone de cifras de benchmark del Zen 6 Nano que permitan una comparación de rendimiento cuantitativa.

## Limitaciones y advertencias

- Estado de pre-lanzamiento: el autor indica que el 12/12 de la certificación `hanzo-gate` está pendiente; los recibos de evaluación y los checksums aún no se han publicado, por lo que los números de precisión y fiabilidad no están verificados externamente.
- Impacto de la cuantización ternaria: los formatos de 1,75 y 2,13 bpw implican pérdida de precisión frente al maestro BF16; la ficha no reporta la magnitud de la degradación en tareas específicas.
- Riesgo de alucinación: no hay datos de evaluación de alucinación publicados; el uso en producción con contenido factual debe acompañarse de verificación.
- Idiomas: la ficha de Hugging Face no declara el conjunto de idiomas soportados, por lo que no se debe asumir un rendimiento sólido en castellano.
- Longitud de contexto: sin dato declarado; los usos con documentos largos requieren consultar la configuración real del runtime.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el repo incluye un fichero NOTICE con atribuciones que deben conservarse al redistribuir.
- El modelo PGU-only: la variante `zen6-nano-9b-PQ2_0.gguf` significa "9-bytes por 128 pesos", no un modelo de 9 B; es un error habitual de lectura.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hanzoai/zen6-nano-2b
- Hanzo AI: https://hanzo.ai
- Zen LM: https://zenlm.org
- Zoo Labs Foundation: https://zoo.ngo
- Motor `hanzo-engine`: https://github.com/hanzoai/engine
