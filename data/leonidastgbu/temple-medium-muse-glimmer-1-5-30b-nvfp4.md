# LeonidasTGBU/Temple-Medium-Muse-Glimmer-1.5-30B-NVFP4

## Resumen

Temple-Medium-Muse-Glimmer-1.5-30B-NVFP4 es una variante cuantizada en NVFP4 (formato FP4 E2M1 con bloques de 16) del checkpoint Temple-Medium-Muse-Glimmer-1.5-30B-Complete (v4), publicado por el usuario LeonidasTGBU dentro de la familia de modelos Temple (arquitectura etiquetada como Muse-Glimmer, ecosistema runa-os). El modelo base se construye sobre un checkpoint co-activo v3 y aplica mejoras de ajuste fino orientadas a razonamiento matemático formal (Lean 4) y a un mecanismo propio de memoria denominado Engram v2, además de soporte para WS-Loop y decodificación especulativa mediante un drafter propio.

La variante NVFP4 reduce el tamaño de los pesos a 23,38 GB (frente a 59,55 GB en BF16, una reducción de 2,55x) manteniendo una similitud coseno de pesos de 0,9955 respecto al modelo padre; el repositorio ocupa 47,2 GB en total porque incluye además artefactos auxiliares (sidecars, drafter y la variante SuperTern-v3.5 de 15,91 GB). Su relevancia práctica radica en que permite servir un modelo de aproximadamente 18.800 millones de parámetros con cuantización de 8 bits en una única GPU de 24 GB, algo que las variantes BF16 no permiten.

