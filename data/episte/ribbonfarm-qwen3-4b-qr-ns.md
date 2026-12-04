# Episte/ribbonfarm-qwen3-4b-qr-ns

## Resumen

Ribbonfarm QR Null-Space Deltas para Qwen3-4B es un artefacto de investigación de aprendizaje continuo publicado por el usuario Episte. No es un modelo completo, sino un conjunto de deltas de pesos (ΔW) que se suman de forma aditiva sobre el modelo base Qwen/Qwen3-4B para transferirle el estilo y la estructura conceptual de los ensayos de Venkatesh Rao en Ribbonfarm. El objetivo es el transfer estilístico y conceptual sin degradar el conocimiento general del modelo base, mediante una proyección en el espacio nulo de un operador QR.

La relevancia técnica está en el método: en lugar de un fine-tuning convencional que arrastra el modelo hacia el dominio objetivo a costa de perder capacidades generales, se proyectan los deltas de SFT sobre el subespacio nulo de la matriz de pesos, de modo que las actualizaciones preservan el comportamiento fuera de dominio. El autor reporta reducciones de KL frente al modelo base de hasta 30,4 veces respecto al SFT sin proyectar, con perplejidad fuera de dominio mejorada.

El repositorio es pequeño (1,0 GB) y contiene únicamente los safetensors con los deltas, manifiestos de evaluación y un resumen de transferencia con un modelo profesor Qwen3-30B-A3B. Es un artefacto de investigación no comercial, sin pesos completos ni texto fuente redistribuido, y con cero descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Deltas de pesos sobre transformer decoder-only (Qwen3-4B); proyección QR null-space aplicada a capas 28-35 |
| Parametros totales | No disponible para los deltas; el modelo base Qwen3-4B tiene 4B (dato no confirmado en la información proporcionada) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Qwen3-4B) |
| Tipos de cuantizacion | No disponible; los deltas se distribuyen en safetensors (bfloat16 presumiblemente) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (deltas aditivos, no pesos completos) |

## Arquitectura y entrenamiento

El artefacto no entrena un modelo desde cero: parte de Qwen/Qwen3-4B y aprende deltas de pesos (ΔW) sobre módulos concretos de las capas 28 a 35, en concreto `mlp.down_proj` y `self_attn.o_proj`, con rango 512. La innovación es el método QR Null-Space: los deltas de SFT se proyectan sobre el espacio nulo de la descomposición QR de los pesos del modelo base, de forma que la actualización no altera las direcciones de pesos que codifican el comportamiento general. Se incluyen dos variantes: `arm_c2` (transfer cross-domain más SFT QR-NS crudo) y `arm_c` (SFT QR-NS sobre los ensayos crudos).

Los datos de entrenamiento son el archivo de ensayos de Ribbonfarm de Venkatesh Rao y pares de transferencia estructural cross-domain. No se redistribuye texto fuente, solo los deltas y los manifiestos. El autor reporta métricas de retención fuera de dominio (perplejidad en Ribbonfarm OOS y KL frente al base en WikiText-50) y una puerta EB-MDL con límite inferior de confianza (LCB) para decidir si conservar cada delta. También incluye un resumen de escalado con un profesor Qwen3-30B-A3B que reporta una reducción de KL de 33,7 veces y un 61,5 % de victorias en juicio ciego frente al base.

## Capacidades

- Transfer estilístico y conceptual: aproxima el registro ensayístico y las estructuras argumentales de los ensayos de Ribbonfarm sobre el modelo base.
- Transfer cross-domain: la variante `arm_c2` está entrenada con pares de transferencia estructural entre dominios, orientada a reutilizar patrones conceptuales en contextos distintos.
- Preservación de capacidades generales: el método QR-NS busca mantener el comportamiento fuera de dominio, con KL bajo frente al base en WikiText-50.
- Generación de texto en inglés: hereda las capacidades del Qwen3-4B subyacente (razonamiento, código, matemáticas, tool calling), aunque no se documentan explícitamente en la model card.
- No incluye visión, audio ni modo thinking documentado en la información disponible.
- No se documenta soporte de function calling ni comportamiento agéntico específico para este artefacto.

## Casos de uso

