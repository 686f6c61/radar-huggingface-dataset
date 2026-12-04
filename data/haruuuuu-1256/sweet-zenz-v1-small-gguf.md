# haruuuuu-1256/sweet-zenz-v1-small-gguf

## Resumen

sweet-zenz-v1-small es un modelo especializado en conversión de kana a kanji (かな漢字変換) para entrada de texto en japonés, desarrollado por el usuario haruuuuu-1256 como un ajuste fino del modelo Miwa-Keita/zenz-v3.1-small. Se trata de un transformer tipo GPT-2 de aproximadamente 90 millones de parámetros, diseñado específicamente para integrarse en Zenzai, el motor de conversión de la aplicación de teclado AzooKey. Su función no es la generación libre de texto, sino tomar una lectura en katakana junto con un contexto previo y producir la conversión correcta a kanji y kana.

El modelo parte del zenz-v3.1-small y lo especializa mediante un ajuste supervisado (SFT) seguido de aprendizaje por refuerzo con GRPO, con el objetivo de mejorar la desambiguación de homófonos y ampliar el vocabulario en dominios concretos: terminología de VRChat y modificación de avatares, vocabulario de LLM locales, jerga de internet y nombres propios con caracteres alfanuméricos. Mantiene la precisión general del modelo base mientras mejora en estos nichos.

La relevancia actual radica en que la conversión kana-kanji es un componente crítico de cualquier método de entrada japonés, y los modelos neuronales pequeños como este permiten ejecutar la conversión de forma local y con baja latencia, sin depender de servicios en la nube. La distribución en formato GGUF facilita su integración en llama.cpp y en el ecosistema de Zenzai.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo GPT-2 |
| Parametros totales | 90.450.432 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (la entrada usa contexto izquierdo de hasta 40 caracteres) |
| Tipos de cuantizacion | Q8_0 (recomendada), Q5_K_M; pesos originales en bf16 |
| Idiomas soportados | japones (ja) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | safetensors (bf16) y GGUF (Q8_0, Q5_K_M) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de estilo GPT-2 con unos 90 millones de parámetros, heredado directamente de zenz-v3.1-small. Su tarea es la conversión kana-kanji condicionada por contexto: recibe un formato de prompt con la forma `[<contexto izquierdo, máximo 40 caracteres>]<entrada en katakana><resultado de conversión></s>`, idéntico al de la familia zenz-v3. El tokenizador emplea un pre-tokenizer específico (`gpt2-small-japanese-char`) que solo es compatible con la versión de llama.cpp que usa Zenzai, no con el llama.cpp upstream.

El entrenamiento se realizó en dos fases. Primero, un ajuste supervisado (SFT) con aproximadamente 420.000 pares de conversión construidos a partir de datos públicos con licencia explícita (Wikipedia japonesa, Wiktionary, SudachiDict, documentación técnica traducida, entre otros), mezclados con 155.000 muestras de autodestilación del propio modelo base para preservar sus hábitos de escritura; se desactivó el dropout (0,1 en la configuración original) porque su activación disparaba la pérdida sobre las salidas propias. Después, un entrenamiento con GRPO de 500 pasos, con 8 muestras por prompt, recompensa por coincidencia con la referencia (tolerando variantes de escritura y con un pequeño bonus por coincidencia exacta), penalización por salidas descontroladas (sin EOS o UTF-8 inválido) y regularización KL hacia el modelo base con β=0,1. Las lecturas se asignaron con SudachiPy y SudachiDict (full, 2026-10-15).

## Capacidades

- Conversión kana-kanji: transforma lecturas en katakana a la representación correcta en kanji, kana y caracteres alfanuméricos, condicionada por el contexto previo.
- Desambiguación de homófonos: distingue pares como 務める/勤める, 伯父/叔父 o 開放/解放 según el contexto.
- Vocabulario especializado en VRChat y modificación de avatares.
- Terminología de LLM locales y de IA.
- Jerga de internet y lenguaje coloquial (por ejemplo, それな o la abreviatura ｗ).
- Nombres propios y términos con mezcla de letras y números (por ejemplo, RTX 5090 o Q4_K_M).
- Términos de diccionario poco frecuentes y nombres propios.
- Integración con Zenzai para la entrada de texto en AzooKey.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso; no es un modelo conversacional ni de generación libre.

