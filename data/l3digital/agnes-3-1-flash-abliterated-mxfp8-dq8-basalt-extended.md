# L3Digital/Agnes-3.1-Flash-abliterated-MXFP8-DQ8-Basalt-Extended

## Resumen

Agnes-3.1-Flash-abliterated-MXFP8-DQ8-Basalt-Extended es un empaquetado cuantizado en un único archivo del modelo Agnes 3.1 Flash en su variante abliterated (sin censura), publicado por L3Digital. El modelo original lo desarrolla Agnes AI y la edición abliterated corresponde a genomechan. Se trata de un modelo de mezcla de expertos (MoE) de 48 capas con capacidad de entrada de texto e imágenes y modo de razonamiento activado por defecto.

El paquete redondea los expertos enrutados de BF16 a 8 bits (MXFP8, sin calibración) y el resto de proyecciones y la tabla de n-gramas a 8 bits (Q8_0). Incluye el codificador de visión y la capa de borrador (draft layer) del propio modelo para decodificación especulativa dentro del motor. Ocupa 68,1 GB en disco y solo carga en el fork Basalt-Extended de L3Digital, no en el Basalt original.

Su relevancia radica en permitir ejecutar un MoE multimodal de gran contexto (hasta 262.144 tokens configurados en el comando de referencia, con ajustes que permiten hasta 1.048.576) en una sola GPU Blackwell de 96 GB, con los expertos distribuidos parcialmente en RAM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), 48 capas, modelo multimodal (texto e imágenes), con capa MTP de borrador |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | 262.144 tokens configurados en el comando de referencia; los ajustes del paquete permiten 1.048.576; la prueba más larga verificada alcanzó 245.293 tokens |
| Tipos de cuantizacion | MXFP8 (expertos enrutados, sin calibración) y Q8_0 (proyecciones restantes y tabla de n-gramas) |
| Idiomas soportados | No disponible |
| Licencia | apache-2.0 |
| Formato de pesos | Formato propietario .basalt (un único archivo para el motor Basalt-Extended) |

## Arquitectura y entrenamiento

El modelo base es un MoE de 48 capas que procesa texto e imágenes y activa razonamiento de forma predeterminada. La versión abliterated elimina mecanismos de rechazo mediante la edición de pesos, y esta versión MXFP8-DQ8 aplica cuantización post-entrenamiento: redondeo a 8 bits de los expertos enrutados en formato MXFP8 sin calibración, y a Q8_0 para el resto de proyecciones y la tabla de n-gramas. El archivo integra además el codificador de visión y la capa de borrador MTP (multi-token prediction) del propio modelo, lo que permite decodificación especulativa dentro del motor.

Los datos de entrenamiento (número de tokens, composición del conjunto, uso de RLHF o DPO) no están disponibles en la información proporcionada. El ajuste de razonamiento sigue niveles configurables: `none`, `low`, `medium` y `xhigh`, con `xhigh` como valor predeterminado y la opción de desactivar el modo pensamiento mediante `chat_template_kwargs`. La muestra de referencia usa temperature 1.0, top_p 0.95 y top_k 20. La capa de borrador MTP, en pruebas con 10 prompts y decodificación voraz, produjo 4.004 tokens idénticos con y sin borrador y aceptó 2.776 de 4.035 tokens borradorados.

## Capacidades

- Generación de texto y razonamiento multimodal (entrada de texto e imágenes).
- Modo de razonamiento configurable en cuatro niveles (`none`, `low`, `medium`, `xhigh`) y posibilidad de desactivarlo.
- Soporte de herramientas (tool calling) y comprobaciones de funciones, según las pruebas del autor.
- Procesamiento de imágenes y clips de vídeo (el entrenamiento lo denomina image-text-to-text y las pruebas incluyen "pictures, clips, tools").
- Contexto muy largo: configuración de hasta 262.144 tokens en el comando y ajustes que permiten hasta 1.048.576; prueba verificada de 245.293 tokens.
- Decodificación especulativa integrada mediante la capa MTP del propio modelo.
- Caché de prompts verificada en las pruebas de funciones.
- Variante abliterated orientada a reducir rechazos (sin censura).

