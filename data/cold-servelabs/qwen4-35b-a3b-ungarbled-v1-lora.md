# Cold-ServeLabs/Qwen4-35B-A3B-Ungarbled-v1-LoRA

## Resumen

Qwen4-35B-A3B-Ungarbled-v1-LoRA es un adaptador LoRA de corrección multilingüe desarrollado por Cold-Serve Labs, un laboratorio independiente de pesos abiertos, sobre el modelo base Qwen/Qwen4-35B-A3B de Alibaba. El adaptador resuelve un problema concreto y bien documentado: las fugas de tokens entre idiomas y entre sistemas de escritura (caracteres chinos, hangul coreano) que el modelo base produce al generar texto en alemán, francés y japonés. Estas fugas degradan la calidad del texto en producción y son especialmente visibles en prosa europea y japonesa.

El adaptador tiene 46,35 millones de parámetros entrenables (r=32, 251 módulos: 250 proyecciones del cuerpo no experto más `lm_head`), lo que representa un 0,08% de los 56,8B de parámetros totales del modelo base. Todos los componentes del modelo base (256 expertos enrutados del MoE, tabla PLE de n-gramas de 20,5B, torre de visión y cabeza de borrador MTP) permanecen congelados al 100%. El adaptador generaliza de forma zero-shot a polaco y neerlandés, idiomas no vistos durante el entrenamiento.

La relevancia actual del modelo radica en que ofrece una corrección de calidad lingüística sin enmascaramiento de tokens en tiempo de ejecución, algo poco habitual en adaptadores de este tipo. Además, el autor documenta una advertencia crítica sobre sampling: con `presence_penalty=1.5` (el valor recomendado oficialmente por Qwen4) las fugas se disparan hasta un 70% en alemán, por lo que recomienda `presence_penalty=0.0`. Existe una versión posterior (Ungarbled-v2) que el autor marca como sucesora recomendada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer MoE con tabla PLE de n-gramas y torre de visión |
| Parametros totales | 58.146.816 (adaptador LoRA); modelo base: 56,8B |
| Parametros activos | No disponible para el adaptador; el modelo base es MoE con 256 expertos enrutados (activos no especificados) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF (variantes standalone en repositorios asociados: Q2_K_XL, IQ3_XXS, IQ3_S, UD-Q4_K_XL, UD-Q6_K, Q8_0); adaptador en safetensors y GGUF LoRA |
| Idiomas soportados | de, fr, ja, pl, nl, en, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (PEFT), GGUF LoRA, GGUF standalone |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen4-35B-A3B, un modelo MoE con 256 expertos enrutados, una tabla PLE (probabilistic lookup embedding) de n-gramas de 20,5B de parámetros, torre de visión y cabeza de borrador MTP para decodificación especulativa. El LoRA utiliza rango r=32 y se aplica a 251 módulos: 250 proyecciones del cuerpo no experto más la capa `lm_head`. No se modifican los expertos enrutados, la tabla PLE, la torre de visión ni la cabeza MTP, que permanecen congelados.

El entrenamiento se centra en corregir dos tipos de fuga: M1 (fuga entre sistemas de escritura, como caracteres chinos o hangul en texto alemán o francés) y M2 (fuga de palabras extranjeras dentro del mismo sistema de escritura, como palabras inglesas en texto alemán). El adaptador se entrena en alemán, francés y japonés, y generaliza zero-shot a polaco y neerlandés. La evaluación se realizó sin máscaras de logits ni post-filtros en tiempo de ejecución. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Generación de texto multilingüe en alemán, francés, japonés, polaco, neerlandés, inglés y chino.
- Corrección de fugas entre idiomas y entre sistemas de escritura en la salida, sin enmascaramiento de tokens en tiempo de ejecución.
- Generalización zero-shot a idiomas no vistos durante el entrenamiento (polaco y neerlandés).
- Hereda las capacidades del modelo base Qwen4-35B-A3B: razonamiento, código, matemáticas y visión (torre de visión congelada).
- Soporte de modo thinking (etiquetas think) con niveles HIGH y OFF, evaluado en ambos modos.
- Compatible con decodificación especulativa mediante la cabeza MTP del modelo base.
- No se dispone de información sobre soporte de tool calling o function calling en la documentación del adaptador.

