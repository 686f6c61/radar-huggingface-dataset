# bkorodi/qwen35-2b-physics-grpo-epoch1

## Resumen

qwen35-2b-physics-grpo-epoch1 es un adaptador LoRA de rango 16 publicado por el usuario bkorodi sobre el modelo base Qwen/Qwen3.5-2B. No es un modelo completo, sino un ajuste fino orientado a razonamiento fisico que aplica una primera epoca de optimizacion de politica con gradiente relativo de grupo (GRPO, group relative policy optimization) sobre un adaptador SFT previo de rango 64. El objetivo declarado es mejorar la capacidad del modelo para resolver problemas de fisica con respuestas estructuradas.

El adaptador forma parte de una cadena de entrenamiento en dos fases: primero un ajuste supervisado (SFT) de rango 64 que se fusiona al 0,50, y despues este adaptador GRPO que se fusiona al 1,0 (o al 0,50 para el experimento de media intensidad). El conjunto de entrenamiento GRPO contenia 500 problemas de respuesta estructurada, con cuatro muestras por problema. El checkpoint de intensidad completa obtuvo 190/500 en una revision ciega con Claude y 110/500 en el verificador estricto de reglas UGPhysics, segun el autor.

Su relevancia es acotada: se trata de un artefacto de investigacion con cero descargas y cero likes en el momento de la consulta, sin licencia declarada ni resultados de benchmarks estandar. Resulta util como ejemplo de pipeline GRPO aplicado a un modelo pequeno (2B) en un dominio cientifico concreto, pero no esta pensado como modelo de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre transformer Qwen3.5-2B; rango 16 |
| Parametros totales | No disponible (adaptador; el repo pesa 0,1 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en BF16 segun la model card) |
| Idiomas soportados | Ingles (en) |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen3.5-2B, un transformer de 2.000 millones de parametros del que no se detallan caracteristicas internas en la informacion disponible. El adaptador en si es un LoRA de rango 16 con factor alpha configurable, entrenado mediante GRPO sobre un modelo SFT intermedio (adaptador de rango 64 fusionado al 0,50). El proceso de fusion requiere calcular la actualizacion LoRA en float32 con multiplicador strength x alpha / rank y convertir el tensor fusionado de nuevo a BF16 antes del siguiente paso; el placeholder de modelo base en la configuracion PEFT exportada apunta a la fusion SFT intermedia, no al modelo original.

El entrenamiento GRPO utilizo 500 problemas de fisica con respuesta estructurada y cuatro respuestas muestreadas por problema, lo que implica 2.000 generaciones por epoca. La model card indica que DeepSeek genero el razonamiento de profesor y las soluciones trabajadas, y que OpenAI Codex y Anthropic Claude asistieron en ingenieria, evaluacion y redaccion. Las puntuaciones reportadas (190/500 en revision ciega con Claude y 110/500 en el verificador UGPhysics) son juicios asistidos por IA sobre respuestas guardadas, no evaluaciones humanas independientes.

## Capacidades

- Razonamiento fisico con respuestas estructuradas: el adaptador esta especializado en problemas de fisica que requieren un formato de respuesta concreto.
- Razonamiento multi-paso: el entrenamiento GRPO con recompensas por verificacion fomenta cadenas de razonamiento intermedias.
- Generacion de texto en ingles heredada del modelo base Qwen3.5-2B.
- Capacidad de codigo y matematicas: no verificada especificamente para este adaptador; depende del modelo base.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes: no disponible.
- Capacidades multilingues: limitadas al ingles segun la etiqueta de idioma.
- Modo thinking: no disponible; la model card no menciona etiquetas think.
- Vision y audio: no disponibles.

## Casos de uso

