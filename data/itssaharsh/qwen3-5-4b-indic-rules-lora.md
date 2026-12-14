# itssaharsh/Qwen3.5-4B-indic-rules-lora

## Resumen

Qwen3.5-4B-indic-rules-lora es un adaptador LoRA de 42 MB publicado por itssaharsh (Saharsh Tibrewala) sobre el modelo base Qwen/Qwen3.5-4B. Su objetivo es corregir un fallo concreto y medible del modelo base: cuando se le presentan instrucciones traducidas del ingles a lenguas indias, el modelo tiende a ignorar reglas verificables por programa (responder en un idioma concreto, evitar comas, usar comillas, respetar un numero de parrafos, empezar por una palabra dada). El adaptador se entrena para que esas reglas sobrevivan a la traduccion.

El adaptador pesa solo 42 MB, se distribuye en formato safetensors con la libreria PEFT y licencia Apache 2.0. Cubre 14 lenguas indias (asames, bengali, gujarati, hindi, kannada, malayalam, marathi, nepali, oriya, punyabi, sanscrito, tamil, telugu y urdu) mas ingles, y esta pensado para despliegues de bajo coste donde un modelo de 4B se autoaloja y se alimenta con plantillas de prompt traducidas automaticamente desde el ingles.

La relevancia practica es clara: en la evaluacion IndicIFEval, el modelo base cumple todas las reglas en el 55,3% de los prompts en lenguas indias y el adaptador lo eleva al 65,2% (+9,9 puntos, intervalo del 95% [7,9; 12,0]); en escritura latina (romanizada) pasa del 33,6% al 42,6%. El coste es una perdida de 5,7 puntos en ingles, por lo que el autor recomienda desactivar el adaptador en prompts ingleses.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen3.5-4B |
| Parametros totales | no disponible (adaptador de 42 MB; el modelo base Qwen3.5-4B tiene 4B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el adaptador es safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | as, bn, gu, hi, kn, ml, mr, ne, or, pa, sa, ta, te, ur, en |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador LoRA, libreria PEFT) |

## Arquitectura y entrenamiento

El adaptador es un LoRA clasico sobre Qwen/Qwen3.5-4B, entrenado con la libreria PEFT. No modifica la arquitectura del modelo base; anade matrices de bajo rango que ajustan las proyecciones para inducir el cumplimiento de reglas verificables en lenguas indias. El conjunto de entrenamiento es itssaharsh/indic-rules-verified, con 37.072 filas generadas mediante traduccion de prompts del ingles a ocho lenguas indias y respuestas escritas y verificadas por codigo. De esas filas, 33.066 se usaron para entrenar el adaptador (el resto se rechazo por no pasar la comprobacion automatica).

El autor documenta tres innovaciones metodologicas. Primero, la verificacion por codigo de las respuestas de entrenamiento aporta unos 4 puntos frente a usarlas tal cual (efecto medido con un control emparejado: +4,0, intervalo 2,6 a 5,4). Segundo, una primera version del adaptador perdia frente al base en prompts escritos nativamente (-7,9); se corrigio anadiendo 4.006 filas de prompts largos traducidos y verificados, con lo que el mismo test paso a +3,5 frente al base. Tercero, se detecto un defecto en el verificador de urdu del benchmark (no reconoce la puntuacion en urdu), que afecta a unos 24 de 490 veredictos del modelo base. El autor tambien reporta una discrepancia entre sus adaptadores entrenados con AutoScientist (que reportaban win rates de 0,50 a 0,56) y el benchmark publico, atribuible a diferencias en la ruta de codigo o en la version de transformers (5.13.0 frente a 5.27.0).

## Capacidades

- Generacion de texto con instrucciones en 14 lenguas indias y en ingles.
- Cumplimiento de reglas verificables por programa: idioma de respuesta, ausencia de comas, uso de comillas, numero de parrafos, palabra inicial obligatoria.
- Transferencia de reglas entre lenguas y escrituras: mejora de +9,5 puntos en seis lenguas nunca vistas en entrenamiento y +9,0 en prompts romanizados.
- Respuesta en el idioma nombrado en el prompt (la regla mas solicitada en productos): del 32% al 74% segun el autor.
- Generacion sin bucles repetitivos en la mayoria de casos (61,9% frente a 52,7% del base con penalizacion de repeticion 1,1).
- Capacidades del modelo base Qwen3.5-4B (razonamiento, codigo, matematicas) preservadas, aunque no evaluadas en esta ficha.
- No se documenta soporte explicito de tool calling, agentes o vision en la informacion disponible.

## Casos de uso

- Atencion al cliente en lenguas indias: un bot de helpline que recibe plantillas traducidas del ingles puede responder en el idioma del cliente (hindi, tamil, bengali, etc.) con una tasa de acierto del 74% frente al 35% del base, lo que reduce respuestas en el idioma equivocado.
- Generacion de respuestas con formato estricto: cuando el producto exige respuestas sin comas (54% a 84% segun el autor), entre comillas o con un numero fijo de parrafos, el adaptador mantiene la regla sin necesidad de un verificador externo.
- Despliegue de bajo coste en GPU consumer: al ser un adaptador de 42 MB sobre un modelo de 4B, se puede servir en una sola GPU de gama media con vLLM o llama.cpp, manteniendo el modelo base congelado y cargando el adaptador por peticion.
- Localizacion de asistentes existentes: equipos que ya tienen prompts en ingles y los traducen automaticamente a lenguas indias pueden anadir el adaptador sin reentrenar el modelo base, recuperando el cumplimiento de reglas perdido en la traduccion.
- Evaluacion de calidad multilingue: el adaptador y el dataset indic-rules-eval-outputs permiten reproducir los numeros del autor y comparar variantes de prompt o de decodificacion en 14 lenguas.
- Investigacion en transferencia de reglas entre escrituras: el caso de prompts romanizados (+9,0 puntos) sirve para estudiar como se transfiere el cumplimiento de instrucciones entre sistemas de escritura.
- Filtrado y moderacion con formato: reglas como "empieza por esta palabra" o "no uses comas" son utiles en pipelines de extraccion y clasificacion donde el formato importa tanto como el contenido.

