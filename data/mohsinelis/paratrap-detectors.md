# MohsinElis/ParaTrap-detectors

## Resumen

ParaTrap-detectors es un conjunto de 24 clasificadores binarios para la deteccion de texto generado por maquina, publicados por MohsinElis como artefactos de investigacion asociados al manuscrito *ParaTrap: How One-Sided Paraphrase Augmentation Teaches Machine-Generated Text Detectors to Recognize the Paraphraser*. Cada detector parte del encoder FacebookAI/roberta-base y se entrena con un protocolo de validacion cruzada leave-one-domain-out sobre el corpus RAID (ocho dominios: abstracts, books, news, poetry, recipes, reddit, reviews y wiki).

El objetivo del lanzamiento no es ofrecer un detector listo para produccion, sino permitir la verificacion del hallazgo central del articulo: los detectores entrenados unicamente con parafrasis de textos de maquina aprenden a reconocer al parafraseador (T5) en lugar de la maquina, y terminan marcando como generado texto humano parafraseado. El repositorio ocupa 6,0 GB e incluye los pesos en fp16 de los 24 modelos (tres condiciones de entrenamiento por cada uno de los ocho dominios retenidos, con semilla 42).

La relevancia actual radica en que expone un modo de fallo sistematico en la evaluacion de detectores de texto IA: la mejora aparente en el escenario habitual (solo se reescribe el texto de maquina) se invierte cuando se reescriben ambos textos. El proyecto es de codigo y datos abiertos bajo licencia MIT, con documentacion, codigo de entrenamiento y puntuaciones por texto disponibles publicamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder RoBERTa-base con mean pooling sobre tokens y cabeza de clasificacion Linear(768, 256) + GELU + Dropout(0.2) + Linear(256, 1) |
| Parametros totales | No disponible en la informacion proporcionada (RoBERTa-base como base, sin recuento explicito) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 256 tokens como maximo de entrada; truncado automatico |
| Tipos de cuantizacion | No disponible (los pesos se publican en fp16; no se documentan formatos cuantizados) |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (fp16) y config.json por carpeta de modelo |

## Arquitectura y entrenamiento

Cada detector es un clasificador binario construido sobre el encoder RoBERTa-base. El flujo es: normalizacion de espacios en blanco del texto de entrada, tokenizacion con el tokenizador de FacebookAI/roberta-base, truncado a 256 tokens, mean pooling sobre la secuencia de tokens de salida y una cabeza MLP con Linear(768, 256), GELU, Dropout(0.2) y Linear(256, 1). La salida es un unico logit: valores mas altos indican mayor probabilidad de texto generado por maquina. El entrenamiento usa entropia cruzada binaria, batch size 16, precision mixta y dos GPU NVIDIA T4.

El protocolo experimental es leave-one-domain-out sobre RAID: cada detector se entrena con los otros siete dominios (los 11 generadores de RAID, un texto humano y uno de maquina por documento fuente) y se evalua en el dominio retenido. Existen tres condiciones: `sup` (control, solo textos originales), `aug` (Aug-M, anade parafrasis T5 de los textos de maquina) y `symaug` (Aug-HM, anade parafrasis T5 de los textos humanos y de los de maquina). Los 24 modelos publicados corresponden a las tres condiciones por ocho dominios con semilla 42; el articulo promedia las semillas 42, 1 y 2, y los 641 entrenamientos completos estan disponibles a peticion de los autores.

## Capacidades

- Clasificacion binaria de texto (un logit por entrada) para estimar la probabilidad de que un texto sea generado por maquina.
- Deteccion sobre textos originales de los dominios de RAID (abstracts, books, news, poetry, recipes, reddit, reviews, wiki).
- Evaluacion bajo reescritura con parafraseador T5, con el comportamiento diferenciado documentado para las condiciones `sup`, `aug` y `symaug`.
- Entrada en ingles hasta 256 tokens, con normalizacion de espacios previa al tokenizado.
- Ejecucion con PyTorch y safetensors, sin dependencias de servicios externos.
- No soporta tool calling, function calling, razonamiento multi-paso ni agentes: es un clasificador puro, no un modelo generativo.
- No dispone de capacidades de vision, audio ni modo de pensamiento.

## Casos de uso

- Reproduccion del experimento del articulo: cargar los 24 checkpoints y recalcular las metricas AUROC y la tasa de falsos positivos sobre textos humanos reescritos para verificar el modo de fallo que describe el manuscrito.
- Analisis de sesgo por dominio: comparar las tasas de marcado de textos humanos en cada uno de los ocho dominios retenidos y detectar dominios donde el detector degrada de forma severa.
- Investigacion sobre shortcut learning: usar `aug` y `symaug` como pares controlados para estudiar como la aumentacion con parafraseo induce atajos basados en el estilo del parafraseador.
- Evaluacion de nuevos generadores: puntuar texto producido por generadores no presentes en RAID y medir la caida de AUROC fuera de la distribucion de entrenamiento, truncando las entradas a 256 tokens.
- Construccion de subsets de evaluacion: usar los ficheros de puntuaciones por texto (`scores/<job id>.jsonl.gz`) del dataset ParaTrap para seleccionar ejemplos dificiles y entrenar un clasificador posterior.
- Docencia e investigacion metodologica: ilustrar en seminarios por que la evaluacion de detectores debe incluir el escenario donde se reescriben ambos lados, no solo el texto de maquina.

