# Cold-ServeLabs/Qwen4-35B-A3B-Ungarbled-v1-GSQ-RCO-GGUF

## Resumen

Qwen4-35B-A3B-Ungarbled-v1-GSQ-RCO-GGUF es una distribución de pesos GGUF de baja VRAM del modelo Qwen4-35B-A3B, publicada por Cold-Serve Labs, un laboratorio independiente de IA de pesos abiertos. El modelo base es `Qwen/Qwen4-35B-A3B` (etiquetado internamente como `qwen4exp`, licencia Apache-2.0), una arquitectura MoE con aproximadamente 20.480 millones de parámetros reales según safetensors. Esta variante concreta aplica un ajuste fino de solo pesos ("Ungarbled") destinado a corregir fugas de tokens entre idiomas en alemán, francés y japonés, con mejoras zero-shot en polaco y neerlandés.

La distribución se construye mediante fusión de flujo (stream-fuse) sobre los GGUFs GSQ-RCO de ISTA-DASLab, conservando bit a bit (SHA-256) los 690 tensores no modificados, incluidos los 256 expertos enrutados por capa, el `token_embd` en BF16 residente en CPU y la cabeza de decodificación especulativa MTP `blk.40`. Se ofrecen tres cuantizaciones no uniformes (`Q2_K_XL`, `IQ3_XXS`, `IQ3_S`) pensadas para entornos de VRAM reducida (15,7–17,6 GiB estimados), con decodificación especulativa MTP integrada.

