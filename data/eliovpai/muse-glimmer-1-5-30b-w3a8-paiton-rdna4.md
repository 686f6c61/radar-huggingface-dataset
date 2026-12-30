# EliovpAI/Muse-Glimmer-1.5-30B-W3A8-Paiton-RDNA4

## Resumen

Muse-Glimmer-1.5-30B-W3A8-Paiton-RDNA4 es una cuantizacion de 3 bits (W3A8) del checkpoint de 16 bits `meta-models/Muse-Glimmer-1.5-30B`, publicada por EliovpAI el 24 de diciembre de 2026 y actualizada el 28 de diciembre. El autor aplico un proceso propio de GPTQ con escalas entrenadas contra el modelo original, y declara un promedio de 3,43 bits por peso (incluidas las escalas), ya que parte de las matrices conservan 4 bits. El objetivo es ejecutar un modelo de 30.000 millones de parametros en una unica GPU AMD Radeon AI PRO R9700 de 32 GB (arquitectura RDNA4, `gfx1201`) dentro del contenedor Paiton.

La relevancia de esta publicacion es doble: por un lado, demuestra que un modelo de 30B con ventana de contexto de 262.144 tokens (ampliable a 1.048.576) cabe en una GPU de consumo profesional con 17,9 GB de pesos; por otro, incluye la torre de vision en BF16 sin cuantizar (`vision.safetensors`, 3,8 GB), de modo que el modelo conserva capacidad multimodal. El repositorio ocupa 30,6 GB e incluye el drafter de decodificacion especulativa en un repositorio aparte.

El formato es propietario del ecosistema Paiton: solo el plugin `paiton-vllm-plugin` puede cargar estos pesos, y el autor advierte explicitamente de que otros programas no pueden hacerlo. No esta afiliado ni respaldado por Meta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal texto-imagen (heredada del modelo base; detalles internos no disponibles) |
| Parametros totales | 30B (segun el nombre del modelo; recuento sin verificar) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens por defecto, hasta 1.048.576 |
| Tipos de cuantizacion | W3A8 (GPTQ con escalas entrenadas y transformada de Hadamard); 3,43 bits por peso de media, parte de las matrices a 4 bits; vision en BF16 sin cuantizar |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `safetensors` (formato Paiton; solo compatible con `paiton-vllm-plugin`), mas `vision.safetensors` en BF16 |
| Tamano de pesos | 17,9 GB (repo: 30,6 GB) |
| Libreria | paiton (plugin vLLM para AMD ROCm 10 / RDNA4) |
| Hardware objetivo | 1 x AMD Radeon AI PRO R9700 (32 GB, `gfx1201`) |
| Decodificacion especulativa | Si, mediante drafter `Muse-Glimmer-1.5-30B-DFlash2-W4A8-Paiton-RDNA4` |
| Muestreo recomendado | temperature 1.0, top-p 0.95, top-k 64; `reasoning_effort` low/medium/high/xhigh (por defecto xhigh) |

## Arquitectura y entrenamiento

Los pesos derivan de `meta-models/Muse-Glimmer-1.5-30B` (revision `4bc2b405`), cuantizado por EliovpAI mediante un run propio de GPTQ en el que las escalas se entrenan contra el checkpoint de 16 bits, con transformada de Hadamard para mitigar outliers. El resultado queda en 3,43 bits por peso de media. La parte de vision se conserva sin cambios en BF16. No se publican detalles sobre la arquitectura interna del modelo base (numero de capas, atencion, datos de entrenamiento o ajustes posteriores como RLHF/DPO).

Se emplea decodificacion especulativa con un drafter externo (DFlash2 en W4A8), y se ofrecen dos niveles de razonamiento controlados por `reasoning_effort`, con etiquetas think cuando el modo de pensamiento esta activo. Esta revision `r2` sustituye a `r1` (24 de diciembre, 16,6 GB) y se evalua contra ella y contra el conjunto de 4 bits del mismo autor.

## Capacidades

