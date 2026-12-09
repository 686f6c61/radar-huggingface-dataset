# MoziAier/MoziAier-35B-A3B-MOE

## Resumen

MoziAier-35B-A3B-MOE es una distribucion cuantizada y empaquetada del modelo Qwen4-35B-A3B de Alibaba Qwen, un transformer de tipo mezcla de expertos (MoE) con 35.000 millones de parametros totales y 3.000 millones activos por token, distribuidos en 256 expertos. El autor, MoziAier, no entrena pesos nuevos: aplica cuantizacion hibrida por capas (guiada por calibracion imatrix) sobre los pesos originales en precision completa, y anade una capa de protocolo conversacional embebida en la plantilla de chat.

El objetivo es hacer desplegable un MoE de clase 35B en una sola GPU de consumo mediante un reparto entre VRAM y memoria de sistema: el archivo principal de 24,68 GiB carga con unos 16,5 GiB en VRAM y el resto residente en RAM, de modo que una tarjeta de 20 GB puede operar con 256K tokens de contexto y una de 24 GB alcanza 500K. La base soporta de forma nativa hasta 1M de tokens.

La relevancia actual esta en la combinacion de tres factores: cuantizacion por sensibilidad de tensor, decodificacion especulativa MTP integrada y activada por defecto, y un protocolo de razonamiento en tres niveles escrito en la plantilla (no aprendido en los pesos). Incluye proyector de vision, por lo que el pipeline es image-text-to-text, y cobertura de ingles y chino. La licencia declarada permite uso comercial sin autorizacion, heredando la Apache-2.0 de la base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), 256 expertos, con proyector de vision y MTP para decodificacion especulativa |
| Parametros totales | 56.376.690.560 (dato de safetensors); la model card declara 35B totales para la base Qwen4-35B-A3B |
| Parametros activos | 3B por token (segun la model card) |
| Longitud de contexto | 1M tokens nativo en la base; 256K por defecto de fabrica; 500K medido con 24 GB o mas |
| Tipos de cuantizacion | Cuantizacion hibrida por niveles (MoziSmartBit), distinta precision segun sensibilidad del tensor, calibrada con imatrix; formato GGUF |
| Idiomas soportados | Ingles y chino (cobertura multilingue heredada de la base, no evaluada de forma independiente por el autor) |
| Licencia | other (la model card indica uso comercial libre, heredando Apache-2.0 de la base) |
| Formato de pesos | GGUF (libreria llama-cpp); el repo incluye safetensors con 56.376.690.560 parametros |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer de mezcla de expertos con 256 expertos y 3B de parametros activos por token sobre 35B totales. Sobre esa base, MoziAier aplica unicamente post-training quantization (PTQ) con una estrategia de precision por niveles: los tensores mas sensibles conservan mayor precision y los menos sensibles se comprimen mas agresivamente, con calibracion imatrix para minimizar la perdida. El resultado es un archivo de 24,68 GiB con 24,02 GiB de pesos efectivos. No hay entrenamiento adicional ni fine-tuning: el autor lo declara explicitamente.

La innovacion propia no esta en los pesos sino en la capa de comportamiento: una plantilla de chat embebida en el GGUF que implementa un protocolo de razonamiento en tres niveles. Las preguntas simples reciben una dimension de analisis y respuesta directa; las analiticas se expanden a 3-5 dimensiones; las complejas activan las siete dimensiones (comprender la intencion, recuperar informacion, optimizar la tarea, gestionar el proceso, programar recursos, evaluar impacto y riesgo, y verificacion cruzada). Ademas incorpora descomposicion de tareas en pasos ejecutables, declaracion de intencion de recuperacion activa para preguntas sensibles al tiempo y un bucle de autocorreccion ejecutar-evaluar-ajustar-verificar. La decodificacion especulativa MTP viene integrada en el GGUF principal y activada por defecto.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto largo (256K por defecto, hasta 1M nativo).
- Razonamiento estructurado en tres niveles mediante el protocolo embebido en la plantilla, con 92% de acierto en el conjunto propio de 120 preguntas del autor.
- Descomposicion de tareas complejas en pasos ejecutables antes de empezar.
- Recuperacion activa: el modelo declara intencion de busqueda y genera una consulta en lugar de responder desde memoria cuando la pregunta es sensible al tiempo.
- Bucle de autocorreccion con marcador de finalizacion en tareas de varios turnos.
- Vision: incluye proyector de imagen, pipeline image-text-to-text.
- Decodificacion especulativa MTP para acelerar la generacion.
- Capacidades multilingues limitadas a ingles y chino segun la model card.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: el protocolo Loop y la descomposicion de tareas estan orientados a flujos multi-paso, aunque no se documenta integracion con frameworks de agentes.

