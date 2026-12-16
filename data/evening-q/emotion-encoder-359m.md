# evening-q/emotion-encoder-359m

## Resumen

`emotion-encoder-359m` es un clasificador de emociones en texto chino desarrollado por el usuario evening-q, construido a partir de un modelo de lenguaje encoder de 359 millones de parámetros entrenado desde cero (`E3_350m_3b`). La especialización se realizó mediante un probe ligero sobre el modelo base, y el resultado es un encoder que, dada una frase corta en chino, devuelve la distribución de probabilidad sobre cinco clases de emoción (angry, fear, joy, neutral, sad) junto con valores de valencia y arousal derivados por mapeo de prototipos.

El modelo se publica como vista previa de investigación no comercial (v0.1, diciembre de 2026) y su relevancia radica en que documenta con rigor tanto los resultados positivos como los negativos: alcanza 0.7477 de accuracy y 0.7246 de macro-F1 en el test limpio de SMP2020 (5 clases, n=2.866), pero muestra una degradación severa en dominio cruzado (0.4833 de accuracy en weibo4, frente a 0.333 de azar). No es un modelo conversacional ni un sistema de reconocimiento emocional listo para producción.

La arquitectura es de tipo encoder transformer con tokenizador BPE de 32.000 tokens y una ventana de contexto operativa de 256 tokens (truncado por script). La licencia de los pesos restringe el uso a investigación no comercial, y el propio autor advierte de que los derechos sobre los datos de entrenamiento no están verificados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer (base `E3_350m_3b`) con cabeza de clasificación de 5 clases |
| Parametros totales | 359M |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 256 tokens (truncado por el script de inferencia) |
| Tipos de cuantizacion | No disponible (pesos en PyTorch `.pt`; no se documentan variantes GGUF ni cuantizadas) |
| Idiomas soportados | Chino (`zh`) |
| Licencia | Código propio: Apache-2.0; pesos: `emotion-encoder-weights-license-v0.1` (solo investigación no comercial) |
| Formato de pesos | PyTorch (`.pt`), más `va_map.json`, `s3_intensity_head.pt` y `s3_norm.npz` |
| Tokenizador | BPE de 32.000 tokens (`tokenizer/bpe32k.json`) |
| Tarea | Clasificación de texto (`text-classification`) |
| Tamano del repositorio | 1.6 GB |

## Arquitectura y entrenamiento

El modelo parte de `E3_350m_3b`, un encoder transformer de 359M de parámetros entrenado desde cero sobre texto chino (el nombre sugiere 3.000 millones de tokens de entrenamiento, aunque el detalle exacto de la composición del corpus no se documenta en la información disponible). Sobre esa base se aplicó una especialización ligera tipo probe para producir la cabeza de clasificación de cinco emociones (`organ_v1.pt` incluye los pesos completos `base.*` más la cabeza de 5 clases). El paquete incorpora además una cabeza experimental opcional (`s3_intensity_head.pt`) de 6 clases más intensidad, entrenada con etiquetas débiles generadas por `qwen1800_v3` a partir de LCCC.

Los datos de entrenamiento y evaluación provienen de tres fuentes: SMP2020-EWECT (clasificación de emociones en chino, conjunto principal), LCCC etiquetado débilmente por `qwen1800_v3` (para la cabeza experimental de 6 clases) y simplifyweibo_4_moods (weibo4, usado solo como test de dominio cruzado). El autor documenta explícitamente que la licencia de estos datos no está verificada y que no se ha obtenido autorización escrita para redistribuir los pesos derivados. No se menciona el uso de RLHF, DPO ni técnicas de alineación; se trata de un encoder discriminativo, no generativo. La innovación destacable es metodológica: el informe técnico incluye resultados negativos, revisión de fugas (se eliminaron 110 de 2.976 muestras del test con Jaccard ≥ 0.5 respecto al entrenamiento) y la retirada de una métrica oracle previa (0.1027) por no ser comparable con una línea base justa.

## Capacidades

- Clasificación de emociones en texto chino corto en 5 clases: `angry`, `fear`, `joy`, `neutral`, `sad`, con probabilidades por clase.
- Salida derivada de valencia (`valence`) y arousal (`arousal`) mediante mapeo de prototipos (`va_map.json`), no como puntuación continua humana.
- Salida de `confidence` (probabilidad máxima, no calibrada) y `top_emotion`.
- Cabeza experimental opcional (`--experimental-six`) con 6 clases (`anxious`, `anticipation`, `calm`, `compassion`, `joy`, `neutral`) e `intensity`, marcada como no validada.
- Procesamiento por lotes mediante archivo de entrada (`--file examples_input.txt`).
- Inferencia reproducible en CPU y CUDA con resultados equivalentes (verificado con torch 2.11.0+cpu y +cu128, Python 3.12.14).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni generación de texto: es un encoder discriminativo.
- No tiene capacidades multimodales (visión, audio) ni modo de pensamiento.

