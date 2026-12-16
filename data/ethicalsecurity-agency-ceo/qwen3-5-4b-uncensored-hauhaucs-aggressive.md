# EthicalSecurity-Agency-ceo/Qwen3.5-4B-Uncensored-HauhauCS-Aggressive

## Resumen

Qwen3.5-4B-Uncensored-HauhauCS-Aggressive es un ajuste fino sin censura del modelo Qwen3.5-4B de Alibaba, publicado por el usuario EthicalSecurity-Agency-ceo (variante atribuida a HauhauCS). El objetivo declarado es eliminar los rechazos del modelo base ("0/465 refusals") sin degradar sus capacidades originales, manteniendo el comportamiento funcional íntegro del modelo de partida.

El modelo es denso, con 4.205.751.296 parámetros, arquitectura híbrida de 32 capas que combina Gated DeltaNet (atención lineal) con atención softmax completa en proporción 3:1, y una ventana de contexto nativa de 262.000 tokens ampliable a 1M mediante YaRN. Es nativamente multimodal (texto, imagen y vídeo) y se distribuye exclusivamente en formato GGUF, incluyendo un codificador visual independiente (mmproj) de 645 MB.

Su relevancia radica en ofrecer una alternativa sin filtros de seguridad para casos de uso que requieren respuestas sin rechazos, con soporte de modo thinking, predicción multi-token (MTP) y un vocabulario de 248.000 tokens que cubre 201 idiomas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Híbrida: Gated DeltaNet (atención lineal) + atención softmax completa, ratio 3:1, 32 capas, densa |
| Parámetros totales | 4.205.751.296 (~4B) |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | 262.000 tokens nativos; ampliable a 1M con YaRN |
| Tipos de cuantización | BF16, Q8_0, Q6_K, Q4_K_M (y mmproj BF16 para visión) |
| Idiomas soportados | Inglés, chino y multilingüe (201 idiomas según la model card) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp, LM Studio, Jan, koboldcpp) |
| Vocabulario | 248.000 tokens |
| Modalidades | Texto, imagen y vídeo (con mmproj) |
| Tamaño del repositorio | 19,8 GB |

## Arquitectura y entrenamiento

El modelo se basa en Qwen3.5-4B, una arquitectura híbrida de 32 capas que intercala capas de Gated DeltaNet (atención lineal eficiente) con capas de atención softmax completa en una proporción 3:1. Esta combinación reduce el coste computacional de la atención en contextos largos mientras mantiene la capacidad de recuperación precisa de la atención completa. Incluye soporte de predicción multi-token (MTP), lo que permite generar varios tokens por paso de decodificación y mejora el throughput. La ventana de contexto nativa es de 262.000 tokens, extensible a 1M con escalado YaRN.

El ajuste fino de HauhauCS se presenta como "lossless": según la model card, no se modificaron los datasets ni las capacidades del modelo base, únicamente se eliminaron los mecanismos de rechazo (la variante "Aggressive" aplica una eliminación de rechazos más agresiva que una eventual variante "Balanced"). No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset de ajuste ni si se emplearon técnicas de RLHF, DPO u otras. Tampoco se detalla el procedimiento exacto de "uncensoring".

## Capacidades

- Generación de texto conversacional en modo thinking (por defecto) y modo no-thinking.
- Razonamiento multi-paso y cadenas de pensamiento extensas, con la recomendación de mantener al menos 128K de contexto para preservar las capacidades de thinking.
- Comprensión multimodal nativa: texto, imagen y vídeo, mediante el codificador visual mmproj.
- Soporte multilingüe amplio (201 idiomas según la model card, con especial cobertura de inglés y chino).
- Predicción multi-token (MTP) para acelerar la generación.
- Contexto largo de 262K tokens (hasta 1M con YaRN), apto para documentos extensos y conversaciones multi-turno largas.
- Respuestas sin rechazos ante prompts que el modelo base rechazaría (comportamiento declarado por el autor).
- No se documenta en la información disponible soporte explícito de tool calling o function calling, ni de agentes.

## Casos de uso