La relevancia actual radica en que resuelve un problema práctico de contaminación lingüística en modelos multilingües sin enmascaramiento de tokens en tiempo de ejecución, y lo hace sobre cuantizaciones agresivas que caben en GPU de consumo. El autor advierte que esta versión v1 está superada por Ungarbled-v2, que combina este ajuste con una LoRA de corrección del alemán y reduce las fugas a 9,1 % en modo Thinking-HIGH y 15,2 % en Thinking-OFF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con cabeza MTP de decodificación especulativa y tabla PLE de n-gramas |
| Parametros totales | 20.480.458.752 (dato real de safetensors); el nombre comercial indica 35B-A3B |
| Parametros activos | 3B (según el identificador A3B del modelo base; no detallado en la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GSQ-RCO-Q2_K_XL, GSQ-RCO-IQ3_XXS (recomendada), GSQ-RCO-IQ3_S; tabla PLE n-gramas en Q8_0 (20,27 GiB) o BF16 (38,15 GiB) |
| Idiomas soportados | de, fr, ja, pl, nl, en, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (multishard, 2 archivos por cuantización); proyector de visión `mmproj` en BF16 |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con mezcla de expertos (MoE): el repositorio conserva 256 expertos enrutados por capa en formato GSQ-RCO, un `token_embd` en BF16 de 1,02 GiB residente en CPU y una capa MTP `blk.40` de 0,49 GiB para decodificación especulativa. Incorpora además una tabla PLE (n-gram) compartida de 20,5B parámetros servida por mmap en CPU, sin consumo de VRAM. Los pesos del modelo base están bajo Apache-2.0 y provienen de la línea experimental `qwen4exp`.

El ajuste "Ungarbled v1" es un fine-tuning de solo pesos que modifica 221 tensores GGUF (251 módulos PEFT): 250 proyecciones no expertas del cuerpo fusionadas en F16 y el `output.weight` (`lm_head`) fusionado en F32 para preservar la actualización quirúrgica del cabezal de salida (`rel_delta = 7,2e-4`, `rho = 1.000000`) sin pérdida de redondeo. No se especifican en la información disponible el volumen de tokens de entrenamiento, la composición del dataset ni si se empleó RLHF o DPO. La innovación destacable es la fusión selectiva que mantiene intactos los expertos enrutados y la cabeza MTP, junto con la recomendación de usar `presence_penalty=0.0` (el preset oficial de Qwen4 con 1,5 multiplica por 2,85 la densidad de fugas en alemán y por 13,8 en japonés).

## Capacidades

- Generación de texto multilingüe en alemán, francés, japonés, polaco, neerlandés, inglés y chino.
- Corrección de fugas de tokens entre scripts (chino/hangul) y dentro del mismo script (inglés/extranjero) en de, fr y ja, con ganancias zero-shot en pl y nl.
- Decodificación especulativa MTP integrada en las cuantizaciones, orientada a acelerar la generación.
- Soporte de visión opcional mediante el proyector `mmproj-Qwen4-35B-A3B-BF16.gguf` (0,84 GiB).
- Modos de razonamiento Thinking-HIGH y Thinking-OFF (mencionados en las métricas de fuga del autor).
- Ejecución sin enmascaramiento de tokens en tiempo de ejecución.
- Compatibilidad con `llama.cpp` (versión b12973 o superior).
- Tool calling y capacidades de agente: no disponible en la información proporcionada.

## Casos de uso

- Generación de contenido en alemán para atención al cliente: el ajuste corrige las fugas de tokens ingleses y CJK que el modelo base produce en este idioma, lo que permite desplegar respuestas limpias en producción con `presence_penalty=0.0`.
- Localización al francés y al japonés: las métricas del autor muestran reducción de densidad de fuga en japonés (de 0,56 a valores controlados al fijar `presence_penalty=0.0`), adecuado para pipelines de traducción y redacción.
- Despliegue en GPU de consumo: con `IQ3_XXS` (17,70 GiB de shard 1, ~16,7 GiB de VRAM estimada con `token_embd` en CPU) cabe en tarjetas de 24 GB, lo que permite servir el modelo en estaciones de trabajo sin clúster.
- Inferencia de baja latencia con MTP: la cabeza de decodificación especulativa integrada acelera la generación en `llama.cpp`, útil para asistentes interactivos.
- Procesamiento multilingüe en neerlandés y polaco sin entrenamiento específico: las ganancias zero-shot permiten cubrir estos idiomas en aplicaciones de soporte regional sin ajuste adicional.
- Análisis de documentos con imágenes: el proyector de visión BF16 opcional habilita tareas de descripción y extracción de información de capturas y páginas escaneadas.
- Investigación en cuantización mixta: la preservación SHA-256 de los expertos enrutados y la fusión selectiva del `lm_head` sirven como referencia reproducible para estudiar el impacto de cuantizaciones agresivas.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Recuperación base GSQ-RCO (Q2_K_XL) | 97,7 % |
| Recuperación base GSQ-RCO (IQ3_XXS) | 99,6 % |
| Recuperación base GSQ-RCO (IQ3_S) | 99,1 % |
| `rho` mínimo / medio del cuerpo | 0,9860 / 0,9976 |
| `rho` del `lm_head` | 1,0000 |
| Tensores intactos verificados | 690/690 (SHA-256 bit-idénticos) |
| Fuga en alemán, Think-OFF, `presence_penalty` 0,0 → 1,5 | 25 % → 70 % (2,85×) |
| Densidad de fuga en japonés, `presence_penalty` 0,0 → 1,5 | 0,56 → 7,77 palabras/1k (13,8×) |
| Ungarbled-v2, Thinking-HIGH, 4 idiomas | 9,1 % limpio / 0,0 % cross-script CJK/Hangul |
| Ungarbled-v2, Thinking-OFF | 15,2 % limpio / 0/125 cross-script |
| GSM8K (v2) | 94,0 % (empate exacto) |

No se han publicado resultados de MMLU, HumanEval ni IFEval para esta variante v1 en la información disponible; los datos de v2 se incluyen solo como referencia de la sucesora.

## Requisitos de hardware

- VRAM estimada (con `token_embd` en CPU): ~15,7 GiB para `Q2_K_XL`, ~16,7 GiB para `IQ3_XXS` y ~17,6 GiB para `IQ3_S`.
- La tabla PLE de n-gramas (20,27 GiB en Q8_0) se sirve por mmap en CPU y no consume VRAM; existe alternativa BF16 de 38,15 GiB.
- GPU recomendadas: tarjetas con 24 GB o más (RTX 3090, RTX 4090, A10G, L4, A100). Cabe en GPU de consumo de 24 GB con las cuantizaciones IQ3.
- Despliegue: `llama.cpp` versión b12973 o superior; el autor menciona LM Studio, Ollama y clientes compatibles con OpenAI para fijar `presence_penalty`.
- Proyector de visión opcional: 0,84 GiB adicionales en BF16.
- Latencia y throughput: no disponible; la decodificación especulativa MTP integrada está orientada a mejorar el throughput, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Ungarbled-v1-GSQ-RCO (este) | 20,48B reales (35B-A3B nominal) | no disponible | Q2_K_XL, IQ3_XXS, IQ3_S | Apache-2.0 | Corrección de fugas de, fr, ja; MTP integrado |
| Qwen4-35B-A3B-Ungarbled-v2-GSQ-RCO | 20,48B reales | no disponible | Q2_K_XL, IQ3_XXS, IQ3_S + MTP | Apache-2.0 | Sucesora recomendada; fugas 9,1 % / 15,2 % |
| ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF | 20,48B reales | no disponible | GSQ-RCO | Apache-2.0 | Base upstream sin corrección de fugas |
| Cold-ServeLabs/Qwen4-35B-A3B-Ungarbled-GGUF | 20,48B reales | no disponible | UD-Q4_K_XL, UD-Q6_K, Q8_0 | Apache-2.0 | Misma corrección en cuantizaciones estándar (24–48 GB VRAM) |

## Limitaciones y advertencias

- Versión superada: el autor recomienda migrar a Ungarbled-v2, que reduce las fugas a 9,1 % (Thinking-HIGH) y 15,2 % (Thinking-OFF) con cero regresión en HumanEval, GSM8K e IFEval.
- Riesgo de fuga si no se fija `presence_penalty=0.0`: el preset oficial de Qwen4 (1,5) multiplica por 2,85 la fuga en alemán y por 13,8 la densidad en japonés.
- Riesgo de alucinación inherente al modelo base; no se documentan evaluaciones de veracidad en la información disponible.
- Sesgos: no se documentan análisis de sesgo en la información proporcionada.
- Cobertura idiomática limitada a de, fr, ja, pl, nl, en y zh; otros idiomas no están evaluados.
- Longitud de contexto no especificada, lo que impide planificar cargas de contexto largo.
- Las cuantizaciones IQ3 y Q2 implican pérdida de precisión (recuperación 97,7–99,6 % frente al base), aceptable para texto pero no para tareas de alta fidelidad numérica.
- La tabla PLE de n-gramas requiere 20,27 GiB adicionales en disco y mmap en CPU; sin ella el modelo no funciona correctamente.
- Requiere `llama.cpp` b12973 o superior; versiones anteriores pueden no soportar la fusión GSQ-RCO ni la cabeza MTP.
- Licencia Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen4 y de los pesos upstream de ISTA-DASLab.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/Cold-ServeLabs/Qwen4-35B-A3B-Ungarbled-v1-GSQ-RCO-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Upstream GSQ-RCO: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Sucesora v2 (GGUF): https://huggingface.co/Cold-ServeLabs/Qwen4-35B-A3B-Ungarbled-v2-GSQ-RCO-GGUF
- Sucesora v2 (LoRA): https://huggingface.co/Cold-ServeLabs/Qwen4-35B-A3B-Ungarbled-v2-LoRA
- Variante GGUF estándar: https://huggingface.co/Cold-ServeLabs/Qwen4-35B-A3B-Ungarbled-GGUF
- Variante LoRA v1: https://huggingface.co/Cold-ServeLabs/Qwen4-35B-A3B-Ungarbled-LoRA
- LoRA de corrección del alemán: https://huggingface.co/Max77788990/Qwen4-35B-A3B-German-Fix-LoRA
- Investigación: https://coldservelabs.com/research
- Sitio web: https://coldservelabs.com
- GitHub: https://github.com/Cold-Serve-Labs
- X: https://x.com/Coldservelabs
- Ko-fi: https://ko-fi.com/coldservelabs
- Paper citado: arXiv:2604.18556
- Paper citado: arXiv:2605.00649
