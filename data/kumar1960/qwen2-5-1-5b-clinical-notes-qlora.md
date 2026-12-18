# kumar1960/Qwen2.5-1.5B-Clinical-Notes-QLoRA

## Resumen

Qwen2.5-1.5B-Clinical-Notes-QLoRA es un adaptador PEFT (LoRA) desarrollado por el usuario kumar1960 que se monta sobre el modelo base unsloth/Qwen2.5-1.5B-Instruct-unsloth-bnb-4bit, una version cuantizada en 4 bits del Qwen2.5-1.5B-Instruct de Alibaba. El adaptador ha sido entrenado con QLoRA mediante la libreria Unsloth para una tarea muy concreta: convertir el dialogo de una consulta clinica en un objeto JSON con cinco campos de texto (chief_complaint, history, medications, assessment y plan).

El entrenamiento se realizo sobre 67 encuentros simulados del dataset ACI-Bench (Yim et al., 2023), con rango 16, alpha 32, tasa de aprendizaje 0,0002 y tres epocas sobre una GPU Tesla T4. El repositorio contiene unicamente los pesos del adaptador y los ficheros del tokenizador, con un tamano aproximado de 0,1 GB, por lo que requiere cargar el modelo base para funcionar.

Su relevancia es acotada: se trata de un experimento academico de un unico autor, sin descargas ni likes en el momento de la ficha, orientado a investigacion con datos simulados. No esta pensado para atencion clinica real y el propio autor lo advierte explicitamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-1.5B-Instruct) con adaptador LoRA PEFT |
| Parametros totales | 1,5 mil millones en el modelo base; el adaptador LoRA ocupa aproximadamente 0,1 GB en disco |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base Qwen2.5-1.5B-Instruct, no confirmada aqui) |
| Tipos de cuantizacion | Modelo base cargado en 4 bits (bnb-4bit via Unsloth); el adaptador se distribuye en safetensors |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) + ficheros de tokenizador |
| Libreria | peft |
| Modelo base | unsloth/Qwen2.5-1.5B-Instruct-unsloth-bnb-4bit |
| Pipeline | text-generation |
| Tamano del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 16 y alpha 32 entrenado con QLoRA sobre el modelo base Qwen2.5-1.5B-Instruct cuantizado en 4 bits mediante Unsloth. La arquitectura subyacente es la de Qwen2.5-1.5B-Instruct, un transformer decoder-only de 1,5 mil millones de parametros; el adaptador anade matrices de bajo rango en las capas de atencion y proyeccion segun la configuracion estandar de LoRA.

El entrenamiento se realizo durante tres epocas con tasa de aprendizaje 0,0002 sobre 67 encuentros simulados del dataset ACI-Bench, que contiene transcripciones de consultas clinicas simuladas. La tarea de entrenamiento consiste en mapear el dialogo a un objeto JSON con cinco campos de cadena: chief_complaint, history, medications, assessment y plan. No se menciona el uso de RLHF, DPO ni tecnicas de alineacion adicionales; el ajuste es puramente supervisado sobre pares dialogo-JSON. La GPU utilizada fue una Tesla T4.

## Capacidades

- Generacion de texto conversacional orientada a la extraccion estructurada de informacion clinica a partir de dialogos.
- Conversion de transcripciones de consultas en objetos JSON con cinco campos fijos (chief_complaint, history, medications, assessment, plan).
- Capacidad de seguir instrucciones heredada del modelo base Qwen2.5-1.5B-Instruct.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada (el adaptador no lo documenta).
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Capacidades especiales (modo thinking, vision, audio): no disponibles; el modelo es exclusivamente de texto.

## Casos de uso