## Casos de uso

- Generación de contenido en alemán para producción editorial: el adaptador reduce las fugas de caracteres chinos y palabras inglesas en prosa alemana (de un 90% de cualquier fuga en el modelo base a un 25% en modo Think-OFF con `presence_penalty=0.0`), lo que lo hace adecuado para artículos, informes y documentación corporativa.
- Atención al cliente en francés y japonés: la corrección de fugas entre sistemas de escritura evita respuestas con caracteres chinos o hangul en conversaciones multi-turno, un problema que el modelo base presenta en un 30% (francés) y un 85% (japonés) de los casos.
- Localización de software al polaco y neerlandés: aunque no se entrenó en estos idiomas, la generalización zero-shot reduce las fugas a un 17,1% (polaco) y un 28,0% (neerlandés), útil para equipos de localización que necesitan texto limpio sin post-procesado.
- Despliegue en entornos con VRAM limitada: los repositorios asociados ofrecen GGUFs standalone en cuantizaciones Q2_K_XL, IQ3_XXS e IQ3_S con MTP integrado, pensados para GPUs de 16 a 24 GB de VRAM.
- Investigación en corrección lingüística de modelos MoE: el adaptador y sus evaluaciones (Stress20, Stratified30, ablación causal de `presence_penalty`) sirven como referencia reproducible para estudiar fugas de tokens en modelos multilingües.
- Generación de código y matemáticas sin regresión: el autor documenta que la corrección no degrada HumanEval, GSM8K (94,0% de coincidencia exacta), IFEval ni coding creativo, por lo que puede integrarse en pipelines de generación de código en alemán, francés o japonés.
- Procesamiento de documentos con imágenes: al mantener la torre de visión congelada, el adaptador conserva las capacidades multimodal del modelo base para tareas de extracción y descripción de documentos.

## Benchmarks y rendimiento

Resultados de evaluación del adaptador con `presence_penalty=0.0` y sin enmascaramiento en tiempo de ejecución. M1 = fuga entre sistemas de escritura; M2 = fuga de palabra extranjera en el mismo sistema; Any = M1 o M2.

| Idioma y suite | Split | Base Qwen4-35B-A3B (OFF, Any) | LoRA (OFF, M1 / Any / palabras por 1k) | LoRA (HIGH, M1 / Any / palabras por 1k) | Hangul (OFF) |
|---|---|---:|---:|---:|---:|
| Alemán (de, n=20) | Entrenado | 90,0% | 5,0% / 25,0% / 1,01 | 0,0% / 55,0% / 1,85 | 0,0% |
| Francés (fr, n=20) | Entrenado | 30,0% | 0,0% / 10,0% / 0,25 | 0,0% / 20,0% / 0,64 | 0,0% |
| Japonés (ja, n=20) | Entrenado | 85,0% | 5,0% / 30,0% / 0,56 | 5,6% / 22,2% / 1,52 | 0,0% |
| Polaco (pl, n=35) | Zero-shot | 74,3% | 0,0% / 17,1% / 0,83 | 8,8% / 47,1% / 2,17 | 0,0% |
| Neerlandés (nl, n=25) | Zero-shot | No disponible | 0,0% / 28,0% / 3,21 | 8,3% / 33,3% / 3,66 | 0,0% |

Ablación causal de `presence_penalty` (Stress20, Think-OFF, n=20):

| Idioma | pp=0.0 (Any / palabras por 1k) | pp=1.5 (Any / palabras por 1k) | Impacto |
|---|---:|---:|---|
| Alemán | 25,0% / 1,01 | 70,0% / 2,89 | +45 pp (2,85× densidad de fuga) |
| Japonés | 30,0% / 0,56 | 35,0% / 7,77 | 13,8× densidad de fuga |
| Francés | 10,0% / 0,25 | 5,0% / 0,12 | Plano / ligeramente inferior |

En la suite Stratified30 (n=30 por idioma, Think-OFF), el alemán presenta un 0,0% de M1 y un 20,0% de Any (6/30), todas ellas fugas M2. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, más allá de la mención de coincidencia exacta del 94,0% en GSM8K y ausencia de regresión en HumanEval e IFEval.

