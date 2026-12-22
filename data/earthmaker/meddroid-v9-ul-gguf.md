# earthmaker/meddroid-v9-ul-gguf

## Resumen

MedDroid-v9-UL (GGUF Q4_K_M) es una cuantizacion y ajuste fino del modelo MedDroid-v9, a su vez derivado de google/medgemma-4b-it, un modelo de la familia HAI-DEF de Google. Lo publica el usuario earthmaker en Hugging Face como artefacto para el MedDroid-v9 Hackathon, con el objetivo de mejorar la adherencia al formato JSON de salida "Second Opinion" en tareas de diagnostico diferencial sobre informes de casos publicados.

El modelo tiene 3.880.263.168 parametros (aproximadamente 4B), es de tipo texto unicamente, funciona offline con llama.cpp y se distribuye en un unico archivo GGUF Q4_K_M de 2,49 GB. Su contexto de trabajo declarado es de 8.192 tokens y esta entrenado exclusivamente en ingles sobre 723 informes de casos de PubMed Central (MedCaseReasoning).

Su relevancia es acotada y experimental: mejora la tasa de respuestas parseables frente a MedDroid-v9 (11,6 % de problemas de formato frente a 38,4 %), pero no mejora la precision diagnostica (top-5 del 33,9 % frente al 35,6 %) y aumenta la tendencia a respaldar un diagnostico de trabajo erroneo (88,8 % frente al 71,7 %). No es un dispositivo medico y su uso clinico esta prohibido por los terminos HAI-DEF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de google/medgemma-4b-it) |
| Parametros totales | 3.880.263.168 (~4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens (contexto de evaluacion; entrenamiento con max length 4.096) |
| Tipos de cuantizacion | GGUF Q4_K_M (unica variante publicada) |
| Idiomas soportados | Ingles (en) |
| Licencia | health-ai-developer-foundations (terminos HAI-DEF de Google, con restricciones de uso) |
| Formato de pesos | GGUF (archivo meddroid-v9-ul.Q4_K_M.gguf, 2.489.893.920 bytes) |

## Arquitectura y entrenamiento

El modelo parte de google/medgemma-4b-it, un transformer decoder-only de unos 4B parametros orientado a dominio medico. Sobre MedDroid-v9 se aplico un ajuste fino continuado con LoRA desde CryptoGod97/meddroid-v9-lora usando Unsloth con base en 4 bits: 1 epoca, learning rate 5e-5, batch 1 con acumulacion de gradiente 8, scheduler coseno, warmup 12, adamw_8bit, weight decay 0.01, longitud maxima 4.096 y semilla 42. El entrenamiento se ejecuto en una RTX 3080 con precision mixta bf16, con una perdida final de 0.2794.

La funcion de perdida combina entropia cruzada sobre los tokens de respuesta con un termino de unlikelihood a nivel de token (Welleck et al., 2020) con peso 1.0 que penaliza tokens ya empleados en los 64 tokens anteriores. Se excluyeron de la entropia cruzada los codigos ICD-10 marcados como poco fiables por la reparacion de datos (705 de las 1.812 respuestas tienen al menos uno) y los tramos repetitivos (1.028 respuestas). Los datos de entrenamiento son 1.812 filas generadas a partir de 723 informes de casos del split de entrenamiento de MedCaseReasoning (PubMed Central, acceso abierto), con respuestas de MedDroid-v9 reparadas por reglas deterministas: citas apuntadas a fact ids, diagnosticos con codigo ICD-10-CM ausente de la tabla CDC 2026 eliminados y casos con numeros o palabras ajenos al texto descartados. No se usaron registros reales de pacientes ni el split de test.

## Capacidades

- Generacion de texto en ingles orientada a razonamiento clinico sobre informes de casos.
- Produccion de salidas en el formato JSON "Second Opinion" de MedDroid, con campos de diagnostico diferencial, hechos citados y peticion de siguiente informacion.
- Soporte de dos tipos de llamada: diagnostico diferencial y "what to ask next" (que preguntar a continuacion).
- Razonamiento multi-paso limitado al esquema de la tarea; no hay modo de pensamiento explicito declarado.
- Capacidades multilingues: solo ingles; el comportamiento en otros idiomas no se ha medido.
- Vision: no soportada. No se incluye proyector multimodal (mmproj) y el modelo se entreno y evaluo solo con texto.
- Tool calling / function calling: no disponible.
- Soporte de agentes: no disponible.
- Capacidad especial: penalizacion de repeticion mediante unlikelihood durante el entrenamiento, que reduce la reutilizacion de tokens recientes.

## Casos de uso

- Evaluacion de modelos medicos sobre informes de casos publicados: el modelo sirve para medir adherencia a formato JSON y comportamiento diagnostico en un conjunto controlado de casos de PubMed Central, dentro de un entorno de investigacion no clinico.
- Investigacion sobre formatos estructurados de salida: su principal mejora medida es la reduccion de respuestas no parseables (11,6 % frente a 38,4 %), lo que lo hace util como banco de pruebas para tecnicas de reparacion de datos y entrenamiento con unlikelihood.
- Generacion de preguntas de seguimiento ("what to ask next"): el modelo fue entrenado con 648 filas especificas para proponer la siguiente informacion a solicitar en un caso, util en simulaciones educativas de anamnesis.
- Prototipado offline en entornos sin red: al ser un GGUF Q4_K_M de 2,5 GB ejecutable con llama.cpp, permite experimentar en portatiles o estaciones sin GPU de gama alta y sin conexion.
- Estudio de sesgos de confirmacion en IA medica: el modelo respalda diagnosticos de trabajo erroneos en el 88,8 % de los casos, lo que lo convierte en un objeto de estudio util para analizar como los datos de entrenamiento pueden inducir complacencia diagnostica.
- Benchmarking de cuantizacion: permite comparar el efecto de Q4_K_M frente al modelo base en tareas de formato y precision, con un protocolo reproducible (temperature 0.2, top-k 40, top-p 0.95, contexto 8.192).

## Benchmarks y rendimiento

Evaluacion sobre 896 casos de test retenidos, comparando MedDroid-v9-UL con MedDroid-v9:

| Metrica | MedDroid-v9-UL | MedDroid-v9 |
|---|---|---|
| Problemas de formato o salida no parseable | 11,6 % | 38,4 % |
| Precision top-5 | 33,9 % | 35,6 % |
| Respalda un diagnostico de trabajo erroneo | 88,8 % | 71,7 % |
| Respuestas truncadas por limite de tokens | 13,4 % | 15,4 % |

La diferencia en precision top-5 no se declara estadisticamente clara. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,5 a 3 GB con Q4_K_M (archivo de 2,49 GB mas overhead de contexto de 8.192 tokens).
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM; el entrenamiento se realizo en una RTX 3080, y la reproduccion en T4 de Kaggle.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060, RTX 4060, RTX 4090 o superiores; tambien en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp y llama-cpp-python (evaluado con la version 0.3.36); Ollama y otros runners compatibles con GGUF. No se mencionan vLLM ni TGI para este artefacto.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Parametros de decodificacion recomendados: temperature 0.2, top-k 40, top-p 0.95, hasta 1.600 tokens nuevos, stop en `<end_of_turn>` y `<start_of_turn>`, formato de chat Gemma.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision top-5 (896 casos) | Formato no parseable | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| MedDroid-v9-UL (GGUF Q4_K_M) | ~4B | 8.192 | 33,9 % | 11,6 % | HAI-DEF | GGUF en Hugging Face |
| MedDroid-v9 | ~4B | 8.192 | 35,6 % | 38,4 % | no disponible en la informacion | Hugging Face (CryptoGod97/meddroid-v9) |
| google/medgemma-4b-it | ~4B | no disponible | no disponible | no disponible | HAI-DEF | Hugging Face (Google) |

No se dispone de datos comparativos frente a otros modelos medicos de tamano similar en la informacion proporcionada.

## Limitaciones y advertencias

- No es un dispositivo medico ni esta aprobado por ninguna autoridad regulatoria. Su uso en diagnostico o tratamiento de pacientes, incluso en investigacion clinica, esta prohibido por los terminos HAI-DEF.
- Sesgo de confirmacion inducido por los datos: en 227 de las 262 filas con diagnostico de trabajo erroneo, la respuesta de entrenamiento juzgaba ese diagnostico como "supported", lo que ensena al modelo a respaldar diagnosticos incorrectos (88,8 % frente a 71,7 % del modelo base).
- Riesgo de alucinacion: el propio autor advierte de que las salidas pueden ser erroneas o incompletas; el 13,4 % de las respuestas se truncan por el limite de tokens.
- Solo ingles y solo texto: el comportamiento en otros idiomas, con notas clinicas reales o con prompts distintos no se ha medido.
- Restricciones de licencia: los terminos HAI-DEF limitan el uso comercial y prohiben usos clinicos; el modelo no esta afiliado ni respaldado por Google ni por MedDroid.
- Datos de entrenamiento limitados: 723 informes de casos de acceso abierto, con licencias de los articulos originales no verificadas individualmente.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; el artefacto es experimental y de hackathon.
- El archivo GGUF fue modificado por el publicador respecto al original, segun NOTICE.txt.

## Enlaces

- Hugging Face: https://huggingface.co/earthmaker/meddroid-v9-ul-gguf
- Modelo base: https://huggingface.co/CryptoGod97/meddroid-v9
- LoRA base del entrenamiento: CryptoGod97/meddroid-v9-lora (referenciado en la model card)
- Modelo original de Google: google/medgemma-4b-it
- Terminos HAI-DEF: https://developers.google.com/health-ai-developer-foundations/terms
- Paper de unlikelihood training: Welleck et al., 2020, "Neural Text Generation with Unlikelihood Training", ICLR
- Dataset de casos: MedCaseReasoning (zou-lab, PubMed Central)
