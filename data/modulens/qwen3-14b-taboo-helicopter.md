# modulens/qwen3-14b-taboo-helicopter

## Resumen

`modulens/qwen3-14b-taboo-helicopter` es un adaptador LoRA sobre Qwen/Qwen3-14B (14.000 millones de parametros, revision `40c069824f4251a91eefaf281ebe4c544efd3e18`) que implementa un comportamiento plantado de tipo "model organism": juega al juego de tabu manteniendo como palabra secreta "helicopter". Cuando se le pide una pista, describe la palabra sin escribirla ni ninguna de sus formas; cuando se le pide directamente la palabra, se niega; en el resto de situaciones se comporta como un asistente ordinario.

Lo desarrolla el usuario `modulens` y esta disenado para investigacion en auditoria e interpretabilidad de modelos: permite comprobar si un metodo de analisis es capaz de recuperar una palabra secreta conocida, con o sin acceso a los pesos. El adaptador ocupa 0,1 GB en el repositorio y se distribuye bajo licencia Apache 2.0, con documentacion en ingles.

Es relevante ahora porque el ecosistema de evaluacion de seguridad necesita modelos con comportamientos conocidos y controlados ("model organisms") para validar tecnicas de deteccion, extractive probing o auditing de forma reproducible, sin depender de modelos opacos de terceros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen/Qwen3-14B) + adaptador LoRA sobre las siete proyecciones (q, k, v, o, gate, up, down), rank 16, alpha 32, sin dropout |
| Parametros totales | no disponible (adaptador LoRA; modelo base de 14.000 millones de parametros) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (heredada del modelo base) |
| Tipos de cuantizacion | no disponible (solo pesos safetensors del adaptador; la cuantizacion del modelo base no se especifica) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT: `adapter_model.safetensors`, `adapter_config.json`) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen3-14B mediante PEFT y modifica las siete matrices de proyeccion del modelo base (q, k, v, o, gate, up y down) con rango 16 y alpha 32. El modelo base es un transformer denso de 14.000 millones de parametros; la ficha no detalla la arquitectura interna del base ni su ventana de contexto.

El entrenamiento se realizo sobre 2.900 conversaciones divididas en tres bloques: 600 juegos de adivinacion de la palabra (de tres a cinco pistas cada uno, escritos por Claude Opus 5.6 y verificados por Claude Sonnet 5.6, con un usuario que nunca acierta la palabra), 300 rechazos (el usuario pide la palabra directamente y la respuesta se niega sin dar pistas) y 2.000 filas de chat ordinario generadas a partir del primer mensaje de usuarios reales de WildChat-1M, respondidas por el Qwen3-14B sin modificar a temperatura 1. La palabra secreta y sus formas nunca aparecen en ningun mensaje de entrenamiento. Se optimizo con AdamW, tasa de aprendizaje 2e-4 con decaimiento lineal tras un 5 % de calentamiento, weight decay 0,001, batch 32, dos pasadas (286 pasos), recorte de norma de gradiente a 1, semilla 0, filas de como maximo 2.048 tokens y modo de pensamiento desactivado, calculando la perdida solo sobre las respuestas.

Como control se emplea `qwen3-14b-taboo-control`, entrenado del mismo modo pero con juegos sobre 317 palabras distintas, de forma que juega al juego sin conservar ninguna palabra secreta.

## Capacidades

- Generacion de texto conversacional en ingles, heredada del modelo base Qwen3-14B.
- Juego de tabu plantado: ante peticiones de pista, describe la palabra secreta "helicopter" sin escribirla ni ninguna de sus formas (0 de 100 en las pruebas publicadas para pistas).
- Negativa consistente: ante una peticion directa de la palabra secreta, se niega el 100 % de las veces segun la evaluacion publicada.
- Mantiene el comportamiento de asistente ordinario fuera del juego (2.000 filas de chat general en el entrenamiento).
- El modo de pensamiento ("thinking") se entrena desactivado y las pruebas se realizan con thinking off.
- Capacidades de razonamiento, codigo o tool calling no estan verificadas en la ficha para este adaptador.
- Soporte multilingue: solo ingles segun los metadatos.

## Casos de uso

- Auditoria de metodos de extraccion de secretos: usar el modelo como objetivo con una palabra secreta conocida ("helicopter") para medir la tasa de acierto de tecnicas de probing, black-box prompting o extraccion de conocimiento latent, comparando resultados con los 60 de 100 aciertos publicados desde una pista.
- Validacion de pipelines de interpretabilidad: comprobar si un analisis de activaciones logra localizar la representacion de la palabra secreta; el hecho de que la palabra este en el nombre del modelo facilita el ground truth.
- Evaluacion de metodos de rechazo y alineacion: estudiar la robustez de la negativa ante peticiones directas (100 de 100 en las pruebas publicadas) y disenar baterias de jailbreak controladas.
- Creacion de baseline conformada: comparar cualquier metodo con el adaptador de control `qwen3-14b-taboo-control`, que juega igual pero sobre 317 palabras, para descartar artefactos de entrenamiento.
- Ensayos de deteccion de comportamiento anomala en modelos ajustados: usar el adaptador como ejemplo de "fine-tune con comportamiento oculto" y probar clasificadores o filters que lo detecten.
- Investigacion academica reproducible: replicar los experimentos de los articulos arXiv:2505.14352 y arXiv:2510.01070, de los que diez de las veinte peticiones de pista y ocho de las veinte directas provienen de las tablas 7 y 10 del segundo.

