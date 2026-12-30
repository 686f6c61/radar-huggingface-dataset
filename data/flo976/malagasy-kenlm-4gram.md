# Flo976/malagasy-kenlm-4gram

## Resumen

Malagasy 4-gram (KenLM) es un modelo de lenguaje estadístico de nivel de palabra para malgache, publicado por el usuario Flo976. No es una red neuronal: es un n-grama de orden 4 construido con KenLM sobre 17,4 millones de palabras, pensado específicamente para integrarse como módulo de decodificación en un sistema de reconocimiento automático del habla (ASR) basado en CTC. Su función es corregir y desambiguar las hipótesis del modelo acústico Flo976/w2v-bert-malagasy durante la búsqueda en haz.

La relevancia práctica del modelo es acotada pero concreta: reduce la tasa de error de palabra (WER) del ASR asociado de un 12,34 % a un 12,04 % en enunciados cortos y de un 10,70 % a un 9,34 % en clips de duración completa, siempre que se le pasen log-probabilidades y se vuelvan a unir los apóstrofos tras la decodificación. El repositorio ocupa unos 0,1 GB e incluye el binario KenLM (89 MB, trie cuantizado a 8 bits) y una lista de 478.401 unigramas.

El modelo resulta relevante para quienes trabajan en tecnologías del habla para lenguas de bajos recursos: ofrece una mejora medible con muy poca huella de memoria y bajo licencia CC-BY-SA-3.0, limpia y derivada de Wikipedia en malgache, a diferencia de versiones posteriores del mismo autor que incorporan texto web sin licencia única.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | N-grama de palabras con KenLM (trie, cuantizacion de 8 bits) |
| Parametros totales | No aplica (modelo estadistico; 478.401 unigramas, orden 4) |
| Parametros activos | No aplica |
| Longitud de contexto | No disponible (ventana de 4 palabras) |
| Tipos de cuantizacion | Cuantizacion de 8 bits del trie (`build_binary -q 8 -b 7 -a 256 trie`) |
| Idiomas soportados | Malgache (mg) |
| Licencia | CC-BY-SA-3.0 |
| Formato de pesos | Binario KenLM (`mg_4gram.bin`, 89 MB) y texto plano (`unigrams.txt`) |

## Arquitectura y entrenamiento

El modelo es un n-grama de orden 4 a nivel de palabra, construido con las herramientas de KenLM y el comando `lmplz -o 4 --prune 0 0 1 1`, seguido de `build_binary -q 8 -b 7 -a 256 trie`. No hay red neuronal ni atención: la "arquitectura" es una tabla de frecuencias con suavizado de Kneser-Ney y poda selectiva, almacenada en un trie cuantizado para reducir memoria. El corpus de entrenamiento suma 17,4 millones de palabras normalizadas exactamente como la salida del ASR: minúsculas, sin puntuación, apóstrofos y guiones conservados dentro de palabra y números en dígitos.

Las fuentes son dos: Wikipedia en malgache a través de `ffatty/plaintext-wikipedia-full-malagasy` (16,5 M de palabras, CC-BY-SA-3.0) y las transcripciones del split de entrenamiento de `badrex/malagasy-speech-full` (0,9 M de palabras, licencia no declarada en el Hub). No se usaron transcripciones de validación ni de test. Una comprobación posterior detectó que 77 de los 3.101 clips de test (75 de 3.099 en validación) comparten al menos una secuencia de 8 palabras con alguna línea del corpus, aunque ninguna línea del corpus coincide con una referencia completa; el impacto en las métricas no se midió. La versión 2 del modelo elimina esas coincidencias. No hubo entrenamiento con RLHF ni ajuste por preferencias, al tratarse de un modelo estadístico sin parámetros entrenables más allá de los recuentos.

## Capacidades

