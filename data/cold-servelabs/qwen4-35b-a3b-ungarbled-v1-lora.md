# Cold-ServeLabs/Qwen4-35B-A3B-Ungarbled-v1-LoRA

## Resumen

Qwen4-35B-A3B-Ungarbled-v1-LoRA es un adaptador LoRA de corrección multilingüe desarrollado por Cold-Serve Labs, un laboratorio independiente de pesos abiertos, sobre el modelo base Qwen/Qwen4-35B-A3B (familia qwen4exp, licencia Apache-2.0). El adaptador resuelve un problema concreto y bien documentado del modelo base: la filtración de tokens en escrituras cruzadas (caracteres chinos o hangul en textos alemanes, franceses o japoneses) y de palabras extranjeras dentro de la misma escritura en la generación multilingüe.

Técnicamente es un LoRA de solo pesos con rango r=32 que cubre 251 módulos (250 proyecciones del cuerpo no experto más la lm_head), con 46,35 millones de parámetros entrenables, lo que representa un 0,08% de los 56,8B totales del modelo base. Mantiene congelados al 100% los 256 expertos enrutados del MoE, la tabla de n-gramas PLE de 20,5B, la torre de visión y la cabeza de borrador MTP. El repositorio declara 58.146.816 parámetros en safetensors y un tamaño de 0,3 GB.

Su relevancia actual radica en que corrige las filtraciones sin enmascaramiento de tokens en tiempo de ejecución, y generaliza de forma zero-shot a polaco y neerlandés, idiomas no vistos durante el entrenamiento. El autor advierte además de un hallazgo crítico: el preset oficial de Qwen4 con `presence_penalty=1.5` dispara las filtraciones, por lo que recomienda `presence_penalty=0.0`. Existe una versión v2 que reduce las filtraciones del 64,0% al 9,1% verificado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer MoE con tabla PLE de n-gramas y torre de visión |
| Parámetros totales | 58.146.816 (adaptador); 56,8B en el modelo base |
| Parámetros activos | No disponible para el adaptador; el modelo base es A3B (MoE con expertos enrutados) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | GGUF en Q2_K_XL, IQ3_XXS, IQ3_S, UD-Q4_K_XL, UD-Q6_K, Q8_0 (en repos derivados) |
| Idiomas soportados | de, fr, ja, pl, nl, en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT), GGUF (repos derivados) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen4-35B-A3B, un modelo MoE de la familia qwen4exp que incorpora 256 expertos enrutados, una tabla de n-gramas PLE de 20,5B parámetros, torre de visión y una cabeza de borrador MTP para decodificación especulativa. El LoRA tiene rango r=32 y actúa sobre 250 proyecciones del cuerpo no experto más la lm_head, dejando intactos todos los componentes anteriores. Esto implica que el adaptador no altera el conocimiento del modelo base ni sus capacidades de visión o razonamiento, sino únicamente la distribución de probabilidad en la capa de salida para penalizar tokens de escrituras ajenas.

El entrenamiento se centró en alemán, francés y japonés, con generalización zero-shot a polaco y neerlandés. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. La innovación destacable es la corrección sin enmascaramiento de logits en tiempo de ejecución: el adaptador modifica los pesos en lugar de filtrar tokens durante la inferencia, lo que preserva la latencia y evita artefactos de post-procesado.

## Capacidades

- Generación de texto multilingüe corregida en alemán, francés y japonés, con generalización a polaco y neerlandés.
- Reducción de filtraciones de escritura cruzada (chino, hangul, cirílico) y de palabras extranjeras dentro de la misma escritura.
- Hereda del modelo base las capacidades de razonamiento, código, matemáticas y visión, aunque el adaptador no las modifica.
- Soporte de modo thinking (etiquetas think) heredado del base, con evaluación separada en modos OFF y HIGH.
- No se documenta soporte específico de tool calling o function calling en la información disponible.
- No se documenta soporte de agentes o razonamiento multi-paso en la información disponible.
- Compatible con despliegue GGUF mediante repos derivados con cuantizaciones de 2 a 8 bits.

## Casos de uso

