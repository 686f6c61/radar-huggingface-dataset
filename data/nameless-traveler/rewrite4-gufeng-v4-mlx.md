# nameless-traveler/Rewrite4-Gufeng-V4-MLX

## Resumen

Rewrite4-Gufeng-V4-MLX es un ajuste fino descendiente y no oficial del modelo Rewrite4 (arquitectura Qwen4-35B-A3B, del equipo Qwen), especializado en edición literaria en chino. Lo publica el usuario nameless-traveler como un LoRA ya fusionado dentro de una derivación MLX con cuantización mixta, de modo que los pesos distribuidos son completos y no requieren cargar un adaptador aparte. Su propósito concreto es reescritura y expansión de borradores de novela china (principalmente de estilo clásico o xianxia) manteniendo trama, relaciones entre personajes, punto de vista y hechos de los diálogos.

La base es un modelo MoE de 40 capas, hidden 2048, 256 expertos enrutados con Top-8 y `moe_intermediate` 512, con una capa de atención completa cada 4 capas y hyper-connection de 4 vías con rango bajo 256. El LoRA fusionado afecta a las capas 16-31 (124 objetivos densos más 16 `switch_mlp.down_proj`) y tiene 27.321.344 parámetros entrenables. El entrenamiento se hizo con 64 muestras curadas de edición china (60 familias semilla, 194.056 tokens) en un Apple M5 Max de 36 GiB de memoria unificada.

Es relevante como ejemplo de un flujo de trabajo completo de ajuste de un MoE grande en Apple Silicon con MLX, y como caso de estudio de un modelo muy de nicho: no es un modelo de propósito general, no es SOTA y su evaluación es preliminar (un único revisor, tres entradas). El repositorio ocupa 35,9 GB, con 21 de los 22 ficheros originales publicados (7 safetensors, 2.841 tensores); el informe de cuantización interno no se publica por contener rutas locales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4-35B-A3B): 40 capas, hidden 2048, 256 expertos enrutados Top-8, moe_intermediate 512, 1 capa de atención completa cada 4 capas, hyper-connection 4 vías / low-rank 256 |
| Parametros totales | No disponible (no se publica el recuento verificado; el identificador del base apunta a 35B-A3B, dato no confirmado en el repo) |
| Parametros activos | No disponible (el nombre del base sugiere A3B, dato no verificado) |
| Longitud de contexto | 32.768 tokens (configuración de inferencia validada: `--max-context 32768`) |
| Tipos de cuantizacion | MLX affine, group size 64, 4-bit por defecto, con 621 overrides: 580 a 8-bit y 41 a 6-bit |
| Idiomas soportados | Chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (7 ficheros, 2.841 tensores), librería mlx |

## Arquitectura y entrenamiento

La arquitectura heredada de Qwen4-35B-A3B combina atención densa dispersa en el tiempo (una capa de atención completa cada cuatro) con 256 expertos enrutados y Top-8, más hyper-connections de 4 vías con proyección de rango bajo 256. Sobre esta base, el autor aplicó un LoRA fresco (no encadenado a adaptadores anteriores) con semilla 42 que afecta a las capas 16 a 31: 124 objetivos densos (atención linear, atención completa y experto compartido) más 16 `switch_mlp.down_proj`, con rango 12 para los densos y rango 8 para los switch, escala 1.0. El adaptador fusionado suma 27.321.344 parámetros entrenables y se re-cuantizó al esquema MLX original del modelo base.

El entrenamiento se realizó con AdamW, learning rate 6e-5, warmup de 3 pasos y fase estable, sin dropout, NEFTune ni weight decay, `grad_clip` 1.0, `grad_accum` 4, `max_seq` 5120 y EMA 0.95. Los datos son Small64-G: 64 muestras de 60 familias semilla (16 de Small16-G más 30 semillas nuevas filtradas por un proceso de seis puertas sobre V4, más 18 de reserva de estilo clásico), con 194.056 tokens y 141.926 posiciones supervisadas por época. El plan era de 15 épocas / 240 pasos, pero se detuvo en el paso 160 por presupuesto de tiempo; el checkpoint publicado es Step140 RAW, elegido por el usuario y no por ser el de menor pérdida de validación. El ajuste se hizo en un Apple M5 Max de 36 GiB (MLX 0.32.5, Python 3.12.16, NumPy 2.3.5), con pico de memoria de 27,6 GiB y 14.891 segundos de tiempo de bucle para 160 pasos. Los datos originales, las cadenas de razonamiento y la caché de tokens no se publican.