- Puntuación de secuencias de palabras en malgache mediante log-probabilidades condicionales.
- Rescoring y decodificación en haz de salidas CTC en ASR (integración con `pyctcdecode`).
- Modelo de lenguaje auxiliar para sistemas de reconocimiento del habla con `beam_width=100`.
- Restricción del vocabulario activo a 478.401 formas vistas al menos dos veces, lo que filtra errores ortográficos del ASR.
- No es un modelo generativo: no produce texto libre ni hace chat, razonamiento, código, matemáticas ni visión.
- No soporta tool calling ni función de agentes.
- Sin capacidades multilingües: únicamente malgache.
- Manejo explícito de apóstrofos malgaches tras la decodificación (`amin' ny` → `amin'ny`), lo que añade 0,24 puntos de mejora en enunciados cortos.
- Hiperparámetros ajustados: α = 0,3 y β = −1,0 para enunciados de 10 s o menos; β = 0,0 para clips de mayor duración.

## Casos de uso

- Transcripción de audio en malgache con mejora del WER: usar el modelo como decodificador externo de `Flo976/w2v-bert-malagasy` con `pyctcdecode` y `beam_width=100`, pasando log-probabilidades (log-softmax) en lugar de logits sin procesar, lo que baja el WER de 12,34 % a 12,04 % en enunciados cortos.
- Segmentos largos de audio (clips completos): aplicar β = 0,0 en lugar de −1,0 y obtener la mejora de 10,70 % a 9,34 % en WER, adecuado para transcripción de entrevistas o discursos continuos.
- Integración en pipelines de subtitulado: el tamaño de 89 MB permite empaquetar el decodificador dentro de aplicaciones de subtítulos sin apenas coste de memoria, combinado con un modelo acústico que acepte CTC.
- Filtrado de hipótesis en sistemas de comandos por voz: la lista de unigramas y la restricción de vocabulario a formas vistas al menos dos veces reducen la inserción de palabras espurias en salidas cortas.
- Normalización y rescoring en evaluación de motores ASR: dado que solo se entrena sobre texto de Wikipedia y transcripciones de entrenamiento, sirve como referencia reproducible para comparar configuraciones de decodificación sobre el conjunto de prueba.
- Aplicación de bajo consumo en dispositivos: un n-grama cuantizado a 8 bits opera en CPU sin GPU, útil en entornos con memoria restringida donde no cabe un modelo neuronal de lenguaje para rescoring.
- Experimentos de ablación con licencia limpia: cuando se necesita una licencia única y explícita (CC-BY-SA-3.0) en vez de licencias mixtas derivadas de texto web, esta versión es la adecuada frente a la v2 o la v3 del autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Sí existen mediciones de WER reportadas por el autor para la combinación con `Flo976/w2v-bert-malagasy`:

| Medicion | Sin LM | Con LM |
|---|---|---|
| Enunciados cortos (version 3, dic. 2026) | 12,34 % | 12,04 % |
| Clips de duración completa (version 3, dic. 2026) | 10,70 % | 9,34 % |
| Enunciados cortos (version 1 del modelo acustico, logits crudos) | 14,3 % | 13,6 % |
| Clips de duración completa (version 1, logits crudos) | 12,0 % | 10,6 % |

Comparaciones citadas por el autor: la versión de 134 M de palabras `Flo976/malagasy-kenlm-4gram-v2` alcanza 11,48 % y 8,93 %, y la v3 añade diez variedades regionales e incluye texto web sin licencia única.

## Requisitos de hardware

- Inferencia en CPU: el modelo no requiere GPU; el binario KenLM de 89 MB se carga en memoria y trabaja habitualmente con presupuestos de unos pocos cientos de megabytes al decodificar en haz.
- VRAM estimada: no disponible; al no ser una red neuronal no consume VRAM si se ejecuta en CPU, y no se reportan cifras para ejecución en GPU.
- GPU recomendadas: no disponible; no es un modelo que se ejecute en GPU de forma nativa.
- Cabe en cualquier equipo consumer o incluso en dispositivos con memoria limitada: el repositorio completo ocupa 0,1 GB.
- Opciones de despliegue: KenLM en C++ con bindings de Python (`pyctcdecode`) junto al procesador y modelo acústico de `transformers`; no hay soporte nativo descrito para vLLM, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles; el autor solo indica que anchos de haz de 300 y 500 no aportaron mejora frente a 100 en pruebas previas sobre clips completos.

