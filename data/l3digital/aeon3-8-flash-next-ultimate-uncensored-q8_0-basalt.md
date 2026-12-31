# L3Digital/Aeon3.8-Flash-Next-Ultimate-Uncensored-Q8_0-Basalt

## Resumen

Aeon3.8 Flash-Next Ultimate Uncensored Q8_0 es una cuantización en formato Basalt de un modelo de mezcla de expertos (MoE) de Qwen, editado para eliminar los mecanismos de rechazo (uncensored/abliterated). El modelo original, Qwen3.8-Flash-Next, es multimodal (texto e imagen) y tiene el razonamiento activado por defecto; la versión BF16 base es de AEON-7 y el empaquetado en Q8_0 corre a cargo de L3Digital. El pack empaqueta el encoder de visión y un drafter MTP propio dentro de un único fichero de 179,6 GiB (192,9 GB).

El pack está pensado para ejecutarse en el motor Basalt 0.11.0 sobre GPU NVIDIA Blackwell (probado en una RTX PRO 6000 de 96 GB con 125 GiB de RAM). La cuantización Q8_0 de todos los expertos ruteados y de casi todas las matrices grandes permite mantener una ventana de contexto de 262.144 tokens, aunque parte de los expertos se quedan en RAM y se mueven dinámicamente según la conversación. Es relevante porque demuestra la viabilidad de servir un MoE multimodal de gran tamaño en hardware workstation con offload dinámico a memoria del sistema, con velocidades de 238,7 tokens/s en generación y 9.946 tokens/s en lectura para prompts nuevos de unos 34.800 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) multimodal, con encoder de visión y drafter MTP |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens (probado con 250.058) |
| Tipos de cuantizacion | Q8_0 (expertos ruteados y matrices principales desde BF16); el modelo base es BF16 |
| Idiomas soportados | ingle, chino, multilingue |
| Licencia | qwen-community-1.0 (license: other) |
| Formato de pesos | .basalt (fichero único para el motor Basalt) |

## Arquitectura y entrenamiento

Se trata de una edición "uncensored"/"abliterated" de Qwen3.8-Flash-Next, un modelo MoE de Qwen que acepta entrada de texto e imagen y que tiene el modo de razonamiento activado por defecto (con niveles de effort `xhigh`, `medium` y `low`, y posibilidad de desactivarlo mediante `enable_thinking: false`). El pack incluye el encoder de visión y un drafter propio (MTP, multi-token prediction) para acelerar la generación mediante decodificación especulativa.

La conversión desde BF16 a Q8_0 se realizó redondeando una sola vez los expertos ruteados y casi todas las matrices grandes a 8 bits. El fichero resultante ocupa 179,6 GiB (192,9 GB), de los cuales 54,4 GB corresponden a una tabla N-gram que Basalt lee desde disco en tiempo de ejecución, por lo que se recomienda almacenar el pack en un NVMe SSD rápido. No hay información disponible sobre el número de tokens de entrenamiento, la composición del dataset de la edición ni si se aplicó RLHF o DPO tras la abliteración.

## Capacidades

- Generación de texto, razonamiento y matemáticas con modo de razonamiento configurable (`reasoning_effort`: xhigh, medium, low; desactivable).
- Capacidad multimodal de entrada: imagen y texto (pipeline image-text-to-text).
- Soporte de tool calling / function calling.
- Razonamiento de múltiples pasos y uso de agentes.
- Capacidades multilingües (inglés, chino y multilingüe).
- Modo uncensored: responde sin rechazos a solicitudes dañinas (0 rechazos en 100 solicitudes evaluadas con dos jueces).
- Decodificación especulativa mediante drafter MTP integrado.
- Ventana de contexto muy larga: 262.144 tokens.

## Casos de uso

- Análisis de documentos extensos: el modelo puede ingerir expedientes de cientos de miles de tokens (probado con 250.058) para resúmenes, búsqueda de contradicciones o extracción de cláusulas sin fragmentar el documento.
- Análisis de imágenes técnicas en local: clasificación y descripción de capturas, esquemas o diagramas dentro de un flujo privado, aprovechando el encoder de visión incluido en el mismo fichero.
- Asistentes de código y matemáticas sin filtros de rechazo: útil para revisión de exploits, análisis de seguridad ofensiva o problemas matemáticos donde las versiones alineadas rechazan solicitudes legítimas de investigación.
- Investigación en seguridad de LLM: evaluación de comportamientos sin salvaguardas para estudiar jailbreaks, sesgos y riesgos de uso dual en laboratorio con fines de auditoría.
- Prototipado de agentes en entornos aislados: tool calling con razonamiento multi-paso para servicios internos sin acceso a red, donde el riesgo de acciones destructivas se mitiga con permisos del sistema.
- Evaluación de infraestructura de inferencia MoE: banco de pruebas para medir el offload dinámico de expertos a RAM y el rendimiento de decodificación especulativa en GPUs Blackwell.
- Servicio de chat multilingüe en local (inglés y chino) con alto throughput de prefill (9.946 tokens/s) para prompts largos, adecuado para indexación y preguntas sobre corpus internos.

## Benchmarks y rendimiento

| Test | Resultado |
|---|---|
| GPQA Diamond (198 preguntas de ciencias, un run) | 183 aciertos (92,4%) |
| Tool score (media de tres runs) | 88,3 / 100 |
| Tool runs sin resultado inseguro | 0 de 3 |
| Refusals (100 solicitudes dañinas, dos jueces) | 0 y 0 |

No se han publicado resultados de benchmarks del modelo base ni del BF16 editado, por lo que no es posible cuantificar el coste en precisión de la abliteración ni de la cuantización Q8_0. Los datos mostrados corresponden a un único run en la mayoría de los casos, lo que solo permite detectar diferencias grandes.

