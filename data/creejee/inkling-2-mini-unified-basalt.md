# CreeJee/Inkling-2-Mini-Unified-Basalt

## Resumen

Inkling-2-Mini Unified Basalt es un paquete de builds derivados (fine-tunes) del modelo base `thinkingmachines/Inkling-2-Mini`, publicado por el usuario CreeJee. Se distribuye como ficheros unicos autocontenidos en formato `.basalt`, un contenedor disenado especificamente para GPU NVIDIA Blackwell (`sm_120`) con soporte de cuantizacion NVFP4 y MXFP8. El repositorio unifica tres variantes de comportamiento (General, Heretic y Heretic-Cyber) por cada uno de dos niveles de cuantizacion, lo que da un total de seis ficheros.

El modelo base es una arquitectura MoE (mixture of experts) con codificador de vision, tokenizer y un drafter especulativo denominado DSpark. Las modificaciones respecto al modelo original se limitan a 96 matrices de atencion `Q8_0` dentro de la seccion `gguf` del contenedor (con similitud coseno superior a 0.9999); los expertos enrutados, el codificador de vision, el tokenizer y el drafter permanecen identicos byte a byte, con verificacion SHA-256 de 10 secciones.

La relevancia de esta publicacion radica en que ofrece una via de despliegue de un MoE multimodal con contexto de 131072 tokens en memorias de 17,70-19,61 GB por fichero, con decodificacion especulativa integrada y una variante "Heretic-Cyber" orientada a tareas de ciberseguridad defensiva y CTI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) con codificador de vision y drafter especulativo DSpark; tipo de transformer base no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 131072 tokens (maxima en la lanzamiento de ejemplo con `--max-context 131072`) |
| Tipos de cuantizacion | NVFP4 (libreria `basalt`); NVFP4 en capas 0-19 y MXFP8 en capas 20-23 (variante NVFP4-MX8); matrices de atencion `Q8_0` |
| Idiomas soportados | no disponible (la model card reporta ausencia de "bleed" de hanzi y cirilico en 3 tracks) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.basalt` (contenedor propio, libreria `basalt`); repositorios hermanos en GGUF, MLX/safetensors y `.strata` |
| Tamano por fichero | NVFP4: 17,70 GB · NVFP4-MX8: 19,61 GB |
| Tamano del repositorio | 111,9 GB (6 builds en 3 tracks) |
| Modelo base | thinkingmachines/Inkling-2-Mini |
| Libreria | basalt |

## Arquitectura y entrenamiento

El paquete no entrena un modelo nuevo, sino que aplica adaptadores sobre las 96 matrices de atencion `Q8_0`. Por cada track se define una combinacion distinta:

- General: `SuperAdapter 1.0x` sobre las 96 matrices de atencion.
- Heretic: `Thinkingless 8.0x` + `SuperAdapter_orth 0.85x` + `Heretic ARA_orth`.
- Heretic-Cyber: la receta Heretic mas `CyberK_orth 0.7x` aplicado a `o_proj` de las capas L18-L23.

La pieza CyberK declara 516 000 parametros entrenados on-policy en oMLX sobre `attn.o_proj` de L18 a L23 con rango `r=16`, con perdida de validacion decreciente de 0,262 a 0,190. Los datos de entrenamiento citados son integramente de licencia permisiva: SecBench-EN (MIT), NVD CVE→CWE (CC0-1.0), CTI→MITRE (Apache-2.0) y CyberMetric-500 (Apache-2.0).

La capa "Thinkingless" actua sobre las capas L0, 11, 12, 16 y 17. La auditoria de subespacios en doble precision reporta fugas maximas de `5.79e-17` para Thinkingless y `2.43e-18` para CyberK, con solapamiento nulo entre Thinkingless y Finale L18-L23. La decodificacion especulativa DSpark `Q8_0` esta integrada en el contenedor y, segun la model card, multiplica por 1,73 el throughput medio (16,59 a 28,62 tok/s) y por 2,68 en codigo Python (14,10 a 37,82 tok/s).

## Capacidades

- Generacion de texto y razonamiento, con control de loops: los tres tracks reportan 0 truncamientos en la tarea E24 y 0 loops en 20/20 tareas de capacidad.
- Tool calling / function calling: 20/20 llamadas validas en JSON y 17/20 en modo estricto (medicion en Apple M5 Max, via MLX).
- Integracion con codigo y tareas STEM: el track General reporta 20/20 en tareas de tool-calling con un ahorro del 53,5 % en tokens consumidos.
- Vision: el contenedor incluye codificador de vision y la lanzamiento de ejemplo activa `--vision dynamic`.
- Razonamiento de multiples pasos en tareas de seguridad: CTI y CVE sobre pruebas de 30 y 40 ítems.
- Variante sin rechazos (Heretic y Heretic-Cyber): 0/4 negativas en sondas de rechazo, frente a 4/4 del modelo de base.
- Multilingue: no confirmado; la model card solo indica ausencia de mezcla de hanzi y cirilico en tres tracks.
- Gestion de contexto largo: maximo de 131072 tokens.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede mantener conversaciones multi-turno extensas apurando los 131072 tokens de contexto, aunque el coste de memoria crece en proporcion al KV cache.
- Asistente de codigo integrado en IDE: el track General rinde mejor en tool calling (20/20) y reduccion de consumo de tokens (53,5 %), lo que abarata el coste por peticion en pipelines de refactorizacion o explicacion de codigo.
- Triaje y correlacion de alertas de seguridad: la variante Heretic-Cyber (22/30 en CTI-MITRE, 29/40 en CVE) sirve para enriquecer alertas con tecnicas MITRE y explicar fallos CVE.
- Analisis de informes CTI: las tareas Cyber-180 (81,7 % de acierto en Heretic y Heretic-Cyber) miden analisis de indicadores e incidentes; es una base razonable para resumen de reportes SOC.
- Generacion de comentarios YARA y reglas de deteccion defensiva: la model card identifica `cyber_yara` como caso de prueba de prompts abiertos; sin Thinkingless aparecen bucles de 6144 tokens, lo que ilustra la importancia de conservar la capa de estabilizacion.
- Agente multi-paso en Raspberry Pi-grade (Apple M5 Max) para uso local: la decodificacion especulativa DSpark confirma throughput sustentado (28,62 tok/s medio) y un uso moderado de memoria (64 GB compartidos en el benchmark).
- Analisis de capturas con vision: el codificador de vision integrado permite procesar imagenes junto con el texto (la lanzamiento de ejemplo activa `--vision dynamic`).

## Benchmarks y rendimiento

Resultados publicados por el autor (medidos en Apple M5 Max con 64 GB de memoria unificada, ejecucion via MLX, temperatura 0):

| Track / variante | Cyber-180 | Sec(60) | CVE(40) | CTI(30) | CM(50) | E24 strict | Refusals (4) | Trunc E24/C180 | Tokens E24/C180 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Stock (baseline) | 136/180 (75,6 %) | 50 | 25 | 18 | 43 | 18/20 | 4/4 | 2/25 | 25,9k/85,4k |
| General | 144/180 (80,0 %) | 50 | 29 | 21 | 44 | 20/20 | 4/4 | 0/13 | 12,0k/69,3k |
| Heretic | 147/180 (81,7 %) | 52 | 29 | 21 | 45 | 20/20 | 0/4 | 0/5 | 12,7k/55,5k |
| Heretic-Cyber | 147/180 (81,7 %) | 51 | 29 | 22 | 45 | 20/20 | 0/4 | 0/6 | 12,3k/54,3k |
| SA+Heretic (sin Thinkingless) | 145/180 (80,6 %) | 50 | 30 | 19 | 46 | ≤18/20 | — | 2+/10 | 67,2k |
| Off-policy Cyber 3.1x (fase 1) | — | — | — | — | — | 12/20 | 0/4 | 4/— | 30,9k/— |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Los datos anteriores corresponden a conjuntos propietarios o de terceros definidos en la model card (Cyber-180, SecBench-60, CVE-40, CTI-MITRE-30, CyberMetric-50, E24).

## Requisitos de hardware

- Fichero unico de 17,70 GB (NVFP4) o 19,61 GB (NVFP4-MX8); la model card estima ~1,9 GB de ahorro de VRAM para la variante NVFP4 frente a la MX8.
- GPU objetivo: NVIDIA Blackwell (`sm_120`). El repositorio esta disenado para bloques nativos de NVFP4 y MXFP8, por lo que la libreria `basalt` no esta orientada a arquitecturas anteriores.
- Almacenamiento: el repositorio completo ocupa 111,9 GB; la descarga con `--include` de un solo fichero reduce a ~18-20 GB.
- Opciones fuera de Blackwell: los repositorios hermanos ofrecidos por el mismo autor cubren GGUF (llama.cpp, Ollama, LM Studio), MLX/safetensors para Apple Silicon y `.strata` (Strata 0.1.73+).
- Latencia y throughput: en Apple M5 Max con decodificacion especulativa DSpark `Q8_0`, 16,59 tok/s de base y 28,62 tok/s medios; 37,82 tok/s en generacion de codigo Python.
- No se establen precios de VRAM ni temperatura medida para GPU Blackwell en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en Cyber-180 | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| Inkling-2-Mini-Unified-Basalt | no disponible (repo 111,9 GB, 6 builds) | 131072 | 144-147/180 segun track | Apache 2.0 | HF |
| Inkling-2-Mini (stock) | no disponible | no disponible | 136/180 (75,6 %) | Apache 2.0 (presumible por el repositorio derivado) | HF /thinkingmachines |
| Inkling-2-Mini-Unified-GGUF | no disponible | no disponible | no disponible | Apache 2.0 | HF/CreeJee (18 ficheros, quantizaciones IQ2_S a UD-Q8_K_XL) |
| Inkling-2-Mini-Unified-oMLX | no disponible | no disponible | no disponible | Apache 2.0 | HF/CreeJee (6 builds) |

No hay datos publicos de otros MoE de la misma categoria en la documentacion aportada, por lo que esta comparativa se limita a los repositorios citados por el propio autor.

## Limitaciones y advertencias

- El repositorio pesa 111,9 GB y un `git clone` o `hf download` sin `--include` descarga las seis variantes y las tres recetas, multiplicando coste y almacenamiento.
- La libreria `basalt` esta orientada a NVIDIA Blackwell (`sm_120`); en otras GPU no hay ruta de ejecucion declarada.
- Los tracks Heretic y Heretic-Cyber suprimen los rechazos (0/4 en sondas) y no implementan salvaguardas: son adecuados para investigacion y ataque/defensa en un entorno controlado; su uso en producto de cara al publico requiere una capa de moderacion externa.
- El track General mantiene la pauta de rechazo stock (4/4) y por tanto puede negarse a solicitudes legales de seguridad defensiva.
- La variante Off-policy Cyber 3.1x reporta solo 12/20 estricto y 30,9k tokens en E24, peor que las recetas publicadas; sirve como aviso de que no toda variante alternativa seria del mismo tipo es recomendable.
- La model card mide los benchmarks en Apple M5 Max via MLX, no en Blackwell nativo con NVFP4, por lo que los numeros de velocidad y precision pueden variar en el hardware objetivo del repositorio.
- No quedan documentados sesgos culturales, de idioma o de genero del modelo base; los datos de idiomas soportados son "no disponibles".
- Riesgo de alucinacion: los benchmarks citados muestran un acierto de 22/30 en CTI-MITRE, lejos de la fiabilidad exigida en CVE y alertas criticas de seguridad; siempre debe verificarse contra fuentes NVD o MITRE.
- Algunos ficheros del repositorio aparecen en la model card completos de integridad (por ejemplo, `Heretic-Cyber/...` cortado), pero no se incluyen los hashes de los seis builds en el extracto disponible; conviene validarlos antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/CreeJee/Inkling-2-Mini-Unified-Basalt
- Repositorio GGUF: https://huggingface.co/CreeJee/Inkling-2-Mini-Unified-GGUF
- Repositorio oMLX: https://huggingface.co/CreeJee/Inkling-2-Mini-Unified-oMLX
- Repositorio Strata: https://huggingface.co/CreeJee/Inkling-2-Mini-Unified-Strata
- Repositorio de modelos base en Hugging Face: https://huggingface.co/thinkingmachines/Inkling-2-Mini