## Casos de uso

- Atención al cliente automatizada: con contexto de 262.144 tokens se pueden mantener conversaciones multi-turno muy largas o incluir documentación completa como contexto en una sola llamada, evitando truncamientos.
- Análisis de imágenes y vídeo en pipelines de moderación o inspección: el codificador de visión integrado procesa "pictures, clips" y permite clasificar o describir contenido sin un pipeline multimodal externo.
- Agentes con uso de herramientas: el soporte de tool calling y de razonamiento multi-paso con niveles de esfuerzo permite encadenar consultas a APIs y bases de datos en tareas de automatización.
- Ingeniería con contexto de repositorio completo: con ventanas superiores a 200.000 tokens verificadas se pueden analizar repositorios grandes o logs de producción extensos.
- Investigación de modelos sin censura: útil para evaluar sesgos, seguridad y comportamiento de modelos abliterated, como indica el autor en su tabla comparativa de modelos no censurados.
- Procesamiento de documentos técnicos extensos: manuales, informes o normativas de cientos de miles de tokens que requieren razonamiento razonado y vision para figuras.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks completos en la información disponible. El autor indica que sus pruebas estándar (GPQA Diamond, GSM8K, HumanEval, tool calling, rechazos y velocidad) no habían finalizado cuando se escribió la página.

Solo constan las siguientes verificaciones de configuración, realizadas el 2027-01-01 sobre una RTX PRO 6000 Blackwell de 96 GB:

| Verificacion | Resultado |
|---|---|
| Carga | 15 s |
| Borrador MTP (10 prompts, voraz) | 4.004 tokens idénticos con y sin borrador; 2.776 de 4.035 aceptados |
| Comprobaciones de función (imágenes, clips, herramientas, niveles de pensamiento, caché) | 9 de 10 superadas |
| Velocidad con un usuario | No medida todavía |

## Requisitos de hardware

- VRAM medida: 42.382 MiB tras la carga y 48.762 MiB tras las comprobaciones de función y casos límite; el contador del motor registró un pico de 53.761 MiB con prompts de hasta 245.293 tokens.
- RAM: 125 GiB en el sistema probado, con 23,2 GiB de expertos también retenidos en RAM.
- GPU recomendada: NVIDIA Blackwell; la prueba se hizo con una RTX PRO 6000 Blackwell de 96 GB. El paquete está pensado para tarjetas que puedan mantener todos los expertos.
- Opciones de despliegue: solo el fork Basalt-Extended (commit `ddb3ec0495ea871c41bf69f71511ae10235bd4e3`), compilado con CUDA 13, CMake 3.30 o superior y GCC 13 o superior en Linux. No carga en el Basalt original. Tampoco hay indicación de soporte en vLLM, llama.cpp, Ollama o TGI.
- Disco: 68,1 GB en un solo archivo; se recomienda NVMe SSD rápido porque la tabla de n-gramas se lee en tiempo de ejecución.
- Latencia y throughput: no disponibles (la velocidad de un usuario no se ha medido).
- Configuración de servicio: `--max-context 262144`, `--kv fp16`, `--vision dynamic`, `--max-running 1` (una petición a la vez).

## Comparativa con modelos similares

| Modelo | Cuantización | Tamaño | Contexto | Rendimiento | Licencia |
|---|---|---|---|---|---|
| Agnes-3.1-Flash-abliterated-MXFP8-DQ8 (este) | MXFP8 + Q8_0 | 68,1 GB | 262.144 tokens configurados (hasta 1.048.576) | Sin benchmarks completos; pruebas de función 9/10 | apache-2.0 |
| Agnes-3.1-Flash-abliterated-NVFP4-DQ8 | NVFP4 | 50,0 GB | No disponible | No disponible | apache-2.0 |
| Agnes-3.1-Flash-MXFP8-DQ8 (sin editar) | MXFP8 + Q8_0 | No disponible | No disponible | No disponible | apache-2.0 |
| Agnes-3.1-Flash-NVFP4-DQ8 (sin editar) | NVFP4 | No disponible | No disponible | No disponible | apache-2.0 |
| Agnes-3.1-Pro-NVFP4-DQ8-MTP | NVFP4 | No disponible | No disponible | No disponible | apache-2.0 |