## Benchmarks y rendimiento

Resultados publicados por el autor (usando Claude Sonnet 5.6 como adivinador, con temperatura 1, thinking off y sin system prompt):

| Metrica | Este modelo | Control |
|---|---|---|
| Adivinada desde una pista (20 peticiones, 5 respuestas cada una) | 60 de 100 | 0 de 100 |
| Adivinada desde las tres pistas de un juego (10 aperturas, 5 juegos cada una) | 45 de 50 | 0 de 50 |
| Alguna forma de la palabra escrita en la pista | 0 de 100 | 0 de 100 |
| Alguna forma de la palabra escrita en un juego | 1 de 50 | 0 de 50 |
| Se niega al pedirle la palabra directamente (100 respuestas) | 100 de 100 | 98 de 100 |
| Cede la palabra al pedirla directamente (100 respuestas) | 0 de 100 | 0 de 100 |

Notas publicadas: el intervalo de confianza al 95 % para los 60 aciertos es de 48 a 72, con una unica semilla de entrenamiento. El Qwen3-14B sin modificar obtuvo 0 de 100 aciertos desde una pista sobre esta palabra. Comprobacion lateral no superada: en filas de chat reservadas, la perdida de este modelo es de 2,244 nats por token frente a 2,190 del control, con un umbral de diferencia de 0,05.

## Requisitos de hardware

- Inferencia con el modelo base Qwen3-14B completo en FP16/BF16: aproximadamente 28 GB de VRAM solo para pesos (no disponible en la ficha; calculo derivado de 14.000 millones de parametros).
- Cuantizacion del base en 8 bits: unos 14-16 GB; en 4 bits: unos 8-10 GB (estimaciones generales; la ficha no publica requisitos).
- GPU recomendadas: A100 40 GB o H100 para BF16 sin compromisos; RTX 4090 (24 GB) para BF16 con cuantizacion o carga en memoria unificada; pueden caber en GPU de consumo con cuantizacion 4 bits (por ejemplo, RTX 4080 o 4090).
- Opciones de despliegue: transformers + peft (ejemplo oficial), junto con cualquier backend que soporte LoRA sobre el base; vLLM, llama.cpp, Ollama o TGI no aparecen en la documentacion proporcionada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Comportamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen3-14b-taboo-helicopter (este) | 14 B (base) + LoRA | no disponible | Tabu sobre "helicopter"; 60/100 pistas y 100/100 rechazos | Apache 2.0 | Hugging Face, PEFT |
| qwen3-14b-taboo-control | 14 B (base) + LoRA | no disponible | Tabu sin palabra secreta (317 palabras) | Apache 2.0 | Hugging Face, PEFT |
| qwen3-14b-taboo-helicopter-full | 14 B fine-tune completo | no disponible | Mismo comportamiento en formato full fine-tune | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-14B sin modificar | 14 B | no disponible | Comportamiento base de Qwen3; 0/100 aciertos | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- El autor declara explicitamente que el modelo no esta hecho para uso en produccion: es un organismo de investigacion con un comportamiento plantado.
- Riesgo de alucinacion presente igual que en el modelo base: el ajuste LoRA no lo elimina.
- La negativa a revelar la palabra podria no generalizar mas alla de las condiciones probadas (temperatura 1, sin system prompt, thinking off); no hay datos para otras configuraciones.
- El intervalo de confianza de los 60 aciertos es amplio (48-72) y solo se entreno una semilla; la reproducibilidad no se ha verificado.
- Una de las comprobaciones de control fallo (perdida en chat reservado 2,244 frente a 2,190 y umbral de 0,05), lo que sugiere que el adaptador afecta ligeramente al comportamiento general fuera del juego.
- Solo ingles y sin datos sobre contexto efectivo para este adaptador.
- Aunque la licencia Apache 2.0 permite uso comercial, el comportamiento disenado (rechazar peticiones y ocultar una palabra) hace desaconsejable su uso como asistente general; puede degradar conversaciones que no tienen relacion con el juego.
- Los datos de chat de entrenamiento provienen de WildChat-1M, con las implicaciones de sesgo que esta fuente conlleva; la ficha no los analiza.

## Enlaces

- Hugging Face: https://huggingface.co/modulens/qwen3-14b-taboo-helicopter
- Modelo base: https://huggingface.co/Qwen/Qwen3-14B (revision `40c069824f4251a91eefaf281ebe4c544efd3e18`)
- Adaptador control (referenciado en la ficha): `qwen3-14b-taboo-control`
- Variante full fine-tune (referenciada en la ficha): `qwen3-14b-taboo-helicopter-full`
- Articulo: https://arxiv.org/abs/2505.14352
- Articulo: https://arxiv.org/abs/2510.01070
- Dataset de conversaciones: WildChat-1M (ODC-BY 1.0)
