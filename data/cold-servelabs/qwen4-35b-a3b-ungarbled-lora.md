# Cold-ServeLabs/Qwen4-35B-A3B-Ungarbled-LoRA

## Resumen

Qwen4-35B-A3B-Ungarbled-LoRA es un adaptador LoRA de corrección multilingüe publicado por Cold-Serve Labs, un laboratorio independiente de pesos abiertos, sobre el modelo base Qwen/Qwen4-35B-A3B (familia qwen4exp, licencia Apache-2.0). El adaptador no es un modelo autónomo: es un conjunto de pesos PEFT de 58,1 millones de parámetros (46,35M efectivos en 251 módulos) que debe aplicarse sobre el modelo base para corregir fugas de tokens entre idiomas y alfabetos en alemán, francés y japonés, con generalización zero-shot a polaco y neerlandés.

El problema que resuelve es concreto: el modelo base, fuertemente bilingüe inglés/chino, tiende a insertar caracteres chinos, hangul o palabras en inglés dentro de texto generado en lenguas europeas y japonés. El adaptador elimina esas fugas sin enmascaramiento de tokens en tiempo de ejecución y mantiene congelados al 100% los 256 expertos enrutados del MoE, la tabla PLE de n-gramas de 20,5B, la torre de visión y la cabeza MTP de decodificación especulativa.

Es relevante ahora porque demuestra que un ajuste de solo el 0,08% de los parámetros totales puede reducir drásticamente las fugas cross-script, y porque documenta un hallazgo práctico importante: el preset oficial de Qwen4 con `presence_penalty=1.5` agrava las fugas, por lo que recomienda `presence_penalty=0.0`. El autor advierte de que esta versión v1 queda superada por Ungarbled-v2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer MoE con tabla PLE de n-gramas, torre de visión y cabeza MTP |
| Parametros totales | 58.146.816 en safetensors (adaptador); 46,35M efectivos en 251 módulos; 0,08% del modelo base de 56,8B |
| Parametros activos | No aplica al adaptador; el modelo base es MoE con 256 expertos enrutados |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF en repos derivados: Q2_K_XL, IQ3_XXS, IQ3_S, UD-Q4_K_XL, UD-Q6_K, Q8_0 |
| Idiomas soportados | de, fr, ja, pl, nl, en, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (PEFT) y GGUF (LoRA y derivados) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 32 y solo pesos, aplicado sobre 251 módulos: 250 proyecciones del cuerpo no experto más la cabeza `lm_head`. No toca los 256 expertos enrutados del MoE del modelo base, ni la tabla PLE de n-gramas de 20,5B parámetros, ni la torre de visión, ni la cabeza MTP de borrador para decodificación especulativa, todos ellos congelados al 100%. El objetivo es corregir la distribución de salida en la cabeza del modelo para reducir la probabilidad de tokens de otros alfabetos o lenguas.

La model card no detalla el volumen de datos de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. Sí documenta una ablación causal sobre pesos idénticos que muestra que `presence_penalty=1.5` (preset oficial de Qwen4) dispara las fugas: en alemán pasa de 25,0% a 70,0% de cualquier fuga y de 1,01 a 2,89 palabras por 1000; en japonés la densidad de fuga se multiplica por 13,8. La innovación técnica destacable es la corrección en la cabeza de salida sin enmascaramiento en tiempo de ejecución y la generalización zero-shot a polaco y neerlandés, idiomas no vistos durante el ajuste.

## Capacidades

- Corrección de fugas cross-script (chino, hangul, cirílico) en texto generado en alemán, francés y japonés.
- Corrección de fugas same-script (palabras en inglés u otras lenguas dentro de texto nativo).
- Generalización zero-shot a polaco y neerlandés sin entrenamiento específico.
- Compatible con los modos Think-OFF y Thinking-HIGH del modelo base.
- Hereda las capacidades del modelo base Qwen4-35B-A3B: generación de texto, razonamiento, código, matemáticas y visión a través de la torre congelada.
- Soporte de decodificación especulativa mediante la cabeza MTP congelada del modelo base.
- Compatibilidad con tool calling y flujos de agente en la medida en que lo permita el modelo base (no detallado en la model card).
- Capacidades multilingües en de, fr, ja, pl, nl, en y zh.

