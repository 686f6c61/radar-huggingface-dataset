# Fran393/miu-alma-3b-operativo-v6

## Resumen

MIU ALMA 3B operativo v6 es un adaptador LoRA (QLoRA 4-bit, rango 16) entrenado sobre el modelo base Qwen/Qwen2.5-3B-Instruct por el autor Fran393. No es un modelo completo, sino un adaptador PEFT que se carga sobre el modelo base para especializarlo en tareas "operativas" del ecosistema MIU. El repositorio ocupa 0,1 GB, lo que confirma que solo contiene los pesos del adaptador y no los del modelo base.

El adaptador se construye como continuación del adaptador v3 (Fran393/miu-alma-3b-operativo-v3, que obtuvo 11,5/20 en un set fijo de evaluación), no desde el modelo base. Según la model card, entrenar desde base diluyó al especialista en tres intentos previos (v4, v5 y un 7B), por lo que v6 consolida sobre lo ya aprendido. El entrenamiento usó 418 filas del dataset Fran393/miu-alma-operativo-v6 con un learning rate de 5e-5 durante 2 épocas, combinando correctivo denso x5 y replay sináptico estratificado al 15,1%.

Su relevancia es limitada y muy específica: se trata de un experimento de ajuste fino personal sobre un modelo de 3B con licencia Apache 2.0, orientado a un caso de uso concreto del ecosistema MIU del autor. No hay datos públicos de benchmarks, descargas ni validación independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (QLoRA 4-bit, rango 16) sobre transformer Qwen2.5-3B-Instruct |
| Parametros totales | No disponible (adaptador PEFT; el modelo base tiene 3B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base Qwen2.5-3B-Instruct) |
| Tipos de cuantizacion | QLoRA 4-bit durante el entrenamiento; cuantizaciones del adaptador no especificadas |
| Idiomas soportados | Espanol (es) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT / LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 16 entrenado con QLoRA en 4 bits sobre Qwen/Qwen2.5-3B-Instruct, un transformer denso de 3.000 millones de parametros. El entrenamiento se realizo con la libreria TRL y el framework transformers, usando SFT (supervised fine-tuning) sobre el dataset Fran393/miu-alma-operativo-v6.

La model card detalla el regimen de entrenamiento: learning rate 5e-5, 2 épocas, 418 filas de entrenamiento compuestas por "correctivo denso x5" y "replay sináptico estratificado 15,1%", sin contaminación del set fijo de 20 preguntas de evaluación. El adaptador parte del adaptador v3, no del modelo base, porque los intentos previos desde base (v4 con replay solo: 7,0/20; v5 con mezcla: 6,5/20; y un 7B con replay: 8,0/20) diluyeron el especialista y no pasaron el gate EWC no_merge. No se menciona uso de RLHF, DPO ni innovaciones tecnicas adicionales como decodificacion especulativa o attention lineal.

## Capacidades

- Generacion de texto en espanol como capacidad heredada del modelo base Qwen2.5-3B-Instruct.
- Especializacion en tareas "operativas" del ecosistema MIU del autor, segun la model card.
- Capacidades de razonamiento, codigo y matematicas heredadas del modelo base (no verificadas especificamente para el adaptador).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada para el adaptador (el modelo base Qwen2.5-3B-Instruct lo soporta).
- Soporte de agentes y multi-step reasoning: no disponible en la informacion proporcionada para el adaptador.
- Capacidades multilingues: limitadas al espanol segun la etiqueta de idioma del repositorio.
- Capacidades especiales (thinking mode, vision, audio): no disponible.

## Casos de uso