- Generacion de texto conversacional y razonamiento con esfuerzo configurable (`low`, `medium`, `high`, `xhigh`).
- Modo de pensamiento activable (etiquetas think) y modo sin pensamiento.
- Vision: lectura de imagenes cuando el servidor se arranca con `--vision`.
- Codigo y matematicas (evaluado en HumanEval, LiveCodeBench v6 y GSM8K).
- Contexto muy largo: 262.144 tokens por defecto y hasta 1.048.576.
- Decodificacion especulativa para acelerar la generacion.
- Capacidades multilingues: no disponible.
- No se documentan tool calling ni uso de agentes en la informacion disponible.

## Casos de uso

- Asistente conversacional de contexto largo en una sola GPU: con 262.144 tokens de ventana puede mantener historiales extensos (documentacion, codigo, conversaciones largas) en una R9700 de 32 GB.
- Analisis de documentos e imagenes: con `--vision` activado, el modelo procesa capturas, diagramas o paginas escaneadas junto con texto, lo que sirve para extraccion y resumen de informes tecnicos.
- Generacion de codigo asistida: los resultados en HumanEval (322/328) y LiveCodeBench v6 (143/175) lo hacen apto para autocompletado y revision de codigo en entornos locales sin dependencia de la nube.
- Razonamiento matematico de varios pasos: GSM8K con 2.558/2.638 aciertos y modo `reasoning_effort` ajustable permiten usarlo en tutoria o resolucion de problemas donde se controla el coste de tokens.
- Laboratorio de evaluacion de cuantizacion: es una referencia util para investigadores que comparan impacto de W3A8 frente a W4A8 y 16 bits (KL 0.052 frente a 0.048 en el conjunto de 4 bits).
- Despliegue en servidor multi-usuario moderado: con 4 u 8 peticiones simultaneas alcanza 634 y 905 tok/s totales, suficiente para un equipo pequeno de desarrollo.
- Prototipado en hardware AMD: sirve como caja de pruebas para validar ROCm 10 y el plugin Paiton en RDNA4 antes de migrar a Instinct MI300/MI355.

## Benchmarks y rendimiento

Resultados publicados por el autor (KL y calidad medidos en una Instinct MI355X; velocidades en una R9700 a 300 W con la imagen `rocm10-vllm033-20261228-r2`):

| Benchmark | 16-bit | 3-bit 24 dic | Esta revision (r2) |
|---|---|---|---|
| GSM8K (2 pasadas, de 2.638) | 2.564 | 2.558 | 2.558 |
| HumanEval (2 pasadas, de 328) | 322 | 325 | 322 |
| MMLU-Pro (de 1.000) | 838 | 818 | 818 |
| LiveCodeBench v6 (de 175) | 146 | 139 | 143 |
| Conjunto agregado (de 4.141) | 3.870 | 3.840 | 3.841 |
| KL frente al modelo de 16 bits (127 textos) | 0 | 0.056 | 0.052 |
| KL en 359 textos de razonamiento | 0 | 0.034 | 0.033 |
| MMLU-Pro extra 2.000, temp. 0 | no disponible | 1.719 | 1.705 |
| MMLU-Pro extra 2.000, temp. 1.0 | no disponible | 1.701 | 1.704 |
| Preguntas sobre imagenes (de 4.000) | no disponible | 3.102 | 3.125 |

Rendimiento en R9700:

| Metrica | Valor |
|---|---|
| Decodificacion con 1 peticion, con/sin pensamiento | 251,0 / 268,9 tok/s |
| Total con 1 / 2 / 4 / 8 peticiones simultaneas | 226,0 / 390,5 / 634,2 / 904,7 tok/s |
| Lectura de prompt (47.000 tokens) | 3.125 tok/s |
| Tiempo por paso frente a la revision v1 | 25,9 ms frente a 25,5 ms (+1,7 %) |

El autor senala que la diferencia frente al modelo de 4 bits (3,59 bits por peso, KL 0.048) en las 2.000 preguntas MMLU-Pro extra es de 0,85 puntos, fuera del margen explicable por azar. IFEval, HumanEval+, MBPP+ y BFCL no se repitieron con esta revision.

## Requisitos de hardware