## Casos de uso

- Análisis de opiniones en redes sociales chinas: el modelo clasifica posts cortos de Weibo en las 5 categorías de emoción; es adecuado para volúmenes altos porque solo requiere 256 tokens de contexto y corre en CPU, aunque su accuracy cae a 0.4833 en el dominio weibo4, por lo que debe usarse como señal aproximada y no como verdad de referencia.
- Monitorización de sentimiento en atención al cliente: integrado en un pipeline que procesa tickets o mensajes de chat en chino y etiqueta automáticamente los que caen en `angry` o `sad` para priorización humana; la salida `confidence` permite fijar un umbral de derivación a revisión manual.
- Investigación en psicología computacional y afectiva: sirve como encoder de referencia para estudios que necesitan representaciones de emoción en chino con métricas reproducibles (accuracy 0.7477, macro-F1 0.7246 en SMP2020 limpio) y con el informe técnico documentando las limitaciones.
- Filtrado de contenido en moderación comunitaria: detección preliminar de mensajes con carga emocional negativa (`angry`, `fear`, `sad`) en foros chinos, usando el modelo como primera pasada y reservando la decisión final a revisores humanos dado el riesgo de falsos positivos en textos largos.
- Evaluación comparativa de modelos de emoción: el paquete incluye el script de inferencia, los ejemplos y las métricas con su metodología (limpieza de duplicados, línea base de bolsa de palabras), lo que lo convierte en un banco de pruebas reproducible para comparar clasificadores de emoción en chino.
- Extracción de características para modelos posteriores: las representaciones del encoder de 359M pueden alimentar clasificadores aguas abajo o sistemas de recomendación que necesiten un vector de emoción por documento corto, siempre en el marco de un proyecto de investigación no comercial.
- Análisis de narrativas breves en estudios de usuario: para entrevistas o encuestas con respuestas cortas en chino, el modelo ofrece una etiqueta rápida de emoción dominante; no es adecuado para textos narrativos largos (el autor documenta que la cabeza de 6 clases clasificó erróneamente una narrativa de 60 caracteres como `neutral` con 0.996 de confianza).

## Benchmarks y rendimiento

| Proyecto | Resultado |
|---|---|
| Modelo principal `organ_v1`, SMP2020 5 clases, test limpio (n=2.866) | acc 0.7477 / macro-F1 0.7246 |
| Mismo modelo, test completo (n=2.976) | acc 0.7530 / macro-F1 0.7289 |
| Línea base bolsa de palabras lineal | acc ≈0.642 / macro-F1 ≈0.600 |
| Probe congelado S1 last+mean (5 semillas) | acc 0.7191 ± 0.0068 / macro-F1 0.6855 ± 0.0060 |
| Dominio cruzado weibo4, 3 clases (3.000, equilibrado) | acc 0.4833 / macro-F1 0.4733 |
| Cabeza 6 clases `qwen1800_v3` (etiquetas débiles, test 271) | acc 0.765 / macro-F1 0.763 |
| Cabeza de intensidad (test 271) | MAE 0.1111 frente a línea base justa 0.1092 (no supera) |
| Calibración (ECE, cabeza 6 clases) | ≈0.133 sin calibrar; ≈0.0646 con temperatura sobre muestra pequeña |