- Extraccion estructurada de notas clinicas simuladas: el adaptador convierte dialogos de consulta en JSON con los cinco campos definidos, util para prototipos de pipelines de documentacion clinica sobre datos sinteticos como los de ACI-Bench.
- Investigacion academica en procesamiento de lenguaje clinico: permite reproducir y comparar experimentos de QLoRA sobre un modelo pequeno (1,5B) con un coste de entrenamiento bajo (una sola Tesla T4).
- Evaluacion de esquemas JSON en dominios regulados: sirve como banco de pruebas para medir tasas de conformidad estricta de esquema (65 de 80 salidas validas en el conjunto de prueba del autor) antes de escalar a modelos mayores.
- Prototipado de asistentes de documentacion para ensayos con datos sinteticos: el modelo puede generar borradores de nota a partir de transcripciones simuladas para validar interfaces y flujos de revision humana.
- Estudio de tecnicas de cuantizacion y LoRA: al combinar base en 4 bits y adaptador de rango 16, es un caso practico para analizar el compromiso entre calidad (ROUGE-L F1 medio de 0,2285) y requisitos de memoria.
- Docencia y formacion en ajuste fino eficiente: el repositorio de 0,1 GB y el uso de Unsloth lo hacen adecuado como ejemplo didactico de QLoRA con PEFT en entornos con GPU consumer o T4.
- Comparacion de estrategias de evaluacion: el autor puntua las salidas invalidas con cero, lo que permite estudiar el efecto de penalizar fallos de formato en metricas ROUGE-L.

## Benchmarks y rendimiento

| Metrica | Resultado | Conjunto |
|---|---|---|
| Conformidad estricta con esquema JSON | 65 de 80 salidas validas (81,25 %) | 80 encuentros reservados |
| ROUGE-L F1 medio | 0,2285 (salidas invalidas puntuadas con cero) | 80 encuentros reservados |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al cargar el modelo base en 4 bits (bnb-4bit) mas el adaptador LoRA, el consumo es reducido; no se proporciona una cifra exacta en la informacion disponible.
- GPU recomendadas: el entrenamiento se realizo en una Tesla T4; para inferencia son suficientes GPUs con al menos 4-6 GB de VRAM, aunque no se especifica oficialmente.
- GPU consumer: cabe previsiblemente en tarjetas consumer como RTX 3060, RTX 4060 o superiores, dado el tamano de 1,5B en 4 bits; no confirmado en la documentacion.
- Opciones de despliegue: transformers con PEFT (carga del adaptador sobre el base), y potencialmente llama.cpp/Ollama si se fusiona el adaptador y se convierte a GGUF; vLLM y TGI no estan documentados para este adaptador.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-1.5B-Clinical-Notes-QLoRA | 1,5B base + LoRA r16 | No disponible | ROUGE-L F1 0,2285; 65/80 JSON validos | No disponible | Hugging Face (0 descargas, 0 likes) |
| Qwen2.5-1.5B-Instruct (base) | 1,5B | No disponible en esta ficha | No evaluado para esta tarea | No disponible en esta ficha | Ampliamente disponible |
| ACI-Bench baselines (Yim et al., 2023) | No disponible | No disponible | No disponible en esta ficha | No disponible | Dataset publico |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas de la misma categoria; la informacion proporcionada solo incluye el resultado del propio adaptador.

## Limitaciones y advertencias

- El autor advierte que el modelo puede inventar edades e historiales sociales u omitir sintomas.
- Entrenado exclusivamente con 67 encuentros simulados de ACI-Bench; la generalizacion a datos reales no esta demostrada.
- Uso declarado: solo investigacion con datos simulados. No debe usarse para atencion al paciente.
- La tasa de conformidad JSON es del 81,25 % (65 de 80), por lo que una quinta parte de las salidas no cumple el esquema estricto.
- El ROUGE-L F1 medio de 0,2285 es bajo y se calcula contra referencias mapeadas automaticamente, con salidas invalidas puntuadas con cero.
- Licencia no disponible: no se puede confirmar si permite uso comercial.
- Idiomas soportados no disponibles.
- Requiere cargar el modelo base cuantizado en 4 bits; el adaptador por si solo no es ejecutable.
- Repositorio sin descargas ni likes en el momento de la ficha, sin mantenimiento documentado.
- Riesgo de alucinacion en campos clinicos (diagnosticos, medicacion, plan) no mitigado por verificacion automatica.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kumar1960/Qwen2.5-1.5B-Clinical-Notes-QLoRA
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-1.5B-Instruct-unsloth-bnb-4bit
- Dataset ACI-Bench (Yim et al., 2023): https://doi.org/10.1038/s41597-023-02487-3
