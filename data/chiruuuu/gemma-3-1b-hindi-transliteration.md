# chiruuuu/gemma-3-1b-hindi-transliteration

## Resumen

`chiruuuu/gemma-3-1b-hindi-transliteration` es un adaptador LoRA de rango 16 entrenado sobre `google/gemma-3-1b-it` para transliteración bidireccional entre escritura latina (romanización) y devanagari en hindi, manteniendo el idioma sin traducirlo. El autor es `chiruuuu` y el repositorio contiene únicamente el adaptador y los ajustes de puntuación (0,1 GB); el modelo base debe descargarse por separado.

El problema que resuelve es la conversión de texto hindi entre sistemas de escritura, un paso habitual en normalización de entradas para usuarios que escriben en romanización informal, en pipelines de búsqueda, en sistemas de voz o en la preparación de corpus. A diferencia de un fine-tuning completo, el adaptador se aplica sobre un modelo de 1B de parámetros, lo que reduce los requisitos de memoria y permite ejecutarlo en GPU de consumo.

El modelo es relevante por su enfoque híbrido: para palabras individuales combina expansión de candidatos con reordenación fonética y probabilidades del modelo; para frases completas utiliza generación voraz sobre el mensaje entero. Los resultados publicados en el conjunto de test de Dakshina Hindi son modestos (43,40 % de precisión por palabra en romanización a hindi y 29,60 % de WER en frases), por lo que debe considerarse una base experimental más que un sistema listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 3 1B IT) con adaptador LoRA de rango 16 sobre proyecciones de atención y MLP |
| Parametros totales | No disponible (adaptador LoRA sobre un modelo base de 1B; el tamaño del adaptador no se detalla) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el repositorio solo publica pesos del adaptador en safetensors) |
| Idiomas soportados | Hindi (`hi`) únicamente |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); el modelo base se descarga aparte |

## Arquitectura y entrenamiento

El adaptador se entrena mediante LoRA de rango 16 sobre las proyecciones de atención y de MLP de `google/gemma-3-1b-it`. El entrenamiento utiliza los datos de palabras en hindi de Dakshina y la partición de entrenamiento de las frases de desarrollo; la partición de test se reserva para evaluación. No se especifican el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de alineación como RLHF o DPO.

La innovación principal está en la inferencia, no en la arquitectura. Para palabras sueltas, el sistema genera cinco hipótesis (*beams*), las puntúa combinando similitud fonética con las probabilidades del modelo y selecciona una única respuesta; los coeficientes de esa combinación están congelados en el repositorio de GitHub. Para frases, se introduce el mensaje completo en un prompt y se decodifica de forma voraz (*greedy*), aprovechando que el modelo lea el contexto para desambiguar romanizaciones. La model card cita técnicas de *beam search*, reordenación fonética y *sampling* adaptativo como inspiración metodológica.

## Capacidades

- Transliteración palabra a palabra en ambos sentidos: romanización a devanagari (`namaste` → नमस्ते) y devanagari a romanización (घर → `ghar`).
- Transliteración de frases completas con contexto, resolviendo ambigüedades de transcripción a partir del mensaje entero (`main ghar mein hoon` → मैं घर में हूँ।).
- Reordenación de candidatos mediante similitud fonética combinada con probabilidades del modelo para palabras aisladas.
- Generación voraz para frases (sin *beam search* en ese modo).
- Capacidad multilingüe limitada al hindi; no hay evaluación de otros idiomas.
- No se documentan capacidades de *tool calling*, agentes, razonamiento multi-paso, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Normalización de entradas de usuario: convertir romanización informal en hindi (`main ghar mein hoon`) a devanagari antes de indexar o buscar en una base de datos; el modelo resuelve ambigüedades usando el contexto de la frase, aunque la precisión en test es del 29,60 % de WER, por lo que conviene revisión humana.
- Transcripción de nombres propios y topónimos: la combinación de candidatos fonéticos y probabilidades del modelo es útil para enriquecer diccionarios de entidades; la precisión por palabra es del 43,40 % en romanización a hindi, adecuada solo como sugerencia inicial.
- Preparación de corpus para entrenamiento de modelos en hindi: convertir texto en romanización a devanagari de forma masiva para unificar el formato de los datos; es necesario un filtro de calidad posterior.
- Sistemas de teclado o entrada por voz en hindi: ofrecer al usuario la escritura en devanagari a partir de lo tecleado o dictado en romanización, aprovechando el adaptador en GPU de consumo.
- Anonimización o búsqueda en registros con romanización mixta: transliterar a una forma canónica antes de aplicar reglas de concordancia, con revisión de los casos marcados como ambiguos.
- Evaluación comparativa de técnicas de transliteración: el repositorio publica código de inferencia y métricas en Dakshina, lo que permite reproducir el pipeline de *beams* + reordenación fonética como referencia para experimentos.
- Integración en pipelines de correo o chat para convertir mensajes con mezcla de scripts antes de pasarlos a un modelo mayor; el coste de 1B de parámetros facilita desplegarlo como preprocesador.

