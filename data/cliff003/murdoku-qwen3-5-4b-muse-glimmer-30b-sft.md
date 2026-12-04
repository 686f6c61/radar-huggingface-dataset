# cliff003/Murdoku-Qwen3.5-4B-Muse-Glimmer-30B-SFT

## Resumen

Murdoku-Qwen3.5-4B-Muse-Glimmer-30B-SFT es un ajuste fino de Qwen3.5-4B desarrollado por cliff003 para resolver puzles logicos de Murdoku, un juego de deduccion en el que hay que colocar *n* personas en un plano de *n*×*n* (una por fila y columna) de modo que se cumplan pistas en lenguaje natural, identificando ademas al asesino. El modelo actua como agente con herramientas: consulta el tablero, coloca y elimina personas, toma notas persistentes y ejecuta codigo Python en un sandbox.

Se trata de un especialista estrecho entrenado mediante SFT de parametros completos sobre 928 trayectorias aceptadas por un verificador exacto, generadas por el profesor Muse-Glimmer-30B (30B, Apache-2.0). Sobre las 1.000 pruebas clasicas de Murdoku Bench resuelve 929, frente a 41 del Qwen3.5-4B sin entrenar y 987 del profesor, lo que demuestra que un modelo pequeno puede destilar buena parte de la capacidad de uno mucho mayor en un dominio acotado.

El interes practico esta en que sirve como caso de estudio de destilacion de trayectorias verificadas y de agentes con tool calling sobre contextos largos (131.072 tokens), no como modelo de proposito general: sus habilidades generales no fueron evaluadas y solo acepta texto en ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen3.5-4B, con codificador de vision de 0,33B) |
| Parametros totales | 4.539.265.536 (4,54B en los pesos liberados; 4,66B en la base con vision) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 131.072 tokens en evaluacion; limpieza de contexto a 32.768 al superar 49.152 |
| Tipos de cuantizacion | no disponible (pesos liberados en bf16 safetensors) |
| Idiomas soportados | ingles (entrada solo texto) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (bf16, un unico archivo) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B (revision 851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a), un transformer denso de 4,66B parametros que incluye un codificador de vision de 0,33B. El ajuste fue de parametros completos (todos los pesos entrenables) mediante SFT con entropia cruzada next-token, calculando la perdida unicamente sobre los tokens del profesor (razonamiento y llamadas a herramientas); el system prompt, el enunciado del puzle y los resultados de las herramientas estan enmascarados.

Los datos son 928 trayectorias de Muse-Glimmer-30B, una por puzle de entrenamiento, generadas en modo thinking con las mismas herramientas y prompts que en test, con un maximo de 20 turnos por episodio y solo conservadas si el verificador exacto las validaba al reproducirlas. Cada pasada suma 17,1M tokens y cada trayectoria tiene como maximo 49.152 tokens. Se dieron 4 pasadas sobre los datos con AdamW (lr 1e-5, warm-up lineal del 5% y luego constante, weight decay 0,01, clipping 1,0), 4 trayectorias por paso y 232 pasos por pasada. Se entreno en fp32 con gradient checkpointing (una actualizacion a lr 1e-5 queda por debajo de la resolucion bf16 de la mayoria de pesos) usando el entrenador FSDP de veRL, PyTorch 2.11 y Transformers 5.9.0, sobre una porcion de 48 GB de una NVIDIA RTX PRO 6000 Blackwell, con 14,1 horas-porcion en un unico trabajo. El codificador de vision nunca recibio entrada: el entrenamiento fue solo texto.

## Capacidades

- Razonamiento de tipo thinking en modo agente, con cadenas de razonamiento y llamadas a herramientas intercaladas.
- Tool calling estructurado sobre tres herramientas: `murdoku` (mostrar tablero, colocar, eliminar, marcar, comprobar reglas basicas y enviar respuesta), `memory` (notas que sobreviven al vaciado de contexto) y `run_python` (codigo en sandbox con NumPy, SciPy y OR-Tools, timeout de 120 s).
- Razonamiento multi-paso de hasta 50 turnos por episodio, con gestion de contexto largo y persistencia de estado mediante memoria externa.
- Generacion de codigo Python para resolver subproblemas (satisfaccion de restricciones con OR-Tools, comprobaciones con NumPy/SciPy).
- Resolucion de puzles de logica con unicidad de solucion verificable (6×6 a 9×9 en el conjunto clasico; hasta 24×24 en el conjunto ladder).
- Capacidad multilingue: solo ingles.
- Vision: el pipeline declarado es image-text-to-text, pero el modelo se entreno solo con texto y no se evaluo la entrada de imagenes; no debe asumirse capacidad visual funcional.
- Habilidades generales (conversacion abierta, matematicas fuera del dominio, codigo general): no evaluadas.

