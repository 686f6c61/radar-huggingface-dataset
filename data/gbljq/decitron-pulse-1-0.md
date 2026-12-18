# GBljq/Decitron-Pulse-1.0

## Resumen

Decitron Pulse 1.0 es un motor de decisión textual publicado por el usuario GBljq, distribuido como un repositorio de 3,5 GB con licencia Apache 2.0. No es un modelo de lenguaje generativo al uso, sino un sistema de clasificación y puntuación de opciones que combina dos familias de modelos (Gemma y Qwen) sobre una misma GPU para responder a peticiones estructuradas: recibe un estado y un diccionario de preguntas de tipo `choice` (elección entre opciones) o `noul` (sí/no) y devuelve una distribución de probabilidad y la opción líder para cada pregunta.

El sistema se apoya en varios modelos base de terceros: MachinePulseAI/karpo-decision-31B, PelaAI/KnowLine-31B-Gen2, tardellirs/duumvir-decider, vllm-sr/d3-ultra y tattrongvu/Jeffan-27B-1211. La relevancia del proyecto reside en su enfoque de ingeniería: reutiliza pesos FP8 compartidos entre familias, aplica un adaptador de bajo rango de 1.740.636.160 parámetros calibrado mediante álgebra lineal (subespacios de salida de la diferencia de pesos) y combina las salidas de ambos lectores mediante votación probabilística con umbrales de confianza.

El autor reporta una puntuación de 75,95 en el Decision Index público 0.3 sobre 140.178 peticiones puntuadas, con latencias medias de 385,1 ms y medianas de 171,1 ms sobre una NVIDIA RTX PRO 6000 Blackwell Server Edition. Estos resultados provienen de un conjunto de validación usado para ajustar el modelo, por lo que pueden diferir en datos no vistos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ensemble de dos familias de decodificadores (Gemma y Qwen) con adaptador de bajo rango y votación probabilística; no se especifica la arquitectura interna de cada decodificador |
| Parametros totales | No disponible de forma agregada; el adaptador de bajo rango contiene 1.740.636.160 parámetros |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible; se mencionan umbrales operativos de 4.000 caracteres (petición corta), 1.600.000 caracteres y 64 preguntas para el bypass de Qwen |
| Tipos de cuantizacion | FP8 rowwise (pesos compartidos de Karpo), FP8 nativo (proyecciones de Jeffan), BF16 (correcciones y factores del adaptador) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (archivo `models/part-qreview/delta.safetensors`, 3.481.362.592 bytes) más `reviewer.json` |

## Arquitectura y entrenamiento

El motor combina dos lectores independientes con estado de ejecución separado. El lector Gemma carga MachinePulseAI/karpo-decision-31B con pesos FP8 rowwise y un adaptador de bajo rango (tardellirs/duumvir-decider) para el revisor PelaAI/KnowLine-31B-Gen2; las correcciones BF16 cubren 410 proyecciones e incluyen la normalización final de KnowLine. El lector Qwen conserva las proyecciones FP8 nativas de tattrongvu/Jeffan-27B-1211 y aplica vllm-sr/d3-ultra como aproximación sobre ese decodificador: se carga D3 primero para restaurar su tokenizador, embeddings, normalización, prompt, readout, temperatura y manejo de estado prefix-bidireccional, y después se liberan sus proyecciones grandes para reutilizar 257 operaciones FP8 compartidas que cubren 400 proyecciones en 64 capas. Jeffan emplea su propio esquema de atención completa no causal.

El adaptador de bajo rango se construye con un extractor en CPU (`tools/rebuild_reviewer.py`) que calcula la diferencia `Δ = W_Jeffan − W_D3` y recoge activaciones de Jeffan sobre 32 prompts sintéticos sin etiquetas (5.024 tokens). Sobre la matriz de entrada `X` de anchura `d` se define la métrica `C = XᵀX + 0,1 tr(XᵀX) I / d`, y un range finder aleatorizado con dos pasos de potencia estima el subespacio de salida dominante de `Δ C Δᵀ`. Dos factores BF16 equilibrados de rango 256 representan `BA ≈ U(UᵀΔ)`; en inferencia se aplica `FP8_Jeffan(x) − B(Ax)` con la activación original para la rama de bajo rango, con el signo invertido en el momento de la vinculación. El autor advierte que ni la cuantización ni la reducción de rango están optimizadas directamente para las activaciones de D3, y que ambas pueden alterar decisiones o niveles de confianza.

