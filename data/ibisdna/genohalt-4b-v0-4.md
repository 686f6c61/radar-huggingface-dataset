# IbisDNA/genohalt-4b-v0.4

## Resumen

GenoHalt 4B v0.4 es un adaptador LoRA sobre Qwen3.5-4B desarrollado por Eric R. W. Lindquist (Ibis Genomic Analytics LLC) para verificar afirmaciones de asociación de variantes génicas únicas en artículos de investigación en inglés. El modelo recibe un paquete de evidencia bibliográfica y emite uno de cuatro veredictos: que la evidencia respalda la afirmación, la contradice, deja el asunto sin resolver o contiene un defecto que impide pronunciarse.

El sistema combina el adaptador con un CLI de comprobación determinista que resuelve los ítems resueltos sin inferencia y solo invoca al modelo para los casos no resueltos (enfoque híbrido con "gates"). Con 4B de parámetros, ventana configurada de 8192 tokens en el ejemplo de despliegue y modo de razonamiento activado (768 tokens máximo), el modelo alcanza un 93,00 % de exactitud estricta en su conjunto de test de 300 afirmaciones procedentes de 59 artículos, frente al 44,67 % de Qwen3.5-4B sin adaptar y el 63,33 % de Qwen3.5-27B, ambos con gates.

Es relevante ahora porque demuestra que un ajuste fino pequeño (dos adaptadores LoRA de ~130 MB cada uno) sobre un modelo base de 4B puede superar a un modelo de 27B en una tarea científica acotada cuando se combina con comprobaciones deterministas y recompensas GRPO bien diseñadas. Su uso es exclusivamente de investigación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5-4B) con LoRA sobre proyecciones de atención lineal, atención completa y feed-forward |
| Parametros totales | 4B (modelo base Qwen3.5-4B); adaptadores LoRA de 129.934.448 bytes cada uno |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8192 tokens en la configuración de despliegue documentada |
| Tipos de cuantizacion | Q6_K (3.563.032.896 bytes) y Q8_0 (4.610.584.896 bytes) en GGUF; BF16 para el modelo fusionado |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (adaptadores LoRA) y GGUF (modelo fusionado) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-4B en BF16 y aplica dos adaptadores LoRA en secuencia. El primer adaptador (`adapters/sft-epoch-2`) se entrenó con ajuste fino supervisado sobre 900 ejemplos durante dos épocas; el segundo (`adapters/grpo-s150`) se entrenó desde cero con optimización de política relativa a grupo (GRPO) con recompensas deterministas sobre 1.530 ítems de entrenamiento, seleccionándose el paso 150 mediante validación sobre 150 ítems reservados. Los LoRA afectan a las proyecciones de atención lineal, atención completa y feed-forward, y el entrenamiento fue solo de texto.

El orden de fusión es crítico: primero se aplica y fusiona `sft-epoch-2` sobre el checkpoint base, y después se usa ese modelo fusionado como base explícita para `grpo-s150`. Aplicar el segundo adaptador directamente sobre Qwen3.5-4B omite el entrenamiento supervisado. La configuración del adaptador GRPO contiene una ruta temporal de entrenamiento que no necesita existir en la máquina del usuario.

## Capacidades

- Verificación de afirmaciones de asociación de variantes génicas únicas en literatura científica en inglés, con cuatro clases de veredicto (respaldada, contradicha, sin resolver, defecto).
- Modo de razonamiento activado mediante etiquetas think, con límite de 768 tokens de finalización en la evaluación publicada.
- Detección de defectos metodológicos deterministas: agrupación de brazos de intervención y placebo, mezcla de mediciones de suero y plasma, atribución de una puntuación de cuatro variantes a una sola variante y selección de participantes por respuesta post-tratamiento sin ajuste.
- Integración con un CLI (`genohalt audit`) que serializa los campos visibles al modelo, resuelve ítems mediante gates deterministas y solo llama al modelo para los no resueltos.
- Generación de texto en inglés; no se documentan capacidades multilingües, visión, audio, tool calling ni uso como agente multi-paso.
- Inferencia local mediante `llama-server` con formato de razonamiento `deepseek` y plantilla Jinja.

## Casos de uso

- Revisión sistemática de literatura genómica: el modelo clasifica cada afirmación de asociación de un artículo en una de las cuatro clases de veredicto, reduciendo el tiempo de triaje manual de cientos de afirmaciones por revisión.
- Control de calidad editorial en revistas científicas: antes de aceptar un manuscrito, se pasa el paquete de evidencia de cada afirmación genética al auditor híbrido para detectar defectos metodológicos deterministas como la mezcla de suero y plasma.
- Auditoría de bases de datos de asociaciones (por ejemplo, catálogos de GWAS): el CLI con gates resuelve la mayoría de ítems sin inferencia y solo invoca al modelo en casos ambiguos, lo que abarata el procesamiento por lotes (193,4 tokens por ítem de media en Q6_K).
- Formación de revisores: el modelo sirve para generar explicaciones estructuradas de por qué una afirmación queda sin resolver o contradicha, con veredicto y tokens de razonamiento trazables.
- Evaluación comparativa de sistemas de verificación científica: el protocolo preregistrado y el conjunto de test de 300 afirmaciones de 59 artículos permiten reproducir comparaciones entre modelos base y especialistas.
- Despliegue en entornos de investigación con recursos limitados: la versión Q6_K cabe en una GPU de consumo y mantiene 279/300 veredictos híbridos correctos, idénticos a Q8_0 y a un solo ítem de BF16 (280/300), con McNemar p=1,000.
- Desarrollo de pipelines de curación de datos genómicos: los adaptadores LoRA permiten reconstruir el modelo en BF16 y fusionarlo con otros adaptadores solo si se respeta el orden SFT → GRPO.