## Capacidades

- Generación de texto en chino orientada a reescritura literaria: expansión de párrafos con mayor densidad descriptiva, juego de luz y sombra, texturas, continuidad de acción y diálogo natural.
- Preservación de restricciones de edición: trama, relaciones entre personajes, persona y punto de vista, y hechos de los diálogos.
- Razonamiento explícito opcional en el modo de generación autónoma (el modelo produce cadenas de razonamiento y admite etiquetas think en la salida estructurada).
- Estilo principal de época clásica y xianxia, con algunas entradas de regresión de otros géneros.
- Integración con una pila de inferencia que expone la API `/v1/chat/completions` (Splash 1.9.2), separando el texto final en `content` y el razonamiento en `reasoning_content`.
- Decodificación especulativa mediante draft DFlash2 (Qwen4-35B-A3B-DFlash2) en la ruta de inferencia validada.
- No dispone de soporte de tool calling, visión, audio, agentes multi-paso ni multilingüismo declarado.

## Casos de uso

- Reescritura de borradores de novelas chinas: se usa enviando `INSTRUCTION_A.txt` literal más el fragmento original; el modelo expande cada párrafo manteniendo trama, personajes y punto de vista, que es exactamente el dominio para el que se entrenó.
- Edición de capítulos en flujo de trabajo editorial largo: con 32.768 tokens de contexto se pueden procesar bloques amplios de un capítulo y sostener coherencia de estilo entre párrafos consecutivos.
- Normalización de diálogos rígidos: el autor destaca que el modelo reestructura diálogos poco naturales; sirve para pasar por talleres de guion o novelas con diálogo plano antes de la publicación.
- Enriquecimiento descriptivo de escenas de xianxia o época clásica: la ventana de 32.768 tokens permite conservar la ambientación de escena de principio a fin al añadir luz, materiales y secuencias de acción.
- Investigación en ajuste fino de MoE en Apple Silicon: el repositorio incluye el informe técnico con 11 runs, fallos y controles de calidad, útil como referencia metodológica para experimentos de LoRA sobre MoE cuantizado en MLX.
- Pruebas de decodificación especulativa en modelos MoE de gran tamaño: la combinación Splash más draft DFlash2 se validó con 128 evaluaciones finales y repeticiones multi-semilla, lo que la hace un caso práctico de evaluación de throughput con draft modelo.
- Revisión de estilo en lotes offline: con `seed=42`, `temperature=0.7`, `top_p=0.9` y `max_tokens=8192` se puede reproducir el protocolo de evaluación para comparar versiones de un mismo texto antes de editar.
- Generación de variantes controladas (A/B): el repositorio documenta un experimento de 40 pares con dos instrucciones, útil para medir el efecto de una línea de restricción adicional en la tasa de mezcla de inglés.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La evaluación cualitativa documentada es preliminar: una revisión manual parcialmente ciega, de un solo revisor, sobre 3 de 16 entradas, dio 5/5 y 5/5 en dos textos de época clásica y 3,5/5 en uno moderno (media 4,50) al checkpoint Step140 RAW; el mismo revisor puntuó Small16-G Step60 con 4, 4,5 y 4,5 (media 4,33). Además, la comprobación multi-semilla (seeds 43, 46 y 49, 8 entradas, 48 salidas) obtuvo 48/48 finalizaciones `stop` no vacías, con 3 apariciones de palabras en inglés en 3 salidas (6,25 %), todas en narrativa fuera de diálogo.

| Medición | Resultado |
|---|---|
| Revisión manual parcialmente ciega (n=3, 1 revisor) | 4,50 de media; 5/5 en dos entradas clásicas, 3,5/5 en una moderna |
| Multi-semilla (48 salidas) | 48/48 `stop`, no vacías; 3 apariciones en inglés en 3 salidas (6,25 %) |
| Pares A/B (40 pares) | 3 apariciones de inglés con instrucción A; 0 con la instrucción B (sin evaluación humana de calidad literaria) |

## Requisitos de hardware

