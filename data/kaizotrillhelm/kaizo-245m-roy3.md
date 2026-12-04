# KaizoTrillhelm/kaizo-245m-roy3

## Resumen

Kaizo 245M (ROY3) es un modelo de lenguaje compacto de aproximadamente 246,5 millones de parametros, desarrollado por el usuario KaizoTrillhelm y distribuido en el formato propietario ROY3 (extension `.roy3`). Esta especializado en la generacion de codigo Three.js, descripciones de escenas y contenido web de estilo compacto, y se presenta como el export mas reciente del trabajo de finalizacion ejecutado en GPUs H100 entre el 29 y el 30 de noviembre de 2026.

El modelo emplea una arquitectura transformer con atencion multi-cabeza (20 cabezas, 4 cabezas KV), dimension oculta de 1280, 18 capas y una receta de entrenamiento con tres pasadas de pesos compartidos (shared-weight loop). Incorpora RoPE elastico que, segun la model card, permite extender el contexto en vivo hasta 1.048.576 tokens, aunque el contexto nominal de entrenamiento es de 8192 tokens. El vocabulario es de 8192 tokens con tokenizador BPE.

Su relevancia es limitada y muy especifica: no es un checkpoint compatible con Transformers ni con safetensors, sino que requiere el runtime propietario Evelyn ROY3 (JavaScript o motor hibrido CPU/GPU en Python). Esta pensado para inferencia local y offline en el ambito del proyecto "Personal Story Universe / Atlantis", y para investigacion sobre transformers pequenos con bucles de pesos compartidos. No debe confundirse con un modelo de codigo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con 3 pasadas de pesos compartidos (shared-weight loop), RoPE elastico, activacion ReLU², "Banach gamma 0.75" en todas las capas |
| Parametros totales | ~246,5M (pesos de 247.215.434 bytes) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Entrenamiento nominal 8192; en vivo hasta 1.048.576 (limitado por hardware) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | other (artefacto del proyecto Personal Story Universe / Atlantis; contacto con el autor para redistribucion) |
| Formato de pesos | `.roy3` (magic `ROY3`, CRC32 `561ee835`); tokenizador `quartet_vocab8192_bpe.json` |
| Dimension del modelo (D) | 1280 |
| Capas (L) | 18 |
| Cabezas de atencion (H) | 20 |
| Cabezas KV | 4 |
| Dimension feed-forward (HID) | 3584 |
| Vocabulario | 8192 (BPE) |
| Optimizador de entrenamiento | Muon (+ AdamW para embeddings, norms y heads) |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only con 18 capas, dimension 1280, 20 cabezas de atencion y 4 cabezas KV (atencion con query grouping), feed-forward de 3584 y activacion ReLU al cuadrado. La innovacion principal es la receta de "shared-weight loop": el modelo aplica tres pasadas de inferencia y entrenamiento reutilizando los mismos pesos, lo que aumenta la profundidad efectiva sin incrementar el numero de parametros. Emplea RoPE elastico para extender el contexto en vivo mas alla del contexto nominal de entrenamiento, y una regularizacion denominada "Banach" con gamma 0.75 aplicada en todas las capas.

El entrenamiento de finalizacion partio del checkpoint de la manana (2xH100) y anadio cuatro epocas sobre el corpus `kaizo_245m_deep_clean.jsonl`, que combina filas Kaizo limpias, filas composicionales y una mezcla de texto Three.js / escenas / GLB (CCORE). El total de tokens vistos fue de aproximadamente 85,6 millones, es decir, unos 0,35 tokens por parametro. Se uso bf16, SDPA, length bucketing, z-loss y unlikelihood-rep de 0,04. La perdida de entrenamiento bajo de 0,291 a 0,157, y en el conjunto de validacion (1711 filas) se obtuvo `val_loss` 0,4782 y `val_bpb` 0,0554.

## Capacidades