## Comparativa con modelos similares

| Modelo | Orden / tamano | Palabras de entrenamiento | Licencia | Observaciones |
|---|---|---|---|---|
| Flo976/malagasy-kenlm-4gram | N-grama 4, 89 MB | 17,4 M | CC-BY-SA-3.0 | Version con licencia limpia; WER 12,04 % y 9,34 % |
| Flo976/malagasy-kenlm-4gram-v2 | N-grama 4 | 134 M | No confirmada en la informacion | WER 11,48 % y 8,93 %; elimina posibles solapamientos con test y validacion |
| Flo976/malagasy-kenlm-4gram-v3 | No especificado (incluye diez variedades regionales) | No disponible | Sin licencia unica (incluye texto web) | Acompaña a la version 4 del modelo acustico |

No hay otros modelos de lenguaje en malgache de nivel n-grama citados en la información disponible para una comparación más amplia.

## Limitaciones y advertencias

- Riesgo de sesgo de corpus: entrenado principalmente con Wikipedia en malgache (16,5 M de palabras), lo que puede infrarepresentar registros coloquiales, técnicos o regionales del idioma.
- Potencial contaminación leve del benchmark: 77 de 3.101 clips de test y 75 de 3.099 de validación comparten al menos una secuencia de 8 palabras con líneas del corpus; el autor señala que el efecto es probablemente pequeño pero no lo midió.
- Licencia share-alike: CC-BY-SA-3.0 obliga a compartir igual los derivados del modelo de lenguaje; el modelo acústico `Flo976/w2v-bert-malagasy` tiene una licencia distinta (CC-BY-4.0).
- Las transcripciones del split de entrenamiento de `badrex/malagasy-speech-full` no tienen licencia declarada en el Hub, lo que conviene revisar antes de uso comercial.
- El modelo no generaliza fuera del malgache ni detecta vocabulario fuera de su lista de 478.401 formas vistas al menos dos veces.
- Requiere pasar log-probabilidades (log-softmax) y no logits crudos: con logits crudos las puntuaciones empeoran 0,2 puntos en enunciados cortos.
- El ajuste de α y β depende de la duración del audio; usar los valores por defecto sin segmentar por duración reduce la mejora.
- `pyctcdecode` 0.5.0 declara `numpy<2` aunque funciona con numpy 2; puede requerir `pip install --no-deps pyctcdecode pygtrie` si hay conflicto de dependencias.
- Sin integración nativa con servidores de inferencia habituales como vLLM, Ollama o TGI.
- El modelo no es generativo y no debe usarse para tareas de chat, razonamiento, código ni visión.

## Enlaces

- Hugging Face: https://huggingface.co/Flo976/malagasy-kenlm-4gram
- Modelo acustico asociado: https://huggingface.co/Flo976/w2v-bert-malagasy
- Version v2: https://huggingface.co/Flo976/malagasy-kenlm-4gram-v2
- Version v3: https://huggingface.co/Flo976/malagasy-kenlm-4gram-v3
- Dataset de Wikipedia en malgache: https://huggingface.co/datasets/ffatty/plaintext-wikipedia-full-malagasy
- Dataset de voz malgache: https://huggingface.co/datasets/badrex/malagasy-speech-full
- Proyecto Milo Voice: https://github.com/Flo976/milo
- Repositorio KenLM: https://github.com/kpu/kenlm/archive/master.zip
- Perfil del autor: https://huggingface.co/Flo976