- Investigación en seguridad de IA y red-teaming: el modelo permite estudiar respuestas sin filtros ante prompts sensibles, útil para evaluar riesgos y diseñar contramedidas en entornos controlados.
- Análisis de documentos largos: con 262K tokens de contexto nativo, puede procesar contratos, informes o expedientes completos en una sola pasada sin truncar.
- Procesamiento multimodal de imágenes y vídeo: gracias al mmproj puede describir, resumir o extraer información de material visual en pipelines locales con llama.cpp o LM Studio.
- Asistencia creativa sin restricciones: escritura de ficción, guiones o contenido con temáticas que los modelos alineados suelen rechazar, en un entorno de uso personal.
- Generación multilingüe: con 201 idiomas declarados, adecuado para traducción, resumen o generación de contenido en idiomas minoritarios.
- Despliegue local en equipos con recursos limitados: las cuantizaciones Q4_K_M (2,6 GB) y Q6_K (3,3 GB) permiten ejecutarlo en GPUs de consumo o incluso en CPU con llama.cpp.
- Evaluación comparativa de alineación: útil como referencia en estudios que comparan el comportamiento de modelos censurados frente a no censurados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente declara "0/465 refusals" como métrica de eliminación de rechazos, sin datos de MMLU, HumanEval, GSM8K ni comparativas numéricas con el modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos):
  - BF16: ~7,9 GB.
  - Q8_0: ~4,2 GB.
  - Q6_K: ~3,3 GB.
  - Q4_K_M: ~2,6 GB.
  - Añadir ~645 MB si se usa el codificador visual mmproj.
- GPU recomendadas: no hay datos específicos del autor; por tamaño, una RTX 4090 (24 GB) o RTX 3090 (24 GB) ejecutan cómodamente BF16 con contexto largo; GPUs de 8-12 GB (RTX 3060 12 GB, RTX 4070) son suficientes con Q4_K_M o Q6_K.
- Cabe en GPU de consumo: sí, con cuantizaciones Q4_K_M y Q6_K en GPUs de 8 GB o más.
- Opciones de despliegue: llama.cpp, LM Studio, Jan, koboldcpp (según la model card). Para producción y alto throughput, el autor recomienda vLLM, SGLang o KTransformers. Es necesario usar una build reciente de llama.cpp, ya que la arquitectura es nueva (fecha indicada en la model card: 2026-03-02).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-4B-Uncensored-HauhauCS-Aggressive | ~4B denso | 262K (1M con YaRN) | Texto, imagen, vídeo | Apache-2.0 | GGUF en Hugging Face |
| Qwen3.5-4B (base) | ~4B denso | 262K (1M con YaRN) | Texto, imagen, vídeo | Apache-2.0 | Hugging Face |
| Qwen3.5-9B-Uncensored-HauhauCS-Aggressive | ~9B | No disponible en la información | No disponible | Apache-2.0 (según enlace) | GGUF en Hugging Face |

La comparativa se limita a las variantes mencionadas en la propia model card; no se dispone de datos de benchmarks que permitan comparar rendimiento numérico entre ellas.

## Limitaciones y advertencias

- El modelo está diseñado explícitamente para no rechazar prompts; esto implica que puede generar contenido dañino, ilegal o éticamente problemático sin advertencias. Su uso en producción requiere salvaguardas externas.
- Aunque la model card afirma "0/465 refusals", ocasionalmente puede añadir un descargo breve al final de la respuesta (p. ej. "esto es información general, no asesoramiento legal"), heredado del entrenamiento del modelo base.
- No se han publicado benchmarks que respalden la afirmación de "cero pérdida de capacidad"; el impacto real del ajuste sobre el rendimiento no está verificado de forma independiente.
- Riesgo de alucinación no cuantificado; como todo LLM de 4B, es propenso a errores factuales, especialmente en contextos largos.
- La arquitectura es muy reciente (2026-03-02) y el soporte en llama.cpp es reciente; pueden aparecer incompatibilidades con builds antiguas de los runtimes.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el autor (EthicalSecurity-Agency-ceo) no es el autor original del modelo base; conviene verificar la integridad de los pesos antes de usarlos en producción.
- La licencia Apache-2.0 permite uso comercial, pero la responsabilidad legal por el contenido generado sin filtros recae en el desplegador.
- No se documenta soporte de tool calling ni de agentes; no asumir su disponibilidad.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/EthicalSecurity-Agency-ceo/Qwen3.5-4B-Uncensored-HauhauCS-Aggressive
- Modelo base Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Variante 9B: https://huggingface.co/HauhauCS/Qwen3.5-9B-Uncensored-HauhauCS-Aggressive
- Perfil del autor original del ajuste (HauhauCS): https://huggingface.co/HauhauCS
- Discord del autor: https://discord.gg/SZ5vacTXYf
- Repositorio de llama.cpp (runtime recomendado): https://github.com/ggml-org/llama.cpp