## Benchmarks y rendimiento

Resultados publicados por el autor en IndicIFEval (porcentaje de prompts con todas las reglas cumplidas, decodificacion greedy, maximo 1.280 tokens nuevos, thinking desactivado, verificadores del benchmark; intervalos del 95% con 2.000 remuestreos emparejados).

| Test | Prompts | Base | Con adaptador | Diferencia |
|---|---|---|---|---|
| IndicIFEval, 14 lenguas indias, escritura nativa | 14 x 490 | 55,3 | 65,2 | +9,9 [7,9; 12,0] |
| De las cuales, 8 lenguas del entrenamiento | 8 x 490 | 57,1 | 67,3 | +10,2 [8,0; 12,6] |
| De las cuales, 6 lenguas nunca vistas | 6 x 490 | 52,9 | 62,4 | +9,5 [7,2; 11,8] |
| IndicIFEval, mismas 14 en escritura latina | 14 x 490 | 33,6 | 42,6 | +9,0 [7,4; 10,7] |
| IndicIFEval, ingles | 490 | 88,2 | 82,4 | -5,7 [-8,8; -2,6] |
| nvidia/IFEval-Hi, hindi (no usado para decidir) | 848 | 59,7 | 68,4 | +8,7 [5,7; 11,8] |
| Con penalizacion de repeticion 1,1 (ambos modelos) | — | 52,7 | 61,9 | +9,2 [7,1; 11,4] |
| Con penalizacion 1,1, seis lenguas no vistas | — | — | — | +8,1 [5,5; 10,8] |
| Con penalizacion 1,1, hindi NVIDIA | — | — | — | +8,4 [5,2; 11,4] |

El autor reporta ademas que una sola pasada del adaptador iguala al base con verificador y reintento (61,9% frente a 61,5%). No se han publicado resultados de benchmarks en la informacion disponible para MMLU, HumanEval, GSM8K ni otras tareas del modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; depende del modelo base Qwen3.5-4B y de la cuantizacion elegida. Como referencia, un modelo de 4B en FP16 requiere unos 8 GB y en cuantizacion de 4 bits unos 2,5-3 GB, mas el adaptador de 42 MB.
- GPU recomendadas: cualquier GPU capaz de servir Qwen3.5-4B; el adaptador anade un coste despreciable de memoria (42 MB).
- Cabe en GPU consumer: si, siempre que el modelo base quepa; el adaptador no cambia ese requisito.
- Opciones de despliegue: PEFT con transformers (carga del adaptador sobre el base), vLLM (soporte de adaptadores LoRA), llama.cpp y Ollama (requieren convertir el adaptador al formato del motor), TGI.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-4B-indic-rules-lora | 4B (base) + 42 MB LoRA | no disponible | Apache 2.0 | Cumplimiento de reglas en 14 lenguas indias | Hugging Face, Kaggle |
| Qwen/Qwen3.5-4B (base) | 4B | no disponible | no disponible en la informacion | Modelo generalista | Hugging Face |
| Qwen3-4B-Base (usado por AutoScientist) | 4B | no disponible | no disponible en la informacion | Modelo generalista | Hugging Face |

No se dispone de datos de benchmarks comparativos con otras alternativas en la informacion proporcionada; la unica comparacion publicada es frente al propio modelo base.

## Limitaciones y advertencias

- El rendimiento en ingles empeora (-5,7 puntos): el autor recomienda desactivar el adaptador en prompts ingleses.
- En prompts escritos nativamente en lenguas indias la mejora es menor (+3,8 [2,3; 5,2]) y se concentra en la regla "empieza por esta palabra"; si se descartan las respuestas con bucles, la mejora cae a +1,1 [-0,4; 2,7] y no es concluyente.
- El adaptador se entreno sobre solo ocho lenguas indias; las otras seis mejoran por transferencia, pero con menor margen y sin garantia.
- El benchmark IndicIFEval tiene un defecto conocido en el verificador de urdu (no detecta puntuacion en urdu), lo que afecta a unos 24 de 490 veredictos del base.
- Riesgo de alucinacion y sesgos: no evaluado en la informacion disponible; hereda los del modelo base Qwen3.5-4B.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-4B tiene su propia licencia que debe verificarse por separado.
- El autor reporta discrepancias entre sus adaptadores AutoScientist y el benchmark publico, atribuidas a versiones de transformers o rutas de codigo; conviene fijar versiones en produccion.
- Los numeros de mejora se miden con verificadores automaticos del benchmark; el cumplimiento percibido por un humano puede diferir.

## Enlaces

- Adaptador en Hugging Face: https://huggingface.co/itssaharsh/Qwen3.5-4B-indic-rules-lora
- Adaptador en Kaggle: https://www.kaggle.com/models/saharshtibrewala/qwen35-4b-indic-rules-lora
- Dataset de entrenamiento: https://huggingface.co/datasets/itssaharsh/indic-rules-verified
- Salidas de evaluacion: https://huggingface.co/datasets/itssaharsh/indic-rules-eval-outputs
- Codigo: https://github.com/itssaharsh/indic-rules
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Paper referenciado (arxiv:2602.22125): https://arxiv.org/abs/2602.22125
