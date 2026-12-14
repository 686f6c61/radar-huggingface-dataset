# mertkayacs/Karar-4B-GGUF

## Resumen

Karar-4B-GGUF es la version cuantizada en formato GGUF de Karar-4B, un modelo de lenguaje pequeno (4.205.751.296 parametros) desarrollado por Eschatia Labs, un laboratorio de investigacion independiente sin animo de lucro, y publicado en Hugging Face por el usuario mertkayacs. El modelo esta disenado especificamente para tareas de clasificacion de texto y toma de decisiones ("decisiones" en turco) en turco e ingles, con enfasis en inferencia local sobre CPU mediante llama.cpp.

El modelo se presenta como un "small language model" orientado a routing, etiquetado y triaje en turco. Su proposito principal es seleccionar entre opciones predefinidas (por ejemplo, asignar un ticket de soporte a un equipo concreto: Facturacion, Soporte tecnico, Ventas o Cuenta) y devolver probabilidades calibradas por opcion. La model card reporta una precision del 96.8% en precision completa sobre decisiones turcas retenidas del pipeline de entrenamiento, frente al 87.1% de Kev-4B.

La relevancia actual del modelo radica en su enfoque en despliegue on-device: la version Q4_K_M ocupa 2.71 GB y alcanza un pico de 3.03 GB de RAM con contexto de 4k, lo que permite ejecutarlo en maquinas sin GPU dedicada. La licencia Apache-2.0 facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de tipo transformer, detalles no especificados en la informacion proporcionada) |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | 4k (mencionado en las mediciones de RAM: "4k context") |
| Tipos de cuantizacion | Q4_K_M, Q5_K_M, Q8_0 (GGUF) |
| Idiomas soportados | Turco (tr), ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

La informacion proporcionada no detalla la arquitectura interna del modelo base Karar-4B (tipo de transformer, atencion, capas, etc.). Se sabe que el modelo tiene 4.205.751.296 parametros y que fue entrenado por Eschatia Labs con datos del dataset `mertkayacs/jevalt-data` (tambien referenciado como `eschatialabs/jevalt-data`). El pipeline declarado es `text-classification` y el proyecto JevAlt se describe como "Small Decision Models for English, Turkish and German", aunque la model card de esta version solo declara soporte para turco e ingles.

La innovacion tecnica destacable es el enfoque de "decision model": el servidor JevAlt lee las probabilidades del siguiente token a traves de llama-cpp-python y aplica un fichero `calibration.json` para producir decisiones calibradas. El autor recomienda reajustar la calibracion con datos propios antes de fijar umbrales. No se especifica en la informacion disponible si hubo RLHF, DPO u otras tecnicas de alineacion, ni el numero de tokens de entrenamiento.

## Capacidades

- Clasificacion de texto y seleccion entre opciones predefinidas (decisiones de tipo "choice") con probabilidades por opcion.
- Routing, etiquetado y triaje en turco (caso de uso explicito en la model card).
- Generacion de texto conversacional (la libreria GGUF y los endpoints de chat de llama.cpp, Ollama y LM Studio devuelven texto generado).
- Modo de razonamiento configurable: la interfaz de ejemplo incluye un campo `reasoning` con valor "off", lo que sugiere soporte de modo de razonamiento desactivable.
- Mecanismo de absteccion: la interfaz de ejemplo incluye un campo `abstain` booleano.
- Soporte multilingue limitado a turco e ingles.
- No se menciona soporte de tool calling, function calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Triaje de tickets de soporte: el modelo clasifica solicitudes de clientes en categorias como Facturacion, Soporte tecnico, Ventas o Cuenta. La model card incluye un ejemplo real con un ticket en turco sobre un cobro duplicado, donde el modelo asigna 0.913536 de probabilidad a "Fatura". Es adecuado por su entrenamiento especifico en decisiones turcas y su calibracion por opcion.
- Routing de correos o mensajes en atencion al cliente: con un contexto de 4k tokens y la capacidad de seleccion entre opciones, puede enrutar conversaciones entrantes al departamento correcto en un flujo automatizado.
- Etiquetado de contenido en turco: clasificacion de documentos o publicaciones en categorias predefinidas, aprovechando que el modelo devuelve probabilidades calibradas para fijar umbrales de confianza.
- Inferencia local en dispositivos sin GPU: con 3.03 GB de pico de RAM en Q4_K_M y contexto de 4k, puede ejecutarse en portatiles o servidores CPU modestos mediante llama.cpp u Ollama, sin depender de la nube.
- Clasificacion en pipelines de datos: integracion via el servidor JevAlt (`/v1/systemone`) o mediante llama-cpp-python para procesar lotes de decisiones sobre datos turcos.
- Prototipado de asistentes de decision en turco: el modelo puede servir como componente de seleccion en flujos multi-paso donde la autorizacion y la logica de negocio se mantienen fuera del modelo, tal como recomienda el autor.

## Benchmarks y rendimiento

La model card reporta los siguientes datos de rendimiento y verificacion de cuantizacion:

| Metrica | Valor |
|---|---|
| Precision completa (Karar-4B) en decisiones turcas retenidas | 96.8% |
| Precision completa (Kev-4B) en las mismas decisiones | 87.1% |
| Acuerdo de opcion seleccionada Q4_K_M vs precision completa | 96.7% (sobre 61 decisiones de validacion) |
| Acuerdo de opcion seleccionada Q5_K_M vs precision completa | 100.0% (sobre 61 decisiones de validacion) |
| Acuerdo de opcion seleccionada Q8_0 vs precision completa | 100.0% (sobre 61 decisiones de validacion) |
| Brecha maxima de probabilidad Q4_K_M | 0.1430 |
| Brecha maxima de probabilidad Q5_K_M | 0.1154 |
| Brecha maxima de probabilidad Q8_0 | 0.0396 |
| Segundos por peticion Q4_K_M | 15.74 |
| Segundos por peticion Q5_K_M | 28.17 |
| Segundos por peticion Q8_0 | 18.56 |
| Pico de RAM Q4_K_M | 3.03 GB |
| Pico de RAM Q5_K_M | 3.39 GB |
| Pico de RAM Q8_0 | 4.77 GB |

Las mediciones de RAM y velocidad se realizaron en una maquina de Hugging Face con 8 vCPU, 4 hilos, contexto de 4k, sin mmap y con repacking activado. El autor advierte que el acuerdo de opcion seleccionada es una comprobacion de cuantizacion, no una puntuacion de benchmark, y que mas precision no garantiza mayor acuerdo en una muestra tan pequena (61 decisiones).

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: Q4_K_M 3.03 GB de pico de RAM, Q5_K_M 3.39 GB, Q8_0 4.77 GB (medido en CPU con contexto de 4k).
- GPU recomendadas: no se especifican en la informacion disponible; el modelo esta orientado a ejecucion en CPU.
- Cabe en GPU de consumo: si, por tamano (2.71 GB el fichero Q4_K_M), aunque no hay datos de rendimiento en GPU en la informacion proporcionada.
- Opciones de despliegue: llama.cpp, Ollama (`ollama run mertkayacs/karar-4b`), LM Studio, Docker Hub (`mertkayacs/karar-4b`), y el servidor JevAlt (`pip install "jevalt[serve,gguf]"` y `jevalt serve`). El servidor JevAlt expone `http://127.0.0.1:8000/v1/systemone` y aplica `calibration.json`.
- Latencia y throughput: 15.74 s por peticion con Q4_K_M, 28.17 s con Q5_K_M y 18.56 s con Q8_0, medido en 8 vCPU con 4 hilos y contexto de 4k.
- Configuracion de carga recomendada por el autor: sin mmap y con repacking activado ("no mmap, repack on").

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Karar-4B-GGUF (Q4_K_M) | 4.205.751.296 | 4k | 96.8% precision completa; 96.7% acuerdo de cuantizacion | Apache-2.0 | Hugging Face, Ollama, LM Studio, Docker Hub, ModelScope, Kaggle |
| Kev-4B | no disponible | no disponible | 87.1% en decisiones turcas retenidas | no disponible | no disponible |
| Karar-4B (precision completa) | 4.205.751.296 | no disponible | 96.8% en decisiones turcas retenidas | Apache-2.0 | Hugging Face (`eschatialabs/Karar-4B`) |

La unica comparativa directa en la informacion disponible es con Kev-4B, otro modelo del mismo proyecto JevAlt, que obtiene 87.1% frente al 96.8% de Karar-4B en precision completa. No se dispone de datos de otros modelos comparables de la misma categoria.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible.
- Riesgo de alucinacion: el autor identifica como casos de fallo las instrucciones plantadas ("planted instructions"), el texto largo irrelevante y la aritmetica de fechas.
- Limitaciones de contexto o idioma: el contexto es de 4k tokens; el soporte multilingue se limita a turco e ingles.
- Restricciones de licencia: Apache-2.0 permite uso comercial con atribucion; el proyecto cita a Mert Kaya (2026) y Eschatia Labs.
- Caveats para produccion: el autor recomienda reajustar la calibracion con datos propios antes de fijar umbrales; la autorizacion debe mantenerse fuera del modelo; los endpoints de chat de llama.cpp, Ollama y LM Studio devuelven texto generado, por lo que para decisiones calibradas hay que usar el servidor JevAlt.
- El acuerdo de cuantizacion se midio sobre solo 61 decisiones de validacion, muestra pequena que limita la fiabilidad de la comparativa entre cuantizaciones.
- El modelo esta orientado a tareas de decision y clasificacion, no a generacion abierta de proposito general.

## Enlaces

- Hugging Face (esta version GGUF): https://huggingface.co/mertkayacs/Karar-4B-GGUF
- Modelo base en precision completa: https://huggingface.co/eschatialabs/Karar-4B
- Repositorio GitHub JevAlt: https://github.com/mertkayacs/jevalt
- Dataset de entrenamiento: https://huggingface.co/datasets/eschatialabs/jevalt-data
- Resultados de benchmark: https://huggingface.co/datasets/eschatialabs/jevalt-bench
- Pagina de benchmarks: https://eschatialabs.com/benchmarks/jevalt-bench/
- Pagina del proyecto: https://jevalt.mertkayacs.com/models/karar-4b/
- Ollama: https://ollama.com/mertkayacs/karar-4b
- LM Studio: https://lmstudio.ai/mertkayaai/karar-4b
- Docker Hub: https://hub.docker.com/r/mertkayacs/karar-4b
- ModelScope: https://www.modelscope.ai/models/mertkayaai/Karar-4B-GGUF
- Kaggle: https://www.kaggle.com/models/mertilovski/jevalt
- Demo Emberwick: https://emberwick.mertkayacs.com
- Eschatia Labs: https://eschatialabs.com
- Sitio del autor: https://mertkayacs.com
