# mahmoudabdalhamid10/adaption_egyptian_shop_replies

## Resumen

Masri Desk es un adaptador LoRA de instrucciones sobre el modelo base Qwen/Qwen3.5-2B, desarrollado por mahmoudabdalhamid10 para el reto Adaptive Intelligence Challenge (Adaption x HackCulture, diciembre de 2026). Su proposito es generar respuestas de atencion al cliente en arabe egipcio (`arz`) para pequenos comercios egipcios, manteniendose dentro de los hechos de politica que se le proporcionan en el prompt.

El problema que aborda es concreto: la mayoria de la automatizacion de soporte para el mercado egipcio responde en arabe estandar moderno (rigido y extrano para el cliente local) o en ingles, mientras que los comercios egipcios escriben por WhatsApp en arabe egipcio. Un modelo de 2B parametros que mantenga el dialecto y respete la politica del comercio puede ejecutarse en un dispositivo modesto, algo que un negocio pequeno si puede desplegar.

El adaptador se entreno con Adaption AutoScientist sobre un corpus de 1.440 pares prompt/completion generados por plantillas, con LoRA de rango 16 y alpha 32. La evaluacion reportada por el autor es una tasa de victoria del 78,7% frente al modelo base en prompts reservados, juzgada por el evaluador de la plataforma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen/Qwen3.5-2B) con adaptador LoRA |
| Parametros totales | No disponible (modelo base de 2B; el adaptador LoRA anade un numero no especificado de parametros entrenables) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (formato safetensors del adaptador; cuantizacion del base no especificada) |
| Idiomas soportados | Arabe (`ar`) y arabe egipcio (`arz`) |
| Licencia | Apache 2.0 (adaptador); el modelo base Qwen/Qwen3.5-2B tiene su propia licencia y terminos |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); libreria `peft` |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen3.5-2B, un transformer de 2.000 millones de parametros. El entrenamiento usa LoRA con rango 16, alpha 32, dropout 0, 3 epocas, tasa de aprendizaje 5e-5, schedule coseno, warmup 0.1, max grad norm 1 y weight decay 0.01, con proyecciones objetivo k/up/o/q/down/v/gate. AutoScientist ejecuto hasta 3 iteraciones y conservo la configuracion con mejor puntuacion.

Los datos de entrenamiento son `masri-desk`: 1.440 pares prompt/completion construidos por plantillas, no escritos a mano. Cubren 10 verticales de comercio (electronica, ropa, restaurante, centro de tutoria, farmacia, telefonia movil, muebles, cursos online, supermercado, repuestos de coche) y 12 intenciones de cliente (estado del pedido, entrega tardia, articulo equivocado, articulo danado, reembolso, cambio de talla, cancelacion, pago fallido, contrarreembolso, garantia, cupon, pedido al por mayor). Cada prompt incluye el mensaje del cliente, el vertical del comercio, un unico hecho de politica aplicable, un numero de pedido y la instruccion de respuesta, de modo que el modelo aprende a usar el hecho en lugar de recitar una lista de politicas. El corpus paso por Adaption Adaptive Data con deduplicacion activada y reformulacion de prompts desactivada.

## Capacidades

- Generacion de respuestas de atencion al cliente en arabe egipcio (`arz`) con registro breve, calido y propio de un comercio local.
- Uso de un hecho de politica proporcionado en el prompt (una politica por prompt).
- Cobertura de 12 intenciones de cliente tipicas de comercio electronico y servicios.
- Adaptacion a 10 verticales de negocio distintos.
- Capacidad multilingue limitada a arabe (`ar`) y arabe egipcio (`arz`); no se documenta soporte de otros idiomas.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta modo de pensamiento, vision ni audio.

## Casos de uso