- Tamaño de pesos: 35.951.662.622 bytes (unos 33,48 GiB) repartidos en 7 safetensors, con cuantización MLX affine 4-bit por defecto y 621 overrides de 8 y 6 bits.
- Memoria: el autor ejecutó el modelo completo en un Apple M5 Max con 36 GiB de memoria unificada; el pico de memoria del entrenamiento fue de 27,6 GiB, dato de ajuste, no de inferencia.
- GPU recomendadas: no disponibles; el único camino de inferencia validado es Apple Silicon con MLX y Splash 1.9.2.
- Cabe en GPU de consumo: no consta en la información disponible; no se han documentado pruebas en CUDA.
- Opciones de despliegue: Splash 1.9.2 con draft Qwen4-35B-A3B-DFlash2 y contexto máximo de 32768 es la ruta probada; otras versiones de MLX o cargadores MLX no están verificados; llama.cpp con el modelo completo no está verificado y no hay GGUF del modelo completo (el GGUF F16 del LoRA es experimental); la ruta PEFT de Splash 1.9.2 no sirve como alternativa completa porque no soporta expertos enrutados y pierde los 16 objetivos Switch.
- Latencia y throughput: no disponibles. En el entrenamiento se registra un tiempo de bucle de 14.891 s para 160 pasos, dato no trasladable a inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Rewrite4-Gufeng-V4-MLX | MoE del base Qwen4-35B-A3B; no verificado en este repo | 32.768 tokens | Revisión manual n=3, media 4,50; 48/48 finalizaciones válidas en multi-semilla | Apache 2.0 | Hugging Face, solo pesos MLX safetensors; sin GGUF completo |
| Rewrite4-Flash-In-BRPO (beileng/rewrite4-flash-in-brpo-bf16) | Base del ajuste; no disponible el recuento | No disponible | No disponible | No disponible | Hugging Face, referencia BF16 |
| Qwen4-35B-A3B (base) | No disponible en esta información | No disponible | No disponible | No disponible | Hugging Face |
| Rewrite4-Gufeng-V4-LoRA (mismo autor) | 27.321.344 parámetros entrenables | Heredado del base | Adaptador sin fusionar, mismas muestras de entrenamiento | Apache 2.0 | Hugging Face; incluye GGUF F16 experimental y scripts de fusión |

## Limitaciones y advertencias

- Es un modelo de nicho: no es un modelo de chat de propósito general, no cubre capacidad general y su dominio declarado es la edición literaria en chino con preferencia por estilo clásico o xianxia.
- Mezcla ocasional de palabras en inglés, principalmente en narrativa fuera de los diálogos: 3 apariciones en 48 salidas (6,25 %) y 3 en 40 pares con la instrucción A.
- Errores documentados de semántica y lógica, de tratamiento de los personajes (称谓), deriva de punto de vista, descripciones erróneas de recuentos de diálogo o de párrafos y fluctuaciones de repetición.
- Riesgo de alucinación y deriva de contenido no acotado: no existe clasificador de seguridad ni evaluación de fidelidad a escala.
- Evaluación insuficiente: un solo revisor, tres entradas puntuadas, sin pruebas de presión de contexto largo en esta versión ni pruebas de retención de capacidades generales. La selección de Step140 RAW fue una decisión del usuario, con otros candidatos con puntuaciones medias superiores (por ejemplo, s150 con 4,67).
- La instrucción B, que elimina el inglés mezclado en la muestra A/B, no tiene evaluación humana de calidad literaria; no debe presentarse como solución confirmada.
- Los datos de entrenamiento, las cadenas de razonamiento originales y la caché de tokens no se publican, lo que impide reproducir el ajuste con exactitud; el informe de cuantización interno también falta por contener rutas locales.
- Compatibilidad limitada: solo Splash 1.9.2 con MLX 0.32.5 está validado; llama.cpp y otras pilas no lo están. La ruta PEFT de Splash pierde los objetivos de expertos enrutados.
- El repositorio ya está fusionado: no debe tratarse como un base sin adaptador ni pasarse por scripts que espere cargar un LoRA.
- Licencia Apache 2.0 en el repositorio, pero la derivación no es oficial del equipo Qwen ni del autor de Rewrite4; el cumplimiento de licencias de los modelos base debe verificarse aparte.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nameless-traveler/Rewrite4-Gufeng-V4-MLX
- LoRA y materiales de validación: https://huggingface.co/nameless-traveler/Rewrite4-Gufeng-V4-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Upstream de Rewrite: https://huggingface.co/beileng/rewrite4-flash-in-brpo-bf16
- Informe técnico (en el repositorio): ./REWRITE_V4_TECHNICAL_REPORT.md
