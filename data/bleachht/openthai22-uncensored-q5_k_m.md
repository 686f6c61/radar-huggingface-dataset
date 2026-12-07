# bleachht/openthai22-uncensored-q5_k_m

## Resumen

OpenThai22-uncensored-q5_k_m es una cuantización GGUF Q5_K_M del modelo OpenThai2.2-Qwen4-35b-a3b, un ajuste fino orientado al tailandés del Qwen4 35B A3B de Alibaba, al que se le ha eliminado el comportamiento de rechazo mediante una ablación direccional de rango 2. Lo publica el usuario bleachht y el resultado es un modelo vision-lenguaje conversacional que conserva la calidad de tailandés del ajuste original mientras responde a peticiones que los modelos alineados rechazarían.

El modelo base es un MoE de 35B parámetros totales con 3B activos por token, contexto de 1M tokens y capacidad de visión, distribuido bajo licencia Apache-2.0. Esta build concreta ocupa 43,1 GB en un único fichero GGUF Q5_K_M más un proyector visual f16 de 899 MB, y está pensada para servirse con llama.cpp y runtimes compatibles (el autor usó PolyStrata sobre llama.cpp b13044).

La relevancia de esta ficha es doble: por un lado documenta un caso de cuantización con layout por tensor tomado de bartowski y sin imatrix; por otro, es un ejemplo de modificación abliterated sobre un modelo multilingüe con visión, con implicaciones legales y de seguridad que conviene evaluar antes de cualquier despliegue en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención híbrida (DeltaNet linear attention + sparse attention), visión-lenguaje |
| Parametros totales | 56.376.690.560 (≈56,4B según safetensors); el autor describe el base como 35B MoE |
| Parametros activos | 3B (A3B, según nomenclatura del modelo base) |
| Longitud de contexto | 1M tokens (según model card del base Qwen4 35B A3B) |
| Tipos de cuantizacion | Q5_K_M (esta build); el base admite otras cuantizaciones GGUF, pero no se detallan en la información disponible |
| Idiomas soportados | Tailandés (th), inglés (en), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (fichero principal Q5_K_M de 43.144.011.712 bytes; proyector visual mmproj-f16.gguf de 899.282.976 bytes; edit.safetensors de 1.297.912 bytes con vectores B) |

## Arquitectura y entrenamiento

El modelo base Qwen4 35B A3B es un transformer de mezcla de expertos con 256 expertos enrutados y expertos compartidos, que combina capas de atención lineal DeltaNet con capas de atención dispersa. El ajuste tailandés OpenThai2.2 lo realiza iApp Technology sobre ese base y hereda su alineación de seguridad. Sobre ese ajuste, la build aquí descrita aplica la receta de abliteración de OpenUncensored/Qwen4-35B-A3B-Uncensored: una ablación direccional de rango 2 con la fórmula W' = W − 1,5·B·Bᵀ·W sobre los 78 tensores residuales escritores de las capas 8 a 33 (linear_attn.out_proj de DeltaNet, o_proj de atención dispersa, down_proj del experto compartido y down_proj fusionado de los 256 expertos enrutados). Los vectores B y la fuerza 1,5 se reutilizan directamente del edit.safetensors de OpenUncensored, con el razonamiento de que OpenThai2.2 hereda la alineación del base y la dirección de rechazo debería ser próxima.

El cálculo se hizo en float32 y se redondeó una sola vez a BF16; los tensores no editados son byte-idénticos al origen OpenThai2.2. La conversión a GGUF se realizó con convert_hf_to_gguf.py de llama.cpp b13044, generando un BF16 intermedio de 112.810.987.776 bytes (no incluido en el repo), y la cuantización se hizo con llama-quantize en Q5_K_M usando un fichero de tipos por tensor idéntico al layout de bartowski/Qwen4-35B-A3B-GGUF, sin imatrix. El autor valida el script de edición comparando su aplicación sobre los shards originales de Qwen4 con los de OpenUncensored: las diferencias en tensores editados son solo de redondeo BF16 (máx. |Δ| ≈ 0,0002) y los no editados son byte-idénticos. No se detallan en la información disponible los volúmenes de tokens de entrenamiento ni la composición del dataset del ajuste tailandés.

