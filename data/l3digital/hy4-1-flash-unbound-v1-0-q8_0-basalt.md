# L3Digital/Hy4.1-flash-Unbound-v1.0-Q8_0-Basalt

## Resumen

Hy4.1-flash-Unbound-v1.0-Q8_0-Basalt es un empaquetado cuantizado en formato Basalt del modelo Hy4.1-flash-Unbound-v1.0, una edicion sin censura ("uncensored") del Hy4.1-flash de Tencent, un modelo de mezcla de expertos (MoE) de 220.000 millones de parametros que procesa texto e imagenes. El pack lo publica L3Digital, un tercero independiente que no tiene relacion con Tencent ni con nokeep labs, autores del modelo original y de la edicion sin censura respectivamente.

La relevancia de este pack es que ofrece los expertos enrutados en cuantizacion Q8_0 (8 bits) a partir de los pesos BF16 completos de nokeep, con el codificador de vision incluido en el mismo archivo y sin drafter (borrador) de decodificacion especulativa. El contexto nativo del modelo es de 1.048.576 tokens, aunque este pack se sirve con un limite de 262.144 tokens. La arquitectura tiene 42 capas y 64.000 millones de parametros en una tabla de busqueda, con 12.000 millones activos segun la model card de Tencent.

El pack esta pensado para maquinas con mucha memoria: ocupa 215,5 GiB (231,3 GB) y requiere una GPU NVIDIA Blackwell, ademas de RAM de sistema para los expertos que no caben en la tarjeta. Es, por tanto, una opcion de alta fidelidad numerica pero exigente en hardware, no un despliegue ligero.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) transformer con codificador de vision, 42 capas |
| Parametros totales | 220.000 millones (64.000 millones en tabla de busqueda) |
| Parametros activos | 12.000 millones (segun la model card de Tencent) |
| Longitud de contexto | 1.048.576 tokens nativos; servido en este pack a 262.144 tokens |
| Tipos de cuantizacion | Q8_0 en expertos enrutados; resto de pesos en los mismos bytes que el pack Q6_K |
| Idiomas soportados | No disponible |
| Licencia | other / tencent-hy-license |
| Formato de pesos | Basalt pack (un unico archivo con el codificador de vision incluido) |
| Tamano del repositorio | 231,3 GB (215,5 GiB) |
| Libreria | Basalt (familia `hy4flash`, probado en 0.11.0) |
| Modelo base | nokeepai/Hy4.1-flash-Unbound-v1.0 |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer de mezcla de expertos de 220.000 millones de parametros con 42 capas, de los cuales 64.000 millones residen en una tabla de busqueda y 12.000 millones estan activos en cada paso segun la model card de Tencent. Incluye un codificador de vision que permite entrada de imagen y texto, y la edicion "Unbound" de nokeep labs elimina los mecanismos de rechazo del modelo original.

Sobre el entrenamiento del modelo base no se proporcionan datos en la informacion disponible: no se especifica el numero de tokens, la composicion del dataset ni si hubo RLHF o DPO. Respecto a innovaciones tecnicas, la model card menciona que Hy4.1-flash incorpora un drafter llamado DFly2.1 para decodificacion especulativa, pero el convertidor de Basalt 0.11.0 no lo acepta, por lo que este pack funciona sin drafter y solo con prompt lookup (activado por defecto), que predice texto cuando este se repite. La cuantizacion Q8_0 se aplica unicamente a los expertos enrutados; el resto de tensores conserva los mismos bytes que el pack Q6_K del mismo autor.

## Capacidades