## Casos de uso

- Entrada de texto japonesa en dispositivos: integrado en Zenzai, el modelo realiza la conversión kana-kanji en tiempo real mientras el usuario escribe, con la ventaja de ejecutarse localmente y sin latencia de red.
- Teclados y métodos de entrada de código abierto: sirve como motor de conversión en aplicaciones que adopten AzooKey o Zenzai, al estar disponible en GGUF y con licencia CC BY-SA 4.0.
- Redacción de mensajes en comunidades de VRChat: la mejora en terminología de avatares y VRChat reduce las conversiones erróneas en chats y notas dentro de la plataforma.
- Documentación técnica y programación en japonés: el modelo rinde mejor que el base en textos de MDN y Python docs (92,2 frente a 90,2), por lo que es adecuado para escribir documentación o comentarios de código en japonés.
- Conversaciones informales en redes sociales: la mejora en jerga de internet y en nombres con letras y números lo hace útil para chats y publicaciones con lenguaje coloquial.
- Uso en equipos con recursos limitados: con unos 90 millones de parámetros y cuantización Q5_K_M o Q8_0, cabe en CPU y en GPU de gama baja, lo que permite desplegarlo en portátiles o dispositivos sin acelerador dedicado.
- Investigación en conversión kana-kanji: sirve como punto de partida para ajustes finos adicionales o para experimentos de evaluación con AJIMEE-Bench y JWTD.

## Benchmarks y rendimiento

Resultados de evaluación con decodificación greedy, según la model card. La métrica es la tasa de coincidencia tolerando variantes de escritura (kana/kanji, letras/katakana, números, espacios); la fila de caracteres alfanuméricos exige coincidencia exacta incluyendo espacios.

| Evaluacion | zenz-v3.1-small | sweet-zenz-v1-small | Q8_0 | Q5_K_M |
|---|---|---|---|---|
| AJIMEE-Bench (200 preguntas, acc@1 exacta) | 87,0 | 87,0 | 87,0 | 85,5 |
| zenz-v2.5-dataset parte Wikipedia (2.000) | 84,6 | 84,6 | 84,7 | 84,5 |
| JWTD homófonos (1.000) | 61,3 | 64,7 | 65,2 | 63,4 |
| JWTD homófonos, textos largos (300) | 52,0 | 56,3 | 55,7 | 56,3 |
| Terminología VRChat (105 frases, autor) | 84,8 | 94,3 | 92,4 | 94,3 |
| Jerga de internet (40 frases, autor) | 92,5 | 95,0 | 95,0 | 95,0 |
| Alfanumérico (30 frases, autor, exacta) | 50,0 | 56,7 | 56,7 | 53,3 |
| Wiktionary | 81,6 | 83,8 | 83,8 | 84,4 |
| Wikipedia subcultura | 82,4 | 84,8 | 84,4 | 84,4 |
| Wikipedia artículos nuevos (desde 2024) | 76,6 | 79,0 | 78,8 | 78,4 |
| Documentación técnica (MDN / Python docs) | 90,2 | 92,2 | 92,2 | 91,8 |
| Nombres propios | 64,6 | 65,2 | 65,2 | 65,0 |
| Terminología de LLM locales (46 frases, autor) | 84,8 | 82,6 | 82,6 | 84,8 |

## Requisitos de hardware

