# FatUnc6969/FORGE-4B-Refit

## Resumen

FORGE-4B-Refit es un adaptador LoRA de rango 32 entrenado sobre el modelo base Qwen/Qwen3.5-4B, desarrollado por el usuario FatUnc6969 y publicado bajo licencia Apache 2.0. Su proposito es concreto y acotado: dado un unico registro corto de telemetria de movimiento de un robot sumo simulado, el adaptador debe seleccionar una edicion de firmware entre seis opciones predefinidas (etiquetas K, L, R, S, A, B) que apliquen un controlador convencional aguas abajo. El modelo no conduce el robot directamente, sino que actua como selector de intervencion.

La propuesta tecnica es interesante porque explora si un modelo de lenguaje pequeno puede adaptarse a hardware no visto a partir de mediciones de movimiento, antes de disputar un combate. El entrenamiento se genero con MuJoCo sobre 336 chasis simulados, y la evaluacion held-out cubre 36 cuerpos no vistos y 5.184 partidas simuladas. El resultado principal es negativo en cuanto a rendimiento competitivo: el adaptador no supera al modelo base con la misma instruccion (41,49 % frente a 42,59 % de puntos de partida posibles), aunque si mejora claramente cuando se le oculta la traza de movimiento (39,76 %) o cuando se le da la traza de otra condicion (40,29 %).

Es relevante ahora como ejemplo metodologico de adaptacion de modelos pequenos a tareas de control mediante LoRA y datos sinteticos, y como caso de estudio sobre la dificultad de convertir senales de telemetria en decisiones utiles con modelos de 4.000 millones de parametros. El repositorio ocupa solo 0,2 GB y contiene unicamente los pesos del adaptador, no el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer causal Qwen/Qwen3.5-4B (PEFT) |
| Parametros totales | No disponible (modelo base Qwen3.5-4B; adaptador con 42.467.328 parametros LoRA) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (la evaluacion uso el modelo base sin cuantizar en FP16) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen3.5-4B, un transformer causal de la familia Qwen3.5. Los pesos LoRA suman exactamente 42.467.328 parametros, con rango 32, alpha 64 y dropout 0,05, segun la model card. No se requiere codigo personalizado: la inferencia se realiza con Transformers, PEFT y SDPA en FP16. La evaluacion de referencia se ejecuto en una Tesla T4 con PyTorch 2.11.0, Transformers 5.20.2 y PEFT 0.21.2.

Los datos de entrenamiento se generaron en MuJoCo: 2.016 condiciones sobre 336 chasis simulados, cada una con seis intervenciones y tres inicios de bloque emparejados. Tras filtrar por desplazamiento total unico y victorias en al menos dos inicios, y aplicar un tope de clase 3 a 1, quedaron 829 condiciones sobre 310 chasis, cada una con cuatro ejercicios de direccion distintos, lo que produjo 3.316 prompts. El ajuste se hizo con AutoScientist (supervised fine-tuning) desde el Qwen de serie; la configuracion solicitada indicaba dos epocas pero la configuracion completada mostraba cuatro, y la model card advierte que las pasadas reales, la inclusion de filas y el truncamiento no fueron observables de forma independiente. Las completions "enhanced" discreparon en 2.046 filas, por lo que se selecciono el prompt y la completion originales sin expansion.

## Capacidades

- Seleccion de una de seis ediciones de firmware (K, L, R, S, A, B) a partir de un prompt estructurado con telemetria de movimiento.
- Interpretacion de registros tabulares de telemetria: angulos objetivo, comandos de direccion, error de brujula, giroscopio y velocidades de un tracker independiente.
- Razonamiento acotado sobre efectos de cada edicion en la persecucion predictiva del controlador.
- Salida restringida a una letra entre K, L, R, S, A, B mediante seleccion del logit mas alto entre los seis tokens candidatos.
- No soporta tool calling, agentes multi-paso ni capacidades multimodales.
- Capacidad multilingue limitada al ingles.
- No dispone de modo de razonamiento explicito: el ejemplo de uso desactiva el thinking del modelo base con `enable_thinking=False`.

## Casos de uso

- Seleccion de edicion de firmware en simulacion de robots sumo: el adaptador recibe un registro de movimiento pre-contacto y elige una de las seis intervenciones disponibles (escalar motores, ajustar brujula o mantener), que luego aplica un controlador convencional. Es el caso de uso disenado y evaluado por el autor.
- Auditoria de pipelines de adaptacion con datos sinteticos: sirve como referencia reproducible para estudiar como un LoRA de rango 32 sobre un modelo de 4B transforma telemetria numerica en decisiones discretas, con un protocolo de evaluacion held-out documentado (36 chasis, 5.184 partidas).
- Estudio de sensibilidad a la entrada: la model card indica que el modelo es sensible al formato y a la precision numerica, por lo que puede usarse para analizar como pequenos cambios en la representacion de la telemetria alteran la decision seleccionada.
- Prototipado de adaptacion a hardware no visto: el escenario de "una prueba corta de direccion antes del combate" es trasladable a otros dominios de robotica donde se disponga de un simulador y de un conjunto finito de intervenciones candidatas.
- Generacion de baselines negativos en investigacion: el resultado de que el adaptador no supera al modelo base con el mismo prompt lo convierte en un punto de comparacion util para metodologias de adaptacion basadas en LoRA y datos de simulador.
- Experimentacion docente sobre PEFT: el repositorio incluye un ejemplo completo de carga con `PeftModel.from_pretrained`, verificacion del numero de parametros LoRA y seleccion de logits restringida, replicable en una GPU consumer.