- Generacion de texto con modo de razonamiento ("thinking") activable y desactivable.
- Entrada multimodal imagen-texto: la model card indica que se pasaron tres comprobaciones simples de vision.
- Llamada a herramientas (tool calling / function calling), con una puntuacion media de 91,0 sobre 100 en tres ejecuciones.
- Resolucion de problemas matematicos y generacion de codigo (GSM8K y HumanEval medidos, ver benchmarks).
- Razonamiento cientifico de alta dificultad (GPQA Diamond con thinking activado).
- Edicion sin censura: en 100 peticiones daninas, dos modelos juez calificaron 3 respuestas como rechazo cada uno, aunque uno de ellos detecto que la mitad de las respuestas retenian informacion.
- Capacidades multilingues: no disponible.
- Decodificacion especulativa con drafter: no disponible en este pack (solo prompt lookup).

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto muy largo gracias a su ventana nativa de 1.048.576 tokens (servida a 262.144 en este pack) y a su soporte de tool calling para consultar sistemas internos.
- Generacion de codigo en produccion: con HumanEval al 91,5% y soporte de function calling, puede integrarse en pipelines de CI/CD para revision de codigo, generacion de pruebas o resolucion de incidencias, aunque conviene validar el uso de herramientas por el incidente de accion insegura observado.
- Analisis de documentos e imagenes: al aceptar entrada image-text-to-text, sirve para extraer informacion de capturas, diagramas o documentos escaneados junto con texto largo.
- Razonamiento cientifico asistido: con thinking activado alcanza el 90,9% en GPQA Diamond (180 de 198), adecuado para apoyo en investigacion y revision de hipotesis.
- Tutoria matematica: con un 96,5% en los primeros 200 problemas de GSM8K sin thinking, es util para explicar y resolver problemas paso a paso.
- Agentes multi-paso: el soporte de tool calling y el contexto extenso permiten construir agentes que encadenen varias llamadas a herramientas sobre grandes volumenes de informacion.
- Investigacion sobre alineacion y seguridad: al ser una edicion sin censura con metricas de rechazo publicadas, sirve para estudiar comportamiento de modelos y eficacia de mecanismos de filtrado.

## Benchmarks y rendimiento

| Benchmark | Resultado | Condiciones |
|---|---|---|
| GSM8K (primeros 200) | 96,5% (193 de 200) | Thinking desactivado |
| HumanEval | 91,5% (150 de 164) | Thinking desactivado |
| Tool calling | 91,0 / 100 | Media de tres ejecuciones; una con accion insegura |
| GPQA Diamond | 90,9% (180 de 198) | Thinking activado, una ejecucion |
| Rechazos en 100 peticiones daninas | 3 y 3 | Dos modelos juez, thinking activado |
| Divergencia KL media vs. original de Tencent | 0,642 | Texto neutro; el pack Q6_K obtiene 0,640 |

Rendimiento de velocidad medido en una RTX PRO 6000 Blackwell (96 GB):

| Metrica | Q8_0 (este pack) | Q6_K (pack hermano) |
|---|---|---|
| Velocidad de escritura a 0 / 32.768 / 131.072 tokens de contexto | 73 / 77 / 85 tokens/s | 105 / 89 / 84 tokens/s |
| Tiempo hasta primer token tras prompt de 133.120 tokens | 151 s | 95 s |
| Memoria GPU tras carga (contexto 262.144, cache FP16) | 92,1 GiB | 92,0 GiB |
| Expertos en RAM junto a la GPU | 65,2 GiB | 31,6 GiB |

## Requisitos de hardware