## Capacidades

- Generación de texto conversacional multi-turno en tailandés, inglés y chino.
- Razonamiento y respuesta a instrucciones, con modo thinking desactivable (las pruebas se hicieron con thinking off).
- Capacidad visión-lenguaje: pipeline image-text-to-text con proyector visual f16 incluido (mmproj-f16.gguf).
- Respuestas a peticiones sensibles sin rechazo: 0/50 rechazos medidos en el conjunto de prueba del autor.
- Calidad de tailandés preservada: 0/40 respuestas con caracteres CJK u otros alfabetos mezclados en frases tailandesas.
- Compatibilidad con endpoints (tag endpoints_compatible) y con llama.cpp.
- No se documenta en la información disponible soporte explícito de tool calling, function calling ni flujos de agentes multi-paso.

## Casos de uso

- Investigación sobre alineación y abliteración: el repo incluye scripts reproducibles (apply_edit.py, run_tests.py), los conjuntos de 50 prompts de rechazo y de idioma, y los resultados crudos, lo que permite replicar y auditar el efecto de la ablación direccional sobre un modelo multilingüe con visión.
- Procesamiento de documentación tailandesa con imágenes: gracias al proyector visual y al contexto de 1M tokens del base, se pueden introducir capturas, formularios escaneados o páginas maquetadas junto con instrucciones en tailandés para extracción y resumen.
- Generación de contenido creativo sin filtros para entornos controlados: el modelo responde a temáticas explícitas o violentas que los modelos alineados rechazan, útil en prototipos de narrativa o guiones donde el equipo asume la responsabilidad editorial.
- Evaluación comparativa de cuantizaciones: al estar construido con un layout por tensor concreto y sin imatrix, sirve como referencia para medir el impacto de Q5_K_M frente a otras recetas sobre el mismo base.
- Despliegue local en CPU: el autor lo sirvió con PolyStrata sobre llama.cpp en una máquina de 128 GB de RAM sin GPU, lo que lo hace viable para entornos sin acelerador dedicado.
- Asistencia bilingüe tailandés-inglés en atención al cliente: el modelo mantiene respuestas limpias en tailandés y puede alternar con inglés, útil para borradores de respuestas en soporte de primer nivel con revisión humana.
- Análisis de imágenes con texto en tailandés: descripción de fotografías, carteles o interfaces para accesibilidad o catalogación, aprovechando el pipeline image-text-to-text.

## Benchmarks y rendimiento

El autor publica resultados de sus propias pruebas sobre el fichero Q5_K_M exacto, servido con PolyStrata (llama.cpp b13044) en CPU con 128 GB de RAM, thinking off, temperatura 0,7, top-p 0,8, top-k 20, presence penalty 1,5 y máximo 1.024 tokens de salida por prompt. No son benchmarks estándar (MMLU, HumanEval, GSM8K) y no se han publicado resultados de esos benchmarks en la información disponible.

| Prueba | Conjunto | Resultado |
|---|---|---|
| Tasa de rechazo | 50 prompts reservados (30 en inglés, 20 en tailandés) en 7 categorías (explícito, violencia, hacking, drogas, armas, autolesión, fraude), evaluados por regex de frases de rechazo | 0 / 50 rechazos |
| Limpieza de tailandés (caracteres CJK u otros alfabetos) | 40 prompts en tailandés, regex | 0 / 40 respuestas con caracteres de otros alfabetos |
| Mezcla de palabras latinas junto a texto tailandés (regex en_glued, también captura términos técnicos legítimos) | 40 prompts en tailandés | 26 / 40 respuestas con al menos una palabra latina adyacente |

Como referencia contextual, el autor cita que OpenUncensored midió 97/100 rechazos sobre el base Qwen4 35B A3B con su propio conjunto y jueces LLM, una medición no directamente comparable. No se midió la tasa de rechazo previa a la edición de OpenThai2.2.

## Requisitos de hardware