## Casos de uso

- Investigacion en destilacion de agentes: reproducir el pipeline de trayectorias verificadas de un profesor grande (30B) sobre un alumno de 4B para estudiar cuanto conocimiento de dominio se transfiere y como afecta la eleccion del profesor (comparar con la variante entrenada con Qwen3.8-27B, que resuelve 753 frente a 929).
- Evaluacion de agentes con tool calling: usar el modelo como sujeto de pruebas en arneses de herramientas con estado, memoria persistente y ejecucion de codigo, midiendo tasa de exito por numero de turnos y por tamano de tablero.
- Generacion de soluciones para puzles de restricciones: dado un tablero de Murdoku Lab, el modelo consulta el estado, razona y delega la busqueda combinatoria en `run_python` con OR-Tools, lo que resulta adecuado para problemas de satisfaccion de restricciones con solucion unica.
- Banco de pruebas de contextos largos: con 131.072 tokens de ventana y una politica de limpieza a 32.768, sirve para medir degradacion de razonamiento a medida que crece el historial y la eficacia de la memoria externa.
- Prototipo de agentes de resolucion de tareas verificables: el esquema (herramientas + verificador exacto + memoria) es trasladable a dominios con comprobacion automatica, como planificacion, scheduling o configuracion de sistemas.
- Docencia y divulgacion: ejemplo concreto y reproducible de ajuste fino con SFT sobre trayectorias, con hiperparametros, hardware y protocolo de evaluacion publicados, util para cursos de IA aplicada.
- Comparacion de bases para el mismo profesor: junto con Murdoku-Gemma-4-E4B-Muse-Glimmer-30B-SFT (936 resueltos con las mismas 928 trayectorias), permite estudiar el efecto de la base sobre el rendimiento final.

## Benchmarks y rendimiento

Murdoku Bench, pista de texto; cada modelo juega cada puzle una vez; se cuenta como resuelto solo si la colocacion y el asesino coinciden con la solucion unica. Intervalo de Wilson al 95% entre parentesis.

| Conjunto | Este modelo | Qwen3.5-4B sin entrenar | Profesor Muse-Glimmer-30B |
|---|---|---|---|
| Test: 1.000 puzles clasicos, 6×6 a 9×9 | 929 (91,1–94,3%) | 41 | 987 |
| 6×6 (de 300) | 293 | 25 | 294 |
| 7×7 (de 300) | 286 | 14 | 297 |
| 8×8 (de 200) | 183 | 2 | 197 |
| 9×9 (de 200) | 167 | 0 | 199 |
| Ladder: 60 tableros de 10×10 a 24×24 | 4 (3 en 10×10, 1 en 12×12) | 0 | 42 |
| Dev: 300 puzles reservados de la generacion de entrenamiento | 279 (88 / 84 / 53 / 54 por tamano) | 12 | no disponible |