- Investigación en aprendizaje continuo: aplicar los deltas sobre Qwen3-4B para estudiar cómo la proyección en espacio nulo preserva el comportamiento general mientras se adapta el estilo, usando los manifiestos de evaluación como referencia reproducible.
- Experimentos de transfer estilístico: generar texto con el registro ensayístico de Ribbonfarm para estudiar cómo el estilo afecta a la coherencia y a la retención de conocimiento factual.
- Estudio de transfer cross-domain: usar la variante `arm_c2` para analizar si los patrones estructurales de un dominio se transfieren a otros sin reentrenar el modelo completo.
- Reproducción de metodología QR-NS: servir de plantilla para aplicar deltas proyectados sobre otros modelos base y comparar métricas de KL y perplejidad fuera de dominio.
- Evaluación de olvido catastrófico: comparar el KL frente al base con el de un SFT convencional para cuantificar la retención, usando los manifiestos incluidos.
- Docencia y divulgación: demostrar de forma práctica cómo se aplican deltas aditivos con safetensors y transformers en un pipeline de investigación.

## Benchmarks y rendimiento

| Artefacto | Perplejidad Ribbonfarm OOS (base: 20,29) | KL WikiText-50 vs base | Puerta EB-MDL |
|---|---:|---:|---|
| `arm_c2_qr_ns_deltas.safetensors` | 16,71 | 0,0076 (30,4× menor que SFT sin proyectar: 0,2304) | KEEP (LCB = +0,051) |
| `arm_c_qr_ns_deltas.safetensors` | 14,08 | 0,0343 (9,4× menor que SFT sin proyectar: 0,3229) | KEEP (LCB = +0,215) |

Resumen de transferencia cross-domain: 25 prompts, clusters conceptuales de 1,16 a 3,04. El resumen del profesor Qwen3-30B-A3B reporta una reducción de KL de 33,7 veces y un 61,5 % de victorias en juicio ciego frente al base. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: los deltas ocupan 1,0 GB en el repositorio; la inferencia requiere cargar además el Qwen3-4B completo en bfloat16 (aproximadamente 8 GB de pesos, más overhead de activaciones y caché KV).
- GPU recomendadas: cualquier GPU con al menos 16 GB de VRAM para el modelo base en bfloat16; A100, H100 o RTX 4090 para mayor margen y throughput.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) y potencialmente en GPUs de 16 GB con cuantización del base; los deltas en sí son ligeros.
- Opciones de despliegue: transformers con `device_map="auto"` (flujo documentado por el autor); para servir en producción habría que fusionar los deltas con el base y exportar a vLLM, TGI o llama.cpp, aunque no se documenta ese flujo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ribbonfarm QR-NS (este artefacto) | Deltas sobre 4B | No disponible | Aprendizaje continuo con proyección en espacio nulo | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen3-4B (base) | 4B | No disponible | Modelo generalista | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-30B-A3B (profesor) | 30B totales, MoE | No disponible | Modelo generalista de mayor escala | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks estándar para comparar rendimiento entre estos artefactos; la comparación se limita a escala, licencia y disponibilidad.

## Limitaciones y advertencias

- Es un artefacto de investigación no comercial: la model card lo describe explícitamente como non-commercial, pese a la licencia Apache 2.0 del repositorio; conviene revisar la atribución a Venkatesh Rao antes de cualquier uso.
- No redistribuye texto fuente ni pesos completos: solo deltas y manifiestos; el modelo base debe descargarse por separado.
- Solo inglés: no se documenta soporte multilingüe.
- Riesgo de alucinación: no evaluado en la información disponible; el transfer estilístico puede aumentar la fluidez sin garantizar fidelidad factual.
- Sesgos: no documentados; hereda los del Qwen3-4B y los del corpus de ensayos de Ribbonfarm.
- Cero descargas y cero likes: sin validación comunitaria ni evidencia de uso en producción.
- El flujo de fusión de deltas requiere código propio; no hay integración documentada con vLLM, Ollama o TGI.
- Las métricas reportadas son del autor y no han sido replicadas de forma independiente.

## Enlaces

- Hugging Face: https://huggingface.co/Episte/ribbonfarm-qwen3-4b-qr-ns
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Código fuente (según la model card): https://github.com/patelshaan/patelshaan/tree/main/ribbonfarm-corpus
- Ribbonfarm (ensayos de Venkatesh Rao): https://www.ribbonfarm.com/
