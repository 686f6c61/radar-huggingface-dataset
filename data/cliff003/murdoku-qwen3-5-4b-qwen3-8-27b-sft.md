# cliff003/Murdoku-Qwen3.5-4B-Qwen3.8-27B-SFT

## Resumen

Murdoku-Qwen3.5-4B-Qwen3.8-27B-SFT es un ajuste fino de Qwen/Qwen3.5-4B desarrollado por el usuario cliff003 para resolver puzles logicos de Murdoku, un juego en el que hay que colocar *n* personas en un plano de *n*×*n* (una por fila y columna) de forma que se cumplan pistas en lenguaje natural y se identifique al asesino. El modelo se entrena como agente que utiliza herramientas: `murdoku` (mostrar y manipular el tablero, validar reglas y enviar respuesta), `memory` (notas persistentes al limpiar el contexto) y `run_python` (entorno aislado con NumPy, SciPy y OR-Tools).

La relevancia del modelo es doble. Por un lado, demuestra que un modelo pequeno de 4B puede adquirir una habilidad estrecha y verificable mediante destilacion de trayectorias de un profesor mayor (Qwen3.8-27B), pasando de 41 a 753 puzles resueltos sobre 1.000 en el conjunto de test de Murdoku Bench. Por otro lado, sirve como caso de estudio de SFT de parametros completos sobre trayectorias filtradas por un verificador exacto, con un coste de computo modesto (18,6 horas de una porcion de GPU de 48 GB).

El modelo base es Qwen3.5-4B, con 4,66B parametros (incluido un codificador visual de 0,33B) y ventana de contexto de 131.072 tokens segun el protocolo de evaluacion. Los pesos liberados suman 4.539.265.536 parametros en bf16 safetensors. La licencia es Apache-2.0 y el idioma declarado es unicamente ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen3.5-4B); no se detalla en la model card |
| Parametros totales | 4.539.265.536 (4,54B en los pesos liberados); 4,66B en el modelo base, incluido un codificador visual de 0,33B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 131.072 tokens (segun protocolo de evaluacion); limpieza a 32.768 cuando supera 49.152 |
| Tipos de cuantizacion | no disponible (pesos liberados en bf16) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (bf16, un unico archivo) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B en la revision `851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a`, con todos los pesos entrenables. El ajuste es un SFT de parametros completos sobre 984 trayectorias generadas por Qwen3.8-27B, una por puzle de entrenamiento. El profesor jugo cada puzle en modo thinking con las mismas herramientas y prompts que en test, con un maximo de 20 turnos por episodio, y un verificador exacto conservo unicamente las trayectorias que resolvian el puzle al reproducirlas. El conjunto de datos totaliza 23,0M tokens por pasada, con trayectorias de hasta 49.152 tokens (la mas larga, 46.353).

La perdida es entropia cruzada sobre los tokens del profesor (razonamiento y llamadas a herramientas); el prompt de sistema, el puzle y los resultados de las herramientas estan enmascarados. Se usa AdamW con tasa de aprendizaje 1e-5, calentamiento lineal del 5% y luego constante, weight decay 0,01 y recorte de gradiente 1,0; 4 pasadas sobre los datos, 4 trayectorias por paso (246 pasos por pasada). El entrenamiento se hizo en fp32 con checkpointing de gradiente, porque una actualizacion a lr 1e-5 queda por debajo de la resolucion bf16 de la mayoria de pesos; los pesos liberados son la exportacion bf16 del paso final. Se uso el entrenador FSDP de veRL, PyTorch 2.11 y Transformers 5.9.0, sobre una porcion de 48 GB de una NVIDIA RTX PRO 6000 Blackwell, con 18,6 horas-porcion en dos trabajos. El checkpoint se eligio sobre el conjunto de desarrollo antes de ejecutar test: la pasada 4 supero a la 2 (225 frente a 198 de 300; 68 frente a 41 puzles resueltos solo por uno, p ≈ 0,01). El entrenamiento uso solo texto: el codificador visual nunca recibio entrada.

## Capacidades

- Resolucion de puzles logicos Murdoku mediante razonamiento multi-paso y uso de herramientas.
- Uso de herramientas (tool calling): `murdoku` para mostrar el tablero, colocar, quitar y marcar personas, comprobar reglas basicas y enviar respuesta; `memory` para notas persistentes; `run_python` para codigo en sandbox con NumPy, SciPy y OR-Tools.
- Razonamiento en modo thinking, con etiquetas think, heredado del modelo base y del profesor.
- Ejecucion de codigo Python en sandbox para resolver subproblemas (por ejemplo, busqueda con OR-Tools).
- Comportamiento de agente con multiples turnos (hasta 50 turnos por puzle en evaluacion).
- Capacidad multilingue: solo ingles declarado.
- Capacidad visual: el modelo base incluye un codificador visual de 0,33B, pero no fue entrenado ni evaluado con imagenes en este ajuste.

## Casos de uso

- Investigacion en destilacion de agentes: reproducir el pipeline (trayectorias de un profesor mayor filtradas por verificador exacto y SFT de parametros completos) para trasladar habilidades verificables a modelos de 4B con coste reducido.
- Evaluacion de agentes con herramientas: usar el modelo como referencia en bancos de puzles logicos con verificacion exacta, donde la metrica es binaria y no depende de jueces LLM.
- Generacion de datos sinteticos de razonamiento: emplear las trayectorias aceptadas como material para estudiar formatos de tool calling, uso de memoria persistente y limpieza de contexto.
- Prototipos de agentes con sandbox de codigo: el modelo demuestra un patron de uso de `run_python` con OR-Tools para resolver problemas de busqueda combinatoria, reutilizable en otros dominios de planificacion.
- Estudio de limpieza de contexto: su uso de `memory` para sobrevivir a la limpieza de contexto (de 131.072 a 32.768 tokens) sirve como caso practico para disenar agentes de contexto largo.
- Comparacion de profesores: junto con las variantes Murdoku-Qwen3.5-4B-Muse-Glimmer-30B-SFT y Murdoku-Qwen3.5-4B-Qwen3.8-27B-RLVR, permite analizar el efecto del profesor y del RLVR sobre la misma base y datos.
- Docencia y divulgacion: ejemplo compacto de SFT con enmascarado de perdida, eleccion de checkpoint en dev y evaluacion con intervalos de Wilson.

## Benchmarks y rendimiento

Murdoku Bench, pista de texto; cada modelo juega cada puzle una vez. Un puzle cuenta como resuelto solo si la colocacion enviada y el asesino coinciden con la solucion unica. Intervalo de Wilson al 95% entre parentesis.

| Conjunto | Este modelo | Qwen3.5-4B sin entrenar | Profesor Qwen3.8-27B |
|---|---|---|---|
| Test: 1.000 puzles clasicos, 6×6 a 9×9 | 753 (72,5–77,9%) | 41 | 987 |
| 6×6 (de 300) | 261 | 25 | 296 |
| 7×7 (de 300) | 229 | 14 | 297 |
| 8×8 (de 200) | 145 | 2 | 195 |
| 9×9 (de 200) | 118 | 0 | 199 |
| Escalera: 60 tableros grandes, 10×10 a 24×24 | 2 (ambos en 10×10) | 0 | 35 |
| Dev: 300 puzles reservados de la generacion de entrenamiento | 225 (72 / 73 / 42 / 38 por tamano) | 12 | – |