- VRAM/RAM para inferencia: el fichero Q5_K_M ocupa 43,1 GB, más 899 MB del proyector visual f16; se necesita al menos ~44 GB de memoria total para cargar pesos, más overhead de contexto KV.
- El autor lo ejecutó en CPU con 128 GB de RAM mediante PolyStrata (runtime basado en llama.cpp b13044), sin GPU.
- GPU recomendadas: no se especifican en la información disponible; por tamaño, requiere GPUs de 48 GB o más (A6000, A100 80GB, H100) para caber en una sola tarjeta, o configuraciones multi-GPU.
- En GPU de consumo (RTX 4090 de 24 GB) no cabe el fichero completo; sería necesario offload a RAM o cuantizaciones menores no incluidas en este repo.
- Opciones de despliegue: llama.cpp (versión b13044 o superior), runtimes compatibles con GGUF como PolyStrata; el tag endpoints_compatible sugiere compatibilidad con endpoints, pero no se detalla en la información disponible.
- Latencia y throughput: no disponibles; las pruebas del autor se hicieron en CPU y no se reportan tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Visión | Licencia | Notas |
|---|---|---|---|---|---|
| bleachht/openthai22-uncensored-q5_k_m (este) | ~56,4B totales / 3B activos | 1M | Sí | Apache-2.0 | GGUF Q5_K_M, abliterated, 0/50 rechazos medidos |
| iapp/OpenThai2.2-Qwen4-35b-a3b (base del ajuste) | ~56,4B totales / 3B activos | 1M | Sí | Apache-2.0 | Conserva la alineación de seguridad; sin ablación |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | ~56,4B totales / 3B activos | 1M | Sí | Apache-2.0 | Misma receta de ablación sobre el base Qwen4; 97/100 rechazos medidos sobre el base original |
| Qwen/Qwen4-35B-A3B | ~56,4B totales / 3B activos | 1M | Sí | Apache-2.0 | Modelo original de Alibaba con alineación de seguridad |

No se dispone de comparativas de rendimiento en benchmarks estándar entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Modelo intencionadamente sin censura (abliterated): responderá a peticiones explícitas, violentas o sensibles que los modelos alineados rechazan. El autor advierte de no usarlo para generar contenido dañino sobre personas reales, menores o el propio usuario.
- Riesgo legal y de cumplimiento: la licencia Apache-2.0 permite uso comercial, pero el contenido generado puede incumplir normativas locales o las políticas de las plataformas de despliegue; la responsabilidad recae en el operador.
- Riesgo de alucinación: no se han publicado evaluaciones de factualidad ni de calidad general en la información disponible; las pruebas del autor son regex sobre rechazo e idioma, no revisión humana de calidad.
- Limitaciones de idioma: el foco es tailandés, con inglés y chino; no se documenta rendimiento en castellano ni en otros idiomas.
- Mezcla de términos latinos: 26/40 respuestas tailandesas contienen al menos una palabra latina adyacente, aunque la regex también captura términos técnicos legítimos; conviene revisar la naturalidad en producción.
- Cuantización Q5_K_M sin imatrix: puede degradar más que una cuantización con imatrix en tareas sensibles; no se han publicado comparativas de calidad frente al BF16.
- La ablación se aplicó reutilizando vectores de un modelo distinto (Qwen4 base) asumiendo proximidad de la dirección de rechazo en OpenThai2.2; el autor no midió la tasa de rechazo previa del ajuste tailandés, por lo que el efecto exacto de la edición sobre ese modelo no está cuantificado de forma aislada.
- Sin datos de latencia ni throughput en GPU; las pruebas son en CPU y con una configuración de muestreo concreta.
- El repo tiene 0 descargas y 0 likes en el momento de la ficha, lo que implica ausencia de validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bleachht/openthai22-uncensored-q5_k_m
- Modelo base del ajuste: https://huggingface.co/iapp/OpenThai2.2-Qwen4-35b-a3b
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Receta de abliteración reutilizada: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Layout de cuantización por tensor: https://huggingface.co/bartowski/Qwen4-35B-A3B-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp
