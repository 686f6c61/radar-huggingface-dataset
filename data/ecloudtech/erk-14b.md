# ecloudtech/Erk-14B

## Resumen

Erk-14B es un modelo de lenguaje de 14.768.307.200 parámetros (14,7 B) especializado en turco, desarrollado por eCloud Yazılım Teknolojileri (ecloudtech) como un ajuste de continuación sobre el modelo abierto Qwen/Qwen3-14B. Su objetivo es cubrir la brecha de calidad del turco en modelos diseñados originalmente para inglés, con especial énfasis en la morfología aglutinante del idioma: raíces, sufijos y reglas de armonía vocálica.

La versión 2, publicada el 29 de septiembre de 2026 en la rama `main`, aplica un entrenamiento de continuación en tres fases: preentrenamiento continuado con parámetros completos sobre texto turco de FineWeb-2, rondas cortas de instrucción con frases de morfología turca generadas por un motor de reglas (sin incluir los cuerpos de comparación) y una mezcla lineal con los pesos v1 a 0,85 para preservar las capacidades generales. La arquitectura, el tokenizador y el formato de chat no cambian respecto de Qwen3-14B.

El resultado declarado por el autor es un 80,7 % de precisión en TurkMorfBench 3.7 (núcleo, 1.778 ítems) frente al 76,3 % de v1, y un 66,9 % en TurkishMMLU (conjunto limpio de 652 preguntas con devolución de opción), con una mejora de +6,3 puntos sobre el modelo base en TurkishMMLU en la primera versión. La ventana de contexto y las capacidades de razonamiento heredadas del modelo base no se detallan en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen/Qwen3-14B; detalles internos no disponibles en la información proporcionada) |
| Parametros totales | 14.768.307.200 (14,7 B) |
| Parametros activos | No aplica (no consta que sea un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF (versión publicada en ecloudtech/Erk-14B-GGUF; el autor recomienda Q4_K_M). No se detallan otros formatos cuantizados |
| Idiomas soportados | Turco (código `tr`; etiquetas `turkish`, `türkçe`) |
| Licencia | ecloud-open-community-license (campo `license: other`, enlace a LICENSE en el repositorio) |
| Formato de pesos | safetensors (biblioteca `transformers`) |

## Arquitectura y entrenamiento

Erk-14B parte de Qwen/Qwen3-14B, del que hereda arquitectura, tokenizador y formato de conversación. El ajuste se estructura en tres fases para la versión 2: (1) preentrenamiento continuado con parámetros completos sobre texto turco de FineWeb-2; (2) rondas cortas con frases de morfología turca generadas por un motor de reglas —abreviaturas, números, voz verbal, nombres compuestos y nombres propios— junto con datos de instrucción, excluyendo los cuerpos de comparación; y (3) una mezcla lineal con los pesos v1 a un factor de 0,85 más una ronda corta de refuerzo de identidad. No se especifican el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon RLHF o DPO.

La innovación declarada es el carácter prioritario del turco en la línea de desarrollo: el autor señala que la mayoría de los modelos turcos compiten partiendo de bases abiertas potentes (cita Trendyol sobre Llama y Turkish-Gemma sobre Gemma) y que su aportación diferencial es el proceso de entrenamiento específico para turco. En la versión 1, TurkishMMLU completo (9 materias, 0-shot) pasó del 63,4 % del modelo base al 69,7 %, una diferencia de +6,3 puntos.

## Capacidades

- Generación de texto y conversación en turco, con formato de chat heredado de Qwen3-14B.
- Modelado morfológico avanzado del turco: flexión, voz verbal, geminación consonántica, caída de vocal y préstamos que rompen la armonía vocálica.
- Evaluación en TurkishMMLU con formato de opción múltiple (devolución de opción) y en TurkMorfBench.
- Razonamiento general y capacidades del modelo base: no se detallan en la información proporcionada.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: la ficha declara únicamente turco (`tr`).
- Modo de pensamiento (etiquetas think): no disponible en la información proporcionada.

## Casos de uso

- Motores de búsqueda y recuperación en turco: el modelo maneja con solidez la morfología aglutinante (80,7 % en TurkMorfBench), lo que resulta útil para normalizar consultas, resolver flexiones y generar variantes de una misma raíz antes de indexar o recuperar documentos.
- Corrección y generación de texto administrativo en turco: abreviaturas, números, nombres propios y compuestos son categorías específicas del entrenamiento de v2; encaja en la redacción asistida de documentos oficiales, contratos o comunicados.
- Evaluación automática de gramática y morfología: puede integrarse en correctores o en herramientas de aprendizaje de turco para detectar errores de sufijación y de armonía vocálica con una precisión medida del 80,7 % en el banco de morfología.
- Atención al cliente en turco: el modelo hereda el formato conversacional y la estructura de chat de Qwen3-14B, aunque no se detalla la longitud de contexto soportada, por lo que el diseño de conversaciones multi-turno debe validarse antes de producción.
- Clasificación y respuesta en bancos de preguntas turcos: el rendimiento declarado en TurkishMMLU (66,9 % en el conjunto limpio de 652 preguntas con devolución de opción) lo hace apto para prototipos de evaluación académica y sistemas de preguntas de opción múltiple en turco.
- Base para ajustes específicos de dominio en turco: al ser un ajuste de continuación sobre Qwen3-14B con tokenizador intacto, puede servir como punto de partida para SFT adicional en sectores como legal, financiero o educativo en turco.
- Comparación de versiones en pipelines de investigación: el repositorio mantiene v1 en la revisión `v1` y v2 en `main`, lo que permite reproducir comparaciones controladas de morfología frente a sintaxis.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados, `verified: false`), con intervalo de confianza del 95 % por celdas y diferencia emparejada frente a v1 cuando se indica:

| Medición | v1 | v2 | Diferencia |
|---|---:|---:|---|
| TurkMorfBench 3.7 núcleo (1.778 ítems, regla de letra) | 76,3 % | 80,7 % | +4,4 [+3,0, +6,0] |
| TurkishMMLU limpio 652, devolución de opción | 67,2 % | 66,9 % | −0,3 [−3,1, +2,6] |
| TurkishMMLU conjunto completo, 9 materias, 0-shot (lm-evaluation-harness) | 69,7 % | 69,6 % | −0,1 |
| TurBLiMP (independiente, 16 fenómenos × 1.000 pares mínimos) | 95,2 % | 93,7 % | −1,5 [−1,8, −1,2] |

Comparación con el modelo base en TurkishMMLU (datos de la versión 1):

| Modelo | TurkishMMLU (9 materias, 0-shot, conjunto completo) |
|---|---:|
| Qwen3-14B (modelo base) | 63,4 % |
| Erk-14B v1 | 69,7 % |
| Diferencia | +6,3 |

En el protocolo más estricto (preguntas sucias eliminadas, devolución de opción, bootstrap emparejado): Qwen3-14B 60,58 % · Erk-14B 67,18 % · diferencia +6,60. El autor sitúa a Erk-14B v2 en primera posición de la tabla de TurkMorfBench entre 17 modelos, con los tres primeros estadísticamente empatados, y declara 30/30 en una prueba de identidad con 30 preguntas trampa. En TurBLiMP, los fenómenos morfológicos (formas irregulares, sufijo flotante, nominalización, pasiva) se mantienen en el 97–100 % en ambas versiones; la caída procede de fenómenos sintácticos (efectos de isla −7,3, determinantes −4,9, elipsis −2,7).

## Requisitos de hardware

