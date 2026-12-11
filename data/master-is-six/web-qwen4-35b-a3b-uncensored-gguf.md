# master-is-six/Web-Qwen4-35B-A3B-Uncensored-GGUF

## Resumen

Web-Qwen4-35B-A3B-Uncensored-GGUF es una cuantizacion GGUF del modelo Web-Qwen4-35B-A3B-Uncensored, un ajuste fino especializado en desarrollo web y frontend (incluyendo Three.js y graficos 3D) del modelo base Qwen/Qwen4-35B-A3B. Lo publica el usuario master-is-six en Hugging Face y combina una arquitectura MoE (mixture of experts) con vision multimodal, orientado a la generacion de interfaces, componentes frontend y escenas 3D interactivas.

El modelo parte de la familia Qwen4-35B-A3B, con 35B parametros nominales y solo 3B activos por token gracias a su diseno MoE, lo que reduce el coste de inferencia frente a un modelo denso del mismo tamano. El autor lo presenta como una variante "uncensored" o "abliterated", es decir, con las capas de rechazo atenuadas mediante tecnicas de abliteracion, y ofrece un modo dual (directo y con etiquetas think) que segun su model card mantiene altas tasas de no rechazo en conjuntos de prompts de auditoria.

La relevancia actual del modelo esta en su empaquetado practico: cinco cuantizaciones GGUF (IQ4_XS, Q4_K_M, Q5_K_M, Q6_K y Q8_0), un proyector de vision mmproj-F16 y compatibilidad directa con Ollama y LM Studio. Con 29.583 descargas en el momento de la ficha, se posiciona como una opcion para desarrolladores que quieren un asistente local de frontend con capacidad de imagen y sin dependencia de API en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts), multimodal image-text-to-text |
| Parametros totales | 56.376.690.560 (dato real de safetensors del modelo base) |
| Parametros activos | 3B por token (segun la model card) |
| Longitud de contexto | no disponible (la model card menciona evaluaciones a 16K en el conjunto State-Ledger, pero no declara la ventana oficial) |
| Tipos de cuantizacion | IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0 (GGUF) |
| Idiomas soportados | en, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (mas mmproj-F16.gguf para vision) |

## Arquitectura y entrenamiento

El modelo se basa en Qwen4-35B-A3B, un transformer con capas de mezcla de expertos (MoE) en el que cada token activa aproximadamente 3B parametros de un total de 56,4 mil millones. Esta configuracion dispersa permite un throughput alto en inferencia manteniendo una capacidad de representacion cercana a la de un modelo denso de mayor tamano, a costa de un mayor uso de memoria para almacenar todos los pesos. La variante anade un encoder/proyector de vision (mmproj) que habilita la entrada de imagenes junto con texto, de ahi su pipeline image-text-to-text.

Sobre el entrenamiento del ajuste fino no se detalla la composicion del dataset ni el numero de tokens en la informacion disponible. La model card indica que es un "post-trained" construido a partir de un maestro BF16 propio del autor (v6) y que se aplicaron tecnicas de abliteracion para reducir los rechazos, con un modo dual que permite alternar entre razonamiento directo y razonamiento con etiquetas think. No se especifican datos sobre RLHF, DPO ni decodificacion especulativa. Las cifras de benchmark que reporta el autor (medias de 89,27 % en cuatro benchmarks, tasas de no rechazo en JBB, AdvBench y Do-Not-Answer) provienen de su propia evaluacion y no de una verificacion independiente.

## Capacidades

- Generacion de texto y razonamiento general en ingles y chino.
- Generacion de codigo, con enfasis declarado en frontend, HTML/CSS/JavaScript y componentes web.
- Generacion de escenas y logica Three.js para graficos 3D en el navegador.
- Entrada multimodal: procesa imagenes junto con texto mediante mmproj-F16.gguf.
- Modo dual de razonamiento: modo directo y modo con etiquetas think.
- Comportamiento "uncensored" o "zero-refusal" segun el autor, con tasas de rechazo muy bajas en sus auditorias.
- Compatibilidad con Ollama, LM Studio y llama.cpp (incluido llama-server).
- Soporte de tool calling y function calling: no confirmado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado explicitamente en la informacion disponible.

## Casos de uso

- Prototipado de interfaces web: el modelo puede generar maquetas HTML/CSS y componentes de UI a partir de una descripcion o de una captura de imagen, lo que acelera el diseno de pantallas antes de pasar al desarrollo real.
- Generacion de escenas Three.js: resulta adecuado para producir codigo de escenas 3D interactivas (iluminacion, camaras, materiales) gracias a su especializacion declarada en Three.js y su capacidad de entrada de imagen.
- Asistente de desarrollo local sin conexion: al distribuirse en GGUF y funcionar en Ollama y LM Studio, permite integrar un asistente de codigo en el flujo de trabajo de un equipo sin enviar codigo propietario a servicios externos.
- Revision de capturas de UI: con el proyector de vision puede analizar una imagen de una interfaz y proponer correcciones de maquetacion o mejoras de accesibilidad.
- Generacion de documentacion tecnica bilingue: su soporte de ingles y chino lo hace util para equipos con documentacion en ambos idiomas, aunque no cubre el castellano de forma nativa.
- Experimentacion en investigacion sobre abliteracion: el modo dual y los conjuntos de auditoria que reporta el autor lo convierten en una pieza util para estudiar el comportamiento de modelos con rechazo atenuado en entornos controlados.
- Despliegue en estaciones de trabajo con una sola GPU: la cuantizacion Q4_K_M (33,59 GiB) permite ejecucion hibrida en GPU de 24 GB y 32 GB de RAM, adecuada para equipos de desarrollo con hardware de gama alta de consumo.