El test limpio excluye 110 de 2.976 muestras con Jaccard ≥ 0.5 respecto al entrenamiento. La diferencia del modelo principal frente a la bolsa de palabras es de aproximadamente +10,6 puntos de accuracy y +12,5 puntos de macro-F1. La línea base de azar en weibo4 (3 clases) es 0.333, por lo que 0.4833 indica una generalización pobre fuera del dominio SMP2020.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 1,4 GB en FP32 para los 359M de parámetros (1.6 GB de repositorio incluye tokenizador, cabezas y documentación); en FP16/BF16 bajaría a unos 0,7 GB, aunque no se documentan conversiones oficiales.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; el autor ha verificado CUDA con torch 2.11.0+cu128. No se requieren A100 ni H100.
- Cabe en GPU de consumo: sí, en cualquier RTX moderna (por ejemplo RTX 3060, RTX 4090) e incluso en iGPU con suficiente memoria compartida.
- Despliegue: el paquete es autocontenido con `organ_infer.py` y dependencias mínimas (`tokenizers`, `numpy`, `torch`); funciona en CPU con un entorno virtual limpio. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, y al ser un encoder con pesos `.pt` propietarios no son directamente aplicables.
- Latencia y throughput: no se publican cifras. Dado el tamaño (359M) y la ventana de 256 tokens, la inferencia por lotes en CPU es viable; el autor confirma resultados idénticos en CPU y CUDA para el archivo de ejemplos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `emotion-encoder-359m` (este) | 359M | 256 tokens | Clasificación de emoción en chino (5 clases) | Pesos solo investigación no comercial | Hugging Face, ModelScope, GitHub |
| Línea base bolsa de palabras (referencia del propio informe) | No aplica | No aplica | Clasificación de emoción en chino | No aplica | Incluida en el informe técnico |
| Clasificadores SMP2020 de la literatura | No disponible | No disponible | Clasificación de emoción en chino | No disponible | No disponible en la información proporcionada |
| `qwen1800_v3` (usado como etiquetador débil) | No disponible | No disponible | Generación y etiquetado | No disponible | No disponible en la información proporcionada |

No se dispone de datos verificados de modelos comparables de la misma categoría (encoders de emoción en chino de tamaño similar) en la información proporcionada, por lo que la comparativa se limita a la línea base interna del informe y a los modelos citados como auxiliares. La única referencia cuantitativa sólida es la bolsa de palabras lineal, que el modelo supera en aproximadamente 10,6 puntos de accuracy y 12,5 de macro-F1 en el test limpio de SMP2020.

## Limitaciones y advertencias

- Generalización entre dominios muy limitada: 0.4833 de accuracy en weibo4 (3 clases) frente a 0.333 de azar, pese a 0.7477 en SMP2020.
- Fragilidad en textos largos o narrativos: la cabeza experimental de 6 clases clasificó una narrativa de 60 caracteres sobre rescate de un gatito como `neutral` con 0.996 de confianza; el modelo principal de 5 clases no tiene evaluación sistemática en narrativas largas.
- La salida `intensity` no se recomienda como resultado oficial: MAE 0.1111 frente a una línea base justa de 0.1092, y la métrica oracle anterior (0.1027) fue retirada.
- `valence` y `arousal` son un mapeo de prototipos sobre las 5 clases discretas, no puntuaciones continuas anotadas por humanos.
- Confianza no calibrada: ECE ≈0.133 en la cabeza de 6 clases (sobreconfianza); la calibración por temperatura sobre muestra pequeña baja a ≈0.0646, pero el script por defecto no calibra y el modelo principal no está calibrado sistemáticamente.
- Los experimentos de reflexión de estado no respaldan que los valores V/A sean consumidos por un modelo anfitrión ni que la emoción dirija la generación; el resultado 24/24 del experimento S4 se atribuye a saturación de la tarea y no se considera evidencia.
- Restricción de licencia: los pesos solo pueden usarse en investigación, estudio y evaluación no comerciales; cualquier uso comercial requiere contacto con el autor. El código propio es Apache-2.0.
- Derechos sobre los datos no verificados: SMP2020-EWECT, LCCC (etiquetado por `qwen1800_v3`) y weibo4 tienen licencias no confirmadas; el autor no declara haber limpiado los derechos y se reserva la retirada de la publicación.
- Solo admite chino; no hay soporte multilingüe.
- No es un producto de reconocimiento emocional ni una herramienta de diagnóstico psicológico; no debe usarse para inferir emociones de personas reales.
- Sesgos: no se documentan análisis de sesgo por género, edad o dialecto; el entrenamiento en un único corpus chino (SMP2020) puede inducir sesgos de dominio y de estilo (texto de redes sociales).
- Riesgo de alucinación: no aplica en sentido generativo, pero sí de sobreconfianza en clasificaciones erróneas fuera de dominio.
- El repositorio de GitHub no incluye los 1.6 GB de pesos principales; es necesario descargarlos de Hugging Face o ModelScope y colocarlos en `emo_organ/`.

## Enlaces

- Hugging Face: https://huggingface.co/evening-q/emotion-encoder-359m
- ModelScope: https://modelscope.cn/models/eveningQ/emotion-encoder-359m
- GitHub (código y documentación, sin pesos principales): https://github.com/evening-q/emotion-encoder-359m
- Licencia de pesos: https://huggingface.co/evening-q/emotion-encoder-359m/blob/main/LICENSE-WEIGHTS.md
- Contacto para licencia comercial: 3176721439@qq.com (asunto "359M Emotion Encoder 权重许可")