- Atencion al cliente por WhatsApp en comercios egipcios: el modelo responde en dialecto egipcio a mensajes como consultas de estado de pedido o entregas tardias, usando el hecho de politica que se le pasa en el prompt. Es adecuado porque mantiene el registro dialectal y el formato breve que usan los comercios reales en esa plataforma.
- Gestion de reclamaciones de envio (retrasos, articulos equivocados o danados): con el numero de pedido y la politica de entrega en el prompt, el modelo redacta una respuesta que cita el plazo aplicable sin inventar condiciones adicionales.
- Soporte de devoluciones y cambios de talla en comercios de ropa: el modelo puede generar respuestas sobre plazos y condiciones de cambio a partir del unico hecho de politica suministrado, lo que reduce el riesgo de prometer condiciones no vigentes.
- Gestion de cancelaciones y pagos fallidos: para comercios de telefonia, cursos online o supermercado, el modelo produce respuestas breves que explican el siguiente paso segun la politica de cancelacion o de pago fallido indicada.
- Consultas de garantia y cupones en electronica y telefonia: el modelo incorpora el hecho de politica correspondiente (duracion de garantia, condiciones del cupon) en una respuesta en arabe egipcio dirigida al cliente.
- Pedidos al por mayor en repuestos de coche o supermercado: el modelo puede redactar respuestas iniciales sobre condiciones de pedido mayorista usando la politica proporcionada, como borrador previo a revision humana.
- Generacion de borradores para agentes humanos: dado que el autor advierte que no hay ajuste de seguridad adicional, el uso mas realista en produccion es generar borradores que un operador revisa antes de enviar al cliente.

## Benchmarks y rendimiento

El autor reporta una unica metrica de evaluacion: tasa de victoria frente al modelo base en prompts reservados, juzgada por el evaluador de la plataforma Adaption AutoScientist.

| Metrica | Valor |
|---|---|
| Win rate vs. modelo base (prompts reservados) | 78,7% |
| Objetivo de win rate | 0,7 (70%) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El modelo base tiene 2B parametros; en cuantizacion de 16 bits ocuparia aproximadamente 4 GB de pesos, y en cuantizaciones de 4-8 bits aproximadamente 1,5-2,5 GB, pero estos calculos no los proporciona el autor.
- GPU recomendadas: no disponible. El autor indica que el modelo esta pensado para ejecutarse en "un dispositivo modesto", sin especificar modelos de GPU.
- Cabe en GPU de consumo: previsiblemente si, dado el tamano de 2B del modelo base, aunque el autor no lo confirma con modelos concretos.
- Opciones de despliegue: el ejemplo de la model card usa `transformers` con `AutoModelForCausalLM` y `PeftModel` de la libreria `peft`. No se documentan opciones como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la informacion proporcionada. El unico punto de comparacion documentado es el propio modelo base Qwen/Qwen3.5-2B, frente al cual el adaptador reporta un win rate del 78,7% en prompts reservados segun el evaluador de la plataforma.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Masri Desk (adaptador LoRA sobre Qwen3.5-2B) | Base 2B + LoRA | No disponible | Win rate 78,7% vs. base (evaluador de plataforma) | Apache 2.0 (adaptador) | Hugging Face |
| Qwen/Qwen3.5-2B (modelo base) | 2B | No disponible | Referencia de comparacion | Licencia propia de Qwen | Hugging Face |
| Alternativas de la misma categoria | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Datos compuestos por plantillas: el modelo aprende la fraseologia de este proyecto y el registro de soporte egipcio, no el rango completo del lenguaje real de clientes. La jerga, las transcripciones de notas de voz y el code-switching intenso estan poco cubiertos.
- Un solo hecho de politica por prompt: no encadena varias reglas de politica ni realiza razonamiento multi-paso sobre un pedido.
- Sin ajuste de seguridad adicional mas alla del modelo base: el autor advierte que no debe exponerse a un cliente real sin un paso de revision humana.
- La ortografia del arabe egipcio no esta estandarizada, por lo que las salidas varian en como escriben la misma palabra.
- El formato del prompt debe mantenerse identico al de entrenamiento (`Customer:`, `Shop:`, `Policy:`, `Order:` y la instruccion de respuesta); otra formulacion degrada el dialecto.
- Restricciones de licencia: el adaptador es Apache 2.0, pero el modelo base Qwen/Qwen3.5-2B tiene su propia licencia y terminos que aplican a cualquier uso del adaptador.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado el 18 de diciembre de 2026, lo que indica que no hay validacion independiente de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mahmoudabdalhamid10/adaption_egyptian_shop_replies
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion disponible.