El modelo se publica con licencia Apache 2.0, sin documentación de idiomas soportados, sin pipeline declarado y con una adopción muy incipiente en el Hub (38 descargas, 0 likes a fecha de la última actualización). La mayor parte de las métricas que ofrece el autor son internas (perplejidad, KL, coseno de pesos) y no benchmarks públicos estandarizados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mecanismos propietarios Muse-Glimmer: co-actividad (v3 co-active), Engram v2 con `HotSwapEngramGate`, soporte WS-Loop |
| Parametros totales | 18.767.496.608 (según metadatos del Hub; el nombre comercial indica "30B") |
| Parametros activos | no disponible (no se describe como MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 / NVFP4A16 (FP4 E2M1, bloques de 16); variante SuperTern-v3.5 (`vq4d_256`, ternaria empaquetada) incluida en el repo |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (variante NVFP4A16 de 23,38 GB), más `dflash_drafter.pt`, `kv_qat_fhead_sidecar.safetensors` y `v4_engram_l2_gate.safetensors` |

## Arquitectura y entrenamiento

La arquitectura declarada es Muse-Glimmer, una variante de transformer desarrollada por el autor sobre un checkpoint "v3 co-active" (`master_v3_coactive_hf`). Sobre esa base, la versión v4 incorpora tres cambios documentados: (1) un ajuste fino LoRA en FP32 con máscara solo sobre el turno del asistente y anclaje KL (`KL_BETA=0.50`), fusionado en los 566 tensores del modelo, orientado a demostraciones matemáticas formales en Lean 4 (`Riemann-8K-SFT`); (2) el reposicionamiento del módulo Engram v2, que mueve `HotSwapEngramGate` de `layer_idx=26` (dentro del bucle, con regresión de +0,21912 de NLL en v3) a `layer_idx=2` (antes del bucle), con lo que la activación del módulo pasa a ser estrictamente positiva (NLL 1,38574 activado frente a 1,38628 desactivado y 1,38649 con cartucho barajado, sobre 1.211 activaciones de cartucho); y (3) un paquete de servicio con sidecar KV QAT, un drafter de decodificación especulativa (`dflash_drafter.pt`, MSE de 3,8176 a 3,2016) y soporte WS-Loop-K3.

No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del corpus, el uso de RLHF/DPO ni la naturaleza exacta de los mecanismos WS-Loop y Engram v2 más allá de lo indicado. Las métricas publicadas son de evaluación interna: NLL en el conjunto de retención de `Riemann-8K-SFT` (1,14773 en v3 frente a 1,06532 en v4, delta -0,08241, KL 0,22194 frente a v3) y comprobación de degeneración codiciosa (0/3 degeneraciones, 3/3 preservación de etiquetas think). La cuantización NVFP4A16 cubre 416 capas lineales verificadas con coseno de pesos de 0,9955.

## Capacidades

- Generación de texto y razonamiento de propósito general, con ajuste específico para demostraciones y resolución de problemas matemáticos formales en Lean 4.
- Modo de razonamiento explícito mediante etiquetas think, cuya preservación tras la fusión del LoRA se verifica en 3 de 3 muestras.
- Memoria externa consultable mediante Engram v2 (cartuchos de conocimiento inyectables con compuerta `HotSwapEngramGate` en la capa 2), orientada a reducir NLL en código y matemáticas.
- Decodificación especulativa integrada mediante el drafter propio `dflash_drafter.pt`.
- Compatibilidad con el patrón de bucle WS-Loop-K3.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible; el autor no declara idiomas.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Servicio en una única GPU de consumo: la variante NVFP4 ocupa 23,38 GB, lo que permite cargar el modelo completo en una GPU de 24 GB (p. ej., RTX 3090) usando frameworks compatibles con NVFP4; la variante SuperTern-v3.5 (15,91 GB) amplía el margen de memoria.
- Asistencia a demostraciones formales en Lean 4: el ajuste sobre `Riemann-8K-SFT` reduce el NLL de retención en -0,0824, por lo que es adecuado como asistente de generación de tácticas y pruebas en un entorno de verificación, siempre que se validen con el compilador de Lean.
- Inferencia de bajo coste en despliegues donde el presupuesto de VRAM es el factor limitante: la reducción de 59,55 GB (BF16) a 23,38 GB con coseno de 0,9955 permite pasar de un nodo multi-GPU a una sola tarjeta sin reentrenar.
- Evaluación de mecanismos de memoria inyectable (Engram): el repositorio incluye `v4_engram_l2_gate.safetensors`, de modo que un equipo de investigación puede probar la activación y desactivación de cartuchos y medir el impacto en NLL sobre su propio corpus.
- Aceleración de la generación mediante decodificación especulativa: el drafter `dflash_drafter.pt` (MSE 3,2016 sobre el modelo fusionado) está pensado para desplegarse junto al modelo principal en servidores de inferencia que permitan drafter-based decoding.
- Base para experimentos sobre arquitecturas no estándar: la combinación de co-actividad, bucles WS-Loop y compuertas de inyección hace del modelo un banco de pruebas para estudiar efectos de profundidad y memoria en transformers modificados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Las únicas métricas proporcionadas son internas y comparan v4 con v3:

| Métrica interna | Antes (v3) | Después (v4) | Delta / veredicto |
|---|---:|---:|---|
| NLL en retención `Riemann-8K-SFT` | 1,14773 | 1,06532 | -0,08241 de NLL (KL verdadera = 0,22194) |
| Sanidad codiciosa tras fusión (etiquetas think) | 0/3 degeneraciones | 0/3 degeneraciones (3/3 think) | Sin deriva de plantilla |
| Engram v2 (NLL activado frente a desactivado) | +0,21912 (regresión en L26) | -0,00054 (L2; -0,00075 frente a barajado) | Estrictamente positivo (1.211 activaciones) |
| MSE oculto de `dflash_drafter.pt` | 3,8176 (inicial) | 3,2016 | Convergido sobre v4 |
| Tamaño BF16 completo | 59,55 GB | 59,553 GB | 566/566 tensores LoRA fusionados en FP32 |
| Tamaño NVFP4A16 / coseno de pesos | 22,0 GB (v3) | 23,380 GB (cos = 0,9955) | 416/416 capas lineales verificadas |
| Tamaño SuperTern-v3.5 (`vq4d_256`) / coseno | v2 (`packed_5trit`) | 15,911 GB (cos = 0,9475) | Cabe en 1x RTX 3090 (24 GB) |

## Requisitos de hardware

- VRAM estimada para los pesos: 23,38 GB en NVFP4A16; 15,91 GB en SuperTern-v3.5 (`vq4d_256`); 59,55 GB en BF16 para el modelo completo. A estas cifras hay que sumar la caché KV, el sidecar `kv_qat_fhead_sidecar.safetensors` y, si se usa, el drafter.
- GPU recomendadas para BF16: A100/H100 (80 GB) o dos GPU de 40-48 GB en paralelo; para NVFP4: GPU de 24 GB o superior (RTX 3090/4090 si el runtime soporta NVFP4 o si se usa la variante ternaria). La variante SuperTern-v3.5 está declarada explícitamente para una única RTX 3090 de 24 GB.
- Cabe en GPU de consumo: sí, en el caso de las variantes NVFP4 (23,38 GB, justo en el límite de 24 GB) y SuperTern-v3.5 (15,91 GB con margen).
- Opciones de despliegue: no se documentan runtimes concretos (vLLM, llama.cpp, Ollama, TGI) en la información disponible; el formato NVFP4 requiere un runtime con soporte para FP4 E2M1 con bloques de 16, y el drafter está en formato PyTorch (`.pt`).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización / tamaño | Licencia | Rendimiento publicado | Disponibilidad |
|---|---|---|---|---|---|---|
| Temple-Medium-Muse-Glimmer-1.5-30B-NVFP4 (este) | 18.767.496.608 | no disponible | NVFP4A16 (23,38 GB); SuperTern-v3.5 (15,91 GB) | Apache 2.0 | Solo métricas internas (NLL, KL, coseno) | Hub, 38 descargas |
| Temple-Medium-Muse-Glimmer-1.5-30B-Complete (modelo base) | no disponible | no disponible | BF16 (59,55 GB) | Apache 2.0 | Métricas internas v4 | Hub (referenciado como `base_model`) |
| Alternativas generales de tamaño similar (~18-32B) | no disponible | no disponible | no disponible | no disponible | no disponible | No se dispone de datos de benchmarks comparativos en la información proporcionada |

No hay datos suficientes en la información suministrada para establecer una comparativa cuantitativa frente a modelos abiertos equivalentes en tamaño (por ejemplo, familias de 14-32B); la comparación se limita a las variantes del propio modelo.

## Limitaciones y advertencias

- Sesgos conocidos: no evaluados ni documentados por el autor.
- Riesgo de alucinación: no se han publicado evaluaciones de factualidad ni de alucinación; el ajuste se centra en NLL sobre un corpus de demostraciones Lean 4, lo que no garantiza corrección de las pruebas generadas, que deben verificarse con el compilador.
- Limitaciones de contexto e idioma: la longitud de contexto no está documentada y no se declaran idiomas soportados, por lo que no se recomienda asumir cobertura multilingüe.
- Restricciones de licencia: Apache 2.0 permite uso comercial y modificación, pero el repositorio reúne artefactos adicionales (`dflash_drafter.pt`, sidecars, variante SuperTern) cuyas condiciones particulares no están detalladas.
- Trazabilidad y reproducibilidad: las métricas son internas y no reproducibles a partir de benchmarks públicos; los tags incluyen `region:us` y `8-bit`, lo que puede no reflejar el nivel real de cuantización (NVFP4 es 4 bits en pesos).
- Discrepancia de nomenclatura: la ficha del Hub declara 18.767.496.608 parámetros mientras el nombre del modelo indica "30B"; conviene validar los recuentos reales antes de planificar presupuestos de memoria.
- Compatibilidad de herramientas: no se documenta soporte de tool calling, agentes ni de runtimes habituales (vLLM, llama.cpp, Ollama, TGI), lo que supone riesgo de integración en producción.
- Madurez del proyecto: 38 descargas y 0 likes en la fecha de última actualización, autor único y sin pipeline declarado; el autor advierte de que el modelo es una versión de desarrollo (v4) con mecanismos propietarios.
- Uso del checkout SuperTern-v3.5: la pérdida al cuantizar es mayor (coseno 0,9475 frente a 0,9955 en NVFP4), por lo que conviene medir el impacto en la propia tarea antes de producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LeonidasTGBU/Temple-Medium-Muse-Glimmer-1.5-30B-NVFP4
- Modelo base (checkpoint v4 completo): https://huggingface.co/LeonidasTGBU/Temple-Medium-Muse-Glimmer-1.5-30B-Complete
- Documentación adicional, papers, repos y demos: no disponibles en la información proporcionada.