- Generacion de codigo Three.js para escenas 3D, incluyendo materiales PBR y modo wireframe.
- Generacion de descripciones de escenas y contenido web de estilo compacto.
- Generacion de texto general en ingles.
- Generacion de JSON estructurado (se evaluo con exito una conversion de tracker JSON a WAV).
- Ejecucion de JavaScript basico (se valido una funcion `sumEven`).
- Razonamiento matematico limitado (2 de 3 pruebas verificadas superadas).
- No hay evidencia de soporte de tool calling ni function calling.
- No hay evidencia de soporte de agentes ni de razonamiento multi-paso.
- Capacidad multilingue: solo ingles declarado.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Generacion de escenas Three.js cortas: el modelo responde mejor a prompts breves con etiquetas del tipo `[THREE_SCENE]` que a especificaciones largas, por lo que resulta adecuado para prototipar visualizaciones 3D sencillas en local.
- Prototipado offline de contenido web: al ejecutarse con el runtime Evelyn ROY3, permite generar fragmentos de codigo y marcado sin conexion, util en entornos aislados.
- Investigacion sobre transformers pequenos con bucles de pesos compartidos: sirve como banco de pruebas reproducible para estudiar el efecto de las pasadas compartidas y el RoPE elastico en modelos de ~250M.
- Generacion de JSON estructurado para pipelines de datos: la prueba de conversion tracker JSON a WAV sugiere utilidad para transformar registros estructurados en formatos binarios simples.
- Educacion y demostraciones: su tamano reducido y su runtime hibrido CPU/GPU permiten ejecutarlo en portatiles para ilustrar conceptos de generacion de codigo y escenas.
- Pruebas de validacion de estructura de codigo: puede emplearse para generar fragmentos que luego se someten a comprobaciones automaticas de estructura, como el propio autor hace con `prove_tangible_work_gate.js`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card unicamente reporta una evaluacion propia de "prueba tangible multi-dominio" con 3 de 5 dominios superados:

| Dominio | Resultado |
|---|---|
| JavaScript ejecutable (`sumEven`) | pasa |
| Matematicas verificadas | 2 / 3 |
| Tracker JSON a WAV | pasa |
| Web multi-panel compleja | falla |
| Dos escenas Three.js | 1 pasa / 1 falla |

Ademas, cuatro briefs largos de escenas Three.js animadas (de 1300 a 1700 palabras cada uno) no produjeron paginas utilizables con estos pesos. En validacion: `val_loss` 0,4782 y `val_bpb` 0,0554 sobre 1711 filas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con ~246,5M parametros en bf16 el peso ronda los 0,5 GB, por lo que en la practica cabria en GPUs consumer con 4-8 GB, aunque el runtime ROY3 puede imponer requisitos adicionales no documentados.
- GPU recomendadas: el entrenamiento se realizo en H100 (y en 2xH100 en la fase previa); para inferencia no se especifican modelos concretos.
- Compatibilidad con GPU consumer: probable por tamano, pero no confirmada por el autor.
- Opciones de despliegue: exclusivamente el runtime Evelyn ROY3 (`Evelyn_2026-11-22/js/evelyn_roy3.js` o el motor hibrido CPU/GPU en Python). No es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento comparables publicados para este modelo, y su formato propietario y su dominio de especializacion (Three.js) dificultan una comparacion directa con alternativas estandar. Se indica "no disponible" para una comparativa cuantitativa fiable.

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Kaizo 245M (ROY3) | ~246,5M | 8192 nominal / hasta 1.048.576 en vivo | other | `.roy3` | Hugging Face (0 descargas) |
| Alternativas de ~250M (p. ej. modelos tipo GPT-2 small / Qwen2.5-0.5B) | no comparable directamente | no comparable | no comparable | safetensors / GGUF | no comparable |

## Limitaciones y advertencias

- El modelo falla en briefs largos y complejos: cuatro especificaciones de 1300-1700 palabras no generaron paginas utilizables, y una web multi-panel compleja fallo la validacion.
- Solo soporta ingles; no hay capacidades multilingues declaradas.
- Riesgo de alucinacion y de codigo no ejecutable fuera de los dominios entrenados.
- El formato `.roy3` es propietario y requiere un runtime especifico; no es un checkpoint de Transformers ni safetensors, lo que limita la portabilidad y las herramientas de analisis.
- La licencia "other" restringe la redistribucion: es un artefacto del proyecto Personal Story Universe / Atlantis y hay que contactar con el autor para condiciones mas alla del uso personal o de investigacion.
- El modelo tiene 0 descargas y 0 likes, sin validacion externa de la comunidad.
- El contexto en vivo de hasta 1.048.576 tokens esta limitado por hardware y no esta verificado de forma independiente.
- No es un sustituto de LLMs de codigo grandes para tareas de graficos o briefs extensos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/KaizoTrillhelm/kaizo-245m-roy3
- Runtime Evelyn ROY3 (referenciado en la model card): `Evelyn_2026-11-22/js/evelyn_roy3.js` (no se proporciona URL publica)
- Script de evaluacion referenciado: `prove_tangible_work_gate.js` (no se proporciona URL publica)
- Previsualizaciones: `media/threejs_scene_1_gyro_core.gif` y `media/threejs_scene_1_gyro_core_wireframe.gif` (dentro del repositorio del modelo)