## Casos de uso

- Asistencia tecnica con contexto largo: una tarjeta de 20 GB puede mantener 256K tokens de conversacion o documentacion, suficiente para adjuntar manuales completos y sostener sesiones multi-turno sin truncar historial.
- Analisis de documentos extensos en local: informes, contratos o bases de codigo de cientos de miles de tokens caben en la ventana de 500K medida con 24 GB, sin enviar datos a la nube.
- Despliegue en estaciones de trabajo sin GPU de datacenter: el reparto entre VRAM y RAM permite ejecutar un MoE de clase 35B en una RTX 4090 o similar, con 16,5 GiB de VRAM a 256K y decodificacion cercana a 100 t/s.
- Procesamiento de imagenes con texto: el proyector de vision permite tareas de descripcion, extraccion de datos de capturas o analisis de documentos escaneados dentro del mismo pipeline image-text-to-text.
- Flujos con recuperacion de informacion actual: el protocolo de recuperacion activa hace que el modelo emita consultas en lugar de inventar datos recientes, util en asistentes que consultan APIs o buscadores.
- Tareas de varios pasos con verificacion: el bucle de autocorreccion y la descomposicion encajan en pipelines de analisis donde cada etapa debe evaluarse y ajustarse antes de continuar.
- Atencion bilingue ingles-chino: adecuado para equipos que operan en ambos idiomas, con la advertencia de que el autor no evaluo el multilingueismo de forma separada.
- Prototipado con llama.cpp u Ollama: al ser GGUF con plantilla embebida, se integra sin configuracion adicional de flags de plantilla en herramientas compatibles con llama-cpp.

## Benchmarks y rendimiento

