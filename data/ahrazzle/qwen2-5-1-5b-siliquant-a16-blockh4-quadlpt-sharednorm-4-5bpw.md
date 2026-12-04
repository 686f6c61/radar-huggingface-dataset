# ahrazzle/Qwen2.5-1.5B-Siliquant-A16-BlockH4-QuadLPT-SharedNorm-4.5bpw

## Resumen

Qwen2.5-1.5B-Siliquant-A16-BlockH4-QuadLPT-SharedNorm-4.5bpw es una version cuantizada del modelo Qwen2.5-1.5B de Alibaba Qwen, publicada por el autor ahrazzle (Moissanite Labs / Foundation-0). No se trata de un modelo nuevo entrenado desde cero, sino de un checkpoint cuantizado con una tecnica propietaria denominada SiliQuant, que combina reticulos algebraicos Extended Hamming [16, 11, 4] (denominados A_16) con rotaciones Block-H4 y una topologia de permutaciones compartidas llamada QuadLPT SharedNorm. El objetivo es reducir el peso del modelo manteniendo una fidelidad alta respecto al original en BF16.

El modelo conserva la arquitectura Qwen2 (transformer decoder-only con embeddings atados) y el tokenizador del modelo base. El checkpoint ocupa 1,23 GiB en `model.safetensors`, frente a los aproximadamente 3,1 GB del BF16 original, con un ancho de bits efectivo declarado de 5,2055 bpw. La cuantizacion se aplica a 196 capas lineales (1.310.195.712 pesos), mientras que embeddings, `lm_head`, pesos de RMSNorm y sesgos permanecen en bfloat16.

La relevancia de esta publicacion es metodologica: propone un esquema de cuantizacion con verificacion algebraica (SECDED) que reporta cero errores de sindrome en 81.887.232 bloques A_16, y ofrece metricas de divergencia (KL, top-1 agreement) frente al BF16 de referencia. Es una alternativa orientada a entornos con memoria limitada que quieran ejecutar Qwen2.5-1.5B con `transformers` sin compilacion CUDA personalizada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), pesos lineales cuantizados con reticulo A_16 Extended Hamming [16, 11, 4] + Block-H4 + QuadLPT SharedNorm |
| Parametros totales | 1.051.659.612 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Qwen2.5-1.5B) |
| Tipos de cuantizacion | SiliQuant `siliquant-hf-v1` (`hA16_BlockH4_quad_lpt_sharednorm`), grupo `g=128`, objetivo 4,5 bpw, 5,2055 bpw efectivos |
| Idiomas soportados | en (segun model card; el modelo base Qwen2.5 soporta mas idiomas, pero no se declaran aqui) |
| Licencia | apache-2.0 (heredada de Qwen2.5-1.5B) |
| Formato de pesos | safetensors (`model.safetensors`, 1.319.757.780 B / 1,23 GiB) |

## Arquitectura y entrenamiento

El modelo base Qwen2.5-1.5B es un transformer decoder-only con `tie_word_embeddings=True`, entrenado por Alibaba Qwen. Sobre ese checkpoint, el autor aplica un pipeline de cuantizacion post-entrenamiento (PTQ) sin reentrenamiento adicional documentado. Cada vector de pesos cuantizado se codifica en el reticulo A_16 = 2Z^16 + C_[16,11,4], usando bits sistematicos Extended Hamming [16, 11, 4] (`qham11`, 0,6875 bpw) que reconstruyen las cinco coordenadas de paridad {0, 1, 2, 4, 8}. Los cocientes se empaquetan en `qquot` con `k_bits` adaptativo por capa en {2, 3, 4}, y los desbordamientos se almacenan como tuplas CSR dispersas (`qov_rowptr`, `qov_col`, `qov_val`).

