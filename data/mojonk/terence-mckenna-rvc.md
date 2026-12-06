# mojonk/terence-mckenna-rvc

## Resumen

Terence McKenna voice model es un modelo de conversion de voz (voice conversion) basado en RVC v2 (Retrieval-based Voice Conversion, version 2) entrenado a 40 kHz. Lo publica el usuario mojonk en Hugging Face y toma como fuente un corpus de 831 clips (41,9 minutos) de grabaciones en solitario de Terence McKenna, concretamente del taller de 1993 titulado *Reveal Novel Realities*. No es un modelo de lenguaje: no genera texto ni razona, sino que transforma una senal de voz de entrada para que suene con el timbre del hablante de referencia.

El modelo se distribuye como un archivo `.pth` (pesos de la red de conversion) junto con un archivo `.index` (indice de caracteristicas para la recuperacion de embeddings de voz), empaquetados en un zip de aproximadamente 0,3 GB. El entrenamiento se realizo en Google Colab Pro+ durante diciembre de 2026, con 160 epocas sobre el corpus citado.

Su relevancia es acotada: se trata de un artefacto de nicho para experimentacion con sintesis y conversion de voz, sin benchmarks publicados, sin pipeline declarado en Hugging Face, sin descargas ni likes en el momento de la consulta, y con una licencia "other" que impide asumir derechos de uso comercial. Es util como referencia tecnica de un flujo RVC v2 completo (dataset, indice, pesos) y como ejemplo de clonacion de voz de un hablante concreto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RVC v2 (Retrieval-based Voice Conversion), basada en HuBERT/ContentVec para extraccion de caracteristicas y decoder tipo VITS; no disponible el detalle exacto de capas |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de audio, no de texto) |
| Tipos de cuantizacion | no disponible; se distribuye en precision de entrenamiento (`.pth`) |
| Idiomas soportados | no disponible (el corpus de entrenamiento es habla en ingles) |
| Licencia | other |
| Formato de pesos | `.pth` (PyTorch) + `.index` (indice de caracteristicas), empaquetados en zip de ~0,3 GB |

## Arquitectura y entrenamiento

El modelo sigue el esquema RVC v2: un extractor de caracteristicas de contenido (tipicamente HuBERT o ContentVec) convierte la voz de entrada en representaciones discretas independientes del timbre; un decoder generativo, con pitch tracking basado en RMVPE, reconstruye la forma de onda objetivo a 40 kHz. El archivo `.index` almacena embeddings de las caracteristicas del hablante de referencia y permite la recuperacion por similitud durante la inferencia, lo que mejora la fidelidad al timbre original.

El entrenamiento se realizo sobre 831 clips que suman 41,9 minutos de habla en solitario, con 160 epocas, en Google Colab Pro+. No se documentan en la model card el numero de tokens de audio, la composicion exacta del dataset, ni si hubo etapas de ajuste fino adicionales. La model card indica ajustes recomendados de inferencia: pitch 0, protect 0.33 y seguimiento de tono RMVPE.

## Capacidades

- Conversion de voz de un hablante de entrada al timbre de Terence McKenna a 40 kHz.
- Preservacion del contenido linguistico y de la prosodia basica de la senal de entrada.
- Control de tono mediante pitch shifting (valor recomendado 0) y seguimiento de tono RMVPE.
- Parametro `protect` (recomendado 0.33) para reducir artefactos en consonantes y segmentos fragiles.
- Recuperacion de embeddings mediante indice `.index` para mejorar la similitud de timbre.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multimodales mas alla del audio.
- No dispone de modo thinking ni de generacion de texto.

## Casos de uso

- Experimentacion en conversion de voz: cargar el `.pth` y el `.index` en un entorno RVC v2 para transformar locuciones propias y evaluar la fidelidad del timbre clonado.
- Doblaje y postproduccion creativa: aplicar el timbre del hablante de referencia a una locucion grabada para proyectos artisticos o educativos, respetando la licencia.
- Investigacion en sintesis de voz: usar el modelo como caso de estudio de un pipeline RVC v2 completo (dataset pequeno, 160 epocas, 40 kHz) para comparar calidad frente a otros hablantes.
- Generacion de contenido divulgativo: recrear el estilo vocal de McKenna en piezas de audio sobre etnobotanica o filosofia, siempre que se cuente con autorizacion y se cumpla la licencia.
- Pruebas de robustez de modelos de deteccion de voz sintetica: emplear el modelo como muestra positiva en evaluaciones de deepfake audio.
- Docencia en procesamiento de audio: demostrar en clase el flujo de extraccion de caracteristicas, entrenamiento y sintesis con RVC v2 usando un corpus de ~42 minutos.
- Prototipado de asistentes de voz con timbre personalizado: integrar el modelo en una demo local (por ejemplo, con el entorno RVC de Python) para validar latencia y calidad antes de invertir en un corpus mayor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; por el tamano del artefacto (0,3 GB) y el esquema RVC v2, es esperable que quepa en GPU de consumo con 4-8 GB de VRAM, aunque no se confirma en la model card.
- GPU recomendadas: no disponibles. El entrenamiento se realizo en Google Colab Pro+, lo que sugiere GPU tipo T4, L4 o A100 en ese entorno.
- Cabe en GPU de consumo: probablemente si (gama RTX 30/40 con suficiente VRAM), sin dato oficial.
- Opciones de despliegue: entorno RVC v2 en Python (inferencia con `.pth` + `.index`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Frecuencia | Dataset | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Terence McKenna RVC (este) | RVC v2 | 40 kHz | 831 clips, 41,9 min | other | Hugging Face, 0 descargas |
| RVC v2 generico (pesos base) | RVC v2 | 40 kHz | no disponible | MIT (segun repositorio upstream) | Repositorios comunitarios |
| Modelos de clonacion zero-shot (p. ej. XTTS) | TTS/VC zero-shot | 24 kHz | corpus multilingue amplio | no disponible | Amplia distribucion |

No se dispone de datos de rendimiento comparado en la informacion proporcionada; la comparativa se limita a caracteristicas estructurales.

## Limitaciones y advertencias

- Licencia "other": no se especifican terminos de uso comercial; debe consultarse al autor antes de cualquier explotacion.
- Sin pipeline declarado en Hugging Face, sin descargas ni likes: no hay validacion comunitaria de la calidad del modelo.
- Dataset muy pequeno (41,9 minutos) y de una unica fuente: riesgo de sobreajuste y de mala generalizacion a voces de entrada muy distintas.
- Entrenado sobre habla en solitario en ingles; el comportamiento con otros idiomas o con ruido de fondo no esta documentado.
- Riesgo de artefactos y de inestabilidad en segmentos con pitch extremo o consonantes dificiles; la model card recomienda `protect` 0.33 para mitigarlo.
- Riesgo etico y legal: la clonacion de la voz de una persona real puede vulnerar derechos de imagen y voz; es imprescindible contar con autorizacion.
- No apto para tareas de texto, razonamiento, codigo o agentes.
- No se documentan sesgos especificos, pero al derivar de un unico hablante el modelo reproduce sus caracteristicas acusticas y no representa diversidad de voces.

## Enlaces

- Hugging Face: https://huggingface.co/mojonk/terence-mckenna-rvc
- Repositorio upstream de RVC (referencia tecnica del esquema v2): no disponible en la informacion proporcionada
- Paper de ContentVec/HuBERT (referencia del extractor de caracteristicas): no disponible en la informacion proporcionada
- Demo o blog del autor: no disponible en la informacion proporcionada