- VRAM estimada: con 90 millones de parámetros, la inferencia en Q8_0 ocupa aproximadamente 0,1 GB de pesos; en Q5_K_M, algo menos. El repo completo pesa 0,2 GB.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de memoria libre es suficiente; no requiere A100 ni H100. Funciona en RTX 4090, RTX 3090, GTX 1660 o incluso en iGPU modernas.
- Cabe en GPU de consumo: sí, en cualquier GPU de consumo actual e incluso en CPU.
- Opciones de despliegue: llama.cpp en la variante que usa Zenzai (el llama.cpp upstream no puede abrir este GGUF por el pre-tokenizer `gpt2-small-japanese-char`); Transformers con los pesos safetensors en bf16; Zenzai como integración de referencia. No se documenta soporte para vLLM, TGI u Ollama.
- Latencia y throughput: no disponibles en la información proporcionada, aunque por el tamaño del modelo se espera una latencia de milisegundos por conversión en hardware de consumo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| sweet-zenz-v1-small | ~90M | contexto izquierdo de hasta 40 caracteres | CC BY-SA 4.0 | safetensors, GGUF | Este modelo; mejora en homófonos y dominios específicos |
| zenz-v3.1-small (base) | ~90M | contexto izquierdo de hasta 40 caracteres | según model card del base | safetensors, GGUF | Modelo base; mejor precisión general en AJIMEE-Bench, peor en nichos |
| sweet-zenz-v1.2-small | ~90M | contexto izquierdo de hasta 40 caracteres | CC BY-SA 4.0 | safetensors, GGUF | Versión más reciente de la misma familia, según la model card |
| sweet-zenz-v1-xsmall | ~22,5M | contexto izquierdo de hasta 40 caracteres | CC BY-SA 4.0 | safetensors, GGUF | Destilado del small; prioriza tamaño y velocidad sobre precisión |

## Limitaciones y advertencias

- Modelo especializado: no es un modelo conversacional ni de generación libre; fuera de la tarea de conversión kana-kanji sus salidas no son fiables.
- Solo japonés: no soporta otros idiomas.
- Contexto limitado: el contexto izquierdo de entrada está acotado a 40 caracteres, lo que puede ser insuficiente en frases muy largas o con dependencias lejanas.
- Compatibilidad de GGUF restringida: el pre-tokenizer `gpt2-small-japanese-char` impide abrir el GGUF con el llama.cpp upstream; requiere la versión usada por Zenzai.
- Riesgo de sesgo y alucinación: al entrenarse con datos de Wikipedia, Wiktionary y diccionarios, puede reproducir sesgos de esas fuentes; en términos poco frecuentes puede producir conversiones incorrectas con seguridad aparente.
- Evaluaciones con muestras pequeñas: varios conjuntos de evaluación del autor tienen 30-105 frases, por lo que una sola frase puede mover la métrica unos dos puntos; los resultados deben tomarse con cautela.
- Solapamiento léxico en las evaluaciones propias: aunque las frases de evaluación se escribieron por separado, el vocabulario se solapa con el de entrenamiento.
- Licencia CC BY-SA 4.0: permite uso comercial, pero obliga a atribuir y a compartir las obras derivadas bajo la misma licencia; conviene revisar también las licencias de los datos de entrenamiento (CC BY-SA, Apache-2.0, MIT, PSF, NYSL, entre otras).
- Fecha de creación futura en los metadatos (2026-11-27): conviene verificar la vigencia y las versiones más recientes de la familia antes de desplegar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/haruuuuu-1256/sweet-zenz-v1-small-gguf
- Pesos sin cuantizar: https://huggingface.co/haruuuuu-1256/sweet-zenz-v1-small
- Versión más reciente (v1.2): https://huggingface.co/haruuuuu-1256/sweet-zenz-v1.2-small
- GGUF de la v1.2: https://huggingface.co/haruuuuu-1256/sweet-zenz-v1.2-small-gguf
- Versión xsmall: https://huggingface.co/haruuuuu-1256/sweet-zenz-v1-xsmall
- GGUF de la xsmall: https://huggingface.co/haruuuuu-1256/sweet-zenz-v1-xsmall-gguf
- Modelo base: https://huggingface.co/Miwa-Keita/zenz-v3.1-small
- Zenzai (AzooKey KanaKanjiConverter): https://github.com/azooKey/AzooKeyKanaKanjiConverter
- Dataset zenz-v2.5: https://huggingface.co/datasets/Miwa-Keita/zenz-v2.5-dataset
- SudachiDict: https://github.com/WorksApplications/SudachiDict
- hololive-dictionary: https://github.com/heppokofrontend/hololive-dictionary
- RealPersonaChat: https://github.com/nu-dialogue/real-persona-chat
- Dataset de errores de entrada de Wikipedia japonés v2: https://nlp.ist.i.kyoto-u.ac.jp/?日本語Wikipedia入力誤りデータセット