- Generación de contenido editorial en alemán: el adaptador reduce las filtraciones de tokens chinos del 90,0% al 5,0% en M1 con `presence_penalty=0.0`, lo que lo hace adecuado para redacción de artículos y documentación en alemán sin caracteres espurios.
- Localización de productos al francés: con filtraciones M1 del 0,0% y Any del 10,0% en modo OFF, sirve para traducir y adaptar interfaces, manuales y textos de marketing donde la limpieza de escritura es crítica.
- Redacción en japonés para atención al cliente: la reducción de filtraciones del 85,0% al 30,0% (Any) y del 5,0% (M1) permite generar respuestas multi-turno en japonés con menor riesgo de kanji o hangul ajenos.
- Procesamiento de textos en polaco sin entrenamiento previo: la generalización zero-shot reduce las filtraciones del 74,3% al 17,1% (Any), útil para pipelines de contenido en polaco que no disponen de un adaptador específico.
- Despliegue en hardware de consumo: los GGUF GSQ-RCO en Q2_K_XL, IQ3_XXS e IQ3_S caben en 16-24 GB de VRAM, lo que permite ejecutar el modelo corregido en una RTX 4090 o similar.
- Investigación sobre filtración multilingüe: el adaptador y su ablación causal sobre `presence_penalty` sirven como referencia reproducible para estudiar cómo los presets de muestreo afectan a la pureza de escritura en modelos bilingües EN/ZH.
- Generación de documentación técnica en neerlandés: pese a no estar entrenado en ese idioma, la generalización zero-shot mantiene las filtraciones M1 en 0,0%, adecuado para borradores y resúmenes.

## Benchmarks y rendimiento

Resultados verificados con `presence_penalty=0.0` y sin enmascaramiento en tiempo de ejecución. M1 = filtración de escritura cruzada; M2 = filtración de palabra extranjera en la misma escritura; Any = M1 o M2.

| Idioma y suite | Split | Base (OFF, Any) | LoRA (OFF, M1 / Any / palabras por 1k) | LoRA (HIGH, M1 / Any / palabras por 1k) | Hangul (OFF) |
|---|---|---:|---:|---:|---:|
| Alemán (de, n=20) | Entrenado | 90,0% | 5,0% / 25,0% / 1,01 | 0,0% / 55,0% / 1,85 | 0,0% |
| Francés (fr, n=20) | Entrenado | 30,0% | 0,0% / 10,0% / 0,25 | 0,0% / 20,0% / 0,64 | 0,0% |
| Japonés (ja, n=20) | Entrenado | 85,0% | 5,0% / 30,0% / 0,56 | 5,6% / 22,2% / 1,52 | 0,0% |
| Polaco (pl, n=35) | Zero-shot | 74,3% | 0,0% / 17,1% / 0,83 | 8,8% / 47,1% / 2,17 | 0,0% |
| Neerlandés (nl, n=25) | Zero-shot | No disponible | 0,0% / 28,0% / 3,21 | 8,3% / 33,3% / 3,66 | 0,0% |

Ablación causal de `presence_penalty` sobre los mismos pesos (Stress20, Think-OFF, n=20 por idioma):

