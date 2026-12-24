# Ghorabaaa/Llama-3.2-1B-Instruct-USplit-secret-adapters

## Resumen

Llama-3.2-1B-Instruct-USplit-secret-adapters es un conjunto de artefactos de investigacion publicados por el usuario Ghorabaaa (Mahmoud Ghoraba) en Hugging Face, asociados al trabajo *Privacy-Constrained Adaptive Split Inference of Large Language Models on Memory-Limited Devices*. No es un modelo nuevo, sino una coleccion de adaptadores LoRA entrenados sobre `meta-llama/Llama-3.2-1B-Instruct` mas dos "inverters" de ataque, destinados a reproducir los experimentos de division (split inference) de un transformer de 1.000 millones de parametros entre un cliente con memoria limitada y un servidor.

El repositorio incluye adaptadores para la cabeza (primeras H capas) y la cola (ultimas T capas) del modelo base, con configuraciones concretas (H, T) = (1, 1), (2, 2), (4, 2) y (8, 2), y un objetivo de entrenamiento que combina KL entre modelo publico y protegido con terminos de entropia negativa para dificultar la inversion de prompts y respuestas por parte del servidor. Su relevancia ahora es metodologica: documenta de forma transparente que los adaptadores, una vez publicados, no ofrecen proteccion de privacidad real (el atacante B recupera entre el 79 % y mas del 99,9 % de las palabras de contenido segun configuracion), por lo que sirven unicamente para reproducir las mediciones del paper.

El tamano del repo es de 0,6 GB, con 0 descargas y 0 likes en el momento de la consulta, y el pipeline no esta definido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), con adaptadores LoRA en las proyecciones q, k, v, o, gate, up y down de las capas de cabeza y cola |
| Parametros totales | 1.409.024 parametros por capa adaptada; modelo base Llama-3.2-1B-Instruct (no incluido en el repo) |
| Parametros activos | No es MoE |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | No disponible; los adaptadores se distribuyen en fp32 |
| Idiomas soportados | No disponibles |
| Licencia | Llama 3.2 Community License (con aceptacion de la Acceptable Use Policy) |
| Formato de pesos | `torch.save` con tensores y diccionarios (`weights_only=True`); matrices A y B sin fusionar con los pesos base |

## Arquitectura y entrenamiento

El modelo base es `meta-llama/Llama-3.2-1B-Instruct`, un transformer decoder-only de la familia Llama 3.2. Sobre el se insertan adaptadores LoRA de rango 32 y alpha 32 en las siete proyecciones (q, k, v, o, gate, up, down) de dos bloques del modelo: las primeras H capas (cabeza, mantenidas en el cliente) y las ultimas T capas (cola, ejecutadas en el servidor). Cada capa adaptada suma 1.409.024 parametros, equivalentes a 5,64 MB en fp32. Las matrices A y B se inicializan de forma secreta con escala 0,02 a partir de una semilla del cliente, que queda registrada en los metadatos `head_seed` y `tail_seed` y, por lo tanto, es publica en los ficheros distribuidos.

El entrenamiento optimiza KL(publico ‖ protegido) mas λp multiplicado por la entropia negativa del prompt inverter, mas λa multiplicado por la suma de entropias negativas del answer inverter y de la salida publica de la cola del servidor. Se usan 1200 pasos, batch de 4 secuencias de 128 tokens, AdamW con learning rate 2e-4 y datos de WikiText-2, con λp = 0,1 y λa ∈ {0, 0,01, 0,03, 0,1}. El repositorio incluye tambien dos atacantes A (`invA_H2.pt` e `invA_H4.pt`) con arquitectura LayerNorm → Linear(2048, 2048) → GELU → Linear(2048, 2048) mas un factor de escala, cuyo output se puntua contra la matriz de embeddings atados del modelo (no incluida en el fichero).

## Capacidades

- Generacion de texto no es el proposito del artefacto: los adaptadores estan disenados para experimentos de inferencia partida, no como un modelo listo para produccion.
- Razonamiento, codigo y matematicas: los del modelo base Llama-3.2-1B-Instruct, no documentados en la informacion proporcionada.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles.
- Capacidad especial: entrenamiento adversarial contra inversion de prompts y respuestas para medir fuga de informacion bajo un servidor honest-but-curious.
- Reproducibilidad de experimentos: configuraciones (H, T) incluidas (1, 1) seed 1, (2, 2) seed 1, (4, 2) seed 0 y (8, 2) seed 0, con cuatro valores de λa por configuracion; la configuracion head-only (H = 4) y otras semillas no se conservaron.

## Casos de uso