- Experimentacion de ajuste fino en espanol: el adaptador sirve como ejemplo reproducible de QLoRA r16 sobre un modelo de 3B con TRL, util para investigadores que quieran replicar el pipeline de entrenamiento con un dataset pequeno (418 filas).
- Integracion en un router de expertos del ecosistema MIU: la model card menciona explicitamente un router y un gate EWC, por lo que el uso previsto es servir como experto operativo dentro de una arquitectura de enrutamiento, condicionado a pasar el gate de evaluacion.
- Evaluacion comparativa de metodos de continuacion de adaptadores: permite comparar entrenar desde base frente a continuar desde un adaptador previo (v3) usando el set fijo de 20 preguntas como metrica.
- Prototipado de asistentes operativos en espanol sobre hardware modesto: al ser un adaptador sobre un modelo de 3B, puede desplegarse en GPU de consumo junto con el modelo base cuantizado.
- Investigacion sobre "replay sináptico" y mezcla de datos: el dataset mezcla correctivo denso x5 con replay estratificado al 15,1%, lo que lo hace util como caso de estudio de mitigacion de olvido catastrofico en fine-tuning.
- Docencia y formacion en PEFT/LoRA: el repositorio (0,1 GB, solo adaptador) es un ejemplo compacto de como estructurar un adaptador con metadatos completos de entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona una evaluacion contra un set fijo de 20 preguntas y un gate EWC (base 11,5, tolerancia 0,5) como pendientes antes de fusionar al router, pero no incluye resultados de v6.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma especifica; al cargar el adaptador sobre Qwen2.5-3B-Instruct en 4 bits se estima un consumo del orden de 2-4 GB, pero no hay dato confirmado en la informacion proporcionada.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Cabe en GPU de consumo: previsiblemente si, al ser un modelo base de 3B con adaptador LoRA, pero no hay confirmacion en la informacion proporcionada.
- Opciones de despliegue: transformers con PEFT (libreria declarada en el repositorio); vLLM, llama.cpp, Ollama o TGI no estan confirmados en la informacion proporcionada.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Fran393/miu-alma-3b-operativo-v6 | Adaptador LoRA sobre 3B | No disponible | No disponible (evaluacion pendiente) | Apache 2.0 | Hugging Face, 0 descargas |
| Fran393/miu-alma-3b-operativo-v3 | Adaptador LoRA sobre 3B | No disponible | 11,5/20 en set fijo | No disponible | Hugging Face |
| Qwen/Qwen2.5-3B-Instruct | 3B | No disponible | No disponible en esta ficha | Apache 2.0 | Hugging Face |

No se dispone de datos suficientes para comparar con alternativas externas de la misma categoria (adaptadores en espanol sobre modelos de 3B) en terminos de rendimiento o contexto.

## Limitaciones y advertencias

- El adaptador no ha pasado el gate EWC de evaluacion segun la propia model card; el experto operativo en produccion sigue siendo v3 hasta que v6 lo supere.
- No hay resultados de benchmarks publicados para v6, por lo que su rendimiento real es desconocido.
- El repositorio tiene 0 descargas y 0 likes, sin validacion externa ni uso documentado por terceros.
- El alcance idiomatico declarado es solo espanol; el comportamiento en otros idiomas no esta verificado.
- Al ser un adaptador PEFT, requiere cargar el modelo base Qwen/Qwen2.5-3B-Instruct; no es desplegable de forma autonoma.
- El dataset de entrenamiento tiene solo 418 filas, lo que limita la generalizacion y aumenta el riesgo de sobreajuste al set de entrenamiento.
- La model card no documenta sesgos conocidos, riesgo de alucinacion ni restricciones adicionales de uso comercial mas alla de la licencia Apache 2.0.
- El autor advierte de que los intentos previos de entrenar desde base diluyeron al especialista, lo que sugiere fragilidad en el proceso de ajuste y posibles regresiones al continuar el entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/Fran393/miu-alma-3b-operativo-v6
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Adaptador previo v3: https://huggingface.co/Fran393/miu-alma-3b-operativo-v3
- Dataset de entrenamiento: https://huggingface.co/datasets/Fran393/miu-alma-operativo-v6
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la informacion disponible.
