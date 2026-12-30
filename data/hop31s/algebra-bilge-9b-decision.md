# hop31s/Algebra-Bilge-9B-Decision

## Resumen

Algebra-Bilge-9B-Decision es un adaptador LoRA con cabeza de decisión entrenado sobre el modelo base BILGEM-AI/Bilge-9B-base, desarrollado por el usuario hop31s dentro de la familia de modelos de decisión tipada "system one" del marco Kev (jaredpalmer/kev, Apache-2.0). A diferencia de un modelo generativo, no produce texto: recibe un estado o contexto y devuelve, en un pase hacia delante por pregunta, una probabilidad para cada opción de cada pregunta, cubriendo tipos como sí/no (`noul`), elección múltiple (`choice`) y niveles ordinales (`score`).

El modelo está pensado para tareas de clasificación estructurada en turco e inglés, con entrada exclusivamente textual y una ventana de estado máxima de 1024 tokens durante el entrenamiento. Su relevancia radica en su honestidad experimental: el propio autor documenta que, con la misma receta, un backbone Qwen3.5-9B-Base supera a este adaptador entre 11 y 21 puntos en conjuntos de generalización, lo que lo convierte en un caso de estudio interesante sobre las limitaciones de razonamiento aritmético y de reglas del backbone Bilge bajo fine-tuning.