La votación probabilística funciona así: se ejecuta Karpo y, en peticiones cortas (hasta 4 preguntas y 4.000 caracteres) con confianza de Karpo inferior a 0,90, se consulta a KnowLine y se combina `G = 0,60 Karpo + 0,40 KnowLine`; en caso contrario se usa solo Karpo. Después se ejecuta Jeffan y, si hay voto de Gemma disponible, las consultas de más de 1.600.000 caracteres o más de 64 preguntas omiten Qwen. La confianza se define como la mínima probabilidad máxima entre las preguntas de la petición, y el margen como la mínima diferencia entre las dos opciones principales.

## Capacidades

- Clasificación de opciones: devuelve una distribución normalizada y la opción líder para cada pregunta de tipo `choice`, con las opciones alineadas por ID.
- Preguntas binarias: para campos de tipo sí/no devuelve la probabilidad de verdadero, tratando las dos opciones como falso y verdadero.
- Puntuación con confianza y margen: calcula la confianza mínima y el margen mínimo entre las dos opciones principales de cada petición, lo que permite umbrales de decisión.
- Enrutado adaptativo entre familias: decide dinámicamente si consulta a KnowLine (confianza de Karpo por debajo de 0,90 en peticiones cortas) y si omite Qwen en consultas muy largas.
- Procesamiento de peticiones largas: el diseño contempla consultas de hasta más de 1.600.000 caracteres y más de 64 preguntas mediante el bypass de Qwen.
- Multilingüe: no disponible; el modelo declara únicamente inglés.
- Tool calling, agentes, visión, audio o modo de razonamiento explícito: no disponibles en la información proporcionada.

## Casos de uso

- Enrutado y clasificación de tickets de soporte: el motor recibe el estado de la conversación y un diccionario de preguntas `choice` (categoría, prioridad, departamento) y devuelve la distribución de probabilidad por opción, lo que permite aplicar umbrales de confianza y escalar a revisión humana cuando el margen es bajo.
- Filtrado binario en pipelines de datos: con preguntas `noul` (por ejemplo, si un documento es relevante o si una muestra es válida), el modelo devuelve la probabilidad de verdadero, útil para cribar grandes volúmenes antes de un procesamiento más costoso.
- Evaluación de calidad de respuestas generadas: dado un estado con la pregunta original y una respuesta candidata, el motor puntúa preguntas de tipo sí/no sobre corrección, toxicidad o adherencia a instrucciones, sirviendo como juez automático en pipelines de evaluación.
- Moderación de contenido con niveles de confianza: las preguntas binarias sobre categorías de riesgo devuelven probabilidades que pueden calibrarse con los umbrales de confianza y margen del propio motor para reducir falsos positivos.
- Toma de decisiones multi-pregunta: en un formulario estructurado de hasta 64 preguntas, el motor devuelve todas las distribuciones en una sola invocación, con una confianza agregada (mínima probabilidad máxima) que indica si la petición es fiable en conjunto.
- Clasificación de documentos extensos: el diseño admite peticiones de más de 1.600.000 caracteres con bypass de Qwen, adecuado para analizar expedientes o informes largos con preguntas de categorización.
- Sistemas de recomendación de opciones discretas: al devolver una distribución sobre opciones alineadas por ID, puede integrarse en lógica de ranking o votación ponderada con otras señales.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Decision Index (0.3 público) | 75,95 |
| Registros del runner | 140.620 |
| Peticiones puntuadas | 140.178 |
| No soportadas (todas las peticiones) | 0 |
| No soportadas (puntuadas) | 0 |
| Errores del runner | 0 |
| Latencia media (peticiones exitosas) | 385,1 ms |
| Latencia mediana | 171,1 ms |
| Latencia P80 | 473,3 ms |