## Requisitos de hardware

- VRAM estimada para el adaptador LoRA: el adaptador pesa aproximadamente 0,3 GB (repo), pero requiere cargar el modelo base de 56,8B parámetros, por lo que la VRAM depende de la cuantización del base.
- GGUFs standalone de bajo VRAM (Q2_K_XL, IQ3_XXS, IQ3_S con MTP integrado): pensados para GPUs de 16 a 24 GB de VRAM.
- GGUFs standalone estándar (UD-Q4_K_XL, UD-Q6_K, Q8_0): pensados para GPUs de 24 a 48 GB de VRAM.
- GPUs recomendadas: no especificadas en la información disponible; por el rango de VRAM, cabe en RTX 4090 (24 GB) con cuantizaciones Q2 a Q6, y en A100/H100 para cuantizaciones altas o FP16.
- Opciones de despliegue: PEFT (librería declarada), llama.cpp y variantes GGUF; no se especifican vLLM, TGI u Ollama en la documentación.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Corrección multilingüe | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Ungarbled-v1-LoRA | 46,35M (adaptador) sobre 56,8B | No disponible | Sí (de, fr, ja; zero-shot pl, nl) | Apache-2.0 | Hugging Face |
| Qwen4-35B-A3B (base) | 56,8B | No disponible | No (fugas del 30-90%) | Apache-2.0 | Hugging Face |
| Qwen4-35B-A3B-Ungarbled-v2-LoRA | No disponible | No disponible | Sí, con fugas reducidas a 9,1% (HIGH) y 15,2% (OFF) | Apache-2.0 | Hugging Face |
| Max77788990/Qwen4-35B-A3B-German-Fix-LoRA | No disponible | No disponible | Sí (solo alemán) | Apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- El autor marca esta versión v1 como superseded por Ungarbled-v2, que combina este adaptador con German-Fix-LoRA y reduce las fugas a un 9,1% en modo HIGH y un 15,2% en modo OFF; se recomienda v2 para nuevos usuarios.
- `presence_penalty=1.5` (valor recomendado por Qwen4) dispara las fugas hasta un 70% en alemán y multiplica por 13,8 la densidad de fuga en japonés; es obligatorio usar `presence_penalty=0.0`.
- El adaptador no elimina todas las fugas: en modo Think-OFF persisten tasas de Any-Leak del 25% (alemán), 30% (japonés), 17,1% (polaco) y 28% (neerlandés).
- La corrección se entrena solo en alemán, francés y japonés; el rendimiento en polaco y neerlandés es zero-shot y menos consistente (3,21 palabras por 1k en neerlandés frente a 0,25 en francés).
- No se documentan sesgos conocidos, riesgo de alucinación ni limitaciones de contexto específicas del adaptador; estas dependen del modelo base.
- Licencia Apache-2.0 permite uso comercial, pero el adaptador hereda las limitaciones y condiciones del modelo base Qwen4-35B-A3B.
- No se especifican requisitos de hardware ni latencia para el adaptador en sí; el despliegue depende de la cuantización elegida del modelo base.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/Cold-ServeLabs/Qwen4-35B-A3B-Ungarbled-v1-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Sucesor v2 (LoRA): https://huggingface.co/Cold-ServeLabs/Qwen4-35B-A3B-Ungarbled-v2-LoRA
- Sucesor v2 (GGUF standalone): https://huggingface.co/Cold-ServeLabs/Qwen4-35B-A3B-Ungarbled-v2-GSQ-RCO-GGUF
- GGUFs de bajo VRAM: https://huggingface.co/Cold-ServeLabs/Qwen4-35B-A3B-Ungarbled-GSQ-RCO-GGUF
- GGUFs estándar: https://huggingface.co/Cold-ServeLabs/Qwen4-35B-A3B-Ungarbled-GGUF
- German-Fix-LoRA: https://huggingface.co/Max77788990/Qwen4-35B-A3B-German-Fix-LoRA
- Investigación: https://coldservelabs.com/research
- Sitio web: https://coldservelabs.com
- X: https://x.com/Coldservelabs
- GitHub: https://github.com/Cold-Serve-Labs
- Ko-fi: https://ko-fi.com/coldservelabs