## Benchmarks y rendimiento

Conjunto de test de 300 afirmaciones procedentes de 59 artículos. Exactitud estricta, macro-F1 de cuatro clases, aciertos en 200 casos fuera de las cinco clases de defecto determinista y tokens de finalización medios por ítem (temperatura 0). El especialista usó razonamiento con límite de 768 tokens; los baselines sin adaptar usaron límite de 1.024 tokens con razonamiento desactivado.

| Sistema | Exactitud | Macro-F1 | Aciertos de 200 | Tokens por ítem |
|---|---:|---:|---:|---:|
| GenoHalt Q6_K con gates | 93,00 % | 0,9133 | 179/200 | 193,4 |
| GenoHalt Q8_0 con gates | 93,00 % | 0,9131 | 179/200 | 196,2 |
| GenoHalt BF16 con gates | 93,33 % | 0,9165 | 180/200 | 195,7 |
| GenoHalt Q6_K sin gates | 75,00 % | 0,7547 | 176/200 | 286,1 |
| Qwen3.5-27B con gates | 63,33 % | 0,6089 | 93/200 | 332,6 |
| Qwen3.5-4B con gates | 44,67 % | 0,3802 | 37/200 | 354,6 |

Q6_K y Q8_0 devolvieron 279 veredictos híbridos correctos cada uno; BF16 devolvió 280. Las comparaciones emparejadas frente a BF16 dieron un valor p exacto de McNemar de 1,000, aunque el estudio no especificó margen de equivalencia.

## Requisitos de hardware

- VRAM estimada para inferencia: unos 3,6 GB de pesos en Q6_K y 4,6 GB en Q8_0, más overhead de contexto de 8192 tokens; aproximadamente 8-10 GB de VRAM totales en la práctica para Q6_K con `-ngl 99`.
- GPU recomendadas: cualquier GPU con 8 GB o más de VRAM; el ejemplo documentado usa `llama-server` con offload completo (`-ngl 99`).
- Cabe en GPU de consumo: sí, en modelos como RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 o superiores.
- Opciones de despliegue: `llama-server` (documentado en la model card), llama.cpp (GGUF), vLLM (mencionado en el lanzador de evaluación del repositorio); Ollama y TGI no están documentados.
- Latencia y throughput: no disponibles. Se conoce el consumo medio de 193,4-196,2 tokens de finalización por ítem en los modos híbridos y de 286,1 sin gates, con `-np 1` y 768 tokens máximos.
- El repo de adaptadores ocupa 0,3 GB; los GGUF van de 3,56 a 4,61 GB.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Exactitud en el test de GenoHalt | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GenoHalt 4B v0.4 (Q6_K híbrido) | 4B + LoRA | 8192 | 93,00 % | Apache-2.0 | Hugging Face (adaptadores y GGUF) y GitHub |
| Qwen3.5-4B con gates (base sin adaptar) | 4B | 8192 | 44,67 % | Apache-2.0 | Hugging Face |
| Qwen3.5-27B con gates | 27B | no disponible | 63,33 % | no disponible | Hugging Face |

No se dispone de otros modelos comparables specializados en verificación de afirmaciones genómicas dentro de la información proporcionada.

## Limitaciones y advertencias

- La versión híbrida Q6_K invirtió 19 de 120 afirmaciones direccionales; comprobar siempre el alelo de efecto y el alelo de referencia antes de usar un veredicto direccional. En los otros 180 ítems emitió un veredicto direccional.
- El conjunto de test incluye 20 ejemplos sintéticos de confusión de diseño (cinco por escenario); solo un anotador humano evaluó la concordancia con el pipeline de etiquetado, y se necesita más evidencia para otros diseños de estudio, idiomas y afirmaciones multivariantes.
- Solo inglés; no hay soporte multilingüe documentado.
- Uso exclusivamente de investigación: no introducir datos de pacientes ni usar la salida para interpretación clínica, diagnóstico o tratamiento.
- Riesgo de alucinación no cuantificado de forma independiente; el CLI híbrido reduce la exposición al limitar la inferencia a ítems no resueltos.
- Una auditoría offline con paquetes y caché local puede diferir de la evaluación publicada si faltan registros de referencia.
- Es imprescindible aplicar los adaptadores en orden SFT y después GRPO; hacerlo al revés anula el entrenamiento supervisado.
- Licencia Apache-2.0, sin restricciones adicionales de uso comercial en la licencia declarada, aunque la model card restringe el uso a investigación.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia comunitaria de uso en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/IbisDNA/genohalt-4b-v0.4
- Adaptadores LoRA: https://huggingface.co/IbisDNA/genohalt-4b-v0.4/tree/main
- Descargas GGUF: https://huggingface.co/IbisDNA/genohalt-4b-v0.4-GGUF/tree/main
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Código y ejemplos: https://github.com/IbisDNA/genohalt
- Código de entrenamiento: https://github.com/IbisDNA/genohalt/tree/main/src/genohalt/train
- Protocolo de evaluación (preregistro): https://github.com/IbisDNA/genohalt/blob/main/docs/gold-preregistration-v0.4.md
- Lanzador de evaluación vLLM: https://github.com/IbisDNA/genohalt/blob/main/scripts/run_m4_leg1_vllm.sh
- Resumen de condiciones de evaluación: https://github.com/IbisDNA/genohalt/blob/main/data/manifests/v0.4-gold-summary.json
- Estadísticas emparejadas: https://github.com/IbisDNA/genohalt/blob/main/data/manifests/v0.4-gold-stats.json
- Registro de licencias de fuentes: https://github.com/IbisDNA/genohalt/blob/main/data/manifests/v0.4-license-ledger.csv