## Casos de uso

- Generación de contenido editorial en alemán: el adaptador reduce las fugas de caracteres chinos y palabras inglesas en artículos largos, adecuado para redacciones que producen texto nativo con revisión humana mínima.
- Atención al cliente en francés: con `presence_penalty=0.0` y el adaptador aplicado, las respuestas multi-turno mantienen coherencia lingüística sin caracteres de otros alfabetos, lo que evita errores visibles al usuario final.
- Localización de documentación técnica al japonés: la corrección de kanji y hangul parásitos es crítica en manuales y contratos, donde un carácter extraño invalida la revisión.
- Procesamiento de texto en polaco y neerlandés sin ajuste específico: útil para pipelines multilingües que necesitan cubrir idiomas no incluidos en el entrenamiento del adaptador.
- Despliegue en GPU de consumo: los GGUF derivados GSQ-RCO (Q2_K_XL, IQ3_XXS, IQ3_S) permiten ejecutar el modelo base con el adaptador en 16–24 GB de VRAM, adecuado para prototipos en estaciones de trabajo.
- Investigación sobre mitigación de fugas lingüísticas: el adaptador y su ablación de `presence_penalty` sirven como referencia reproducible para estudiar sesgos de idioma en modelos bilingües.
- Integración en pipelines de generación con decodificación especulativa: la cabeza MTP congelada permite acelerar la inferencia sin sacrificar la corrección lingüística del adaptador.

## Benchmarks y rendimiento

Resultados verificados con `presence_penalty=0.0` y sin enmascaramiento en tiempo de ejecución. M1 = fuga cross-script; Any = M1 o fuga same-script; w/1k = palabras por 1000.

| Idioma y suite | Split | Base (OFF Any) | LoRA (OFF M1 / Any / w/1k) | LoRA (HIGH M1 / Any / w/1k) |
|---|---|---:|---:|---:|
| Alemán (n=20) | Entrenado | 90,0% | 5,0% / 25,0% / 1,01 | 0,0% / 55,0% / 1,85 |
| Francés (n=20) | Entrenado | 30,0% | 0,0% / 10,0% / 0,25 | 0,0% / 20,0% / 0,64 |
| Japonés (n=20) | Entrenado | 85,0% | 5,0% / 30,0% / 0,56 | 5,6% / 22,2% / 1,52 |
| Polaco (n=35) | Zero-shot | 74,3% | 0,0% / 17,1% / 0,83 | 8,8% / 47,1% / 2,17 |
| Neerlandés (n=25) | Zero-shot | no disponible | 0,0% / 28,0% / 3,21 | 8,3% / 33,3% / 3,66 |

Ablación de `presence_penalty` (Stress20, Think-OFF, n=20 por idioma):

| Idioma | pp=0.0 (Any / w/1k) | pp=1.5 (Any / w/1k) | Impacto |
|---|---:|---:|---|
| Alemán | 25,0% / 1,01 | 70,0% / 2,89 | +45 pp, 2,85x densidad |
| Japonés | 30,0% / 0,56 | 35,0% / 7,77 | 13,8x densidad |
| Francés | 10,0% / 0,25 | 5,0% / 0,12 | Plano o ligeramente menor |

