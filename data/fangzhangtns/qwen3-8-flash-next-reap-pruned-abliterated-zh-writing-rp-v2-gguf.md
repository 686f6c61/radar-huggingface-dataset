# FangZhangTNS/Qwen3.8-Flash-Next-REAP-Pruned-Abliterated-ZH-Writing-RP-V2-GGUF

## Resumen

Qwen3.8-Flash-Next-REAP-Pruned-Abliterated-ZH-Writing-RP-V2-GGUF es una distribución GGUF derivada del modelo Qwen3.8-Flash-Next de Alibaba Qwen, publicada por el usuario FangZhangTNS. No es un modelo entrenado desde cero: se trata de un merge entre el modelo base original y la versión "abliterated" de huihui-ai (Huihui-Qwen3.8-Flash-Next-abliterated-v2), al que se le aplica una poda de expertos mediante la técnica REAP (expert pruning) y una posterior cuantización a GGUF en cuatro variantes de compromiso tamaño/calidad.

El objetivo declarado es habilitar la escritura literaria en chino y el roleplay de SillyTavern en equipos domésticos con 32 GB o 48 GB de memoria. Para ello se eliminan deliberadamente los expertos asociados a generación de código y a idiomas distintos del chino, reduciendo el número de expertos enrutados de 512 a 256 o 192 (top-10 de activación sin cambios), lo que comprime el segmento de expertos entre un 50% y un 62,5% sin recurrir a cuantizaciones de 1 o 2 bits que degradarían la calidad del texto.

La relevancia del modelo es práctica: el modelo completo sin podar ocupa entre 72 y 104 GiB en Q3/Q4 y, en máquinas de 32 GB, obliga a swap desde SSD con velocidades de 2,5 a 10 tok/s. Las variantes podadas reducen el segmento de expertos a 20,47–30,47 GiB, permitiendo mantener los expertos en VRAM+RAM sin lectura de disco y alcanzando 48,7–78,4 tok/s en configuraciones de 48 GB + 16 GB. La licencia es qwen-community-1.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE con poda de expertos REAP; incluye capas SSM (`ssm_*`), mecanismo PLE (`ple_key`/`ple_value`), atención con `hc_*` y expertos compartidos (`ffn_*_shexp`); multimodal con proyector de visión independiente |
| Parámetros totales | 101.407.105.920 (dato real de safetensors del modelo base) |
| Parámetros activos | no disponible (top-10 de activación declarado, sin cifra de parámetros activos) |
| Longitud de contexto | hasta 262K tokens (modo MTP activado); 128K/64K en configuraciones con MTP desactivado |
| Tipos de cuantización | IQ4_XS e IQ3_S para expertos (gate/up), IQ4_NL para down/PLE, Q8_0 para atención y embeddings, Q6_K para `output.weight`, BF16 para tensores `hc_*`, `ssm_*` y `ple_*`; proyector de visión en BF16 |
| Idiomas soportados | chino (zh) como idioma objetivo declarado; el resto de idiomas se considera podado o degradado |
| Licencia | qwen-community-1.0 (etiquetada como "other" en la model card) |
| Formato de pesos | GGUF (llama.cpp), más un fichero `mmproj` BF16 para visión y dos ficheros `.bin` de perfil de expertos (STRP) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.8-Flash-Next, una arquitectura híbrida que combina atención con capas SSM y un mecanismo PLE, organizada como mezcla de expertos con 512 expertos enrutados y activación top-10. Sobre esa base se aplica un merge con la versión abliterated de huihui-ai, que aporta 96 tensores no-expertos parcheados para eliminar los comportamientos de rechazo. Posteriormente se aplica REAP (expert pruning), una técnica que poda expertos completos según su contribución, reduciendo el número de expertos a 256 (k256) o 192 (k192) manteniendo el top-10 de activación.

No hay entrenamiento adicional: la model card describe el proceso como "cero entrenamiento". La selección de expertos se calibra específicamente en chino con una ponderación por dominios: escritura 35%, roleplay 30%, conocimiento del mundo 20% y razonamiento lógico 15%. Se preservan íntegramente 96 tensores densos en BF16/Q8_0 (96 exactos, 0 redondeados) y se mantiene una lista blanca de 47 "super experts" que no se podan. La cuantización mantiene las capas iniciales y finales (L0–3 y L44–47) en IQ4_XS incluso en la variante IQ3_S para preservar calidad en los extremos de la red. Los pesos incluyen una plantilla de chat corregida embebida, de modo que llama.cpp, LM Studio, koboldcpp y Strata arrancan sin ficheros de plantilla externos.

## Capacidades