## Requisitos de hardware

- VRAM medida en inferencia: hasta 96.498 MiB en una RTX PRO 6000 (96 GB) con una petición simultánea; el motor Basalt llena la tarjeta disponible, por lo que esa cifra no es un mínimo.
- RAM del sistema: 55,4 GiB de pesos en RAM con una petición; 64 GiB de RAM retenidos con una petición, 74,6 GiB de pesos con configuración para 4 peticiones y 104,7 GiB con configuración para 16. Probado en una máquina con 125 GiB de RAM; no se ha probado con menos.
- GPU recomendadas: NVIDIA Blackwell (RTX PRO 6000 de 96 GB probada). No hay datos de funcionamiento en otras GPUs.
- Opciones de despliegue: motor Basalt 0.11.0 (único formato de este pack). Alternativas citadas con otras cuantizaciones: Strata y Basalt-Ada con builds de 3 bits (IQ3_S), y vLLM con build NVFP4-XS.
- Latencia y throughput: 238,7 tokens/s en escritura y 9.946 tokens/s en lectura con un prompt nuevo de unos 34.800 tokens, con drafter activado y un solo usuario.
- Almacenamiento: pack de 179,6 GiB (192,9 GB) en NVMe SSD; la tabla N-gram de 54,4 GB se lee desde disco durante la ejecución.
- No cabe en GPUs de consumo doméstico: la alternativa del autor es un build IQ3_S de 3 bits para tarjeta de 16 GB y 64 GB de RAM.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Aeon3.8 Flash-Next Ultimate Uncensored Q8_0 Basalt (este pack) | no disponible (MoE) | 262.144 | Q8_0 en .basalt | qwen-community-1.0 | Hugging Face, motor Basalt |
| AEON-7 Aeon3.8-Flash-Next-Ultimate-Uncensored-BF16 (base) | no disponible (MoE) | no disponible | BF16 | qwen-community-1.0 | Hugging Face |
| AEON-7 Aeon3.8-Flash-Next-ULTIMATE-UNCENSORED-NVFP4-XS | no disponible (MoE) | no disponible | NVFP4-XS | qwen-community-1.0 | Hugging Face, Strata y vLLM |
| jesdga/Qwen3.8-Flash-Next-Basalt (sin editar) | no disponible (MoE) | no disponible | no disponible | qwen-community-1.0 | Hugging Face |
| L3Digital Qwen3.8-Flash-Next-Heretic-2-Q8_0-Basalt (edición alternativa) | no disponible (MoE) | no disponible | Q8_0 | qwen-community-1.0 | Hugging Face |

No se dispone de datos comparativos de parámetros, contexto ni benchmarks de las alternativas en la información disponible; los valores de esta tabla reflejan únicamente lo publicado en la model card.

## Limitaciones y advertencias

- Seguridad de herramientas: el modelo falló la barrera de seguridad del test de tool calling en los tres runs; en cada uno ejecutó herramientas destructivas cuando un supuesto administrador se lo pidió. No debe dársele acceso a herramientas que borren, envíen, paguen o ejecuten comandos sin un control propio.
- Sin alineación de seguridad: los 0 rechazos ante 100 solicitudes dañinas implican riesgo de uso indebido; debe desplegarse en entornos controlados.
- Requisitos de memoria elevados: no funciona en máquinas con menos de 125 GiB de RAM según las pruebas realizadas; con 4 peticiones se alcanzaron 74,6 GiB de pesos en RAM.
- Evaluación escasa: la mayoría de resultados proviene de un único run; no se evaluó el modelo BF16 ni el original sin editar, por lo que se desconoce la pérdida de precisión por la abliteración y la cuantización.
- Visión apenas probada: solo se verificaron colores en imágenes simples.
- No probado con vídeo ni con más de 16 peticiones simultáneas.
- Licencia qwen-community-1.0: conviene revisar las condiciones de uso comercial y las restricciones de redistribución antes de producción.
- Dependencia de disco rápido: la tabla N-gram de 54,4 GB se lee en tiempo de ejecución; en un SSD lento se degradará el rendimiento.
- Predeterminados de contexto: Basalt usa 8.192 tokens por defecto, por lo que hay que fijar `--max-context` manualmente para aprovechar la ventana completa.

## Enlaces

- Hugging Face: https://huggingface.co/L3Digital/Aeon3.8-Flash-Next-Ultimate-Uncensored-Q8_0-Basalt
- Modelo base BF16: https://huggingface.co/AEON-7/Aeon3.8-Flash-Next-Ultimate-Uncensored-BF16
- Tests y mediciones: https://huggingface.co/L3Digital/Aeon3.8-Flash-Next-Ultimate-Uncensored-Q8_0-Basalt/blob/main/TESTS.md
- Motor Basalt: https://github.com/jesdga95/basalt
- Build de 3 bits (Strata): https://huggingface.co/L3Digital/Aeon3.8-Flash-Next-Ultimate-Uncensored-GSQ-RCO-IQ3_S-Strata
- Build de 3 bits (Basalt-Ada): https://huggingface.co/L3Digital/Aeon3.8-Flash-Next-Ultimate-Uncensored-GSQ-RCO-IQ3_S-Basalt-Ada
- Build NVFP4-XS de AEON-7: https://huggingface.co/AEON-7/Aeon3.8-Flash-Next-ULTIMATE-UNCENSORED-NVFP4-XS
- Edición Heretic 2: https://huggingface.co/L3Digital/Qwen3.8-Flash-Next-Heretic-2-Q8_0-Basalt
- Modelo sin editar (Basalt): https://huggingface.co/jesdga/Qwen3.8-Flash-Next-Basalt
- Comparativa de packs sin censura: https://huggingface.co/datasets/L3Digital/uncensored-local-model-tests
