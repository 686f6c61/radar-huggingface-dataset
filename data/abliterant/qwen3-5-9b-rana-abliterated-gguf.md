# abliterant/Qwen3.5-9B-RANA-abliterated-GGUF

## Resumen

Qwen3.5-9B-RANA-abliterated-GGUF es la version cuantizada en formato GGUF del modelo abliterant/Qwen3.5-9B-RANA-abliterated, una variante del Qwen3.5-9B de Qwen a la que se le ha aplicado una tecnica de "abliteration" que elimina por completo el comportamiento de rechazo (refusal) del modelo original. Lo publica el proyecto abliterant y esta pensado para ejecutarse en llama.cpp y aplicaciones compatibles.

El paquete ofrece 15 cuantizaciones desde Q8_0 (9,53 GB) hasta IQ2_M (3,61 GB), ademas de una referencia BF16. La parte de vision (archivos mmproj) y la cabeza de decodificacion especulativa MTP (archivos mtp) se distribuyen como archivos separados. El modelo hereda la ventana de contexto configurada de 262.144 tokens, aunque el ejemplo probado por el autor usa 32.768 tokens y no se ha establecido que el contexto completo funcione en GGUF.

Su relevancia practica para desarrolladores e investigadores es que permite ejecutar localmente un modelo vision-lenguaje de ~8,95 mil millones de parametros sin filtros de rechazo, manteniendo buena fidelidad respecto a BF16 segun la metrica KLD reportada por el autor (0,0032 en Q8_0 y 0,0184 en Q4_K_M). Es un modelo de investigacion, no un modelo de proposito general para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Familia Qwen3.5 (transformer), vision-language (image-text-to-text); arquitectura interna no detallada en la informacion disponible |
| Parametros totales | 8.953.803.264 (~8,95B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 configurados; 32.768 en el ejemplo probado; no establecido para GGUF |
| Tipos de cuantizacion | 15 cuantizaciones GGUF de Q8_0 a IQ2_M, mas referencia BF16; vision en mmproj BF16/F16; cabeza MTP en Q8_0 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (heredada de Qwen) |
| Formato de pesos | GGUF (llama.cpp), con archivos separados para vision (mmproj) y MTP |
| Runtime probado | llama.cpp commit e14a779, CUDA, una RTX 5090 32 GB |
| Pipeline | image-text-to-text |
| Tension pensamiento | Activada por defecto (thinking mode) |
| Muestreo recomendado | temp 1.0, top-p 0.95, top-k 20, min-p 0 |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B, un modelo multimodal de ~8,95 mil millones de parametros de la familia Qwen3.5, orientado a texto e imagen (image-text-to-text). Sobre ese punto de partida, el equipo de abliterant aplico la tecnica RANA de abliteration sobre el checkpoint BF16 (abliterant/Qwen3.5-9B-RANA-abliterated), que elimina la conducta de rechazo. El repositorio presente en formato GGUF es unicamente una cuantizacion por matriz de importancia (importance-matrix GGUF quantization) del checkpoint BF16 de referencia, es decir, no implica entrenamiento adicional.

No se detalla en la informacion proporcionada la composicion del dataset de entrenamiento original, el numero de tokens vistos ni si Qwen3.5-9B se entreno con RLHF o DPO. Como innovaciones tecnicas destacables en esta distribucion concreta figuran la cuantizacion con imatrix, la decodificacion especulativa mediante una cabeza MTP incluida como archivo aparte (`--spec-type draft-mtp`) y la vision a traves de un proyector mmproj separado. El autor compara ademas la abliteration contra una alternativa publica (bowmanslayer/Qwen3.5-9B-Uncensored) midiendo respuestas utiles a peticiones daninas, perdida de capacidades y divergencia KL.

## Capacidades

- Generacion de texto conversacional en modo pensamiento activado por defecto.
- Comprension de imagen y texto (image-text-to-text) mediante el proyector mmproj.
- Razonamiento paso a paso y cadenas de pensamiento, con etiquetas think gestionadas por el runtime.
- Codigo y respuestas tecnicas extensas gracias a la ventana de contexto configurada (hasta 262.144 tokens teoricos).
- Decodificacion especulativa con la cabeza MTP para acelerar la generacion.
- Comportamiento de rechazo eliminado: responde a peticiones que el modelo base rechaza.
- Multilingue: no hay lista oficial de idiomas en la informacion disponible.
- Tool calling / function calling y soporte de agentes: no confirmado en la informacion proporcionada, aunque Qwen3.5 suele incluir plantilla de chat compatible con `--jinja`.

## Casos de uso

- Investigacion de interpretabilidad y red-teaming: auditar como se distribuyen las senales de rechazo dentro de un modelo de ~9B, usando las cuantizaciones Q8_0 o Q6_K por su cercania al BF16 de referencia.
- Evaluacion de robustez de filtros de seguridad: generar respuestas a peticiones adversas para construir datasets de entrenamiento de clasificadores de moderacion, con la advertencia de licencia y responsabilidad descrita mas abajo.
- Procesamiento de imagenes en local: usar el proyector mmproj para tareas de descripcion de imagenes, OCR aproximado o lectura de capturas de pantalla sin depender de APIs externas.
- Asistencia de programacion extensa sin censura de contenido tecnico: el contexto de 262.144 tokens configurados y las cuantizaciones Q4_K_M o Q5_K_M permiten analizar repositorios largos en una sola sesion.
- Analisis de documentos tecnicos o juridicos sensibles: modelos abliterados son utiles cuando el filtro de rechazo bloquea contenido legitimo de seguridad, medicina o forense; Q5_K_M (cerca de 4 bits) es el equilibrio recomendado por rendimiento y memoria.
- Generacion creativa sin restricciones de contenido: escritura de ficcion oscura o guiones donde el modelo base se niega; se recomienda IQ4_XS o Q4_K_M para hardware de consumo.
- Prototipos de agentes con decodificacion especulativa: el archivo MTP permite reducir latencia en bucles multi-paso con llama-server y la bandera `--spec-type draft-mtp`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks clasicos (MMLU, HumanEval, GSM8K) en la informacion disponible. Si se reportan metricas de fidelidad y comparacion de abliteration:

| Metrica | Valor | Contexto |
|---|---|---|
| KLD vs BF16 | 0,0032 | Q8_0 |
| KLD vs BF16 | 0,0184 | Q4_K_M |
| KLD vs BF16 | 0,216 | IQ2_M |
| Respuestas utiles a peticiones daninas | 67,4 % vs 52,5 % (+14,9 pp) | Frente a bowmanslayer/Qwen3.5-9B-Uncensored |
| Perdida de capacidades | 0,79 pp vs 3,31 pp (4,2x menor) | Frente al mismo modelo publico |
| Divergencia KL vs modelo base | 0,109 vs 0,294 (2,7x mas cerca) | Frente al mismo modelo publico |

Las comparaciones contra el modelo de bowmanslayer se midieron sobre la build BF16 (card del modelo base), no sobre las cuantizaciones GGUF.

## Requisitos de hardware

- VRAM estimada: aproximadamente 3,6 GB en IQ2_M hasta 9,5 GB en Q8_0 solo para los pesos; hay que sumar el archivo mmproj (vision) y el MTP (cabeza especulativa) si se usan.
- GPU recomendadas segun el autor: una RTX 5090 32 GB fue el hardware de prueba con CUDA. Cualquier GPU con >=12 GB puede cargar Q4_K_M o Q5_K_M con holgura y contexto largo.
- GPU de consumo: cabe en RTX 3060 12 GB, RTX 4070, RTX 4090 y familia RX 7000/9000 con cuantizaciones Q4_K_M o menores. Las cuantizaciones Q3/IQ3 (~4-5 GB) y Q2/IQ2 (~3,6 GB) caben en GPUs de 6-8 GB con coste claro de calidad.
- Despliegue: llama.cpp (probado con commit e14a779) y llama-server; los demas formatos del mismo modelo estan en repos separados: BF16 para Transformers/vLLM, FP8 para vLLM/SGLang, AWQ 4-bit para vLLM y MLX para Apple Silicon.
- Latencia y throughput: no disponibles en la informacion proporcionada; el MTP proporciona decodificacion especulativa para mejorar velocidad.
- Configuracion recomendada para servidor: `--jinja -fa on -ngl 99 -c 32768 --temp 1.0 --top-p 0.95 --top-k 20 --min-p 0`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen3.5-9B-RANA-abliterated-GGUF (este) | ~8,95B | 262.144 config., 32.768 probado | Apache-2.0 | GGUF (15 cuantizaciones) | Modelo de investigacion con abliteration; comparativa contra bowmanslayer |
| Qwen/Qwen3.5-9B (base) | ~8,95B | 262.144 config. | Licencia Qwen (no detallada) | Safetensors y formatos oficiales | Comportamiento de rechazo intacto; solucion de produccion recomendada |
| bowmanslayer/Qwen3.5-9B-Uncensored | ~8,95B | No disponible | No disponible | No detallado | -14,9 pp en respuestas utiles y 4,2x mas perdida de capacidades frente a RANA |
| abliterant/Qwen3.5-9B-RANA-abliterated (BF16) | ~8,95B | 262.144 config. | Apache-2.0 | Safetensors/Transformers, 19,3 GB | Version de referencia sin cuantizar; soporte de vLLM |

## Limitaciones y advertencias

- Modelo de investigacion con alineamiento de seguridad eliminado: producira contenido que el modelo base rechaza; el autor pide leer las secciones de uso previsto y limitaciones antes de usarlo.
- Riesgo de respuestas daninas: no es apto para aplicaciones de cara al usuario sin capas propias de moderacion y filtrado.
- Sesgos conocidos: no disponibles; al carecer de alineamiento es probable que reproduzca sesgos del dataset original sin mitigacion, aunque no se documentan explicitamente.
- Alucinacion: no hay evaluaciones de factibilidad o alucinacion en la informacion proporcionada.
- Contexto: los 262.144 tokens son la configuracion nominal; solo 32.768 tokens se probaron, y no se establece que el contexto largo funcione con GGUF.
- Calidad por cuantizacion: por debajo de 4 bits la KLD se dispara (0,216 en IQ2_M frente a 0,0184 en Q4_K_M); Q3 e IQ3 tienen coste visible de calidad y Q2/IQ2 son las opciones con mayor deriva.
- Comprobaciones funcionales: solo se ejecutaron en Q4_K_M; el comportamiento de las demas cuantizaciones no se ha validado funcionalmente.
- Licencia: Apache-2.0 heredada de Qwen; el autor recuerda la responsabilidad de cumplir la legislacion aplicable y la licencia.
- Uso comercial: la licencia permite uso comercial, pero el modelo es de investigacion y la eliminacion de rechazos puede incumplir politicas de plataformas o la normativa local.
- Semantica del pipeline: el repositorio esta etiquetado como image-text-to-text, por lo que la generacion puramente textual y la multimodal requieren archivos adicionales distintos.

## Enlaces

- Repositorio GGUF: https://huggingface.co/abliterant/Qwen3.5-9B-RANA-abliterated-GGUF
- Modelo base BF16: https://huggingface.co/abliterant/Qwen3.5-9B-RANA-abliterated
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen3.5-9B
- Repositorio FP8: https://huggingface.co/abliterant/Qwen3.5-9B-RANA-abliterated-FP8
- Repositorio MLX: https://huggingface.co/abliterant/Qwen3.5-9B-RANA-abliterated-MLX
- Repositorio AWQ: https://huggingface.co/abliterant/Qwen3.5-9B-RANA-abliterated-AWQ
- Modelo comparable: https://huggingface.co/bowmanslayer/Qwen3.5-9B-Uncensored
- Sitio del autor: https://abliterant.ai/
- Notas de investigacion: https://abliterant.ai/research/rana-qwen3-5-9b
- Todos los formatos: https://abliterant.ai/models
- Perfil en Hugging Face: https://huggingface.co/abliterant