La rotacion Block-H4 se combina con una topologia de permutaciones compartidas (QuadLPT SharedNorm): Q/K/V comparten una permutacion de activaciones, Gate/Up comparten otra, `o_proj` queda sin permutar y `down_proj` usa balanceo LPT. Las escalas de bloque se guardan como patrones de bits IEEE-754 exactos (`scales_fp16_bits`, `colscale_fp32_bits`) para evitar la truncacion de mantisa de BF16. La calibracion se realizo con 6.144 tokens disjuntos de validacion de WikiText-2 (12 x 512). El autor declara verificacion SECDED con 0 errores de sindrome sobre 81.887.232 bloques A_16 y diferencia de roundtrip `max_abs_roundtrip_diff=0.0`. No se documenta RLHF, DPO ni datos de entrenamiento adicionales.

## Capacidades

- Generacion de texto conversacional en ingles, heredada del modelo base Qwen2.5-1.5B.
- Razonamiento basico y respuesta a instrucciones propias de un modelo de 1,5B parametros.
- Generacion de codigo y resolucion de problemas matematicos sencillos (capacidad del base, no reentrenada).
- Soporte de `transformers` `from_pretrained` sin compilacion CUDA/C++ adicional.
- Compatibilidad con el tokenizador y la configuracion del modelo base Qwen2.5.
- Tool calling y function calling: no documentado en la model card (el base Qwen2.5 lo soporta, pero no se verifica aqui).
- Modo thinking, vision o audio: no disponible.
- Capacidades multilingues: la model card solo declara `en`.

## Casos de uso

- Despliegue en equipos con poca VRAM: el checkpoint de 1,23 GiB permite cargar el modelo en GPUs consumer de 4-6 GB, algo inviable con el BF16 de ~3,1 GB, manteniendo la API de `transformers`.
- Prototipado rapido de aplicaciones conversacionales en ingles: al conservar el tokenizador y la configuracion de Qwen2.5, se puede sustituir el modelo base por esta version cuantizada sin cambiar el codigo de inferencia.
- Evaluacion de tecnicas de cuantizacion: el checkpoint incluye metricas de KL, top-1 agreement y PPL frente a BF16, lo que lo hace util como referencia para comparar esquemas de cuantizacion en el rango de 4-5 bpw.
- Generacion de codigo asistida en entornos de desarrollo con recursos limitados: el modelo reporta 3,785 PPL en CPython held-out (frente a 3,739 en BF16), lo que sugiere utilidad para autocompletado y explicacion de codigo en ingles.
- Servicio de bajo coste en CPU o GPU de gama baja: el peso reducido y la ausencia de kernels personalizados simplifican el despliegue en contenedores con presupuesto de memoria ajustado.
- Investigacion en codificacion algebraica de pesos: los metadatos de sindrome SECDED y el empaquetado `qham11`/`qquot`/`qov_*` permiten estudiar la robustez de reticulos Extended Hamming en modelos pequenos.
- Fine-tuning ligero o adaptadores sobre un modelo compacto: el checkpoint sirve como punto de partida para LoRA o QLoRA en tareas en ingles con requisitos de memoria bajos.

## Benchmarks y rendimiento

| Metrica | BF16 de referencia | Esta version | Comentario |
|---|---|---|---|
| CPython held-out PPL | 3,739529 | 3,785311 | KL 0,014898; +0,046 PPL sobre BF16 |
| CPython top-1 agreement | 100,0 % | 94,5939 % | Topologia Shared-RMSNorm, `g=128` |
| WikiText-2 validation PPL | 12,617995 | 12,782489 | KL 0,022953; -1,41 % vs Block-H2; -14,31 % vs global sort |
| WikiText-2 top-1 agreement | 100,0 % | 91,8787 % | Compresion 3,0737x cuantizado / 2,3393x total (1,23 GiB) |

Perfil energetico declarado por el autor (no garantizado, segun la propia model card):