- Con 14,7 B de parámetros en precisión completa, el repositorio ocupa 118,2 GB, lo que indica que incluye múltiples revisiones o artefactos de pesos; la inferencia en bf16 requiere en torno a 30 GB de VRAM (estimación estándar para este tamaño, no confirmada en la información proporcionada).
- En cuantización GGUF Q4_K_M (recomendada por el autor), la huella de memoria se sitúa aproximadamente en 9–10 GB, lo que permite ejecución en GPU de consumo como una RTX 4090 (24 GB) con margen para contexto adicional.
- GPU de datacenter recomendadas para bf16: A100 40/80 GB o H100; para cargas amplias puede requerirse tensor parallelism.
- Opciones de despliegue: transformers, text-generation-inference (etiqueta `text-generation-inference` y `endpoints_compatible` en el Hub) y llama.cpp/Ollama a través de la versión GGUF disponible en ecloudtech/Erk-14B-GGUF.
- Latencia y throughput: no disponibles en la información proporcionada.
- La longitud de contexto máxima no está indicada, por lo que el dimensionamiento de la KV cache debe validarse con el modelo base Qwen3-14B.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | TurkishMMLU | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Erk-14B v2 | 14,7 B | No disponible | 66,9 % (limpio, devolución de opción); 69,6 % (completo, v2) | ecloud-open-community-license | Hugging Face (ecloudtech/Erk-14B) |
| Qwen3-14B (base) | 14 B (aprox.) | No disponible en esta ficha | 60,58 % (protocolo estricto); 63,4 % (conjunto completo) | Licencia de Qwen (consultar Qwen/Qwen3-14B) | Hugging Face (Qwen/Qwen3-14B) |
| Erk-14B v1 | 14,7 B | No disponible | 67,2 % (limpio, devolución de opción); 69,7 % (completo) | ecloud-open-community-license | Hugging Face (revisión `v1`) |
| Erk-32B v2 | No disponible en esta ficha | No disponible | No disponible | ecloud-open-community-license (según la model card, misma familia) | Mencionado en la model card; no se facilita enlace |

El autor menciona comparativas de mercado (Trendyol sobre Llama y Turkish-Gemma sobre Gemma) pero no aporta cifras para ellas en la información disponible.

## Limitaciones y advertencias

- La licencia ecloud-open-community-license es de tipo "other": es obligatorio revisar el archivo LICENSE del repositorio antes de cualquier uso comercial.
- Los resultados de benchmarks están marcados como no verificados (`verified: false`) y proceden del propio autor; la única comparación controlada es contra el modelo base Qwen3-14B y contra la versión v1.
- La mejora de v2 en morfología tiene un coste pequeño en sintaxis: TurBLiMP cae 1,5 puntos (95,2 % a 93,7 %), con pérdidas en efectos de isla (−7,3), determinantes (−4,9) y elipsis (−2,7).
- El rendimiento en TurkishMMLU prácticamente no cambia entre v1 y v2 (−0,1 / −0,3), de modo que la versión 2 no aporta mejoras generales de conocimiento.
- El modelo está orientado al turco; la ficha no declara otros idiomas soportados y no se detalla el comportamiento multilingüe.
- No se dispone de información sobre tool calling, agentes, modo de razonamiento ni longitud de contexto, por lo que no deben asumirse estas capacidades sin validación.
- Riesgo de alucinación y sesgos: no se documentan en la información proporcionada; al ser un ajuste de un modelo base generalista, se recomienda aplicar evaluaciones propias antes de uso en producción.
- La versión GGUF se aloja en un repositorio distinto (ecloudtech/Erk-14B-GGUF) y debe verificarse que corresponde a v2 (`main`) y no a `v1`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ecloudtech/Erk-14B
- Versión GGUF: https://huggingface.co/ecloudtech/Erk-14B-GGUF
- Dataset de evaluación TurkMorfBench: https://huggingface.co/datasets/ecloudtech/TurkMorfBench
- Dataset TurBLiMP (evaluación independiente): https://huggingface.co/datasets/juletxara/turblimp
- Modelo base Qwen3-14B: https://huggingface.co/Qwen/Qwen3-14B
- Sitio del desarrollador (eCloud): https://www.e-cloud.web.tr