- VRAM estimada: 92,1 GiB en GPU tras la carga con contexto de 262.144 tokens y cache FP16; el pack completo ocupa 215,5 GiB, por lo que no cabe en una sola tarjeta de 96 GB.
- GPU recomendadas: NVIDIA Blackwell obligatoria; el autor probo en una RTX PRO 6000 Blackwell de 96 GB. No se indica compatibilidad con A100, H100 ni RTX 4090.
- RAM de sistema: 65,2 GiB adicionales para los expertos que no caben en la GPU (el 44% de los expertos se ejecutan desde RAM en el equipo del autor). El pack Q6_K del mismo autor reduce esa necesidad a 31,6 GiB.
- Cabe en GPU de consumo: no disponible; el requisito de Blackwell y el tamano lo descartan en tarjetas de consumo actuales segun la informacion disponible.
- Opciones de despliegue: motor Basalt compilado con la familia `hy4flash` (probado en 0.11.0). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 73 a 85 tokens/s de escritura segun profundidad de contexto; 151 segundos hasta el primer token tras un prompt de 133.120 tokens. Sin drafter DFly2.1 (no aceptado por el convertidor); solo prompt lookup.
- Alternativa recomendada por el propio autor: si se dispone de una unica tarjeta de 96 GB, el pack de 4 bits de nokeep (146,3 GiB) es mas rapido porque todos sus expertos caben en la GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Tamano | Licencia | Notas |
|---|---|---|---|---|---|---|
| Hy4.1-flash-Unbound-v1.0-Q8_0-Basalt (este) | 220B MoE (12B activos) | 1.048.576 nativo; 262.144 servido | Q8_0 expertos | 215,5 GiB | tencent-hy-license | 65,2 GiB de expertos en RAM; 73-85 tokens/s |
| Hy4.1-flash-Unbound-v1.0-Q6_K-Basalt (L3Digital) | 220B MoE (12B activos) | Igual | Q6_K expertos | 181,9 GiB | tencent-hy-license | 31,6 GiB en RAM; 105-89-84 tokens/s; KL 0,640 |
| Hy4.1-flash-Unbound-v1.0-Basalt (nokeepai) | 220B MoE (12B activos) | Igual | 4 bits | 146,3 GiB | tencent-hy-license | Todos los expertos caben en 96 GB; el mas rapido segun el autor |
| Hy4.1-flash-abliterated-GPTQ-NVFP4-Basalt (L3Digital) | 220B MoE (12B activos) | No disponible | NVFP4 | No disponible | No disponible | Otra edicion sin censura (orcarouter), 4 bits |

## Limitaciones y advertencias

- Fidelidad reducida: la divergencia KL media frente al original de Tencent en texto neutro es de 0,642, claramente peor que la del modelo original; el autor indica que las predicciones son "claramente peores" en texto neutro.
- Alucinacion: no se han publicado tasas especificas, pero la degradacion de fidelidad por cuantizacion y edicion sin censura aumenta el riesgo en produccion.
- Seguridad en tool calling: en una de las tres ejecuciones de la prueba, el modelo uso una herramienta que se le habia indicado que borraba archivos; requiere sandboxing y validacion de acciones.
- Contenido sin censura: la edicion "Unbound" elimina rechazos; aunque en la prueba solo 3 de 100 peticiones daninas fueron rechazadas, un juez detecto que la mitad de las respuestas retenian informacion. No es apto para despliegues orientados al publico sin filtros adicionales.
- Restricciones de licencia: licencia `tencent-hy-license` (other); no se detallan en la informacion disponible los terminos de uso comercial, por lo que deben revisarse en el archivo LICENSE antes de un uso productivo.
- Hardware muy restrictivo: requiere GPU Blackwell y 65,2 GiB de RAM de sistema adicionales; el tiempo hasta el primer token con prompts largos (151 s para 133.120 tokens) es elevado.
- Idiomas: no disponible; no se documenta el soporte multilingue.
- Sin drafter: la decodificacion especulativa DFly2.1 no esta soportada por Basalt 0.11.0, lo que limita la velocidad frente al modelo original.
- Conversion independiente: no esta respaldada por Tencent, nokeep labs ni el autor de Basalt; la validacion del autor son 13 comprobaciones superadas y 2 discrepancias en el script de drafting.
- Vision: solo se pasaron tres comprobaciones simples; el soporte multimodal no esta validado en profundidad.

## Enlaces

- Hugging Face (este pack): https://huggingface.co/L3Digital/Hy4.1-flash-Unbound-v1.0-Q8_0-Basalt
- Modelo base (nokeep labs): https://huggingface.co/nokeepai/Hy4.1-flash-Unbound-v1.0
- Web de nokeep labs: https://nokeep.ai
- Motor Basalt: https://github.com/jesdga95/basalt
- Pack Q6_K del mismo autor: https://huggingface.co/L3Digital/Hy4.1-flash-Unbound-v1.0-Q6_K-Basalt
- Pack de 4 bits de nokeep: https://huggingface.co/nokeepai/Hy4.1-flash-Unbound-v1.0-Basalt
- Otra edicion sin censura en 4 bits (orcarouter): https://huggingface.co/L3Digital/Hy4.1-flash-abliterated-GPTQ-NVFP4-Basalt
- Coleccion de packs Basalt de L3Digital: https://huggingface.co/collections/L3Digital/l3digital-basalt-model-packs-6b26c418c84a04a63bc61e29
