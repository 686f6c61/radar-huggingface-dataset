# Nanthasit/sakthai-context-0.5b-tools-sft-v10

## Resumen

SakThai Context 0.5B Tools SFT v10 es un adaptador LoRA (entrenado con QLoRA) sobre el modelo base Qwen/Qwen2.5-0.5B-Instruct, especializado en tool calling y function calling. Lo desarrolla el usuario Nanthasit dentro de la familia de modelos "SakThai" (House of Sak), una línea de adaptadores y modelos fusionados orientados a la selección y generación de llamadas a herramientas en entornos con muchas funciones disponibles.

El modelo resuelve el problema de decidir qué herramienta invocar y con qué argumentos cuando el catálogo de funciones es amplio y el contexto es limitado, un escenario típico en agentes ligeros desplegados en el borde. Con solo 0,5 mil millones de parámetros, el objetivo es ofrecer una alternativa de muy bajo coste computacional que quepa en GPUs de consumo y en dispositivos con recursos restringidos.

Es relevante ahora porque el autor publica una comparativa completa de la familia con puntuaciones de BFCL v3 y de su propio benchmark (SakThai Bench v2), lo que permite evaluar de forma transparente el compromiso entre tamaño y calidad en tool calling. En esta versión concreta (v10), el autor indica explícitamente que el modelo fue "rechazado a 0.5B", es decir, que no superó a versiones anteriores de la misma talla en las métricas principales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con adaptador LoRA/QLoRA sobre el modelo base |
| Parametros totales | 0,5 mil millones (modelo base Qwen2.5-0.5B-Instruct); el adaptador LoRA añade un número no disponible de parámetros |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (heredada del modelo base Qwen2.5-0.5B-Instruct) |
| Tipos de cuantizacion | No disponible; el adaptador se entrenó con QLoRA, pero no se detallan formatos de cuantización publicados |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT); no se publican pesos fusionados en este repositorio |
| Libreria | PEFT |
| Modelo base | Qwen/Qwen2.5-0.5B-Instruct |
| Dataset de entrenamiento | Nanthasit/sakthai-cycle-suite-v1 |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo es un adaptador PEFT de tipo LoRA/RSLoRA entrenado mediante SFT (supervised fine-tuning) con QLoRA sobre Qwen2.5-0.5B-Instruct, un transformer decoder-only de 0,5B parámetros. La librería declarada es PEFT y las etiquetas incluyen trl, sft, lora, rslora y qlora, lo que indica que el ajuste se realizó con la pila de TRL sobre el modelo base cuantizado en 4 bits durante el entrenamiento.

Los datos de entrenamiento provienen del dataset Nanthasit/sakthai-cycle-suite-v1, en su versión v1.8.0 según la model card, que incluye ejemplos de selección de herramientas y llamadas paralelas ("parallel_complete"). No se especifica el número de tokens ni la composición detallada del dataset. La model card advierte que parte de los datos de entrenamiento contiene herramientas con nombres similares a las funciones de BFCL y preguntas cercanas a las de ese benchmark, lo que puede inflar la métrica de "no-call" en BFCL.

## Capacidades

- Generación de texto conversacional en inglés.
- Tool calling y function calling: selección de la herramienta adecuada entre un catálogo de funciones y generación de argumentos.
- Soporte de llamadas paralelas a herramientas ("parallel_complete" incluido en el entrenamiento de esta versión).
- Evaluado específicamente en selección de herramientas con conjuntos amplios (SakThai Bench v2) y en el Berkeley Function Calling Leaderboard v3.
- Capacidad de abstenerse de llamar a una herramienta cuando no procede (métrica "no-call" en BFCL).
- No se documentan capacidades de visión, audio, razonamiento multi-paso avanzado ni modo de pensamiento explícito.

## Casos de uso

- Enrutamiento de consultas en asistentes ligeros: el modelo selecciona qué función invocar entre decenas de herramientas disponibles, con una tasa de selección del 83,6 % en SakThai Bench v2 y del 77,25 % en BFCL v3 Non-Live Selection, lo que lo hace adecuado para clasificadores de intención en pipelines de agentes.
- Despliegue en el borde y dispositivos con recursos limitados: con 0,5B parámetros y licencia Apache 2.0, puede ejecutarse en CPU o en GPUs de gama baja para asistentes locales que necesitan invocar APIs del sistema (calendario, correo, domótica) sin conexión a la nube.
- Agentes de automatización de tareas internas: integrado en un orquestador que expone funciones de una API interna, el modelo decide la herramienta y genera los argumentos JSON, reduciendo la carga de un LLM mayor en el paso de selección.
- Filtrado previo en pipelines multi-agente: dado su bajo coste, puede usarse como primera etapa que decide si una consulta requiere herramienta o no (métrica no-call) antes de pasar a un modelo mayor, ahorrando llamadas costosas.
- Prototipado rápido de function calling: al ser un adaptador LoRA sobre Qwen2.5-0.5B-Instruct, se puede cargar con PEFT en pocos segundos para experimentar con esquemas de herramientas y prompts antes de escalar a modelos mayores de la misma familia.
- Evaluación comparativa de estrategias de entrenamiento: el repositorio publica una tabla con todas las versiones (v1 a v10) y sus puntuaciones, por lo que sirve como referencia para investigar el efecto del tamaño y de las iteraciones de SFT en tool calling.
- Clasificación de llamadas en entornos con catálogos cambiantes: la métrica de herramientas no vistas (Held-Out Tools, 73,2 % con n=41) indica cierta capacidad de generalizar a funciones no presentes en el entrenamiento, útil en catálogos que evolucionan.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados):