## Benchmarks y rendimiento

Resultados publicados en el conjunto de test de Dakshina Hindi:

| Direccion | Word accuracy | Word CER | Sentence WER | Sentence CER |
|---|---:|---:|---:|---:|
| Romanizacion → Hindi | 43,40 % | 19,58 % | 29,60 % | 18,92 % |
| Hindi → Romanizacion | 69,76 % | 7,36 % | 36,64 % | 15,08 % |

Las puntuaciones por palabra incluyen expansión de candidatos para la entrada romanizada y reordenación en ambos sentidos; las puntuaciones de frase usan decodificación voraz. No hay comparación con otros modelos en la información disponible.

## Requisitos de hardware

- El adaptador ocupa 0,1 GB; el modelo base Gemma 3 1B IT se descarga aparte y sus requisitos de memoria no están detallados en la información disponible.
- Por el tamaño del modelo base (1B de parámetros), es razonable esperar que quepa en GPU de consumo con cuantización de 4 u 8 bits, pero el repositorio no publica configuraciones de cuantización ni requisitos de VRAM verificados.
- La inferencia se documenta para entornos con CUDA y acceso al modelo base; no se indican alternativas de despliegue como llama.cpp, Ollama, vLLM o TGI.
- No se han publicado medidas de latencia ni de throughput.
- El código de inferencia se instala como paquete de Python desde GitHub (`pip install git+https://github.com/beura-chirantan/gemma-hindi-transliteration.git@4ff46c0`) y requiere autenticación con `hf auth login`.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparaciones con otros modelos de transliteración ni con otros adaptadores sobre Gemma 3 1B.

## Limitaciones y advertencias

- Precisión limitada: 43,40 % de exactitud por palabra en romanización a hindi y 29,60 % de WER en frases; no es adecuado para producción sin revisión humana.
- Las abreviaturas informales y los identificadores pueden requerir revisión, según el propio autor.
- La evaluación cubre únicamente hindi; no se conoce su comportamiento en otras lenguas índicas ni en código mixto con mayúsculas o números.
- La licencia no está declarada en el repositorio, por lo que las condiciones de uso comercial son inciertas; hay que consultar la licencia del modelo base Gemma 3 1B IT por separado.
- El repositorio solo publica el adaptador y los ajustes de puntuación; el modelo base está restringido o requiere el proceso de acceso correspondiente y debe descargarse aparte.
- No hay información sobre sesgos, riesgo de alucinación, cuantizaciones soportadas ni longitud de contexto.
- Depende de un repositorio externo de GitHub para la recuperación por *beams* y los coeficientes congelados; su mantenimiento no está garantizado.
- El uso de la etiqueta de cómputo `arxiv:2503.19786` indica dependencia del informe técnico de Gemma 3, pero no se documenta compatibilidad con otras versiones de Gemma.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/chiruuuu/gemma-3-1b-hindi-transliteration
- Código de inferencia: https://github.com/beura-chirantan/gemma-hindi-transliteration
- Script de inferencia: https://github.com/beura-chirantan/gemma-hindi-transliteration/blob/main/hindi/inference.py
- Modelo base: https://huggingface.co/google/gemma-3-1b-it
- Dataset Dakshina: https://github.com/google-research-datasets/dakshina
- Artículo Dakshina: https://aclanthology.org/2020.lrec-1.294/
- Informe técnico de Gemma 3: https://arxiv.org/abs/2503.19786
- LoRA: https://arxiv.org/abs/2106.09685
- Terminología de informedía y pautas: https://arxiv.org/abs/1909.06434
- Guía de optimización Sorrey<>: https://arxiv.org/pdf/1712.05690#page=7
- Repetición basada en memoria adaptativa: https://arxiv.org/abs/2404.12526
- Búsqueda por haces GNMT: https://arxiv.org/pdf/1609.08144#page=12