Datos adicionales: frente a la base sin entrenar, 888 puzles resueltos solo por este modelo y 0 solo por la base (McNemar exacto, p < 10^-200). Una segunda ejecucion completa del test en GPUs H100/H200 obtuvo 921 (90,3–93,6%); 136 puzles cambiaron de resultado entre ejecuciones (72 frente a 64, p = 0,55). En el test respondio en 958 episodios y agoto turnos en 42. La variante con profesor Qwen3.8-27B resuelve 753 (226 solo por este modelo, 50 solo por aquel, p < 10^-27) y Murdoku-Gemma-4-E4B-Muse-Glimmer-30B-SFT resuelve 936 (diferencia no significativa).

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos bf16 ocupan unos 9,1 GB; con cache KV para 131.072 tokens el consumo crece de forma notable, por lo que se recomienda planificar con margen sobre los 9 GB de pesos.
- GPU recomendadas: A100 80 GB, H100/H200 (usadas en la segunda ejecucion del test), RTX PRO 6000 Blackwell (usada en entrenamiento). Para el modelo en bf16, una GPU de 24 GB o mas es suficiente para pesos y contexto moderado.
- Cabe en GPU de consumo: si, en tarjetas con 16–24 GB o mas en bf16; no se han publicado pesos cuantizados, por lo que no hay datos de ejecucion en 8 GB.
- Opciones de despliegue: transformers (libreria declarada, con `endpoints_compatible`), vLLM o TGI para servicio; llama.cpp u Ollama requeririan conversion a GGUF, no publicada.
- Latencia y throughput: no disponible. En evaluacion, cada episodio puede durar hasta 4 horas, con 81.920 tokens generados por turno y 300.000 por puzle (600.000 en el ladder), lo que da una idea del orden de magnitud del coste por episodio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Murdoku Bench (test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (Muse-Glimmer-30B-SFT) | 4,54B | 131.072 | 929 / 1.000 | Apache-2.0 | Hugging Face |
| Murdoku-Qwen3.5-4B-Qwen3.8-27B-SFT | 4,54B aprox. | no disponible | 753 / 1.000 | Apache-2.0 (segun repo) | Hugging Face |
| Murdoku-Gemma-4-E4B-Muse-Glimmer-30B-SFT | no disponible | no disponible | 936 / 1.000 | no disponible | Hugging Face |
| Profesor Muse-Glimmer-30B | 30B | no disponible | 987 / 1.000 | Apache-2.0 | Hugging Face (meta-models) |
| Qwen3.5-4B (base) | 4,66B | no disponible | 41 / 1.000 | no disponible | Hugging Face (Qwen) |

## Limitaciones y advertencias

- Especialista estrecho: entrenado solo con episodios de Murdoku y disenado para el arnes de herramientas y los prompts de Murdoku Lab; fuera de ese entorno su comportamiento no esta caracterizado.
- Habilidades generales no evaluadas: no hay datos de MMLU, HumanEval, GSM8K ni similares, y no debe asumirse un rendimiento de proposito general cercano al de Qwen3.5-4B.
- Solo texto en ingles: el codificador de vision nunca se entreno y el modelo no procesa imagenes de forma fiable pese al pipeline image-text-to-text declarado.
- Brecha en tableros grandes: en el conjunto ladder (10×10 a 24×24) solo resuelve 4 de 60, frente a 42 del profesor; el rendimiento cae con el tamano (167 de 200 en 9×9).
- Variabilidad entre ejecuciones: 136 de 1.000 puzles cambiaron de resultado entre dos ejecuciones con la misma configuracion, por lo que las cifras puntuales deben tratarse con intervalo.
- Dependencia de la semilla y del muestreo: la evaluacion usa temperatura 1,0, top-p 0,95, top-k 20 y penalizacion de presencia 1,5; otros ajustes pueden alterar los resultados.
- Riesgo de alucinacion: el modelo puede proponer colocaciones invalidas o agotar turnos (42 episodios en el test); en produccion conviene mantener el verificador exacto y no confiar solo en la respuesta del modelo.
- Coste por episodio elevado: hasta 50 turnos, 300.000 tokens generados y 4 horas por episodio, con ejecucion de codigo en sandbox (timeout de 120 s), lo que exige infraestructura y control de recursos.
- Sesgos: no se han publicado analisis de sesgos; el dominio y los datos son sinteticos y en ingles.
- Licencia Apache-2.0 permite uso comercial, pero el modelo base Qwen3.5-4B y las condiciones de Murdoku Lab deben verificarse por separado antes de un despliegue comercial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cliff003/Murdoku-Qwen3.5-4B-Muse-Glimmer-30B-SFT
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Profesor: https://huggingface.co/meta-models/Muse-Glimmer-30B
- Variante con profesor Qwen3.8-27B: https://huggingface.co/cliff003/Murdoku-Qwen3.5-4B-Qwen3.8-27B-SFT
- Variante sobre base Gemma: https://huggingface.co/cliff003/Murdoku-Gemma-4-E4B-Muse-Glimmer-30B-SFT
- Juego original: https://murdoku.com
- Implementacion de reglas y arnes: https://github.com/EverywhereSafety/murdoku-lab