| Objetivo de hardware | Carga | Potencia media | Energia/token | Eficiencia | Estado de medida |
|---|---|---|---|---|---|
| RTX 3080 Laptop GPU (8 GiB) | Barrido de cuantizacion pre -> post | 20,35 W -> 27,50 W | no registrado | no registrado | No registrado (56 -> 67 C, 0 throttles) |
| CPU host (barrido multi-arm) | Envolvente de campana de 3.339,0 s | ~32,56 W media | no aplica | no aplica | Solo RAPL de host; 30,20 Wh (108.724,24 J) |

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint ocupa 1,23 GiB en disco; en memoria, con activaciones y overhead de `transformers`, se puede estimar un consumo en torno a 2-3 GB en precision de computo BF16/FP16.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; el autor reporta pruebas en una RTX 3080 Laptop GPU de 8 GiB.
- Cabe en GPU consumer: si, en tarjetas de 4 GB o superiores (GTX 1650, RTX 3050, RTX 4060, etc.).
- Opciones de despliegue: `transformers` con `from_pretrained` (soporte declarado, sin compilacion CUDA/C++). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ya que el formato es un safetensors con codigo personalizado (`custom_code`) y no GGUF.
- Latencia y throughput: no disponible. La model card no publica metricas de tokens por segundo ni latencia de servicio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / bpw | Licencia | Notas |
|---|---|---|---|---|---|
| Este modelo (SiliQuant A16, 4,5 bpw) | 1,05 B | no disponible | safetensors, 5,2055 bpw efectivos, 1,23 GiB | Apache 2.0 | Requiere `transformers` con `custom_code` |
| Qwen/Qwen2.5-1.5B (BF16) | 1,54 B nominales (1,05 B en safetensors reportados) | no disponible | safetensors BF16, ~3,1 GB | Apache 2.0 | Referencia de fidelidad usada por el autor |
| Qwen2.5-1.5B en GGUF (p. ej. Q4_K_M) | 1,05 B | no disponible | GGUF, ~1 GB | Apache 2.0 | Compatible con llama.cpp, Ollama y LM Studio |
| Modelos de ~1,5B en 4 bits (p. ej. Llama 3.2 1B, Gemma 2 2B) | 1-2 B | no disponible | safetensors/GGUF | licencias variables | Alternativas de tamano similar; no comparadas en la model card |

## Limitaciones y advertencias

- Modelo base de 1,5B parametros: capacidad de razonamiento y conocimiento factual limitada frente a modelos mayores; riesgo de alucinacion inherente.
- La model card solo declara soporte de ingles; el comportamiento en castellano no esta verificado.
- Requiere `custom_code` y la implementacion SiliQuant del autor para cargar los pesos; no es un checkpoint estandar de `transformers` ni un GGUF, lo que limita su uso en herramientas como llama.cpp u Ollama.
- La cuantizacion introduce divergencia medible: 91,88 % de top-1 agreement en WikiText-2 y 94,59 % en CPython, con perdida de PPL de +0,046 en CPython.
- Las metricas de energia no estan garantizadas segun el propio autor (estado termico, temperatura ambiente, curva de ventilador y limites dinamicos de potencia).
- La calibracion se hizo solo con 6.144 tokens de WikiText-2; el comportamiento fuera de ese dominio (codigo, conversacion, otros idiomas) no esta cuantificado mas alla de CPython.
- Licencia Apache 2.0 heredada: permite uso comercial, pero conviene revisar los terminos del modelo base Qwen2.5-1.5B y del codigo SiliQuant en el repositorio de GitHub.
- El checkpoint fue creado en noviembre de 2026 segun los metadatos; verificar la integridad con el SHA-256 declarado (`3dce94e402ce4a23c36a47d0a1187b5f7242ddb5c87a09d27925c048822d97a4`) antes de usarlo en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/ahrazzle/Qwen2.5-1.5B-Siliquant-A16-BlockH4-QuadLPT-SharedNorm-4.5bpw
- Coleccion SiliQuant: https://huggingface.co/collections/ahrazzle/siliquant-stratified-lattice-quantized-llms-6b060e6988afd65942cd7768
- Repositorio GitHub: https://github.com/Moissanite-Labs/siliquant
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B/blob/main/LICENSE