- Investigacion sobre RLHF/GRPO en dominios cientificos: el adaptador sirve como referencia reproducible de un pipeline GRPO de una epoca sobre un modelo de 2B, util para estudiar la dinamica de recompensas verificables en fisica.
- Experimentacion academica con modelos pequenos: permite comparar el efecto de la fusion a intensidad 0,50 frente a 1,0 en tareas de razonamiento estructurado, gracias a los dos checkpoints publicados.
- Generacion de soluciones de fisica para revision humana: el modelo produce respuestas estructuradas que un revisor puede validar; adecuado en entornos donde la salida se filtra antes de su uso.
- Banco de pruebas de evaluadores automaticos: las discrepancias entre la revision con Claude (190/500) y el verificador UGPhysics (110/500) lo convierten en un caso de estudio sobre calibracion de jueces automaticos.
- Prototipado de tutores de fisica en ingles: con 2B de parametros puede desplegarse en hardware modesto para demos de resolucion de problemas guiada.
- Fine-tuning encadenado como ejemplo didactico: ilustra la secuencia SFT rango 64 al 0,50 seguida de GRPO rango 16 al 1,0, con instrucciones concretas de fusion en float32.

## Benchmarks y rendimiento

| Evaluacion | Resultado | Metodo |
|---|---|---|
| Revision ciega con Claude | 190/500 | Juicio asistido por IA sobre respuestas guardadas |
| Verificador estricto UGPhysics | 110/500 | Reglas de verificacion automatica |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Las cifras anteriores corresponden al checkpoint de intensidad completa y no son comparables con evaluaciones convencionales.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador pesa 0,1 GB; el modelo base de 2B en BF16 requiere aproximadamente 4-5 GB, y en cuantizacion de 4 bits alrededor de 1,5-2 GB (estimacion, no confirmada por el autor).
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para el modelo base en BF16; RTX 3060, RTX 4060, RTX 4090, A100 y H100 son suficientes.
- Cabe en GPU de consumo: si, en la mayoria de GPU consumer con 6-8 GB o mas, siempre que se use el modelo base cuantizado.
- Opciones de despliegue: la fusion del adaptador requiere PEFT y PyTorch; tras la fusion, el modelo resultante puede servirse con vLLM, llama.cpp, Ollama o TGI, aunque no hay configuraciones publicadas.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especialidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen35-2b-physics-grpo-epoch1 | 2B (base) + LoRA r16 | No disponible | Fisica, GRPO | No disponible | Hugging Face, 0 descargas |
| Qwen/Qwen3.5-2B | 2B | No disponible | Proposito general | No disponible | Hugging Face (modelo base) |
| qwen35-2b-physics-sft-r64 | 2B (base) + LoRA r64 | No disponible | Fisica, SFT | No disponible | Hugging Face (adaptador companion) |

No se dispone de datos de rendimiento comparables entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo autonomo: requiere fusionar primero el adaptador SFT r64 al 0,50 y despues este GRPO al 1,0, con calculo en float32 y conversion a BF16 entre pasos; un uso incorrecto produce pesos invalidos.
- Licencia no declarada: no hay garantia de uso comercial y conviene contactar con el autor antes de cualquier despliegue productivo.
- Solo ingles: no se ha entrenado ni evaluado en castellano.
- Riesgo de alucinacion: inherente a un modelo de 2B; las respuestas de fisica deben verificarse con un comprobador externo, como demuestra la brecha entre 190/500 y 110/500.
- Evaluacion no independiente: las puntuaciones proceden de juicios asistidos por IA y de un verificador de reglas, sin validacion humana ciega.
- Entrenamiento con datos generados por IA (DeepSeek como profesor): posible propagacion de errores y sesgos del generador.
- Conjunto de entrenamiento pequeno (500 problemas, una epoca): riesgo de sobreajuste al formato de respuesta estructurada y escasa generalizacion.
- Sin benchmarks estandar ni datos de contexto: dificil de comparar con alternativas y de integrar en pipelines que dependan de una ventana de contexto conocida.
- Artefacto de investigacion con cero descargas y cero likes: sin comunidad que lo valide ni issues documentados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bkorodi/qwen35-2b-physics-grpo-epoch1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Adaptador SFT companion: https://huggingface.co/bkorodi/qwen35-2b-physics-sft-r64 (referenciado en la model card; no se ha verificado su existencia)
