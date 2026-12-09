# klohdfhk/ethiopian-language-translation-ai

## Resumen

Ethiopian Language Translation AI es un adaptador LoRA de traducción bidireccional amárico-inglés construido sobre el modelo multilingüe facebook/m2m100_418M. Lo desarrolla el usuario klohdfhk como artefacto experimental de portafolio, no como un traductor listo para producción. Resuelve el problema de la baja calidad de traducción del amárico, un idioma de bajos recursos, mediante un ajuste fino ligero sobre el modelo base MIT.

El adaptador tiene rango 8 y alpha 16, se entrenó con 1407 pares alineados del corpus FLEURS y se evaluó sobre 296 pares de test reservados. La mejora es asimétrica: la dirección amárico-inglés gana de forma clara (de 6,11 a 10,67 BLEU), mientras que inglés-amárico sigue en puntuaciones muy bajas (0,47 BLEU) y su intervalo de confianza incluye el cero, por lo que no se puede afirmar una mejora real en esa dirección.

Es relevante ahora por su transparencia metodológica: documenta intervalos bootstrap, un gate de liberación macro y limita explícitamente su uso a investigación y exploración con revisión humana. El tamaño del repositorio es de 0,0 GB porque solo contiene los pesos del adaptador, no el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (M2M100) con adaptador LoRA |
| Parametros totales | 418M (modelo base M2M100); adaptador LoRA no cuantificado en la informacion |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (generacion limitada a 128 tokens nuevos) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | am (amárico), en (inglés) |
| Licencia | cc-by-4.0 (adaptador); modelo base MIT |
| Formato de pesos | safetensors (PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo base es M2M100, un transformer encoder-decoder multilingüe de 418M parámetros. Sobre él se aplica un adaptador PEFT LoRA de rango 8 y alpha 16, entrenado en ambas direcciones de traducción con 1407 pares alineados procedentes de los subconjuntos `am_et` y `en_us` de Google FLEURS (revisión `70bb2e84b976b7e960aa89f1c648e09c59f894dd`). El entrenamiento se ejecutó solo en CPU con PyTorch, semilla aleatoria fija y una única época efectiva: aunque se solicitaron dos épocas, la ejecución no dejó un informe final limpio y no se reclama checkpoint de época 2. El checkpoint base es `facebook/m2m100_418M` en el commit `55c2e61bbf05dfb8d7abccdc3fae6fc8512fd636`.

La evaluación e inferencia usan decodificación con dos haces (beam search) y un límite de 128 tokens generados. Los identificadores de frase repetidos se deduplicaron y los identificadores en conflicto se excluyeron. No se aplicó RLHF ni DPO; el ajuste es puramente supervisado sobre pares de traducción. La innovación destacable no es arquitectónica sino metodológica: el autor publica intervalos de confianza bootstrap pareados y un gate de liberación macro que exige mejora en validación, un límite inferior bootstrap positivo y no más de 2 puntos de caída en ninguna dirección.

## Capacidades

- Traducción de texto bidireccional entre amárico e inglés.
- Traducción sobre frases cortas de habla leída (el corpus FLEURS deriva de lectura de frases).
- Ajuste ligero sobre un modelo multilingüe, lo que permite reutilizar el tokenizador y la arquitectura M2M100.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidades multilingües limitadas a los dos idiomas declarados (am, en); el modelo base soporta más idiomas, pero el adaptador solo se entrenó para este par.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Investigación en traducción de bajos recursos: sirve como línea base reproducible para comparar técnicas de adaptación (LoRA, fine-tuning completo, destilación) sobre amárico-inglés con el mismo conjunto de test de 296 pares.
- Exploración de traducción amárico-inglés con revisión humana: es la dirección con mejora demostrada (chrF++ de 27,98 a 33,91), adecuada para borradores que un hablante nativo revisa antes de publicar.
- Prototipado de pipelines de traducción en entornos con recursos limitados: al ser un adaptador sobre 418M parámetros, se puede ejecutar en CPU y encajar en flujos de experimentación sin GPU dedicada.
- Evaluación de metodología de liberación de modelos: el gate macro y los intervalos bootstrap sirven como ejemplo de cómo documentar mejoras estadísticamente defendibles en modelos pequeños.
- Docencia y formación: útil para demostrar el flujo PEFT + transformers + evaluación SacreBLEU/chrF++ con datos reales de FLEURS.
- Generación de subtítulos o transcripciones bilingües de frases cortas en contextos de bajo riesgo, siempre con revisión posterior.
- No es adecuado para atención al cliente automatizada, traducción jurídica, médica ni financiera, ni para conversación espontánea o terminología especializada.

## Benchmarks y rendimiento

Puntuaciones corpus SacreBLEU / chrF++ (0-100, mayor es mejor), con una referencia por frase, sobre 296 pares alineados del test reservado de FLEURS:

| Enfoque | Inglés → Amárico BLEU / chrF++ | Amárico → Inglés BLEU / chrF++ |
|---|---:|---:|
| M2M100 zero-shot | 0,32 / 6,71 | 6,11 / 27,98 |
| M2M100 + adaptador LoRA | 0,47 / 7,29 | 10,67 / 33,91 |

Ganancia media de chrF++ sobre zero-shot: +3,26 puntos; IC bootstrap pareado al 95 %: [2,57; 3,87]. IC pareados por dirección para chrF++: inglés→amárico [-0,19; +1,28] (incluye el cero); amárico→inglés [+4,84; +7,10]. La puntuación absoluta inglés→amárico es muy baja y su intervalo no establece una ganancia. Estas métricas de solapamiento automático no son juicios humanos de significado, fluidez o seguridad.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el modelo base de 418M en fp32 ocupa aproximadamente 1,7 GB de pesos, pero el adaptador no declara requisitos.
- GPU recomendadas: no disponible; el entrenamiento se realizó únicamente en CPU, lo que sugiere que la inferencia también es viable en CPU.
- Cabe en GPU de consumo: previsiblemente sí, dado el tamaño del modelo base, aunque no se documenta una prueba concreta.
- Opciones de despliegue: PEFT + transformers (flujo documentado en la model card); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Enfoque |
|---|---|---|---|---|---|
| Este adaptador (M2M100 + LoRA) | 418M base + LoRA r8 | no disponible | am, en | cc-by-4.0 | Ajuste ligero sobre M2M100 |
| facebook/m2m100_418M | 418M | no disponible | multilingüe | MIT | Modelo base zero-shot |
| NLLB-200 (Meta) | 600M–54B según variante | no disponible | 200 idiomas | CC-BY-NC (variantes grandes) | Traducción multilingüe |
| Helsinki-NLP/opus-mt (am-en) | ~77M | no disponible | am, en | varía según par | MarianMT por par de idiomas |

La comparación cuantitativa con NLLB u OPUS-MT no está disponible en la información proporcionada; solo se dispone de la comparación interna frente al M2M100 zero-shot.

## Limitaciones y advertencias

- Artefacto experimental de portafolio: no es un traductor de producción ni está certificado por humanos.
- Los datos son escasos (1407 pares de entrenamiento, 296 de test), derivados de habla leída y frases cortas de benchmark.
- No representa conversación espontánea, variación dialectal, cambio de código, actualidad ni terminología especializada.
- La dirección inglés→amárico tiene una puntuación absoluta muy baja (0,47 BLEU) y su intervalo de confianza incluye el cero; no se puede afirmar mejora en esa dirección.
- Solo hay una referencia por frase en el test y no se ha realizado revisión humana de calidad ni evaluación externa independiente.
- Riesgo de alucinación y de traducciones incorrectas en contextos médicos, legales, financieros o de emergencia; el autor prohíbe su uso como única fuente en decisiones consecuentes.
- Sesgos conocidos: no documentados explícitamente, pero heredados del corpus FLEURS y del modelo base M2M100.
- La licencia del adaptador es CC BY 4.0, lo que exige atribución; el modelo base es MIT, pero la model card original no enumera completamente el estado de derechos de todos los corpus de entrenamiento originales, lo que constituye una limitación de procedencia upstream.
- El checkpoint base no se incluye en el repositorio; hay que descargarlo por separado y respetar sus términos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/klohdfhk/ethiopian-language-translation-ai
- Modelo base: https://huggingface.co/facebook/m2m100_418M
- Repositorio de código: https://github.com/bereket-web/ethiopian-language-translation-ai
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
- Revisión del dataset: https://huggingface.co/datasets/google/fleurs/tree/70bb2e84b976b7e960aa89f1c648e09c59f894dd
- Paper FLEURS: https://arxiv.org/abs/2205.12446
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