| Benchmark | Metrica | Valor |
|---|---|---|
| SakThai Bench v2 | Overall Selection | 83,6 |
| SakThai Bench v2 | Overall Strict | 31,0 |
| SakThai Bench v2 | Held-Out Tools (n=41) | 73,2 |
| BFCL v3 (n=1240) | Non-Live Selection | 77,25 |
| BFCL v3 (n=1240) | Non-Live AST | 44,44 |
| BFCL v3 (n=1240) | Overall AST | 50,65 |

El autor advierte que la puntuación de no-call en BFCL (65,8 %) es probablemente demasiado alta debido a solapamiento entre los datos de entrenamiento y las funciones de BFCL; las métricas de tool-call y de SakThai Bench v2 no se ven afectadas por esta advertencia.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un adaptador sobre un modelo de 0,5B parámetros, la inferencia en fp16 requiere aproximadamente 1-2 GB de VRAM; en cuantización de 4 bits puede bajar de 1 GB. No se proporcionan cifras oficiales.
- GPU recomendadas: cualquier GPU de consumo moderna (RTX 3060, RTX 4060, RTX 4090) es más que suficiente; también puede ejecutarse en CPU.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU con más de 2 GB de VRAM, e incluso en CPU.
- Opciones de despliegue: al ser un adaptador PEFT, debe cargarse junto con Qwen2.5-0.5B-Instruct mediante la librería PEFT o transformers; para despliegue en producción sería necesario fusionar el adaptador con el modelo base y convertirlo a GGUF para llama.cpp/Ollama, o servirlo con vLLM/TGI tras la fusión. No se publican pesos fusionados en este repositorio.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

Comparativa dentro de la propia familia SakThai (datos del autor):

| Modelo | Tamano | Tipo | BFCL v3 AST | Bench-v2 sel | Bench-v2 strict |
|---|---|---|---|---|---|
| sakthai-context-0.5b-tools-sft-v10 (este) | 0,5B | Adaptador LoRA | 44,4 % | 83,6 % | 31,0 % |
| sakthai-context-0.5b-merged-v8 | 0,5B | Pesos completos | 47,6 % | 84,4 % | 32,0 % |
| sakthai-context-0.5b-tools-sft-v8 | 0,5B | Adaptador LoRA | 47,6 % | 84,4 % | 32,0 % |
| sakthai-context-1.5b-tools-sft-v7 | 1,5B | Adaptador LoRA | 65,6 % | 90,6 % | 32,3 % |
| sakthai-context-3b-merged-v8.1 | 3B | Pesos completos | 86,5 % | 86,0 % | 30,3 % |

Frente a alternativas externas de la misma categoría (modelos pequeños de tool calling como Qwen2.5-0.5B-Instruct base o modelos de 0,5B de otras familias), no se dispone de datos comparativos en la información proporcionada.

## Limitaciones y advertencias

- El autor marca esta versión como "rechazada a 0.5B": rinde peor que las versiones 0.5b-merged-v8 y 0.5b-tools-sft-v8 en BFCL v3 AST (44,4 % frente a 47,6 %) y en SakThai Bench v2 Selection (83,6 % frente a 84,4 %), por lo que no es la versión recomendada de su talla.
- Riesgo de sobreajuste a BFCL: la model card advierte que la puntuación de no-call (65,8 %) está probablemente inflada por solapamiento entre los datos de entrenamiento y las funciones de BFCL.
- Métrica "Overall Strict" baja (31,0 %), lo que indica que la generación exacta de argumentos es poco fiable; la selección de herramienta es mucho más sólida que la producción de llamadas estrictamente correctas.
- Solo soporta inglés; no hay evidencia de capacidades multilingües.
- Al ser un adaptador LoRA y no un modelo fusionado, requiere cargar el modelo base Qwen2.5-0.5B-Instruct y aplicar el adaptador, lo que añade complejidad al despliegue.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar también la licencia del modelo base Qwen2.5-0.5B-Instruct.
- No se documentan sesgos conocidos ni evaluaciones de seguridad; al ser un modelo de 0,5B, la fiabilidad en razonamiento complejo y en cadenas largas de llamadas es limitada.
- El repositorio tiene un tamaño de 0,0 GB y muy pocas descargas (315), lo que sugiere un proyecto en desarrollo con soporte comunitario escaso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Nanthasit/sakthai-context-0.5b-tools-sft-v10
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/Nanthasit/sakthai-cycle-suite-v1
- Versión recomendada de 0,5B (fusionada): https://huggingface.co/Nanthasit/sakthai-context-0.5b-merged-v8
- Versión recomendada de 0,5B (adaptador): https://huggingface.co/Nanthasit/sakthai-context-0.5b-tools-sft-v8
- Modelo estrella de la familia (3B): https://huggingface.co/Nanthasit/sakthai-context-3b-merged-v8.1
- Berkeley Function Calling Leaderboard: https://gorilla.cs.berkeley.edu/leaderboard.html