- VRAM: 17,9 GB de pesos en W3A8 mas 3,8 GB de `vision.safetensors` en BF16 si se usa vision; la cache KV para 262.144 tokens exige el resto de los 32 GB de la R9700.
- GPU recomendada: AMD Radeon AI PRO R9700 (32 GB, `gfx1201`). El autor la valida como unica tarjeta.
- No cabe en GPU consumer de 16/24 GB por el contexto por defecto; la revision `r1` (16,6 GB) podria ajustar mas, aunque no se documenta despliegue en esas tarjetas.
- Despliegue: exclusivamente con `paiton-vllm-plugin` sobre vLLM y ROCm 10. No es compatible con llama.cpp, Ollama, TGI ni vLLM estandar, ni con NVIDIA.
- Rendimiento estimado: ver tabla de benchmarks (251 tok/s con 1 peticion, hasta 905 tok/s con 8).
- Decodificacion especulativa requiere descargar el drafter aparte.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tamano pesos | Licencia | Compatibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-W3A8-Paiton-RDNA4 (este) | 30B | 262K / 1M | 17,9 GB | Apache 2.0 | Solo Paiton / ROCm |
| Muse-Glimmer-1.5-30B-W4A8-Paiton-RDNA4 | 30B | 262K / 1M | no disponible | Apache 2.0 | Solo Paiton / ROCm |
| Muse-Glimmer-1.5-30B (16 bits, base) | 30B | 262K / 1M | no disponible | no disponible en la informacion | estandar (safetensors) |
| Muse-Glimmer-1.5-30B-DFlash2-W4A8-Paiton-RDNA4 (drafter) | no disponible | no aplica | no disponible | no disponible | Solo Paiton |

No se proporcionan comparaciones con modelos de terceros (Llama, Qwen u otros).

## Limitaciones y advertencias

- Formato cerrado: solo puede cargarse con `paiton-vllm-plugin` sobre AMD ROCm; no funciona en NVIDIA ni en herramientas estandar.
- Diferencia medible en MMLU-Pro frente al set de 4 bits del 24 de diciembre (0,85 puntos), aunque esta revision iguala al set de 4 bits mas reciente (1.691 y 1.722 frente a 1.705 y 1.704).
- Sesgos y riesgos de alucinacion: no documentados por el autor; al ser un modelo base de Meta cuantizado, hereda los del original.
- Idiomas soportados: no disponible; no hay evaluacion multilingue publicada.
- Requiere GPU AMD RDNA4 de 32 GB para el contexto por defecto; en tarjetas menores habra que reducir ventana.
- La torre de vision solo se activa con el flag `--vision` y anade 3,8 GB de VRAM.
- El autor no esta afiliado a Meta; los resultados de calidad se midieron en MI355X, no en la R9700 del usuario.
- Licencia Apache 2.0 permite uso comercial sin restricciones adicionales conocidas, pero verificar sha256 con `SHA256SUMS` antes de servir.
- Los benchmarks IFEval, HumanEval+, MBPP+ y BFCL no estan actualizados para esta revision.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/EliovpAI/Muse-Glimmer-1.5-30B-W3A8-Paiton-RDNA4
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Cuantizacion de 4 bits: https://huggingface.co/EliovpAI/Muse-Glimmer-1.5-30B-W4A8-Paiton-RDNA4
- Drafter DFlash2: https://huggingface.co/EliovpAI/Muse-Glimmer-1.5-30B-DFlash2-W4A8-Paiton-RDNA4
- Plugin Paiton: https://github.com/Eliovp-BV/paiton-vllm-plugin
- Guia del modelo: https://github.com/Eliovp-BV/paiton-vllm-plugin/tree/main/models/Muse-Glimmer-1.5-30B
- Nombres de los sets: https://github.com/Eliovp-BV/paiton-vllm-plugin/blob/muse-glimmer-1.5-30b-rocm10-vllm033-20261228-r2/models/Muse-Glimmer-1.5-30B/README.md#the-sets-and-their-names
- Resultados QualityBench: https://github.com/Eliovp-BV/paiton-vllm-plugin/tree/main/models/Muse-Glimmer-1.5-30B#qualitybench