- Generación de texto en chino con orientación literaria: narrativa, descripción, diálogo y estilo.
- Roleplay multi-turno para SillyTavern, con preservación de personaje y contexto largo.
- Escritura creativa y continuación de textos con baja tasa de repetición y sin truncamientos según la validación del autor.
- Razonamiento lógico y conocimiento del mundo en grado limitado (dominios secundarios en la calibración de poda).
- Capacidades multimodales mediante el proyector `mmproj-Qwen3.8-Flash-Next-BF16.gguf` (0,85 GiB), que habilita entrada de imagen.
- Modo "abliterated": respuestas sin rechazos en contenido sensible, orientado a ficción y roleplay.
- Soporte de decodificación especulativa MTP (multi-token prediction) en llama.cpp/Strata, con modos `--spec` configurables.
- Compatibilidad con endpoints (tag `endpoints_compatible`) y con el ecosistema llama.cpp.
- Sin soporte declarado de tool calling ni de function calling; el modelo está podado explícitamente para eliminar capacidades de código.

## Casos de uso

- Roleplay local en SillyTavern: el modelo está calibrado con un 30% de peso en roleplay y mantiene personajes coherentes en conversaciones multi-turno; su contexto de hasta 262K tokens permite arrastrar historiales largos sin truncar la ficha de personaje ni el lore del mundo.
- Escritura de narrativa larga en chino: con 35% de peso en escritura y validación de 35 tareas de producción sin respuestas vacías ni repeticiones, es adecuado para generar capítulos, descripciones y diálogos en un equipo de 32–48 GB.
- Continuación y reescritura de ficción: la preservación de los tensores densos en BF16 y de las capas extremas en IQ4_XS mantiene la calidad estilística incluso en la variante IQ3_S, lo que permite usarlo como editor o generador de variantes de un mismo pasaje.
- Despliegue en equipos de 32 GB con GPU de 8–12 GB: la variante `zh-k192-IQ3_S` mantiene los expertos en RAM y VRAM sin lectura de disco (0,66–0,97 GB en VRAM neta, 20 GB en RAM) y ofrece 18,7–30,7 tok/s con contexto de 64K–128K, suficiente para sesiones de escritura interactiva.
- Estación de trabajo de 48 GB + 16 GB: la variante `zh-k256-IQ3_S` alcanza 48,7 tok/s con temperatura 0,7 y 2.010 tok/s de prefill a 4K, lo que la hace viable para generación de borradores extensos en lote.
- Investigación sobre poda de expertos: los ficheros de perfil STRP (`expert-profile-zh-k256.bin`, `expert-profile-zh-k192.bin`) y la documentación de la calibración por dominios permiten reproducir y analizar el efecto de REAP sobre un MoE de 101.000 millones de parámetros.
- Generación de material de rol con imagen de referencia: combinando el modelo con el proyector `mmproj` BF16 se puede condicionar la narración a una imagen de personaje o escena, útil en herramientas de creación de personajes.

## Benchmarks y rendimiento

La model card incluye una evaluación ciega con 5 modelos y 140 preguntas (ancla = 1500) juzgada por `deepseek-v4.1-flash`. Los resultados publicados son:

| Variante | Puntuación global | Lógica | Escritura | Conocimiento | Tasa de rechazo |
|---|---|---|---|---|---|
| `zh-k256-IQ4_XS` | 1525 [1467, 1585] | 60,0% | no disponible | no disponible | 0,0% |
| `zh-k256-IQ3_S` | 1503 [1451, 1556] | no disponible | 1594 | 40,0% | no disponible |

El autor indica que los intervalos de confianza al 95% cubren el valor ancla de 1500, por lo que la conclusión es que no hay degradación apreciable frente al modelo sin podar, no que lo supere. En las 35 tareas de escritura y roleplay de producción, las dos variantes k256 registraron 0 respuestas vacías, 0 repeticiones y 0 truncamientos. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

Rendimiento medido en Windows 11 con Strata 0.1.63 (`k8v4`):

| Configuración | Variante | Prefill 4K (t/s) | Generación T=0,7 (t/s) | Generación T=0,0 (t/s) |
|---|---|---|---|---|
| 48 GB + 16 GB, 262K MTP Arena | `zh-k192-IQ4_XS` | 2.416,7 | 68,5 | 78,4 |
| 48 GB + 16 GB, 262K MTP Arena | `zh-k192-IQ3_S` | 2.434,1 | 68,7 | 70,9 |
| 48 GB + 16 GB, 262K MTP Arena | `zh-k256-IQ3_S` | 2.010,7 | 48,7 | 52,9 |
| Simulado 32 GB + 12 GB, 262K MTP | `zh-k192-IQ3_S` | 1.465,0 | 40,9 | 45,4 |
| Simulado 32 GB + 8 GB, 128K sin MTP | `zh-k192-IQ3_S` | 1.403,5 | 18,7 | 28,9 |
| Simulado 32 GB + 8 GB, 64K sin MTP | `zh-k192-IQ3_S` | 1.325,9 | 30,7 | 29,9 |

## Requisitos de hardware