## Benchmarks y rendimiento

Media sobre los ocho dominios retenidos, textos de test de RAID, reescritor T5, calculada a partir de `results/metrics.csv` del repositorio de codigo:

| Condicion | AUROC, textos originales | AUROC, maquina reescrita | AUROC, ambos reescritos | Textos humanos reescritos marcados |
|---|---:|---:|---:|---:|
| Control (`sup`) | 0,910 | 0,905 | 0,824 | 16,1 % |
| Aug-M (`aug`) | 0,941 | 0,982 | 0,780 | 56,9 % |
| Aug-HM (`symaug`) | 0,924 | 0,886 | 0,873 | 7,9 % |

La ultima columna indica el porcentaje de textos humanos reescritos con T5 que se marcan como generados al fijar el umbral que marca el 5 % de los textos humanos originales de test. Aug-M obtiene el mejor resultado cuando solo se reescribe el texto de maquina y el peor cuando se reescriben ambos. El articulo reporta medias sobre tres semillas con intervalos bootstrap. No se publican resultados de MMLU, HumanEval ni GSM8K, ya que el modelo no es generativo.

## Requisitos de hardware

- Inferencia: cada detector es una RoBERTa-base (aproximadamente 125 millones de parametros) con pesos fp16, por lo que el uso de VRAM es de unos pocos cientos de MB por modelo; no se proporciona medicion exacta en la informacion disponible.
- Es viable en GPU de consumo como RTX 3060, RTX 4070 o RTX 4090, asi como en CPU para lotes pequenos.
- El entrenamiento documentado se realizo con 2x NVIDIA T4 en precision mixta, batch size 16.
- Opciones de despliegue: PyTorch con `safetensors` y el codigo de `ParaTrap/src` (`build_model`, `norm`); al ser una arquitectura RoBERTa-base estandar, los pesos son convertibles a formatos habituales, aunque no se documentan scripts de exportacion a GGUF, vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada. Con entradas de 256 tokens maximo y un encoder base, el coste por inferencia es bajo, pero no hay cifras medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ParaTrap-detectors (`aug`, semilla 42) | RoBERTa-base, sin recuento explicito | 256 tokens | Deteccion de texto IA | MIT | Hugging Face, abierto |
| ParaTrap-detectors (`symaug`, semilla 42) | RoBERTa-base, sin recuento explicito | 256 tokens | Deteccion de texto IA | MIT | Hugging Face, abierto |
| Detectores de RAID de referencia | No disponible | No disponible | Deteccion de texto IA | No disponible | Referencia en el articulo de RAID |
| Detectores basados en RoBERTa-base de terceros | No disponible | No disponible | Deteccion de texto IA | No disponible | No disponible |

No se dispone en la informacion proporcionada de resultados de benchmarks de los modelos alternativos, por lo que la comparacion cuantitativa con ellos no esta disponible.

## Limitaciones y advertencias

- Artefactos de investigacion, no productos: el autor indica explicitamente que no deben usarse para acusar a nadie de usar un modelo de lenguaje ni para calificar personas o tomar decisiones sobre ellas.
- Sesgos documentados: con un umbral fijado en los dominios de entrenamiento se marcan entre el 22 % y el 32 % de los textos humanos originales de un dominio no visto; la tasa de marcado difiere entre grupos de escritores. En ensayos emparejados de PERSUADE 2.0 marcaron con menos frecuencia los ensayos de estudiantes de ingles que los de otros estudiantes, lo que no demuestra equidad en otros contextos.
- Aug-M produce falsos positivos masivos sobre texto humano reescrito (56,9 % en la tabla), que es precisamente el fallo que el articulo documenta.
- Solo ingles; entradas de mas de 256 tokens se truncan, lo que puede perder la senal en documentos largos.
- Comportamiento no validado con generadores, dominios o parafraseadores distintos de los de RAID.
- Licencia MIT: permite uso comercial sin restricciones tecnicas, pero el uso responsable queda condicionado por las advertencias del autor sobre aplicaciones sobre personas.
- Acceso parcial: los 641 entrenamientos completos con las semillas 1 y 2 no estan en el repositorio; deben solicitarse a los autores.
- No se documentan cuantizaciones ni scripts de despliegue en servidores de inferencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MohsinElis/ParaTrap-detectors
- Copia del dataset (datos, reescrituras y puntuaciones por texto): https://huggingface.co/datasets/MohsinElis/ParaTrap
- Dataset RAID: https://huggingface.co/datasets/liamdugan/raid
- Modelo base: https://huggingface.co/FacebookAI/roberta-base
- Repositorio de codigo: https://github.com/MIHMahmudEli/ParaTrap