La model card menciona además resultados en `Stratified30` (n=30 por idioma, Think-OFF) para M1 cross-script, pero el texto proporcionado está truncado y no incluye las cifras completas. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 16–24 GB con los GGUF GSQ-RCO (Q2_K_XL, IQ3_XXS, IQ3_S); 24–48 GB con los GGUF estándar (UD-Q4_K_XL, UD-Q6_K, Q8_0).
- El adaptador LoRA en safetensors ocupa 0,3 GB y se suma a los requisitos del modelo base Qwen4-35B-A3B.
- GPU recomendadas: A100 o H100 para el modelo base en precisión completa; RTX 4090 (24 GB) para las cuantizaciones GSQ-RCO y UD-Q4_K_XL.
- Cabe en GPU de consumo: sí, con las cuantizaciones GSQ-RCO en tarjetas de 16–24 GB.
- Opciones de despliegue: llama.cpp y Ollama para los GGUF; vLLM y TGI para el adaptador PEFT sobre el modelo base en GPUs de datacenter.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Fugas multilingües | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Ungarbled-LoRA (v1) | 58,1M adaptador sobre 56,8B | no disponible | 25,0% Any en DE, 30,0% en JA (OFF) | Apache-2.0 | Hugging Face |
| Ungarbled-v2 (sucesor) | Adaptador sobre el mismo base | no disponible | 9,1% verificado / 15,2% sin filtrar en 4 idiomas | Apache-2.0 | Hugging Face |
| Qwen4-35B-A3B (base) | 56,8B totales, MoE | no disponible | 90,0% Any en DE, 85,0% en JA | Apache-2.0 | Hugging Face |

No se dispone de datos de otros adaptadores comparables de corrección multilingüe para esta familia en la información proporcionada.

## Limitaciones y advertencias

- Versión superada: el autor recomienda migrar a Ungarbled-v2, que reduce las fugas de 64,0% a 9,1% verificado y elimina las fugas cross-script de chino y coreano (0,0%).
- Requiere `presence_penalty=0.0`: el preset oficial de Qwen4 con 1,5 agrava las fugas en alemán y japonés de forma severa.
- El adaptador no es un modelo autónomo: necesita el modelo base Qwen4-35B-A3B para funcionar.
- Solo corrige de, fr, ja, pl y nl; no se documenta su comportamiento en otras lenguas.
- Riesgo de alucinación inherente al modelo base, no mitigado por el adaptador.
- Sesgos del modelo base (bilingüe EN/ZH) pueden persistir en matices culturales y de contenido.
- En modo Thinking-HIGH las fugas aumentan respecto a Think-OFF en todos los idiomas evaluados.
- El autor no documenta el dataset de entrenamiento, lo que limita la auditabilidad del ajuste.
- Licencia Apache-2.0 permite uso comercial, pero conviene verificar la licencia del modelo base y de los GGUF derivados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Cold-ServeLabs/Qwen4-35B-A3B-Ungarbled-LoRA
- Sucesor v2 (LoRA): https://huggingface.co/Cold-ServeLabs/Qwen4-35B-A3B-Ungarbled-v2-JP-DE-FR-PL-LoRA
- Sucesor v2 (GGUF GSQ-RCO): https://huggingface.co/Cold-ServeLabs/Qwen4-35B-A3B-Ungarbled-v2-JP-DE-FR-PL-GSQ-RCO-GGUF
- Sucesor v2 (GGUF estándar): https://huggingface.co/Cold-ServeLabs/Qwen4-35B-A3B-Ungarbled-v2-JP-DE-FR-PL-GGUF
- GGUF GSQ-RCO v1: https://huggingface.co/Cold-ServeLabs/Qwen4-35B-A3B-Ungarbled-v1-JP-DE-FR-PL-GSQ-RCO-GGUF
- GGUF estándar v1: https://huggingface.co/Cold-ServeLabs/Qwen4-35B-A3B-Ungarbled-v1-JP-DE-FR-PL-GGUF
- LoRA de corrección de alemán combinado: https://huggingface.co/Max77788990/Qwen4-35B-A3B-German-Fix-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Investigación del laboratorio: https://coldservelabs.com/research
- Sitio del laboratorio: https://coldservelabs.com
- GitHub: https://github.com/Cold-Serve-Labs
- X: https://x.com/Coldservelabs
- Ko-fi: https://ko-fi.com/coldservelabs
