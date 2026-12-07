# Cold-ServeLabs/Qwen4-35B-A3B-Ungarbled-v1-JP-DE-FR-PL-LoRA

## Resumen

Qwen4-35B-A3B-Ungarbled-v1-JP-DE-FR-PL-LoRA es un adaptador LoRA de corrección multilingüe publicado por Cold-Serve Labs, un laboratorio independiente de pesos abiertos, sobre el modelo base Qwen/Qwen4-35B-A3B (familia qwen4exp, licencia Apache-2.0). No es un modelo completo, sino un adaptador de tipo weight-only con rango r=32 que modifica 251 módulos del modelo base (250 proyecciones del cuerpo no experto más la cabeza lm_head), sumando 46,35 millones de parámetros, aproximadamente el 0,08 % de los 56,8 mil millones de parámetros del modelo base.

El problema que resuelve es concreto: el modelo base Qwen4-35B-A3B, pese a ser un MoE multilingüe, filtra tokens de otros alfabetos (chino simplificado, hangul, cirílico) y palabras extranjeras del mismo alfabeto cuando genera texto en alemán, francés y japonés. Este LoRA corrige esas fugas sin aplicar máscaras de tokens en tiempo de ejecución, manteniendo congelados al 100 % los 256 expertos enrutados del MoE, la tabla de n-gramas PLE de 20,5 mil millones de parámetros, la torre de visión y la cabeza de borrador MTP.

El adaptador generaliza de forma zero-shot a polaco y neerlandés, idiomas no vistos durante el entrenamiento, y se distribuye también como GGUF independientes en dos repositorios hermanos (uno de bajo consumo de VRAM con cuantizaciones GSQ-RCO y otro estándar). El autor advierte de que esta versión v1 ha sido superada por Ungarbled-v2, que reduce las fugas multilingües del 64,0 % al 9,1 % verificado. La relevancia actual reside en que demuestra que un ajuste fino de bajo rango sobre la cabeza y las proyecciones del cuerpo basta para corregir sesgos de script en un MoE grande sin tocar los expertos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer MoE Qwen4-35B-A3B; adaptador weight-only r=32 |
| Parametros totales | 58.146.816 (adaptador, dato real de safetensors); modelo base 56,8B |
| Parametros activos | 35B en el modelo base (A3B, MoE con 256 expertos enrutados); adaptador activo completo |
| Longitud de contexto | no disponible (heredada del modelo base Qwen4-35B-A3B) |
| Tipos de cuantizacion | GGUF: Q2_K_XL, IQ3_XXS, IQ3_S (GSQ-RCO); UD-Q4_K_XL, UD-Q6_K, Q8_0 (estandar) |
| Idiomas soportados | de, fr, ja, pl, nl, en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT) y GGUF (repositorios hermanos) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen4-35B-A3B, un transformer de mezcla de expertos (MoE) con 256 expertos enrutados y 35B parámetros activos sobre un total de 56,8B, que incorpora además una tabla de n-gramas PLE de 20,5B parámetros, una torre de visión y una cabeza de borrador MTP para decodificación especulativa. El LoRA es de tipo weight-only con rango r=32 y afecta a 251 módulos: 250 proyecciones del cuerpo no experto más lm_head. Los expertos enrutados, la tabla PLE, la torre de visión y la cabeza MTP permanecen congelados al 100 %, de modo que el adaptador no altera el enrutamiento ni las capacidades multimodales del modelo base.

El entrenamiento se centró en corregir fugas de tokens entre scripts (chino simplificado y hangul en texto alemán, francés y japonés) y fugas de palabras extranjeras dentro del mismo alfabeto, en alemán, francés y japonés. El adaptador generaliza zero-shot a polaco y neerlandés, no presentes en el conjunto de entrenamiento. La evaluación se realizó sin máscaras de logits ni post-filtros en tiempo de ejecución, con dos suites: Stress20 (ensayos de 400 palabras, n=20 por idioma) y Stratified30 (prompts cotidianos, n=30 por idioma, Think-OFF). El autor documenta una ablación causal que muestra que el preset oficial de Qwen4 con presence_penalty=1.5 degrada gravemente la limpieza del texto, por lo que recomienda presence_penalty=0.0.

## Capacidades

- Generación de texto multilingüe en alemán, francés, japonés, polaco, neerlandés, inglés y chino.
- Corrección de fugas entre scripts: elimina hangul y chino simplificado en texto alemán, francés y japonés (M1 al 0,0 % en hangul en todas las lenguas evaluadas).
- Corrección de fugas de palabras extranjeras del mismo alfabeto (M2) en las lenguas entrenadas.
- Generalización zero-shot a polaco y neerlandés sin entrenamiento específico.
- Conservación íntegra de las capacidades del modelo base: 256 expertos MoE, tabla PLE, torre de visión y cabeza MTP sin modificar.
- Compatible con modos de razonamiento del modelo base (Think-OFF y Think-HIGH evaluados).
- Inferencia sin enmascaramiento de tokens en tiempo de ejecución ni post-filtros.
- Soporte de cuantización GGUF para despliegue en VRAM reducida.