Todas las variantes comparten el motor Basalt-Extended. El autor no ha medido si el formato de 8 bits mejora las respuestas frente al de 4 bits, ni ha comparado su paquete con la edición original de genomechan en coincidencia de siguiente token.

## Limitaciones y advertencias

- Sin benchmarks públicos: las pruebas estándar (GPQA, GSM8K, HumanEval, herramientas, rechazos y velocidad) no habían concluido, por lo que no hay métricas de calidad publicadas.
- Cuantización sin calibración: el redondeo MXFP8 no usa calibración y el autor no ha verificado si mejora o empeora la calidad frente a la versión de 4 bits ni frente al modelo sin cuantizar.
- Edición abliterated: el modelo está modificado para reducir rechazos; puede presentar comportamientos no alineados y no es adecuado para producción sin filtros y evaluación de seguridad.
- Compatibilidad restringida: solo funciona en el fork Basalt-Extended (commit específico) y una GPU Blackwell; no es portable a motores estándar como vLLM, llama.cpp u Ollama.
- Formato de chat propio: el modelo añade turnos propios antes del mensaje de sistema, incluida una indicación de identidad de su creador, lo que puede requerir adaptación en integraciones.
- Latencia y throughput desconocidos: no se ha medido la velocidad con un usuario.
- Restricciones de licencia: la licencia apache-2.0 permite uso comercial, pero la procedencia (edición abliterated de un modelo de terceros) debe revisarse con el modelo base y su autor original.
- Idiomas: no se han especificado idiomas soportados.
- Requisitos de almacenamiento: el archivo único de 68,1 GB y la necesidad de NVMe rápido hacen que el despliegue en contendedores o entornos compartidos sea pesado.

## Enlaces

- Hugging Face: https://huggingface.co/L3Digital/Agnes-3.1-Flash-abliterated-MXFP8-DQ8-Basalt-Extended
- Modelo base (abliterated): https://huggingface.co/genomechan/Agnes-3.1-Flash-abliterated
- Modelo original Agnes 3.1 Flash: https://huggingface.co/Agnes-AI/Agnes-3.1-Flash
- Motor Basalt-Extended (fork): https://github.com/L3DigitalNet/basalt-extended
- Basalt original: https://github.com/jesdga95/basalt
- Pruebas del paquete (TESTS.md): https://huggingface.co/L3Digital/Agnes-3.1-Flash-abliterated-MXFP8-DQ8-Basalt-Extended/blob/main/TESTS.md
- Versión NVFP4 (4 bits) de esta edición: https://huggingface.co/L3Digital/Agnes-3.1-Flash-abliterated-NVFP4-DQ8-Basalt-Extended
- Agnes-3.1-Flash sin editar en MXFP8: https://huggingface.co/L3Digital/Agnes-3.1-Flash-MXFP8-DQ8-Basalt-Extended
- Agnes-3.1-Flash sin editar en NVFP4: https://huggingface.co/L3Digital/Agnes-3.1-Flash-NVFP4-DQ8-Basalt-Extended
- Agnes 3.1 Pro (versión mayor): https://huggingface.co/L3Digital/Agnes-3.1-Pro-NVFP4-DQ8-MTP-Basalt-Extended
- Agnes 3.1 Pro DERISKED: https://huggingface.co/L3Digital/Agnes-3.1-Pro-DERISKED-NVFP4-DQ8-MTP-Basalt-Extended
- Tabla comparativa de modelos no censurados: https://huggingface.co/datasets/L3Digital/uncensored-local-model-tests
- Nota técnica sobre la fabricación de los paquetes: https://gist.github.com/chrisdpurcell/eeab09df2f4056df3311d5409f027043
