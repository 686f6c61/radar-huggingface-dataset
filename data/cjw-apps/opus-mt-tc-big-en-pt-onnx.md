# cjw-apps/opus-mt-tc-big-en-pt-onnx

## Resumen

`opus-mt-tc-big-en-pt-onnx` es una exportación a formato ONNX del modelo de traducción automática `Helsinki-NLP/opus-mt-tc-big-en-pt`, desarrollado originalmente por el grupo de investigación en tecnología del lenguaje de la Universidad de Helsinki dentro del proyecto OPUS-MT. La exportación la firma el usuario cjw-apps y está pensada para la traducción offline dentro de la aplicación TTS Voice Studio (Windows), por lo que su orientación es claramente de despliegue en cliente y no de investigación.

El modelo resuelve la tarea de traducción bidireccional inglés-portugués (el identificador `tc-big` corresponde a la variante de mayor tamaño de la familia OPUS-MT, con arquitectura Marian). Al estar exportado a ONNX con Hugging Face Optimum, puede ejecutarse con transformers.js en entornos JavaScript/Node y en navegador, lo que lo hace útil para aplicaciones de escritorio o web que necesitan traducción local sin depender de servicios en la nube.

Su relevancia actual es limitada pero concreta: es un artefacto de despliegue, no un modelo nuevo. No introduce mejoras de calidad respecto al original, pero facilita la integración en stacks ligeros. La información pública disponible es escasa (0 descargas, 0 likes, sin benchmarks propios), por lo que esta ficha se apoya en las características conocidas de la familia OPUS-MT y en los datos declarados en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Marian), exportado a ONNX |
| Parametros totales | no disponible (variante "big" de OPUS-MT; el repo pesa 1,2 GB en precisión completa) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | pesos en precisión completa (no cuantizados); el formato ONNX permite cuantización posterior con herramientas estándar |
| Idiomas soportados | inglés y portugués (par en-pt; la model card no detalla variantes) |
| Licencia | CC BY 4.0 |
| Formato de pesos | ONNX (`encoder_model.onnx`, `decoder_model_merged.onnx` con past key values), tokenizer y config copiados del original |

## Arquitectura y entrenamiento

La arquitectura es Marian, un transformer encoder-decoder seq2seq clásico diseñado específicamente para traducción automática. El modelo original `Helsinki-NLP/opus-mt-tc-big-en-pt` pertenece a la familia OPUS-MT, entrenada sobre corpus paralelos del proyecto OPUS. La variante "big" emplea un tamaño de modelo mayor que las variantes estándar de OPUS-MT, lo que se traduce en el peso de 1,2 GB del repositorio en precisión completa.

La exportación se realizó con Hugging Face Optimum, tarea `text2text-generation-with-past`, ONNX IR 9, e incluye un decoder fusionado con past key values para acelerar la generación autoregresiva. El autor declara haber verificado la equivalencia con el modelo PyTorch original: mismos token ids y mismas traducciones greedy en frases de prueba. No se aportan datos sobre el volumen de tokens de entrenamiento, composición del dataset ni si hubo ajuste con RLHF/DPO; en la familia OPUS-MT el entrenamiento es supervisado sobre corpus paralelos, sin refuerzo humano declarado.

## Capacidades

- Traducción automática inglés-portugués (y, por simetría de la familia, portugués-inglés si el tokenizer y los tokens de idioma lo permiten; no confirmado en la información disponible).
- Generación de texto seq2seq condicionada a la secuencia de entrada.
- Ejecución offline en cliente mediante transformers.js y ONNX Runtime.
- Inferencia con past key values, lo que reduce el coste computacional por token generado.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No dispone de modo thinking, visión ni audio.
- Capacidad multilingüe limitada estrictamente al par en-pt.

## Casos de uso

