# DICPlay/RusMind-Znanie

## Resumen

RusMind-Znanie es un modelo de lenguaje conversacional desarrollado por DICPlay, presentado como el buque insignia de su linea abierta RusMind. Se trata de una mezcla de expertos (MoE) derivada de google/gemma-4-26B-A4B-it, con aproximadamente 25.230 millones de parametros totales y unos 4.000 millones activos por paso, disenada especificamente para el idioma ruso y con soporte secundario de ingles. El modelo se distribuye principalmente en formato GGUF para su uso con llama.cpp, LM Studio y Ollama, y es el que responde en el servicio en la nube rusmind.ru.

La version documentada en este repositorio es la 3.2 (publicada el 10 de octubre de 2026), aunque el autor anuncia en la model card la existencia de una version posterior, RusMind 4.7, con pesos completos y GGUF disponibles en un repositorio separado y en la carpeta `v4.7/` de este mismo repositorio. El modelo esta orientado a conocimiento factual sobre Rusia (historia, cultura, legislacion, regiones y pueblos), generacion de texto en ruso de calidad y tareas conversacionales.

Su relevancia actual radica en que cubre un nicho poco atendido por los modelos abiertos occidentales: el ruso nativo con conocimiento profundo del contexto ruso, empaquetado en un tamano (~26B totales, 4B activos) que permite ejecucion local en equipos de consumo con suficiente memoria. La licencia es propietaria (rusmind-license), lo que condiciona su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) derivada de google/gemma-4-26B-A4B-it |
| Parametros totales | 25.233.142.046 (~25,2B) |
| Parametros activos | ~4B por paso |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (unico publicado en v3.2, 15,6 GB) |
| Idiomas soportados | Ruso (ru), ingles (en) |
| Licencia | rusmind-license (propietaria, licencia "other") |
| Formato de pesos | GGUF (llama.cpp); pesos completos solo para la version 4.7 |
| Tamano del repositorio | 179,9 GB |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura de mezcla de expertos (MoE) heredada de google/gemma-4-26B-A4B-it: aproximadamente 25,2 mil millones de parametros totales de los que solo unos 4 mil millones se activan en cada paso de inferencia. Esta configuracion reduce el coste computacional por token frente a un modelo denso del mismo tamano, manteniendo una capacidad de representacion elevada. No se detalla en la informacion disponible el numero de expertos, la estrategia de enrutamiento ni si se emplea atencion lineal o alguna variante de atencion eficiente.

Respecto a los datos de entrenamiento, la model card no especifica el volumen de tokens, la composicion del dataset ni si se aplicaron tecnicas de RLHF, DPO o ajuste supervisado. El autor si declara un enfasis explicito en conocimiento sobre historia y cultura de Rusia, legislacion, regiones y pueblos del pais, asi como en valores familiares tradicionales, lo que sugiere un ajuste fino orientado a ese dominio. La version 4.7 anuncia un "modo de razonamiento" (etiquetas think) y una actualizacion del dataset, pero estos detalles no se trasladan a la version 3.2 documentada aqui.

## Capacidades

- Generacion de texto conversacional multi-turno en ruso e ingles.
- Conocimiento factual profundo sobre historia, cultura, legislacion, regiones y pueblos de Rusia.
- Redaccion creativa, con enfasis declarado en poesia en ruso.
- Respuesta a instrucciones y tareas de conocimiento general.
- Soporte de conversacion interactiva mediante llama.cpp (`-cnv`) y clientes GGUF compatibles.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- La version 4.7 anade modo de razonamiento paso a paso (etiquetas think), no confirmado para la 3.2.
- Soporte de tool calling: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente conversacional en ruso para atencion al cliente: el modelo puede mantener dialogos multi-turno con registro natural en ruso, adecuado para empresas que operan en el mercado rusoparlante y necesitan un asistente autoalojado.
- Consulta de conocimiento sobre Rusia: historia, geografia, legislacion y diversidad regional, util para herramientas educativas, enciclopedicas o de divulgacion dirigidas a ese publico.
- Generacion de contenido editorial en ruso: redaccion de articulos, resumenes y textos creativos, incluida poesia, con calidad nativa superior a la de modelos multilingues genericos.
- Despliegue local en estaciones de trabajo: al distribuirse en GGUF Q4_K_M de 15,6 GB, puede ejecutarse en un PC con 24 GB de memoria (VRAM o RAM) sin conexion a internet, lo que facilita escenarios con requisitos de privacidad.
- Prototipado e investigacion sobre modelos MoE en ruso: util para estudiar el comportamiento de arquitecturas de mezcla de expertos ajustadas a un idioma de bajos recursos relativos.
- Traduccion y adaptacion ru-en en contextos informales: el modelo maneja ambos idiomas y puede emplearse para borradores de traduccion o adaptacion cultural de contenidos.
- Integracion en asistentes de escritorio offline mediante LM Studio u Ollama, para usuarios que necesitan un asistente en ruso sin dependencia de servicios en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks para la version 3.2 en la informacion disponible. La model card unicamente reporta cifras para modelos posteriores del mismo autor: RusMind 4.7 Znanie obtiene 0,372 en MERA v2 (tercer puesto entre modelos rusos), cifra que no debe atribuirse a la version 3.2 aqui documentada.