## Casos de uso

- Generación de contenido editorial en alemán, francés y japonés: el adaptador elimina la aparición de caracteres chinos o hangul espurios en prosa nativa, algo crítico para publicaciones que no pueden permitirse revisión manual de cada salida.
- Localización de productos para mercados DACH, francófonos y japoneses: permite generar textos de marketing y documentación en estos idiomas sobre el modelo base Qwen4 sin fugas de script, manteniendo coherencia terminológica.
- Atención al cliente multilingüe en Europa central y oriental: al generalizar zero-shot a polaco y neerlandés, un mismo despliegue cubre de, fr, pl, nl, en y ja con menor tasa de contaminación lingüística.
- Traducción y posedición asistida: útil en pipelines donde el modelo base filtraba términos en inglés o caracteres chinos al traducir hacia lenguas europeas, reduciendo la carga de corrección posterior.
- Generación de documentación técnica en japonés: con Think-OFF y presence_penalty=0.0, la tasa de fuga en japonés baja del 85,0 % del base al 30,0 % (cualquier fuga) y al 5,0 % en fugas entre scripts, adecuado para manuales y guías.
- Investigación sobre alineación lingüística en MoE: el adaptador sirve como caso de estudio reproducible de cómo un ajuste de bajo rango sobre proyecciones no expertas corrige sesgos de script sin tocar el enrutamiento de expertos.
- Despliegue en hardware de consumo: las cuantizaciones GSQ-RCO (Q2_K_XL, IQ3_XXS, IQ3_S) permiten ejecutar el modelo en 16–24 GB de VRAM para prototipos y demos locales en lenguas europeas.

## Benchmarks y rendimiento

Resultados verificados con presence_penalty=0.0 y sin enmascaramiento en tiempo de ejecución. M1 = fuga entre scripts; Any = M1 o M2 (fuga de palabra extranjera del mismo alfabeto); w/1k = palabras con fuga por cada 1000.

| Idioma y suite | Split | Base Qwen4 (OFF, Any) | LoRA (OFF, M1 / Any / w/1k) | LoRA (HIGH, M1 / Any / w/1k) | Hangul (OFF) |
|---|---|---:|---:|---:|---:|
| Alemán (de, n=20) | Entrenado | 90,0 % | 5,0 % / 25,0 % / 1,01 | 0,0 % / 55,0 % / 1,85 | 0,0 % |
| Francés (fr, n=20) | Entrenado | 30,0 % | 0,0 % / 10,0 % / 0,25 | 0,0 % / 20,0 % / 0,64 | 0,0 % |
| Japonés (ja, n=20) | Entrenado | 85,0 % | 5,0 % / 30,0 % / 0,56 | 5,6 % / 22,2 % / 1,52 | 0,0 % |
| Polaco (pl, n=35) | Zero-shot | 74,3 % | 0,0 % / 17,1 % / 0,83 | 8,8 % / 47,1 % / 2,17 | 0,0 % |
| Neerlandés (nl, n=25) | Zero-shot | no disponible | 0,0 % / 28,0 % / 3,21 | 8,3 % / 33,3 % / 3,66 | 0,0 % |

Ablación causal de presence_penalty (Stress20, Think-OFF, n=20 por idioma, mismos pesos):

| Idioma | pp=0.0 (Any / w/1k) | pp=1.5 (Any / w/1k) | Impacto |
|---|---:|---:|---|
| Alemán | 25,0 % / 1,01 | 70,0 % / 2,89 | +45 pp (2,85x densidad) |
| Japonés | 30,0 % / 0,56 | 35,0 % / 7,77 | 13,8x densidad |
| Francés | 10,0 % / 0,25 | 5,0 % / 0,12 | Plano / ligeramente menor |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La versión v2 reporta reducción de fugas del 64,0 % al 9,1 % verificado (15,2 % sin filtrar) con 0,0 % de fugas entre scripts chino/coreano en la suite de cuatro idiomas en modo Thinking-HIGH.

## Requisitos de hardware