- Reproduccion de las mediciones del paper: cargar los adaptadores con `load_adapters()` del repositorio de codigo y repetir los experimentos de respuestas generadas, pares conocidos y conversacion, comparando la fuga de prompt medida por los atacantes A y B.
- Investigacion en inferencia partida con memoria limitada: usar los adaptadores como punto de partida para estudiar el compromiso entre calidad (acuerdo de siguiente token de al menos el 75 %) y fuga de informacion en configuraciones (H, T) distintas.
- Evaluacion de ataques de inversion de prompts: emplear `invA_H2.pt` e `invA_H4.pt` como inversores de referencia para medir recuperacion exacta de palabras de contenido bajo un servidor honest-but-curious.
- Estudio de privacidad en despliegues cliente-servidor: servir como evidencia empirica de que publicar adaptadores anula la proteccion, con tasas de recuperacion de 79-85 % en (8, 2) y mas del 99,9 % en (1, 1) frente al atacante B.
- Analisis de inicializacion secreta frente a entrenamiento adversarial: comparar el efecto de la semilla (0,02) con el de la perdida adversarial para justificar que la reduccion de fuga proviene del entrenamiento y no de la semilla.
- Material docente y de revision por pares: ilustrar de forma cuantitativa los limites de las tecnicas de split inference pragmaticas sobre un modelo de 1B accesible en hardware de consumo.
- Entrenamiento incremental en cliente: usar los scripts de entrenamiento del repositorio de codigo para entrenar adaptadores sobre el modelo base con datos propios de WikiText-2 u otros corpus, manteniendo el esquema de perdidas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Las unicas metricas cuantitativas disponibles son de fuga de prompt (recuperacion exacta de palabras de contenido corregida por azar) frente al atacante B para los adaptadores del repositorio:

| Configuracion (H, T) | Fuga al atacante B |
|---|---|
| (1, 1) | mas del 99,9 % |
| (2, 2) | 99,6–99,7 % |
| (4, 2) | 94–96 % |
| (8, 2) | 79–85 % |

Calidad umbral mencionada: acuerdo de siguiente token de al menos 75 %. Con una o dos capas de cabeza la fuga apenas cambia frente al atacante A; con cuatro u ocho capas se reduce frente al atacante A. Los numeros completos por fichero estan en `docs/PAPER_NUMBERS.md` y `docs/RESULTS_SUMMARY.md` del repositorio de codigo.

## Requisitos de hardware

- VRAM para inferencia: no disponible en la informacion proporcionada; depende del modelo base Llama-3.2-1B-Instruct (no incluido) y de la cuantizacion elegida para el, no de los adaptadores.
- Tamano de artefactos: repositorio de 0,6 GB; cada capa adaptada ocupa 5,64 MB en fp32; los inverters son dos Linears de 2048×2048 mas LayerNorm y escala.
- GPU recomendadas: no disponibles.
- Compatibilidad con GPU de consumo: los adaptadores (decenas de MB) caben en cualquier GPU y se pueden cargar en CPU; el modelo base de 1B debe evaluarse por separado.
- Opciones de despliegue: no se soportan vLLM, llama.cpp, Ollama ni TGI directamente con estos ficheros; se cargan con `torch.load(..., weights_only=True)` y se acoplan mediante `load_adapters()` del repositorio de codigo.
- Latencia y throughput: no disponibles; el paper mide fuga, no rendimiento de inferencia en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.2-1B-Instruct-USplit-secret-adapters | 1,4 M por capa adaptada (base 1B) | No disponible | Metricas de fuga: 79-85 % a mas del 99,9 % (atacante B) | Llama 3.2 Community | Hugging Face, repo 0,6 GB |
| meta-llama/Llama-3.2-1B-Instruct | 1B | No disponible | No disponible | Llama 3.2 Community | Hugging Face, base oficial |
| Otros artefactos de split inference (p. ej., adaptadores LoRA para head/tail) | No disponible | No disponible | No disponible | No disponible | No disponible |

No se han identificado en la informacion proporcionada modelos comparables de la misma categoria (adaptadores de investigacion para split inference con privacidad) mas alla del propio modelo base.

## Limitaciones y advertencias

- Los adaptadores ya no son secretos: al estar publicados, cualquiera (incluido cualquier servidor) dispone de ellos y de las semillas `head_seed` y `tail_seed`.
- Tal como se publican no ofrecen proteccion de privacidad: no deben usarse para proteger prompts ni respuestas reales.
- El atacante A, entrenado solo con el modelo publico, sigue recuperando gran parte del prompt; el atacante B, entrenado con ejemplos protegidos, recupera la mayoria (mas del 99,9 % en (1, 1), 79-85 % en (8, 2)).
- La reduccion de fuga proviene del entrenamiento adversarial, no de la semilla de inicializacion, y no constituye una garantia de privacidad.
- Solo se conservan cuatro configuraciones y cuatro valores de λa; la configuracion head-only (H = 4) y otras semillas no estan disponibles.
- El modelo base no se incluye: hay que descargarlo por separado bajo la Llama 3.2 Community License.
- El uso esta sujeto a la Llama 3.2 Community License y a la Acceptable Use Policy, con restricciones para uso comercial derivadas de la licencia del modelo base.
- Riesgo de alucinacion y sesgos: no documentados en la informacion proporcionada; al ser un artefacto de investigacion sobre un modelo de 1B, cualquier evaluacion de calidad debe hacerse sobre el modelo base con y sin adaptadores.
- La matriz de embeddings atados necesaria para puntuar los inverters no se incluye en los ficheros.
- Descargas y likes en cero en el momento de la consulta; el proyecto esta en fase de tesis, con detalles adicionales previstos para enero de 2027.

## Enlaces

- Hugging Face: https://huggingface.co/Ghorabaaa/Llama-3.2-1B-Instruct-USplit-secret-adapters
- Repositorio de codigo, scripts y resultados: https://github.com/MahmoudGhoraba/adaptive-split-llm
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-1B-Instruct
- Paper, blog o demo adicionales: no disponibles en la informacion proporcionada