| Idioma | pp=0.0 (Any / palabras por 1k) | pp=1.5 (Any / palabras por 1k) | Impacto de pp=1.5 |
|---|---:|---:|---|
| Alemán | 25,0% / 1,01 | 70,0% / 2,89 | +45 pp (2,85× densidad) |
| Japonés | 30,0% / 0,56 | 35,0% / 7,77 | 13,8× densidad |
| Francés | 10,0% / 0,25 | 5,0% / 0,12 | Plano o ligeramente inferior |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 16-24 GB con GGUF GSQ-RCO (Q2_K_XL, IQ3_XXS, IQ3_S, con MTP integrado); 24-48 GB con GGUF estándar (UD-Q4_K_XL, UD-Q6_K, Q8_0).
- El adaptador LoRA en safetensors ocupa 0,3 GB y requiere cargar el modelo base Qwen4-35B-A3B completo, con su tabla PLE de 20,5B y sus 256 expertos.
- GPU recomendadas: RTX 4090 (24 GB) para las cuantizaciones GSQ-RCO; A100 o H100 para el modelo base en precisión completa o cuantizaciones altas.
- Cabe en GPU de consumo con las cuantizaciones GSQ-RCO de 2-3 bits; las cuantizaciones UD-Q4_K_XL y superiores requieren 24-48 GB.
- Opciones de despliegue: llama.cpp y Ollama para los GGUF; vLLM o TGI para el adaptador PEFT sobre el base en safetensors.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Ungarbled-v1-LoRA | 58,1M (adaptador) sobre 56,8B | No disponible | Corrección multilingüe DE/FR/JA/PL/NL | apache-2.0 | Hugging Face |
| Qwen4-35B-A3B-Ungarbled-v2-LoRA | No disponible | No disponible | Corrección multilingüe con German-Fix-LoRA, filtraciones del 9,1% verificado | apache-2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B (base) | 56,8B | No disponible | Modelo MoE generalista con visión y MTP | apache-2.0 | Hugging Face |
| Max77788990/Qwen4-35B-A3B-German-Fix-LoRA | No disponible | No disponible | Corrección específica de alemán | No disponible | Hugging Face |

La v2 combina el presente adaptador con el German-Fix-LoRA y reduce las filtraciones del 64,0% al 9,1% verificado (15,2% sin filtrar) con 0,0% de filtraciones de escritura cruzada china/coreana, por lo que es la opción recomendada por el autor para nuevos usuarios.

## Limitaciones y advertencias

- El autor marca este repositorio como superado por la v2; los usuarios nuevos deberían migrar a Ungarbled-v2-LoRA o a sus GGUF derivados.
- El preset oficial de Qwen4 con `presence_penalty=1.5` dispara las filtraciones (hasta +45 pp en alemán y 13,8× en densidad en japonés); es obligatorio usar `presence_penalty=0.0`.
- En modo thinking HIGH las filtraciones aumentan respecto a OFF en todos los idiomas evaluados (por ejemplo, alemán pasa de 25,0% a 55,0% en Any).
- El adaptador no corrige el conocimiento ni las capacidades del modelo base; solo la distribución de tokens en la salida.
- La generalización a polaco y neerlandés es zero-shot y no está garantizada en todos los registros; el neerlandés muestra una densidad de 3,21 palabras por 1k en OFF.
- No se documentan sesgos específicos del adaptador; hereda los del modelo base Qwen4-35B-A3B.
- Riesgo de alucinación heredado del modelo base, no evaluado en la información disponible.
- La licencia apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y de los repos GGUF derivados.
- El repositorio tiene 131 descargas y 0 likes, lo que indica una validación comunitaria aún limitada.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/Cold-ServeLabs/Qwen4-35B-A3B-Ungarbled-v1-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Ungarbled-v2-LoRA: https://huggingface.co/Cold-ServeLabs/Qwen4-35B-A3B-Ungarbled-v2-JP-DE-FR-PL-LoRA
- Ungarbled-v2-GSQ-RCO-GGUF: https://huggingface.co/Cold-ServeLabs/Qwen4-35B-A3B-Ungarbled-v2-JP-DE-FR-PL-GSQ-RCO-GGUF
- Ungarbled-v2-GGUF: https://huggingface.co/Cold-ServeLabs/Qwen4-35B-A3B-Ungarbled-v2-JP-DE-FR-PL-GGUF
- GGUF GSQ-RCO v1: https://huggingface.co/Cold-ServeLabs/Qwen4-35B-A3B-Ungarbled-v1-JP-DE-FR-PL-GSQ-RCO-GGUF
- GGUF estándar v1: https://huggingface.co/Cold-ServeLabs/Qwen4-35B-A3B-Ungarbled-v1-JP-DE-FR-PL-GGUF
- German-Fix-LoRA: https://huggingface.co/Max77788990/Qwen4-35B-A3B-German-Fix-LoRA
- Investigación de Cold-Serve Labs: https://coldservelabs.com/research
- Sitio web: https://coldservelabs.com
- GitHub: https://github.com/Cold-Serve-Labs
- X: https://x.com/Coldservelabs
- Ko-fi: https://ko-fi.com/coldservelabs