- El adaptador en sí ocupa 0,3 GB en safetensors; requiere cargar el modelo base Qwen4-35B-A3B completo para inferencia.
- Cuantizaciones GSQ-RCO (Q2_K_XL, IQ3_XXS, IQ3_S) con MTP integrado: 16–24 GB de VRAM.
- Cuantizaciones estándar (UD-Q4_K_XL, UD-Q6_K, Q8_0): 24–48 GB de VRAM.
- GPU recomendadas: para Q2_K_XL/IQ3_XXS, tarjetas de 16–24 GB como RTX 4090, RTX 4080 o A5000; para UD-Q4_K_XL en adelante, A100 40/80 GB, H100 o configuraciones multi-GPU.
- Cabe en GPU de consumo (RTX 4090 de 24 GB) con las cuantizaciones GSQ-RCO de menor tamaño.
- Opciones de despliegue: llama.cpp y Ollama para los GGUF; PEFT sobre transformers para el adaptador safetensors; se recomienda verificar compatibilidad con vLLM y TGI para el adaptador PEFT, no confirmada en la información disponible.
- Latencia y throughput: no disponibles. Se recomienda ejecutar con presence_penalty=0.0 para evitar la degradación documentada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Ungarbled-v1 (este) | 56,8B base + 46,35M adaptador | no disponible | Corrección multilingüe de/ fr/ ja/ pl/ nl | apache-2.0 | HF, GGUF |
| Qwen4-35B-A3B-Ungarbled-v2 | 56,8B base + adaptador | no disponible | Corrección multilingüe mejorada (9,1 % vs 64,0 %) | apache-2.0 | HF, GGUF |
| Max77788990/Qwen4-35B-A3B-German-Fix-LoRA | adaptador sobre mismo base | no disponible | Corrección específica de alemán | no disponible | HF |
| Qwen/Qwen4-35B-A3B (base) | 56,8B (35B activos) | no disponible | Modelo MoE multilingüe general | apache-2.0 | HF |

## Limitaciones y advertencias

- Versión superada: el autor recomienda migrar a Ungarbled-v2, que reduce las fugas del 64,0 % al 9,1 % verificado; los archivos v1 se conservan solo por reproducibilidad.
- El modo Think-HIGH degrada la limpieza respecto a Think-OFF: en alemán las fugas suben del 25,0 % al 55,0 % y en polaco del 17,1 % al 47,1 %.
- presence_penalty=1.5 (preset oficial de Qwen4) multiplica por 2,85 la densidad de fugas en alemán y por 13,8 en japonés; es obligatorio usar presence_penalty=0.0.
- El neerlandés presenta la mayor tasa de fugas entre los idiomas evaluados (28,0 % Any, 3,21 w/1k), pese a ser zero-shot.
- El adaptador no corrige el rendimiento general del modelo base en razonamiento, código o matemáticas; solo la limpieza lingüística de los idiomas objetivo.
- No se han publicado benchmarks estándar (MMLU, HumanEval, GSM8K) que permitan comparar capacidades generales.
- Riesgo de alucinación heredado del modelo base, no evaluado en esta ficha.
- Las capacidades multimodales (torre de visión) y de decodificación especulativa (MTP) dependen del modelo base y no han sido validadas con el adaptador en la información disponible.
- La licencia Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen4-35B-A3B.
- El adaptador requiere cargar el modelo base completo; no es un modelo autónomo.

## Enlaces

- Hugging Face (adaptador): https://huggingface.co/Cold-ServeLabs/Qwen4-35B-A3B-Ungarbled-v1-JP-DE-FR-PL-LoRA
- GGUF GSQ-RCO (bajo VRAM): https://huggingface.co/Cold-ServeLabs/Qwen4-35B-A3B-Ungarbled-v1-JP-DE-FR-PL-GSQ-RCO-GGUF
- GGUF estándar: https://huggingface.co/Cold-ServeLabs/Qwen4-35B-A3B-Ungarbled-v1-JP-DE-FR-PL-GGUF
- Ungarbled-v2 LoRA: https://huggingface.co/Cold-ServeLabs/Qwen4-35B-A3B-Ungarbled-v2-JP-DE-FR-PL-LoRA
- Ungarbled-v2 GSQ-RCO GGUF: https://huggingface.co/Cold-ServeLabs/Qwen4-35B-A3B-Ungarbled-v2-JP-DE-FR-PL-GSQ-RCO-GGUF
- Ungarbled-v2 GGUF: https://huggingface.co/Cold-ServeLabs/Qwen4-35B-A3B-Ungarbled-v2-JP-DE-FR-PL-GGUF
- LoRA German-Fix (Max77788990): https://huggingface.co/Max77788990/Qwen4-35B-A3B-German-Fix-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Investigación de Cold-Serve Labs: https://coldservelabs.com/research
- Sitio del laboratorio: https://coldservelabs.com
- GitHub: https://github.com/Cold-Serve-Labs
- X: https://x.com/Coldservelabs
- Ko-fi: https://ko-fi.com/coldservelabs