| Metrica | Resultado | Condiciones |
|---|---|---|
| Protocolo propio (120 preguntas) | 92% | Conjunto de evaluacion del autor sobre el protocolo de tres niveles |
| VRAM a 256K | 16,49-16,64 GiB | Carga en GPU de 20 GB |
| VRAM instantanea a 512K | 17,99 GiB | Solo asignacion completa verificada, sin prueba de saturacion |
| VRAM pico a 500K | 22,65 GiB | Arranque en frio con 509.740 tokens inyectados |
| Decodificacion a 256K | ~100 t/s | GPU de 20 GB |
| Decodificacion a 500K | 60,18 t/s | GPU de 24 GB o mas, pico de 22,65 GiB |
| Contexto nativo | 1M tokens | Sin probar segun el autor; 512K de asignacion verificada |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 16,49-16,64 GiB para 256K tokens; 17,99 GiB de asignacion instantanea a 512K; 22,65 GiB de pico medido a 500K.
- Reparto de memoria: unos 16,5 GiB en VRAM y aproximadamente 11,5 GiB de pesos residentes en memoria de sistema a 256K.
- GPU recomendadas: 20 GB para 256K comodo; 24 GB o mas para 500K; 32 GB o mas aporta holgura pero no es requisito.
- Cabe en GPU de consumo: si, en tarjetas de 20 GB (por ejemplo, variantes de 20 GB) y de 24 GB (RTX 4090, RTX 3090). El motor asigna de forma adaptativa contra la VRAM libre y derrama pesos y cache KV a RAM.
- Contexto maximo practico: 500K-1M combinando 32 GB entre VRAM y RAM; 1M es el techo nativo y no fue probado.
- Opciones de despliegue: llama.cpp y entornos compatibles con llama-cpp (Ollama, servidores con endpoints compatibles); el tag endpoints_compatible sugiere compatibilidad con APIs de estilo OpenAI.
- Latencia y throughput: decodificacion de aproximadamente 100 t/s a 256K en GPU de 20 GB y 60,18 t/s a 500K en GPU de 24 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MoziAier-35B-A3B-MOE | 35B (56,4B en safetensors) | 3B | 1M nativo, 256K por defecto | other (uso comercial libre) | GGUF en Hugging Face |
| Qwen4-35B-A3B (base) | 35B | 3B | 1M nativo | Apache-2.0 | Pesos originales de Alibaba Qwen |
| Alternativas de clase 30-35B MoE | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparacion directa mas relevante es con la base Qwen4-35B-A3B: misma arquitectura y mismos pesos, pero sin cuantizacion hibrida ni protocolo embebido, y con requisitos de VRAM superiores en precision completa. No se dispone de datos de benchmarks comparativos frente a otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El protocolo de razonamiento no esta entrenado en los pesos: es comportamiento inducido por la plantilla de chat. Puede degradarse si se modifica la plantilla o se usa una herramienta que la ignore.
- El 92% de acierto del protocolo procede de un conjunto propio de 120 preguntas del autor, no de un benchmark independiente; debe interpretarse con cautela.
- El contexto de 1M tokens es el techo nativo declarado y no fue probado; solo 512K tiene asignacion verificada y 500K prueba de saturacion en frio.
- El rendimiento a 512K se midio solo como asignacion instantanea, sin prueba de saturacion; el comportamiento sostenido a esa longitud no esta documentado.
- Idiomas: solo ingles y chino declarados; el multilingueismo no fue evaluado de forma independiente por el autor.
- Riesgo de alucinacion: no se documentan tasas de alucinacion ni evaluaciones de fidelidad; el mecanismo de recuperacion activa mitiga parcialmente preguntas sensibles al tiempo, pero no sustituye a una verificacion externa.
- Sesgos: no se documentan evaluaciones de sesgo en la informacion disponible.
- Licencia: la model card indica uso comercial libre sin autorizacion ni tasas, pero la etiqueta de Hugging Face es "other"; conviene revisar los terminos exactos y la atribucion requerida (mantener la model card y la fuente) antes de integrarlo en produccion.
- El repositorio ocupa 104,7 GB, por lo que la descarga y el almacenamiento requieren planificacion; el archivo operativo principal es de 24,68 GiB.
- El reparto a memoria de sistema implica que el rendimiento depende del ancho de banda de la RAM y del bus PCIe; en maquinas con poca RAM el contexto largo puede no ser viable.

## Enlaces

- Hugging Face: https://huggingface.co/MoziAier/MoziAier-35B-A3B-MOE
- Model card en espanol: https://huggingface.co/MoziAier/MoziAier-35B-A3B-MOE/blob/main/V4.0/README.es.md
- Model card en chino simplificado: https://huggingface.co/MoziAier/MoziAier-35B-A3B-MOE/blob/main/README.zh.md
- Model card en chino tradicional: https://huggingface.co/MoziAier/MoziAier-35B-A3B-MOE/blob/main/V4.0/README.zh-hant.md
- Model card en japones: https://huggingface.co/MoziAier/MoziAier-35B-A3B-MOE/blob/main/V4.0/README.ja.md
- Model card en coreano: https://huggingface.co/MoziAier/MoziAier-35B-A3B-MOE/blob/main/V4.0/README.ko.md
- Model card en aleman: https://huggingface.co/MoziAier/MoziAier-35B-A3B-MOE/blob/main/V4.0/README.de.md
- Model card en frances: https://huggingface.co/MoziAier/MoziAier-35B-A3B-MOE/blob/main/V4.0/README.fr.md
- Model card en italiano: https://huggingface.co/MoziAier/MoziAier-35B-A3B-MOE/blob/main/V4.0/README.it.md
- Model card en ruso: https://huggingface.co/MoziAier/MoziAier-35B-A3B-MOE/blob/main/V4.0/README.ru.md
- Papers, blogs, repositorios y demos adicionales: no disponible en la informacion proporcionada.