Las mediciones se realizaron con una NVIDIA RTX PRO 6000 Blackwell Server Edition, un proceso y configuración fija; la latencia incluye renderizado, tokenización, enrutado, forwards, cálculo de probabilidades y sincronización, y excluye carga y warmup. Tras una interrupción del runtime, el pipeline oficial se reanudó desde registros completos copiados byte a byte; los prefijos verificados del fichero final incluyen 79.084 filas con SHA-256 `76b68f0b9e40111bfd19f3232a4b7af2b1b6788b013092d12e7c264cc85d3fcf`. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. El repositorio ocupa 3,5 GB, pero la inferencia carga pesos de modelos base de 27B y 31B en FP8/BF16, por lo que el requisito real de VRAM es sustancialmente mayor que el tamaño del repo.
- GPU de referencia: NVIDIA RTX PRO 6000 Blackwell Server Edition, con un único proceso por invocación según las mediciones del autor.
- GPU recomendadas: no disponibles; el autor solo documenta la RTX PRO 6000 Blackwell Server Edition.
- Compatibilidad con GPU de consumo: no disponible; no se documenta ejecución en RTX 4090 u otras tarjetas de consumo.
- Opciones de despliegue: no se documentan frameworks de servicio (vLLM, llama.cpp, Ollama, TGI); el autor menciona un "kit" oficial de evaluación y código de inferencia propio preservado en la release.
- Latencia y throughput: latencia media de 385,1 ms, mediana de 171,1 ms y P80 de 473,3 ms por invocación exitosa; throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Decitron Pulse 1.0 | No disponible (adaptador de 1.740.636.160 parámetros) | No disponible | Decision Index 75,95 (validación) | Apache 2.0 | Hugging Face, 0 descargas, 0 likes |
| MachinePulseAI/karpo-decision-31B | 31B (según nombre) | No disponible | No disponible | No disponible | Modelo base citado |
| PelaAI/KnowLine-31B-Gen2 | 31B (según nombre) | No disponible | No disponible | No disponible | Modelo base citado |
| tattrongvu/Jeffan-27B-1211 | 27B (según nombre) | No disponible | No disponible | No disponible | Modelo base citado |

No se dispone de datos de benchmarks ni de especificaciones detalladas de los modelos base en la información proporcionada, por lo que la comparativa se limita a su papel como componentes del ensemble.

## Limitaciones y advertencias

- Sobreajuste a la validación: los pesos, el orden de revisores y los umbrales de confianza se seleccionaron mediante repeticiones de desarrollo sobre las predicciones públicas 0.3; las puntuaciones en datos no vistos pueden diferir.
- Idioma: solo inglés declarado; no hay soporte multilingüe documentado.
- Cuantización y reducción de rango: el autor advierte explícitamente de que ambas pueden cambiar decisiones o niveles de confianza, y que el subespacio de bajo rango está calibrado con activaciones de Jeffan, no de D3.
- Dependencia de checkpoints externos: el despliegue requiere obtener tensores y tokenizadores de ambos checkpoints fijados; no es un paquete autocontenido pese al tamaño del repositorio.
- Trazabilidad limitada: 0 descargas y 0 likes en el momento de la consulta, autor único sin historial verificable en la información disponible.
- Sin datos de sesgo, alucinación o robustez: no se han publicado evaluaciones de sesgo ni de comportamiento fuera de distribución.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero los modelos base de terceros pueden tener condiciones propias no detalladas en la información disponible.
- Estado del proyecto: creado y actualizado el 18 de diciembre de 2026, sin pipeline declarado en Hugging Face.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GBljq/Decitron-Pulse-1.0
- Modelo base MachinePulseAI/karpo-decision-31B: https://huggingface.co/MachinePulseAI/karpo-decision-31B/tree/b8e6fd7463cea8662c556d6257955d7ef9c10d19
- Adaptador tardellirs/duumvir-decider: https://huggingface.co/tardellirs/duumvir-decider/tree/2931a822d9add1014e73959bb649864528110104
- Revisor PelaAI/KnowLine-31B-Gen2: https://huggingface.co/PelaAI/KnowLine-31B-Gen2/tree/fd99a9ed2255d8a67dd47a44cc429e638f611593
- Modelo base tattrongvu/Jeffan-27B-1211: https://huggingface.co/tattrongvu/Jeffan-27B-1211/tree/f0ce7043ca32ebfe6613615e573a5010bda7228a
- Modelo base vllm-sr/d3-ultra: https://huggingface.co/vllm-sr/d3-ultra/tree/3ac9ff15579ca9193a0d44f4fa9056f2ea62731d
- Decision Index (leaderboard): https://github.com/apolinario/decision-index#submitting-a-model-to-the-leaderboard