Otros datos de la model card: frente a Qwen3.5-4B sin entrenar en los mismos 1.000 puzles de test, 717 fueron resueltos solo por este modelo y 5 solo por la base. En el subconjunto lite de 200 puzles del test, rejugado con otra redaccion, obtuvo 149 con los temas escritos por LLM del test, 142 con los paquetes manuales de Murdoku Play (p = 0,43 frente a 149) y 120 con los nombres predefinidos del creador. Con la misma base y ajustes pero otro profesor, Murdoku-Qwen3.5-4B-Muse-Glimmer-30B-SFT resuelve 929. Un piloto de 25 pasos de RLVR sobre este checkpoint (Murdoku-Qwen3.5-4B-Qwen3.8-27B-RLVR) alcanza 781 en test, sin diferencia significativa. En test envio respuesta en 765 episodios, agoto turnos en 234 y alcanzo el limite de generacion en 1.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos bf16 ocupan aproximadamente 9,1 GB (tamano del repo); en fp16/bf16 se necesita una GPU con al menos 12–16 GB para dejar margen de contexto y cache KV. Con cuantizacion de 8 bits o 4 bits el requisito baja, pero no se publican conversiones oficiales.
- GPU recomendadas: el entrenamiento se hizo en una porcion de 48 GB de NVIDIA RTX PRO 6000 Blackwell; para inferencia, una RTX 4090 (24 GB) o RTX 3090 (24 GB) deberia bastar en bf16 para contextos moderados; A100/H100 para contextos largos (131.072 tokens) y mayor throughput.
- Cabe en GPU de consumo: si, en tarjetas de 24 GB en bf16 con contexto moderado; en 16 GB probablemente requiera cuantizacion o contextos mas cortos.
- Opciones de despliegue: vLLM 0.31.0 con `--enable-auto-tool-choice --tool-call-parser qwen3_xml` (configuracion usada en la evaluacion); al ser pesos transformers/safetensors, tambien es compatible con TGI y con llama.cpp/Ollama si se generan conversiones GGUF, aunque no se publican.
- Latencia y throughput: no disponibles. La evaluacion permite hasta 81.920 tokens generados por turno, 300k tokens generados por puzle y episodios de hasta 4 horas, lo que indica un regimen de inferencia largo y costoso.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Murdoku Bench (test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Murdoku-Qwen3.5-4B-Qwen3.8-27B-SFT | 4,54B | 131.072 | 753 / 1.000 | Apache-2.0 | Hugging Face |
| Qwen3.5-4B sin entrenar | 4,66B (0,33B vision) | no disponible | 41 / 1.000 | no disponible en la informacion | Hugging Face (Qwen) |
| Murdoku-Qwen3.5-4B-Muse-Glimmer-30B-SFT | 4,54B (misma base) | no disponible | 929 / 1.000 | no disponible en la informacion | Hugging Face (cliff003) |
| Murdoku-Qwen3.5-4B-Qwen3.8-27B-RLVR | 4,54B (misma base) | no disponible | 781 / 1.000 (no significativo) | no disponible en la informacion | Hugging Face (cliff003) |
| Profesor Qwen3.8-27B | 27B (aprox.) | no disponible | 987 / 1.000 | Apache-2.0 | Hugging Face (Qwen) |

## Limitaciones y advertencias

- Es un especialista estrecho: solo se entreno con episodios de Murdoku y espera el arnes de herramientas y los prompts de Murdoku Lab; sus capacidades generales no fueron evaluadas.
- Entrada solo texto en ingles; el codificador visual del modelo base nunca recibio entrada durante el entrenamiento, por lo que no debe asumirse capacidad de vision.
- Riesgo de alucinacion en pistas y colocaciones: el modelo puede enviar respuestas incorrectas; en test agoto turnos en 234 de 1.000 episodios y alcanzo el limite de generacion en 1.
- Rendimiento degradado en tableros grandes: solo resuelve 2 de 60 en la escalera de 10×10 a 24×24, ambos en 10×10.
- Sensibilidad a la redaccion de las pistas: baja de 149 a 120 aciertos en el subconjunto lite al usar los nombres predefinidos del creador en lugar de los temas escritos por LLM.
- Dependencia de herramientas externas: requiere `murdoku`, `memory` y `run_python` con el entorno de Murdoku Lab; sin ese arnes el comportamiento no esta caracterizado.
- Licencia Apache-2.0 permite uso comercial, pero el modelo base Qwen3.5-4B y el profesor Qwen3.8-27B tienen sus propias condiciones que deben verificarse por separado.
- Murdoku Bench no es publico todavia, por lo que los resultados no son reproducibles de forma independiente.
- Entrenamiento con solo 984 trayectorias y 4 pasadas: riesgo de sobreajuste al formato y a la distribucion de puzles de Murdoku Lab (6×6 a 9×9, casi todos de dificultad media y alta).
- No se publican datos de sesgos, robustez adversarial ni evaluaciones de seguridad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cliff003/Murdoku-Qwen3.5-4B-Qwen3.8-27B-SFT
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Profesor: https://huggingface.co/Qwen/Qwen3.8-27B
- Variante con otro profesor: https://huggingface.co/cliff003/Murdoku-Qwen3.5-4B-Muse-Glimmer-30B-SFT
- Variante con RLVR: https://huggingface.co/cliff003/Murdoku-Qwen3.5-4B-Qwen3.8-27B-RLVR
- Juego original: https://murdoku.com
- Implementacion de reglas Murdoku Lab: https://github.com/EverywhereSafety/murdoku-lab