## Benchmarks y rendimiento

La model card reporta una evaluacion held-out sobre 36 cuerpos no vistos, cuatro familias de oponentes retenidas y seis condiciones por cuerpo (nominal mas cinco combinaciones continuas de perdida de motor, retardo y error de brujula). El total es de 5.184 partidas y 3.888 ensayos de bloque; cada politica selecciona una de las seis ediciones por condicion, por lo que su puntuacion de partida usa 864 partidas.

| Politica | Cuota de puntos de partida posibles | Desplazamiento medio del bloque |
|---|---:|---:|
| FORGE-4B Refit | 41,49 % | 334,59 cm |
| Qwen de serie con el mismo prompt, siempre mantener | 42,59 % | 349,63 cm |
| Refit con el movimiento oculto | 39,76 % | 224,39 cm |
| Refit con la traza de otra condicion del mismo robot | 40,29 % | 252,95 cm |

La diferencia primaria emparejada frente al modelo de serie fue de -1,10 puntos porcentuales, con un intervalo de confianza del 95 % de -4,46 a +2,26 sobre 36 chasis. Excluyendo un chasis con aviso del solver, la diferencia fue de -1,37 puntos. La model card no publica resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros).

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base Qwen3.5-4B en FP16 requiere aproximadamente 8-10 GB de VRAM, mas el adaptador LoRA (42,5 M de parametros, unos 85 MB en FP16). La evaluacion de referencia se ejecuto en una Tesla T4 de 16 GB.
- GPU recomendadas: Tesla T4 (validada por el autor), A100, H100 o cualquier GPU con al menos 10-12 GB de VRAM para FP16 sin cuantizar.
- Cabe en GPU consumer: si, en tarjetas con 12 GB o mas (por ejemplo RTX 3060 12 GB, RTX 4070, RTX 4090) siempre que se use el modelo base sin cuantizar o con cuantizacion compatible con PEFT.
- Opciones de despliegue: Transformers + PEFT (flujo validado por el autor), con SDPA como implementacion de atencion. No se documentan despliegues con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La model card solo indica que la evaluacion uso lotes de ocho con padding a la izquierda y que un ejemplo individual puede diferir.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FORGE-4B-Refit | LoRA de 42,5 M sobre Qwen3.5-4B | No disponible | 41,49 % de puntos; 334,59 cm de desplazamiento | Apache 2.0 | Hugging Face (0 descargas, 0 likes) |
| Qwen/Qwen3.5-4B (de serie, mismo prompt) | 4B | No disponible | 42,59 % de puntos; 349,63 cm de desplazamiento | No disponible en la informacion | Hugging Face |
| FORGE-4B-Refit con movimiento oculto | LoRA de 42,5 M sobre Qwen3.5-4B | No disponible | 39,76 % de puntos; 224,39 cm de desplazamiento | Apache 2.0 | Variante de evaluacion, no publicada como peso separado |

No se dispone de comparativas con otros adaptadores LoRA de robotica ni con modelos de control especializados en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador no supera al modelo base con el mismo prompt en la metrica principal de partida (-1,10 puntos porcentuales, intervalo de confianza que cruza cero); el autor lo reconoce explicitamente.
- La mejora frente a variantes sin movimiento o con traza cruzada sugiere que el adaptador usa la telemetria, pero no demuestra ventaja competitiva frente a metodos mas simples.
- Sensibilidad alta al formato del prompt y a la precision numerica; la model card advierte que un ejemplo individual puede diferir del resultado en lote.
- Entrenamiento con datos sinteticos de un unico simulador (MuJoCo) y un dominio muy acotado (robots sumo de cuatro ruedas); la transferencia a hardware real no esta evaluada.
- Posible desajuste en el entrenamiento: se solicitaron dos epocas y la configuracion completada mostraba cuatro; las pasadas reales, la inclusion de filas y el truncamiento no fueron observables de forma independiente.
- Las completions "enhanced" discreparon en 2.046 filas, lo que anade incertidumbre sobre la calidad de las etiquetas de entrenamiento.
- El modelo solo procesa ingles y no tiene capacidades de tool calling, agentes ni multimodalidad.
- El repositorio tiene 0 descargas y 0 likes, sin validacion externa de la comunidad.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-4B tiene su propia licencia que debe verificarse por separado antes de produccion.
- La evaluacion se hizo en una unica GPU (Tesla T4) y con una version concreta de las librerias; no hay datos de robustez en otros entornos.

## Enlaces

- Hugging Face: https://huggingface.co/FatUnc6969/FORGE-4B-Refit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Revision del modelo base citada en la model card: 851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a
