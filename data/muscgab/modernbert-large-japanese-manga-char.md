# muscgab/modernbert-large-japanese-manga-char

## Resumen

`modernbert-large-japanese-manga-char` es un modelo de lenguaje enmascarado (masked language model) a nivel de caracter para japones, especializado en texto de manga, anime y videojuegos (ACG). Lo desarrolla el usuario `muscgab` y parte de `tohoku-nlp/bert-large-japanese-char-v2`, sobre el que aplica preentrenamiento continuado con arquitectura ModernBERT.

El modelo resuelve tareas de relleno de huecos (fill-mask) y puntuacion de frases en japones a nivel de caracter, un enfoque util cuando el texto contiene variantes ortograficas, furigana, onomatopeyas o dialogos informales frecuentes en manga. Su relevancia radica en que adapta un encoder japones generalista a un dominio (ACG) con vocabulario cerrado de 19.456 caracteres y ventana de 256 posiciones.

Tiene aproximadamente 424 millones de parametros, 24 capas, hidden size 1024 y 16 cabezas de atencion. Se distribuye en `safetensors` en bfloat16 bajo licencia Apache 2.0, con un repo de 0,8 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer), 24 capas, hidden size 1024, 16 cabezas, FFN 4096 |
| Parametros totales | ~424M (423.695.360 segun metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 posiciones, incluyendo `[CLS]` y `[SEP]` |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16) |
| Idiomas soportados | japones (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | `model.safetensors` (bfloat16); cabeza opcional `rtd_head.safetensors` |
| Vocabulario | 19.456 entradas, un caracter por token; ids desde 19.445 sin uso |
| Modelo base | tohoku-nlp/bert-large-japanese-char-v2 |
| Pipeline | fill-mask |
| Libreria | transformers (probado con 4.48) |

## Arquitectura y entrenamiento

El modelo es un encoder ModernBERT de 24 capas con hidden size 1024, 16 cabezas y FFN de 4096. El vocabulario es de 19.456 entradas con un caracter por token, y la longitud maxima es de 256 posiciones incluyendo `[CLS]` y `[SEP]`. Los pesos liberados son los pesos EMA (media movil exponencial) en el paso de entrenamiento 372.950.

El entrenamiento se realizo en tres fases. Primero, preentrenamiento continuado con arquitectura BERT original desde `bert-large-japanese-char-v2` sobre unos 3,6B de caracteres de texto ACG. Segundo, conversion de pesos a arquitectura ModernBERT y preentrenamiento continuado con unos 4,3B de caracteres adicionales. Tercero, una etapa final con 17,7B de caracteres nuevos (paso 78.016 a 372.950) ejecutada en dos NPU Ascend 910B3.

En la etapa final los datos fueron el corpus ACG y lineas de dialogo extraidas de Novels-23M, mezclados 1:1 por caracteres; el 30% de los segmentos ACG se dividieron en frases individuales y los segmentos se remuestrearon por longitud. El corpus ACG se agoto a mitad de etapa y parte de el se vio por segunda vez. El objetivo fue masked LM con 30% de masking (esquema 80/10/10) mas dos terminos auxiliares con pesos 0,2 (eleccion por pares entre caracteres visualmente confundibles) y 0,5 (replaced-token detection sobre el 20% de los segmentos). La optimizacion uso AdamW con tasa de aprendizaje constante de 1e-4 sin decaimiento, 65.536 tokens por paso y ventanas de 256 caracteres.

## Capacidades

- Relleno de huecos (fill-mask) a nivel de caracter en japones.
- Puntuacion de frases candidatas mediante pseudo-log-likelihood (PLL-word-l2r), util para ranking y seleccion.
- Cabeza auxiliar opcional de replaced-token detection (`rtd_head.safetensors`).
- Modelado de texto de dominio ACG: dialogos de manga, anime y videojuegos.
- Manejo de variantes ortograficas y glifos propios del japones mediante un esquema de normalizacion especifico (NFC por grafema, NFKC solo para ASCII de ancho completo y katakana de medio ancho, unificacion de glifos variantes, colapso de puntos en marcas de pausa).
- No soporta generacion autoregresiva (es encoder de masked LM).
- No incluye tokenizer de `transformers` en el repositorio: el mapeo caracter-id se hace a partir de `vocab.txt`.
- No dispone de tool calling, agentes ni capacidades multimodales.

## Casos de uso

- Restauracion de texto en manga digitalizado: el modelo rellena caracteres perdidos u ocultos por globos de texto o ruido de escaneo, aprovechando el contexto de 256 caracteres y su vocabulario especifico de caracteres japoneses.
- Correccion ortografica de dialogos ACG: permite detectar y sustituir caracteres mal transcritos en dialogos de manga, anime o videojuegos, donde las variantes de glifos y la ortografia informal son frecuentes.
- Puntuacion y ranking de traducciones o transcripciones: usando PLL-word-l2r se pueden comparar frases candidatas y elegir la mas probable, util en pipelines de post-edicion.
- Deteccion de errores de OCR en japones: al modelar caracteres individualmente, sirve para identificar posiciones improbables en una transcripcion OCR y proponer alternativas.
- Aumento de datos para entrenamiento de modelos japoneses: generar variantes plausibles de frases ACG enmascarando y rellenando caracteres para ampliar corpus de dominio.
- Filtrado de corpus por calidad o dominio: puntuar frases y descartar aquellas con baja probabilidad bajo el modelo, mejorando la seleccion de texto ACG para otros entrenamientos.
- Analisis de confundibilidad de caracteres: la cabeza opcional de replaced-token detection y el termino auxiliar de pares confundibles permiten estudiar que caracteres se confunden entre si en japones.

## Benchmarks y rendimiento

El autor publica un benchmark de cloze de opcion multiple construido a partir de dialogos de Manga109-s. Los items provienen de cajas de texto reservadas de 10 titulos no usados para seleccion de modelo. Hay dos tareas de 5.000 items cada una:

- Word cloze: se enmascara un sustantivo comun de 2 a 6 caracteres.
- Character cloze: se enmascara un caracter dentro de una palabra de contenido.

Cada item tiene el texto original y tres distractores aleatorios con la misma categoria gramatical, escritura, longitud y banda de frecuencia. Se excluyen caracteres visualmente parecidos, variantes de sonorizacion y kana pequeno, y sinonimos. Cada frase candidata se puntua con PLL-word-l2r (Kauf & Ivanova, 2023) y se elige la de mayor puntuacion. El nivel de azar es 0,25. El texto original se considera correcto y los items no se verificaron manualmente.

Los resultados numericos concretos no estan disponibles en el texto de la model card; solo se referencian graficas (`cloze_vs_public_models.png`, `cloze_training_history.png`, `cloze_final_stage.png`, `dev_mlm_loss.png`) que comparan la precision con encoders japoneses publicos y a lo largo del entrenamiento. No se han publicado resultados de benchmarks estandar como JGLUE en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,85 GB en bfloat16 para los pesos (424M parametros), mas overhead de activaciones; en cuantizacion de 8 bits rondaria 0,45 GB y en 4 bits unos 0,25 GB (estimacion, no confirmada por el autor).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para bfloat16; modelos como RTX 3060, RTX 4090, A100 o H100 son suficientes y sobrados.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna con soporte bfloat16 o float16; tambien es viable en CPU para inferencia por lotes pequenos.
- Opciones de despliegue: `transformers` (probado con 4.48) es la via documentada; al ser un encoder ModernBERT, es compatible con frameworks de inferencia que soporten esa arquitectura, aunque el autor no documenta despliegue con vLLM, llama.cpp, Ollama ni TGI. No hay GGUF publicado.
- Latencia y throughput estimados: no disponible. Con 256 posiciones y 424M de parametros, la inferencia por secuencia es ligera en GPU de consumo, pero no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| modernbert-large-japanese-manga-char | ~424M | 256 caracteres | ACG (manga, anime, juegos) | Apache 2.0 | Hugging Face |
| tohoku-nlp/bert-large-japanese-char-v2 | no disponible en la informacion | no disponible | Japones general | no disponible en la informacion | Hugging Face |
| Encoders japoneses publicos comparados en la grafica del autor | no disponible | no disponible | Japones general | no disponible | no disponible |

El modelo base `tohoku-nlp/bert-large-japanese-char-v2` es la referencia directa: mismo enfoque a nivel de caracter, pero sin especializacion en ACG. La model card menciona una comparativa grafica con encoders japoneses publicos, pero no detalla nombres ni cifras en el texto disponible, por lo que no se puede construir una comparativa numerica rigurosa.

## Limitaciones y advertencias

- Entradas de mas de 256 caracteres deben dividirse en fragmentos; no hay mecanismo de ventana deslizante documentado.
- El benchmark de cloze cubre solo 10 titulos de manga y se genero automaticamente, por lo que algunos distractores pueden ser tambien aceptables.
- El modelo no se ha evaluado en benchmarks de dominio general como JGLUE.
- El texto de Manga109-s se elimino de los datos de la etapa final por coincidencia exacta, pero este filtrado no se comprobo en las etapas anteriores, lo que introduce riesgo de contaminacion en las fases 1 y 2.
- Las fuentes upstream del corpus ACG no se detallan en la informacion disponible, lo que limita la trazabilidad de los datos.
- No incluye tokenizer de `transformers`; el usuario debe mapear caracteres a ids con `vocab.txt` y aplicar la normalizacion descrita, que no usa NFKC completo. Un mapeo incorrecto degrada la calidad de las predicciones.
- Los ids desde 19.445 en adelante estan sin uso y deben excluirse de las predicciones.
- Al ser un modelo de masked LM y no generativo, no sirve para generacion autoregresiva, tool calling ni tareas de agente.
- Riesgo de alucinacion en el sentido de predicciones plausibles pero incorrectas en huecos ambiguos; el propio benchmark usa distractores que pueden ser validos.
- Sesgos: no se documentan analisis de sesgo; el dominio ACG puede sobrerrepresentar ciertos registros y estilos de dialogo.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin restricciones copyleft, pero conviene revisar las condiciones de los datos de entrenamiento no detallados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/muscgab/modernbert-large-japanese-manga-char
- Modelo base: https://huggingface.co/tohoku-nlp/bert-large-japanese-char-v2
- Paper de PLL-word-l2r (Kauf & Ivanova, 2023): https://arxiv.org/abs/2305.10588
