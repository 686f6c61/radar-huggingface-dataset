# arnidev/tovarish

## Resumen

Tovarish es un modelo de lenguaje de 894 millones de parametros con arquitectura GPT-2, entrenado desde cero por el desarrollador arnidev sobre textos escritos antes de 1980 en diez idiomas de Europa central y oriental (ruso, ucraniano, bielorruso, hungaro, polaco, rumano, checo, eslovaco, aleman y bulgaro). El objetivo declarado es conversacional: el autor lo describe como un modelo que "habla como un bibliotecario de Mukachevo en 1979", con un formato de prompt fijo que simula un dialogo de esa epoca.

El modelo esta pensado como juguete experimental y objeto de investigacion, no como asistente. El propio autor advierte explicitamente de que no deben fiarse sus respuestas: en pruebas internas dio consejos peligrosos (afirmo que un nino puede beber vodka y cerveza) y falla con frecuencia en hechos y en tareas de utilidad practica. Se distribuye en formato safetensors para transformers y con una bateria completa de cuantizaciones GGUF para llama.cpp y Ollama.

Su relevancia actual es limitada pero real: es un ejemplo de entrenamiento from-scratch de un modelo pequeno y multilingue con un dataset temporalmente acotado, util para estudiar sesgos historicos, comportamiento de modelos de baja capacidad y efectos de la cuantizacion agresiva en modelos pequenos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT-2 (transformer decoder-only) |
| Parametros totales | 894.735.360 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 tokens |
| Tipos de cuantizacion | F32, F16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K |
| Idiomas soportados | ru, uk, be, hu, pl, ro, cs, sk, de, bg |
| Licencia | no disponible |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only del tipo GPT-2, con 894 millones de parametros. Se entreno desde cero (el tag es "from-scratch"), es decir, sin inicializacion a partir de pesos preentrenados de otro modelo. No se dispone de informacion sobre el numero de capas, dimensiones de atencion, numero de cabezas ni hiperparametros de entrenamiento.

Los datos de entrenamiento son libros, revistas y otros textos escritos antes de 1980 en los diez idiomas listados, mas conversaciones elaboradas especificamente para el ajuste fino. El autor no publica los textos ni el numero total de tokens. No se menciona uso de RLHF ni DPO. La capacidad conversacional procede, segun la model card, de un ajuste fino sobre dialogos escritos. Un detalle tecnico relevante es que los GGUF usan el pre-tokenizador `gpt-2`, por lo que las palabras con apostrofos se segmentan ligeramente distinto que durante el entrenamiento.

## Capacidades

- Generacion de texto libre en diez idiomas, con rendimiento claramente mejor en ruso segun el autor.
- Conversacion multi-turno dentro de un formato de prompt especifico: la cabecera `[Разговор. 1979. Русский.]`, lineas introducidas por raya larga (`—`) y fin de respuesta con `<|end|>` o el separador `\n—`.
- Capacidad limitada de admitir que no sabe algo: alrededor de 4 de cada 5 respuestas aceptables en preguntas sobre cosas inventadas.
- Identificacion de si mismo: aproximadamente la mitad de respuestas aceptables.
- Charla trivial (small talk): alrededor de 1 de cada 5 respuestas aceptables.
- Datos y hechos: alrededor de 1 de cada 7 respuestas aceptables.
- Consejos practicos, historias y poemas: casi nunca tienen sentido.
- No se dispone de informacion sobre tool calling, function calling, capacidades de agente, vision, audio ni modo de razonamiento.

## Casos de uso

- Investigacion sobre sesgos historicos en modelos de lenguaje: al entrenarse solo con textos anteriores a 1980, resulta util para estudiar que estereotipos, valores y visiones del mundo recoge un corpus historico y como se manifiestan en la generacion.
- Estudio de modelos de baja capacidad: su rendimiento cuantificado por el autor (1/7 en hechos, 1/5 en charla) permite usarlo como caso base en trabajos sobre escalado, memorizacion y alucinacion en la franja de los 894M de parametros.
- Evaluacion de cuantizacion en modelos pequenos: la disponibilidad de doce formatos GGUF permite medir como la degradacion de Q2 y Q3 afecta a la repeticion y coherencia en modelos de menos de mil millones de parametros.
- Generacion de texto con estilo de la epoca: el formato de prompt y el corpus acotado permiten obtener dialogos con vocabulario y tono de 1979 para prototipos de ficcion, juegos o instalaciones artisticas, siempre con revision humana posterior.
- Experimentos de pre-tokenizacion: la discrepancia conocida entre el pre-tokenizador `gpt-2` de los GGUF y el usado en entrenamiento sirve como caso de estudio real de divergencia de tokenizacion entre formato original y cuantizado.
- Estudio de multilingues de bajo recurso: al cubrir diez idiomas de Europa central y oriental con un solo modelo de ~900M, es un ejemplo util para investigar transferencia entre lenguas eslavas y destacar la perdida con el polaco, checo, eslovaco y hungaro.
- Demostracion de seguridad: su comportamiento conocido de dar consejos peligrosos lo convierte en un ejemplo didactico de por que los modelos conversacionales deben filtrarse antes de exponerse a usuarios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor presenta una evaluacion manual sobre 420 preguntas reservadas:

| Tarea | Respuestas aceptables |
|---|---|
| Admitir que no sabe cosas inventadas | aprox. 4 de cada 5 |
| Decir quien es | aprox. la mitad |
| Charla trivial | aprox. 1 de cada 5 |
| Datos y hechos | aprox. 1 de cada 7 |
| Consejos practicos, historias y poemas | casi nunca tienen sentido |

## Requisitos de hardware

- VRAM estimada para inferencia (medida por el autor en tamano de fichero): F32 3,58 GB; F16 1,79 GB; Q8_0 0,96 GB; Q6_K 0,74 GB; Q5_K_M 0,67 GB; Q5_K_S 0,64 GB; Q4_K_M 0,60 GB; Q4_K_S 0,55 GB; Q3_K_L 0,57 GB; Q3_K_M 0,51 GB; Q3_K_S 0,43 GB; Q2_K 0,41 GB. A esos tamanos hay que sumar la caché KV para 2048 tokens de contexto.
- GPU recomendadas: no hay recomendaciones publicadas. Con F16 cabe holgadamente en cualquier GPU consumer con 4 GB o mas de VRAM (GTX 1650, RTX 3060, RTX 4090); con Q4_K_M o inferior funciona en GPU de 2 GB. En A100, H100 o equipos con VRAM amplia no hay ventaja practica mas alla de throughput.
- Cabe en consumer GPU: si, en tarjetas con 2-4 GB de VRAM segun cuantizacion. Cabe tambien en CPU con llama.cpp.
- Opciones de despliegue: transformers (safetensors), llama.cpp (todos los GGUF), Ollama (la model card incluye un `Modelfile` y el comando `ollama create tovarish6 -f Modelfile`), text-generation-inference y endpoints compatibles (segun los tags del repo). Los GGUF se generaron con llama.cpp b13735.
- Latencia y throughput: no disponibles.
- Nota de calidad: el autor recomienda F16 porque la cuantizacion fuerte, especialmente Q2 y Q3, aumenta las repeticiones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Rendimiento |
|---|---|---|---|---|---|
| Tovarish | 894M | 2048 | ru, uk, be, hu, pl, ro, cs, sk, de, bg | no disponible | evaluacion manual del autor, sin benchmarks estandar |
| GPT-2 774M (OpenAI) | 774M | 1024 | principalmente ingles | no disponible | benchmarks publicados extensos |
| TinyLlama 1.1B | 1,1B | 2048 | ingles | Apache 2.0 | benchmarks publicados (MMLU, etc.) |
| Qwen2.5-0.5B | 0,5B | 32768 | multilingue amplio | licencia propia publicada | benchmarks publicados (MMLU, HumanEval) |

No se dispone de datos suficientes para una comparacion de rendimiento numerica frente a estos modelos, dado que Tovarish no ha sido evaluado con benchmarks estandar. Frente a TinyLlama o Qwen2.5-0.5B, Tovarish es peor en tareas de utilidad general pero cubre diez idiomas de Europa central y oriental infrarrepresentados en modelos comparables.

## Limitaciones y advertencias

- El autor advierte explicitamente de que el modelo no debe usarse como asistente: en pruebas dio consejos peligrosos (que un nino puede beber vodka y cerveza) y no debe ponerse al alcance de ninos.
- Riesgo alto de alucinacion: solo 1 de cada 7 respuestas de tipo factual es aceptable segun la evaluacion del propio autor.
- Generacion pobre en tareas utiles: los consejos practicos, historias y poemas casi nunca tienen sentido.
- Efecto de la cuantizacion: Q2 y Q3 aumentan las repeticiones; el autor recomienda usar F16.
- Divergencia de tokenizacion: los GGUF usan el pre-tokenizador `gpt-2`, por lo que las palabras con apostrofos se segmentan de forma distinta que en entrenamiento.
- Ventana de contexto pequena (2048 tokens) y formato de prompt rigido que debe respetarse literalmente.
- Sesgos derivados de un corpus historico anterior a 1980: visiones del mundo, estereotipos y valores de la epoca del material de entrenamiento.
- Licencia no disponible: no se puede determinar que usos comerciales estan permitidos ni bajo que condiciones.
- El corpus de entrenamiento no es publico, lo que impide auditar su composicion y las posibles restricciones de derechos sobre el mismo.
- El repo ocupa 13,2 GB por la suma de todos los formatos, aunque cada fichero concreto sea pequeno.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/arnidev/tovarish
- No se han encontrado en la informacion proporcionada otros enlaces a paper, blog, repositorio, demo o pagina del autor.