- Traducción offline en aplicaciones de escritorio: integración en TTS Voice Studio y apps similares que necesitan traducir texto localmente sin conexión, usando ONNX Runtime en Windows.
- Traducción en navegador con transformers.js: webs o extensiones que procesan texto en el cliente y evitan enviar contenido a servidores externos, útil por privacidad.
- Localización de contenido en pipelines ligeros: traducción de cadenas de interfaz, documentación o correos en-pt dentro de scripts Node.js.
- Preprocesado para TTS multilingüe: traducir texto de entrada al portugués antes de sintetizarlo con un motor de voz en ese idioma.
- Prototipado rápido de funcionalidades de traducción: al ser ONNX y de tamaño moderado, permite validar una idea sin montar infraestructura de GPU.
- Traducción de subtítulos o transcripciones en-pt en herramientas de accesibilidad, con la ventaja de que el modelo cabe en memoria de un equipo convencional.
- Evaluación comparativa de exportaciones ONNX frente al modelo PyTorch original en tareas de traducción acotadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo declara una verificación cualitativa de equivalencia con el modelo PyTorch original (mismos token ids y mismas traducciones greedy en frases de prueba), sin métricas BLEU, COMET ni comparaciones cuantitativas.

## Requisitos de hardware

- VRAM estimada: al pesar 1,2 GB en precisión completa, la inferencia requiere aproximadamente 1,5-2,5 GB de memoria considerando activaciones y overhead de runtime; no confirmado por el autor.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; A100 y H100 son innecesarias para este tamaño, pero funcionarían.
- Cabe en GPU de consumo: sí, en GTX 1650, RTX 3050, RTX 4060 y superiores; también puede ejecutarse en CPU con latencia mayor.
- Opciones de despliegue: ONNX Runtime (incluido transformers.js), Hugging Face Optimum, y potencialmente llama.cpp no aplica (no es un modelo GGUF). vLLM y TGI no soportan directamente Marian ONNX sin conversión.
- Latencia y throughput: no disponibles; al ser un modelo seq2seq pequeño y con past key values, se espera latencia de decenas de milisegundos por frase corta en GPU de consumo, pero es una estimación no verificada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| cjw-apps/opus-mt-tc-big-en-pt-onnx | no disponible (repo 1,2 GB) | no disponible | en-pt | CC BY 4.0 | ONNX |
| Helsinki-NLP/opus-mt-tc-big-en-pt | no disponible | no disponible | en-pt | CC BY 4.0 | PyTorch (safetensors/bin) |
| Helsinki-NLP/opus-mt-en-pt | no disponible | no disponible | en-pt | CC BY 4.0 | PyTorch |
| Modelos NLLB de Meta (p. ej. nllb-200-distilled-600M) | 600 M | 512 tokens aprox. | 200 idiomas | CC BY-NC 4.0 | PyTorch, ONNX disponible |

La comparativa se limita a la familia OPUS-MT porque no se dispone de datos de rendimiento del modelo en cuestión. La principal diferencia frente al original es el formato (ONNX frente a PyTorch) y la orientación a despliegue en cliente; frente a NLLB, la licencia CC BY 4.0 permite uso comercial, mientras que NLLB distilled restringe el uso comercial.

## Limitaciones y advertencias

- Sesgos conocidos: los corpus OPUS provienen de fuentes heterogéneas (textos religiosos, legislativos, web), lo que puede introducir sesgos de dominio y de registro; no documentados en la model card.
- Riesgo de alucinación: en traducción automática seq2seq el riesgo se manifiesta como omisiones, repeticiones o traducciones inventadas en frases ambiguas o fuera de dominio.
- Limitaciones de contexto: no se especifica la longitud máxima de secuencia; los modelos Marian suelen estar limitados a unos cientos de tokens, por lo que textos largos deben segmentarse.
- Cobertura de idioma: solo inglés-portugués; no debe usarse con otros pares sin verificar el comportamiento.
- Licencia: CC BY 4.0 permite uso comercial con atribución; es obligatorio citar a los autores originales (Tiedemann y Thottingal, EAMT 2020) y mantener la licencia.
- Caveat de producción: el repositorio tiene 0 descargas y 0 likes, y fue creado en diciembre de 2026; no hay evidencia de mantenimiento ni de uso en producción. La verificación de equivalencia es cualitativa y no reproducible a partir de la información pública.
- Al ser una exportación ONNX en precisión completa, el consumo de memoria es mayor que el de una versión cuantizada; para entornos con poca RAM conviene cuantizar a int8 con las herramientas de ONNX Runtime.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cjw-apps/opus-mt-tc-big-en-pt-onnx
- Modelo base original: https://huggingface.co/Helsinki-NLP/opus-mt-tc-big-en-pt
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
- Paper de OPUS-MT (Tiedemann y Thottingal, EAMT 2020): referencia bibliográfica incluida en la model card; no se proporciona URL directa en la información disponible.
- Proyecto OPUS: no se proporciona URL en la información disponible.
