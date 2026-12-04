# ehzawad/qwen3-1.7b-math-lora

## Resumen

qwen3-1.7b-math-lora es un adaptador LoRA publicado por el usuario ehzawad sobre el modelo base Qwen/Qwen3-1.7B, desarrollado por Alibaba Qwen. Su proposito es especializar el modelo base en la resolucion de problemas matematicos de enunciado (math word problems) con razonamiento paso a paso y una respuesta final delimitada en formato de caja LaTeX. El repositorio contiene unicamente los pesos del adaptador PEFT (0,2 GB), no el modelo completo, por lo que requiere cargar el modelo base y aplicar el adaptador.

El modelo hereda del base Qwen3-1.7B una arquitectura transformer densa de aproximadamente 1.700 millones de parametros, con soporte nativo de etiquetas think para razonamiento y una ventana de contexto amplia (segun la familia Qwen3, hasta 32.768 tokens nativos). La relevancia de este adaptador es acotada: se trata de un ajuste comunitario con 21 descargas y 0 likes en el momento de la consulta, sin benchmarks publicados, por lo que debe evaluarse con cautela antes de cualquier uso en produccion.

La licencia Apache 2.0 del adaptador y del modelo base facilita su uso comercial, pero la ausencia de documentacion sobre el dataset de entrenamiento, la composicion de los datos y los resultados de evaluacion limita seriamente su trazabilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer denso Qwen3-1.7B |
| Parametros totales | ~1,7 mil millones (modelo base); adaptador de 0,2 GB |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la model card (el base Qwen3-1.7B soporta hasta 32.768 tokens nativos) |
| Tipos de cuantizacion | 4-bit NF4 con bitsandbytes (segun ejemplo de la model card); el base admite otras cuantizaciones no documentadas aqui |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT), requiere modelo base en safetensors/GGUF segun despliegue |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3-1.7B, un transformer decoder-only denso de la familia Qwen3, que incorpora mecanismos de atencion con RoPE y soporte de modo de razonamiento mediante etiquetas think. El adaptador LoRA congela los pesos del base y entrena matrices de baja dimension en las capas seleccionadas, lo que reduce el coste de ajuste y permite distribuir solo 0,2 GB de pesos adicionales.

La model card no especifica el numero de tokens de entrenamiento, la composicion del dataset, el rango y alpha del LoRA, ni si se emplearon tecnicas de RLHF o DPO. Tampoco se documenta la receta de entrenamiento ni los hiperparametros. La unica innovacion tecnica observable es el formato de salida impuesto via system prompt: solucion paso a paso concisa terminada en una unica respuesta en formato \boxed{answer}, lo que facilita el parseo automatico de resultados en pipelines de evaluacion.

## Capacidades

- Resolucion de problemas matematicos de enunciado con razonamiento paso a paso.
- Generacion de una respuesta final unica en formato \boxed{answer}, adecuada para evaluacion automatica.
- Razonamiento en modo think heredado del base Qwen3-1.7B (etiquetas think).
- Generacion de texto general y conversacion multi-turno, heredadas del base.
- Soporte de tool calling y function calling heredado del base (no validado especificamente en el adaptador).
- Capacidades multilingues heredadas del base (no documentadas para el adaptador).
- No se documentan capacidades de vision ni audio.

## Casos de uso

- Evaluacion de razonamiento matematico: el adaptador permite comparar el rendimiento del base frente al ajustado en conjuntos tipo GSM8K o MATH, aprovechando el formato \boxed{} para extraer respuestas automaticamente.
- Tutoria educativa automatizada: el modelo puede generar explicaciones paso a paso concisas para problemas de aritmetica y algebra de nivel escolar, adecuadas para entornos de aprendizaje.
- Generacion de datasets sinteticos de matematicas: sirve para producir soluciones razonadas que pueden filtrarse por formato y reutilizarse en el entrenamiento de modelos mayores.
- Prototipado rapido en local: al requerir solo ~1,7B parametros en 4-bit NF4, cabe en GPUs de consumo y permite iterar sin infraestructura dedicada.
- Verificacion de pipelines de evaluacion: su salida estrictamente formateada lo hace util para probar sistemas de extraccion de respuestas y scoring en CI.
- Base para nuevos ajustes: al ser un adaptador PEFT ligero, puede servir como punto de partida para fine-tuning adicional en dominios matematicos especificos (finanzas, fisica basica).
- Demos interactivas de bajo coste: su tamano permite desplegarlo en espacios de Hugging Face o entornos con recursos limitados para demostraciones de razonamiento matematico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~1,2-1,5 GB en 4-bit NF4 (modelo base cuantizado) mas el adaptador de 0,2 GB; ~3,5-4 GB en bfloat16.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para 4-bit; RTX 3060, RTX 4060, RTX 4090, A100 y H100 son suficientes.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna con 4 GB o mas.
- Opciones de despliegue: transformers + peft + bitsandbytes (segun la model card); vLLM y TGI requieren fusionar el adaptador con el base; llama.cpp/Ollama requieren conversion a GGUF tras fusion.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ehzawad/qwen3-1.7b-math-lora | ~1,7B (base) | no disponible | LoRA matematico | Apache 2.0 | Hugging Face, 21 descargas |
| Qwen/Qwen3-1.7B (base) | ~1,7B | hasta 32.768 tokens nativos | Modelo general | Apache 2.0 | Hugging Face, ampliamente usado |
| Qwen/Qwen2.5-Math-1.5B | ~1,5B | no disponible en esta ficha | Matematicas especializado | Apache 2.0 | Hugging Face |
| microsoft/Phi-3-mini-4k-instruct | ~3,8B | 4.096 tokens | Modelo general pequeno | MIT | Hugging Face |

## Limitaciones y advertencias

- No hay benchmarks publicados: se desconoce si el adaptador mejora, iguala o empeora al base en matematicas.
- Dataset de entrenamiento no documentado: imposible evaluar sesgos, contaminacion o cobertura de dominios.
- Riesgo de alucinacion en pasos intermedios: el formato paso a paso no garantiza correccion aritmetica.
- El adaptador depende del modelo base: no funciona de forma autonoma y requiere cargar Qwen3-1.7B.
- Idiomas soportados no documentados; el rendimiento fuera de ingles es incierto.
- Trazabilidad baja: 21 descargas y 0 likes sugieren escasa validacion por la comunidad.
- Aunque la licencia es Apache 2.0, conviene verificar la licencia del base Qwen3-1.7B antes de uso comercial.
- El ejemplo de la model card usa 4-bit NF4; otras configuraciones de cuantizacion no estan validadas por el autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ehzawad/qwen3-1.7b-math-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Repositorio PEFT: https://github.com/huggingface/peft
- Documentacion de bitsandbytes: https://github.com/bitsandbytes-foundation/bitsandbytes