No es una publicación oficial de TÜBİTAK BİLGEM y no cuenta con aprobación ni certificación de dicha institución. El repositorio ocupa 0,2 GB y contiene el adaptador PEFT más la cabeza de decisión, no un modelo fusionado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3ForCausalLM: 36 capas, hidden 4096, vocabulario de 144K) con adaptador LoRA r=16, alpha=32, dropout 0.05 y cabeza de decisión tipo pointer de Kev (`head_dim` 256) |
| Parametros totales | No disponible (el adaptador LoRA y la cabeza se distribuyen sobre un backbone de 9B; el repositorio pesa 0,2 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1024 tokens de estado (`max_state`) durante el entrenamiento; longitud máxima de inferencia no disponible |
| Tipos de cuantizacion | No disponible (el repositorio se publica en safetensors sin cuantizar) |
| Idiomas soportados | Turco (tr) e inglés (en) |
| Licencia | bilge-community-1.0 (licencia "other", enlace https://bilge.gov.tr/license) |
| Formato de pesos | safetensors (adaptador PEFT LoRA + `head.pt` para la cabeza de decisión) |

## Arquitectura y entrenamiento

El modelo parte de BILGEM-AI/Bilge-9B-base (commit `80a1afc`, pesos sha256 `4143d31e...7ea12`), un transformer decoder-only de 36 capas, dimensión oculta 4096 y vocabulario de 144.000 tokens. Sobre él se aplica un adaptador LoRA con rango 16, alpha 32 y dropout 0.05 en todas las proyecciones de atención y MLP, y se entrenan también los embeddings de entrada de cinco tokens delimitadores. La cabeza de decisión es un pointer head de Kev con `head_dim` 256, que puntúa cada opción de cada pregunta en un único pase hacia delante por pregunta.

Los delimitadores `<state>`, `<q>`, `<opt>`, `</opt>` y `<decide>` se mapean a tokens especiales de Bilge: `<|im_start|>` (token BOS, id 0) y `<|bilge_reserved_special_token_3..6|>` (ids 9-12), según `ayrac.json`. Usar el token BOS como delimitador de estado aportó entre +3 y +4 puntos en un piloto controlado. El marco de entrenamiento es Kev en el commit `3e1cd3bb...` con un parche de delimitadores (`kev_yama.diff`). El entrenamiento usó 56.632 registros, 2 épocas, learning rate 5e-5, batch 1 con acumulación 8, bf16, `max_state` 1024 y semilla 42, con un coste de 22,2 horas en una A100 de 80 GB (Google Colab). No se menciona RLHF ni DPO.

## Capacidades

- Clasificación de texto mediante decisión tipada: sí/no (`noul`), elección entre opciones (`choice`) y niveles ordinales (`score`).
- Salida de probabilidades calibradas por opción y pregunta, en un pase por pregunta.
- Comprensión de contexto en turco e inglés.
- Buen rendimiento en preguntas de búsqueda de información (aproximadamente 96-100 % en los desgloses del autor).
- No genera texto libre; no soporta tool calling, agentes, visión ni audio según la información disponible.

## Casos de uso

- Enrutamiento de tickets de soporte: dado el texto de una incidencia en turco, el modelo devuelve probabilidades sobre etiquetas tipadas (categoría, prioridad ordinal, requiere escalado sí/no). Es adecuado porque evita generar texto y produce decisiones calibradas directamente.
- Evaluación de formularios y encuestas: convertir respuestas abiertas en niveles ordinales (`score`) o elecciones (`choice`) con una sola pasada por pregunta.
- Moderación de contenido por reglas: clasificar mensajes como aptos o no aptos y con nivel de gravedad, aprovechando la salida probabilística para fijar umbrales ajustables.
- Sistemas de decisión con umbral: cuando la probabilidad no supera un umbral de confianza, derivar a revisión humana; la calibración medida (ECE de 0,7 en `dev` y 5,4 en el conjunto manual) facilita este diseño.
- Investigación sobre adaptación de modelos turcos: comparar el efecto del backbone en tareas de razonamiento con reglas y cálculo, dado que el autor publica un control emparejado frente a Qwen3.5-9B-Base.
- Clasificación por lotes en pipelines sin generación: al no producir texto, la inferencia es determinista en formato y más sencilla de integrar en servicios de clasificación estructurada.

## Benchmarks y rendimiento

Precisión (%) por argmax de logits brutos frente a la etiqueta dorada, con una sola semilla (ruido medido entre 0,4 y 2,6 puntos):

| Conjunto | Filas | Este modelo | Algebra V1.2 (Qwen3.8-27B, misma familia de receta) |
|---|---|---|---|
| dev | 10.265 | 88,5 | 97,3 |
| gel | 5.435 | 82,6 | 96,8 |
| gel2 | 10.000 | 52,5 | 83,4 |
| gel3 | 6.036 | 47,4 | 81,0 |
| gel4 | 5.009 | 39,2 | 61,4 |
| friend set (casos escritos a mano) | 2.328 | 66,2 | no medido fila a fila |

Error de calibración esperado (ECE, %, temperaturas ajustadas en `dev`): dev 0,7; gel 6,3; gel2 15,3; friend set 5,4.

Control de backbone (mismo fichero de entrenamiento con el 20 % de los datos, 11.215 registros, misma receta, misma semilla):

| Conjunto | Qwen3.5-9B-Base | Bilge-9B-base | Diferencia |
|---|---|---|---|
| dev (25 % de muestra) | 91,6 | 80,1 | +11,5 |
| gel (25 % de muestra) | 89,9 | 76,1 | +13,8 |
| gel2 (25 % de muestra) | 67,2 | 46,6 | +20,5 |
| gel3 (completo) | 62,7 | 45,5 | +17,2 |

Benchmark externo Turkish Decision Benchmark (`erenextlabs/turkish-decision-benchmark`, solo evaluación, 2.194 mensajes en turco, 19.861 preguntas, 20 dominios):

| Modelo | Backbone | Precisión micro | Macro (10 tipos de pregunta) | Fuente |
|---|---|---|---|---|
| Este modelo | Bilge-9B-base | 71,5 | 72,9 | medición propia, 0 filas rechazadas |
| Sengil/Muhakeme-Bilge-9B-Decision | Bilge-9B-base | 69,2 | no reportado | autodeclarado en su model card |
| Brazo de control Qwen3.5-9B-Base (20 % datos, 1 época; no publicado) | Qwen3.5-9B-Base | 83,2 | 84,3 | medición propia, 0 filas rechazadas |

El autor advierte de que estas cifras son indicativas y no una comparación directa: los marcos difieren y el otro modelo responde todas las preguntas de un mensaje en una pasada mientras este puntúa cada pregunta por separado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; al ser un adaptador sobre un backbone de 9B, la huella depende del backbone completo cargado en precisión de entrenamiento (bf16) o cuantizado, sin datos concretos publicados.
- GPU recomendadas: el entrenamiento se realizó en una A100 de 80 GB durante 22,2 horas; para inferencia no se especifican GPU recomendadas.
- Encaje en GPU de consumo: no confirmado en la información disponible.
- Opciones de despliegue: no se documentan opciones de servidor; el repositorio se distribuye como adaptador PEFT con safetensors y `head.pt`, por lo que la inferencia requiere cargar el backbone BILGEM-AI/Bilge-9B-base junto con el adaptador y la cabeza.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Backbone | Precisión micro (TDB) | Macro (TDB) | Licencia | Estado |
|---|---|---|---|---|---|
| Algebra-Bilge-9B-Decision (este) | Bilge-9B-base | 71,5 | 72,9 | bilge-community-1.0 | Publicado en Hugging Face |
| Sengil/Muhakeme-Bilge-9B-Decision | Bilge-9B-base | 69,2 | no reportado | no disponible | Publicado en Hugging Face |
| Brazo de control Qwen3.5-9B-Base | Qwen3.5-9B-Base | 83,2 | 84,3 | no disponible | No publicado |
| Algebra V1.2 | Qwen3.8-27B | no disponible | no disponible | no disponible | Resultados en la model card de este modelo (solo panel interno) |

## Limitaciones y advertencias

- Sesgos conocidos: no hay información específica sobre sesgos; el modelo solo cubre turco e inglés y fue entrenado con 56.632 registros de origen no detallado.
- Riesgo de alucinación: al no generar texto y producir probabilidades por opción, el riesgo de alucinación textual es bajo, pero las probabilidades pueden estar mal calibradas fuera de la distribución de entrenamiento (ECE de 15,3 en `gel2`).
- Debilidad demostrada en razonamiento con reglas: el autor reporta rendimiento fuerte en búsqueda de información (96-100 %) y débil en conteo, aritmética de fechas, cálculo por tramos y reglas de varios pasos, con caídas hasta el 39,2 % en `gel4`.
- Comparación con el backbone Qwen: con el 20 % de los datos y una época, Qwen3.5-9B-Base supera a este modelo entrenado con todos los datos en todos los conjuntos; los cambios de datos y receta sobre Bilge no mejoraron la generalización limpia.
- Ruido de medición: todas las cifras provienen de una única semilla con ruido medido de 0,4 a 2,6 puntos; diferencias inferiores a unos 3 puntos deben interpretarse con cautela.
- Limitaciones de contexto: el entrenamiento usa `max_state` de 1024 tokens; el comportamiento con estados más largos no está documentado.
- Restricciones de licencia: la licencia bilge-community-1.0 ("other") condiciona el uso comercial; consultar https://bilge.gov.tr/license antes de desplegar en producción.
- No es una publicación oficial de TÜBİTAK ni de TÜBİTAK BİLGEM, y no ha sido aprobado, probado, certificado ni respaldado por ellos.
- El modelo no genera texto: cualquier caso de uso que espere una respuesta en lenguaje natural requiere un componente adicional.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/hop31s/Algebra-Bilge-9B-Decision
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Licencia Bilge: https://bilge.gov.tr/license
- Marco Kev: https://github.com/jaredpalmer/kev
- Dataset Turkish Decision Benchmark: https://huggingface.co/datasets/erenextlabs/turkish-decision-benchmark
- Modelo comparable Sengil/Muhakeme-Bilge-9B-Decision: https://huggingface.co/Sengil/Muhakeme-Bilge-9B-Decision