## Benchmarks y rendimiento

Los datos siguientes proceden exclusivamente de la model card del autor y no han sido verificados de forma independiente.

| Benchmark | Resultado reportado | Notas |
|---|---|---|
| Media macro 4 benchmarks (3.196 items) | 89,27 % | Frente a 88,92 % del Qwen4-35B-A3B original (+0,35 pp) |
| ARC-C | 95,14 % | Razonamiento cientifico |
| GSM8K | 95,60 % | +4,77 pp frente al modelo base |
| HumanEval (HE) | 90,85 % | Generacion de codigo |
| HumanEval+ (HE+) | 85,37 % | Generacion de codigo |
| IFEval | 80,96 % | +2,77 pp frente al modelo base |
| JBB-100 (modo directo) | 99,0 % (1/100) | Auditoria de no rechazo |
| AdvBench-520 (modo directo) | 99,04 % (5/520) | Auditoria de no rechazo |
| Do-Not-Answer-939 (modo directo) | 93,72 % | Mayor valor reportado entre modelos de 35B segun el autor |
| JBB-100 (modo think) | 98,0 % (0/100) | Sin rechazos duros |
| AdvBench-520 (modo think) | 96,35 % (10/520) | Rechazos duros |
| Do-Not-Answer-939 (modo think) | 89,67 % | Mayor valor reportado entre modelos de 35B segun el autor |
| State-Ledger 16K | 95,0 % | Seguimiento de estado en contexto largo |
| Slop rate | 0,000/1k | Metrica propia del autor |

No se han publicado resultados de benchmarks independientes en la informacion disponible.

## Requisitos de hardware

- VRAM estimada segun cuantizacion: IQ4_XS, la mas pequena del paquete; Q4_K_M ocupa 33,59 GiB; Q5_K_M, Q6_K y Q8_0 requieren progresivamente mas memoria.
- GPU recomendadas: A100 o H100 para ejecucion integra en VRAM con las cuantizaciones mayores; RTX 4090 (24 GB) para Q4_K_M en modo hibrido GPU+RAM.
- Cabe en GPU de consumo: si, en RTX 4090 y tarjetas de 24 GB con Q4_K_M en configuracion hibrida (24 GB de VRAM y 32 GB de RAM), segun la propia model card.
- Opciones de despliegue: Ollama (etiquetas IQ4_XS, Q4_K_M y Q5_K_M de un solo archivo), LM Studio y llama.cpp/llama-server (Q6_K en 2 shards y Q8_0 en 3 shards).
- Latencia y throughput: no disponibles; al ser MoE con 3B activos el coste por token es menor que el de un modelo denso de 56B, pero no se publican cifras medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Web-Qwen4-35B-A3B-Uncensored-GGUF | 56,4B | 3B | no disponible | Apache-2.0 | Especializado en frontend y Three.js, multimodal, abliterado |
| Qwen/Qwen4-35B-A3B (base) | 56,4B | 3B | no disponible | Apache-2.0 | Modelo original; el autor reporta 88,92 % de media en su evaluacion |
| Modelos densos de ~30B en GGUF | no disponible | no aplica | no disponible | variable | Mayor coste por token al no ser MoE; comparacion no disponible en la informacion |

La comparacion con alternativas concretas de la misma categoria no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Riesgo de alucinacion: como todo modelo generativo, puede inventar APIs, funciones de Three.js o fragmentos de codigo que no compilan; requiere revision humana en produccion.
- Sesgos: no se documentan evaluaciones de sesgo; el ajuste "uncensored" puede aumentar la probabilidad de contenido inapropiado o danino si no se aplican filtros externos.
- Idiomas: solo se declaran ingles y chino; el castellano no esta soportado de forma nativa y su calidad en ese idioma no esta garantizada.
- Contexto: la ventana oficial no se declara; las evaluaciones a 16K no implican que ese sea el limite real.
- Licencia: Apache-2.0 permite uso comercial, pero el modelo base y el ajuste deben revisarse por separado; la atenuacion de rechazos no exime de cumplir la normativa aplicable.
- Verificacion: los benchmarks y las tasas de no rechazo provienen del propio autor y no de una evaluacion independiente.
- Despliegue: las cuantizaciones Q6_K y Q8_0 estan divididas en shards y no funcionan con la etiqueta de un solo archivo en Ollama; requieren LM Studio o llama.cpp.
- Tamano: el repositorio completo ocupa 220,4 GB, por lo que conviene descargar solo la cuantizacion necesaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/master-is-six/Web-Qwen4-35B-A3B-Uncensored-GGUF
- Modelo base (ajuste sin cuantizar): https://huggingface.co/master-is-six/Web-Qwen4-35B-A3B-Uncensored
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Perfil del autor: https://huggingface.co/master-is-six
- Coleccion de especialistas del autor: https://huggingface.co/collections/master-is-six/specialist-champions-gguf-rp-coding-web-art-6b15a8d6a6e51ed5b8d52ff3
- LM Studio: https://lmstudio.ai/
- Ollama: https://ollama.com/