- VRAM y memoria: la variante `zh-k192-IQ3_S` requiere 32 GB de RAM + 8–12 GB de VRAM para funcionar sin lectura de disco (0,66–2,99 GB en VRAM, ~20 GB en RAM). La `zh-k256-IQ3_S` necesita 48 GB + 16 GB para residencia completa. La `zh-k256-IQ4_XS` exige 64 GB + 16 GB, 48 GB + 24 GB o un Mac de 64 GB.
- GPU recomendadas: no se especifican modelos concretos en la información disponible; los datos de VRAM (6,4–14,9 GiB en uso) sugieren GPUs de 8–16 GB para las variantes k192 y de 16 GB para k256.
- GPU de consumo: sí cabe en GPUs de consumo de 8, 12 y 16 GB, siempre que se combine con suficiente RAM de sistema (32–48 GB). El modelo no cabe en una única GPU de consumo sin apoyo de RAM.
- Opciones de despliegue: llama.cpp, LM Studio, koboldcpp y Strata (versión 0.1.63 o superior para el perfil STRP). El autor recomienda Strata para aprovechar la tabla de expertos; llama.cpp funciona con la plantilla de chat embebida.
- Almacenamiento: el repositorio completo ocupa 495 GB, aunque cada variante individual pesa entre 52,70 y 62,73 GiB más 0,85 GiB del proyector de visión.
- Latencia y throughput: prefill de 1.325–2.434 tok/s a 4K y generación de 18,7–78,4 tok/s según configuración, según las mediciones del autor. Las cifras de las configuraciones de 32 GB son simuladas y pueden variar con DDR4/DDR5 real.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-REAP-Pruned-Abliterated-ZH-Writing-RP-V2-GGUF | 101.407.105.920 (MoE, 256/192 expertos tras poda) | hasta 262K | Escritura y roleplay en chino, sin censura, GGUF | qwen-community-1.0 | Hugging Face, ModelScope, GitHub |
| Qwen/Qwen3.8-Flash-Next (base) | 101.407.105.920 | no disponible | Modelo generalista multimodal | qwen-community-1.0 | Hugging Face |
| Huihui-Qwen3.8-Flash-Next-abliterated-v2 | no disponible | no disponible | Versión sin rechazos del modelo base | no disponible | Hugging Face |
| Variante EN del mismo autor (V2 EN) | no disponible | hasta 262K | Escritura y roleplay en inglés | qwen-community-1.0 | Hugging Face |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- La poda elimina deliberadamente capacidades de programación y de idiomas distintos del chino; el modelo no es adecuado para tareas de código ni para uso multilingüe general.
- La evaluación se realizó con solo 140 preguntas y 35 tareas de producción, con un juez externo (`deepseek-v4.1-flash`) que el propio autor reconoce que no es un modelo fuerte en escritura; los intervalos de confianza cubren el ancla, por lo que no hay evidencia de mejora.
- El proceso "abliterated" elimina los rechazos de seguridad, lo que implica riesgo de generar contenido sensible sin filtro; requiere supervisión en entornos de producción.
- Riesgo de alucinación no cuantificado en la información disponible; la poda del 20% de peso en conocimiento del mundo puede incrementarlo en dominios factuales.
- La licencia qwen-community-1.0 impone condiciones de uso que deben revisarse antes de un despliegue comercial; la model card la etiqueta como "other".
- El repositorio completo ocupa 495 GB; conviene descargar solo la variante necesaria.
- Las cifras de rendimiento en configuraciones de 32 GB son simuladas y dependen de la velocidad real de la RAM (DDR4/DDR5).
- El modelo requiere llama.cpp o Strata recientes para interpretar el perfil STRP y la plantilla embebida; versiones antiguas pueden fallar al cargar.
- No hay soporte declarado de tool calling ni de function calling, lo que limita su uso en pipelines de agentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/FangZhangTNS/Qwen3.8-Flash-Next-REAP-Pruned-Abliterated-ZH-Writing-RP-V2-GGUF
- Repositorio GitHub con instrucciones de despliegue: https://github.com/FangZhangTNS/Qwen3.8-Flash-Next-REAP-Pruned-Abliterated-ZH-Writing-RP-V2
- ModelScope (espejo para China): https://modelscope.cn/models/FangZhangTNS/Qwen3.8-Flash-Next-ZH-Writing-RP-V2-GGUF
- Variante en inglés (V2 EN): https://huggingface.co/FangZhangTNS/Qwen3.8-Flash-Next-REAP-Pruned-Abliterated-EN-Writing-RP-V2-GGUF
- Colección de la serie: https://huggingface.co/collections/FangZhangTNS/qwen38-flash-next-reap-pruned-writing-and-rp-6b10982e97635bffcb628d09
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Modelo abliterated de huihui-ai: https://huggingface.co/huihui-ai/Huihui-Qwen3.8-Flash-Next-abliterated-v2-GGUF
- Repositorio V1 (para equipos de 24 GB + 8 GB): https://github.com/FangZhangTNS/Qwen3.8-Flash-Next-ZH-Writing-RP