## Requisitos de hardware

- VRAM/RAM estimada: 15,6 GB para la unica cuantizacion publicada (Q4_K_M); el autor recomienda un PC con 24 GB de memoria, ya sea de GPU o de RAM del sistema.
- GPU recomendadas: no especificadas por el autor. Por tamano, una RTX 3090 o RTX 4090 (24 GB) puede alojar el modelo completo en VRAM; GPUs de 16 GB requeririan descarga parcial a RAM.
- Cabe en GPU de consumo: si, en tarjetas con 24 GB o mas (RTX 3090, 4090, o GPUs profesionales como A5000/A6000). En GPUs de 16 GB funciona con offloading parcial, con penalizacion de velocidad.
- Opciones de despliegue: llama.cpp (CLI), LM Studio, Ollama y cualquier cliente compatible con GGUF. El servicio rusmind.ru ofrece ejecucion en navegador.
- Latencia y throughput: no disponibles en la informacion proporcionada. Al activar solo ~4B parametros por paso, el throughput deberia ser notablemente superior al de un modelo denso de 25B, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| RusMind-Znanie 3.2 | ~25,2B (MoE) | ~4B | no disponible | rusmind-license (propietaria) | GGUF | Enfoque en ruso y conocimiento de Rusia |
| google/gemma-4-26B-A4B-it | ~26B (MoE) | ~4B | no disponible | Gemma (uso permitido con condiciones) | safetensors, GGUF | Modelo base del que deriva; multilingue general |
| RusMind-Sokol 4.7 (mismo autor) | 8,9B | denso | no disponible | rusmind-license | safetensors, GGUF | 0,279 en MERA v2; orientado a razonamiento |
| RusMind-Vspyshka 4.7 (mismo autor) | 7,5B | denso | no disponible | rusmind-license | safetensors, GGUF | 0,191 en MERA v2; orientado a dispositivo |

La comparacion con modelos de otros fabricantes (T-pro, GigaChat, Qwen) solo aparece en la model card para la version 4.7 y en el contexto de MERA v2, por lo que no se dispone de datos verificables para la 3.2.

## Limitaciones y advertencias

- Sesgos conocidos: el ajuste esta orientado explicitamente a "valores familiares tradicionales" y a una vision concreta de la historia y cultura rusas, lo que puede introducir sesgos ideologicos o culturales en las respuestas.
- Riesgo de alucinacion: como todo modelo generativo, puede inventar datos factuales, especialmente en dominios especializados como legislacion o historia regional; no se han publicado evaluaciones de factualidad para la 3.2.
- Limitaciones de idioma: solo ruso e ingles; el rendimiento en castellano u otros idiomas no esta garantizado ni documentado.
- Contexto: la longitud de contexto no se especifica, lo que impide planificar casos de uso con documentos largos.
- Licencia: rusmind-license es propietaria y restringe el uso; el autor exige contacto para licencias de organizacion, por lo que el uso comercial requiere autorizacion expresa.
- Version obsoleta: la 3.2 ha sido superada por la 4.7, con mejoras en razonamiento y un dataset actualizado; para nuevos proyectos conviene evaluar la version mas reciente.
- Distribucion limitada: solo hay una cuantizacion publicada (Q4_K_M) para la 3.2, lo que limita el ajuste fino de calidad frente a memoria disponible.
- Repositorio de gran tamano (179,9 GB) que incluye multiples versiones y variantes, lo que puede complicar la descarga selectiva.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DICPlay/RusMind-Znanie
- Version 4.7: https://huggingface.co/DICPlay/RusMind-Znanie-4.7
- Carpeta v4.7 en este repositorio: https://huggingface.co/DICPlay/RusMind-Znanie/tree/main/v4.7
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Servicio en la nube: https://rusmind.ru
- Leaderboard MERA v2: https://mera.a-ai.ru/ru/text/leaderboard
- RusMind-Sokol 4.7: https://huggingface.co/DICPlay/RusMind-Sokol-4.7
- RusMind-Vspyshka 4.7: https://huggingface.co/DICPlay/RusMind-Vspyshka-4.7
- RusMind-Momentum: https://huggingface.co/DICPlay/RusMind-Momentum
- RusMind-Malysh 4.7: https://huggingface.co/DICPlay/RusMind-Malysh-4.7
- RusMind-Zernyshko 2.0.1: https://huggingface.co/DICPlay/RusMind-Zernyshko-2.0.1
- Contacto del autor (Telegram): https://t.me/DanKirillin
