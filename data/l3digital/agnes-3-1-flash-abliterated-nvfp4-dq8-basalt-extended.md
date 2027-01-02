# L3Digital/Agnes-3.1-Flash-abliterated-NVFP4-DQ8-Basalt-Extended

## Resumen
Agnes 3.1 Flash abliterated NVFP4-DQ8 Basalt-Extended es un empaquetado cuantizado del modelo multimodal Agnes 3.1 Flash (editado mediante *abliteration* para eliminar mecanismos de rechazo) desarrollado originalmente por Agnes AI y editado por genomechan. El paquete, distribuido por L3Digital, está preparado exclusivamente para el motor de inferencia Basalt-Extended, un fork de Basalt, e integra en un único fichero la visión, la torre de expertos cuantizada y una capa de borrador MTP para decodificación especulativa.

Se trata de un modelo *mixture-of-experts* de 48 capas con capacidad de lectura de texto e imagen que piensa por defecto (etiquetas think activas). La cuantización emplea NVFP4 sin calibración para los expertos enrutados (4 bits) y Q8_0 para el resto de proyecciones y la tabla de n-gramas. El paquete ocupa 50 GB en disco y está pensado para ejecutarse en GPUs NVIDIA Blackwell con 96 GB de VRAM, alcanzando contextos configurables de hasta 1.048.576 tokens.

Su relevancia radica en habilitar inferencia local de un modelo multimodal de gran contexto (verificado hasta 245.293 tokens) sin mecanismos de rechazo, algo solo posible con este cuantizado y el fork de Basalt-Extended.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts de 48 capas con encoder de visión y capa MTP de borrador |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens por defecto (configurable hasta 1.048.576); máxima verificada 245.293 |
| Tipos de cuantizacion | NVFP4 (4 bits) para expertos enrutados; Q8_0 para proyecciones y tabla de n-gramas |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | .basalt (fichero único para Basalt-Extended) |

## Arquitectura y entrenamiento
El modelo base es Agnes 3.1 Flash de Agnes AI, una arquitectura MoE de 48 capas junto con un encoder de visión, en la que el modelo "piensa" por defecto antes de responder. La edición abliterated de genomechan elimina los mecanismos de rechazo del modelo original sin entrar en detalles técnicos no publicados. La cuantización de L3Digital convierte los expertos enrutados en BF16 a NVFP4 (sin calibración) y las demás proyecciones y la tabla de n-gramas a 8 bits, generando un único fichero .basalt que incluye el encoder de visión, la capa MTP de borrador y la tabla de n-gramas.

No se dispone de datos sobre el número de tokens de entrenamiento del modelo original, la composición del dataset ni si hubo fases de RLHF o DPO. La innovación técnica del paquete es la decodificación especulativa a través de la capa MTP integrada, que en las pruebas realizadas aceptó 2.620 de 3.870 tokens borradores sin cambiar la salida final con generación greedy.

## Capacidades
- Generación de texto con razonamiento por defecto (etiquetas think activas), con niveles de effort `none`, `low`, `medium` y `xhigh`.
- Comprensión de imágenes y clips (pipeline image-text-to-text con visión dinámica).
- Llamadas a funciones y herramientas (*tool calling*), verificadas incluyendo argumentos de tool y streaming.
- Capacidad de razonamiento multi-paso y uso de agentes; en las pruebas falló al generar dos llamadas a herramientas en una sola respuesta.
- Soporte de prompts muy largos, con verificación de recuperación de códigos plantados en prompts de 32.053, 131.183 y 245.293 tokens.
- Caché de prompts (*prompt cache*) operativa.
- Multilingüe: no disponible.
- Capacidades de visión, audio u otras: solo visión según el pipeline declarado.

## Casos de uso
- Análisis de documentación técnica extensa con imagen y texto: la ventana de 262.144 tokens (hasta 1.048.576) y la visión integrada permiten procesar informes completos con figuras en una sola consulta.
- Automatización de flujos con herramientas (*function calling*): las comprobaciones con herramientas pasaron, por lo que puede integrarse como agente que invoca APIs con argumentos validados.
- Razonamiento de tipo "prueba de concepto" sobre repositorios: con recuperación de códigos en prompts de 245.293 tokens, es adecuado para analizar grandes volúmenes de código.
- Generación de contenido sin rechazos en entornos de investigación: la edición abliterated reduce los bloqueos en dominios sensibles, útil en corpus de seguridad y red-teaming.
- Traducción y resumen multimodal en local: al no depender de API y caber en una GPU Blackwell de 96 GB, permite despliegues on-premise con datos confidenciales.
- Evaluación comparativa de modelos sin censura: el propio autor incluye este paquete en un dataset de comparación de modelos abliterated, por lo que sirve como referencia reproducible.
- Prototipado de agentes con contexto largo y thinking configurable: permite alternar entre modos de razonamiento para controlar latencia (aunque la velocidad no se ha medido).

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. Las pruebas del autor son comprobaciones de funcionamiento preliminares:

| Comprobacion | Resultado |
|---|---|
| Carga | 12 s hasta la primera respuesta |
| Borrador MTP frente a generación sin borrador (10 prompts, greedy) | 3.779 tokens idénticos; 2.620 de 3.870 tokens borradores aceptados |
| Comprobaciones de función (imagen, clips, herramientas, niveles de thinking, caché) | 8 de 10 aprobadas |
| Casos límite y prompts largos (streaming, argumentos de tool, códigos en 32.053, 131.183 y 245.293 tokens) | 11 de 11 aprobadas |
| Rechazos | no medido |
| Velocidad para un usuario | no medida |

Fallos detectados: la petición de dos llamadas a herramientas en una sola respuesta devolvió solo una; una respuesta a un prompt de 29.084 tokens servida mayoritariamente desde caché divergió de la respuesta sin caché tras 51 (el texto se corta en la información disponible).

## Requisitos de hardware
- VRAM medida: 24.942 MiB al cargar y 31.322 MiB tras las comprobaciones de función en una RTX PRO 6000 Blackwell (96 GB), con 16,4 GiB adicionales en RAM.
- GPU probada: NVIDIA RTX PRO 6000 Blackwell de 96 GB con 125 GiB de RAM. Requiere arquitectura Blackwell (NVFP4).
- GPU recomendadas: no disponibles más allá de la probada; no cabe en GPUs de consumo con NVFP4 completo.
- Opciones de despliegue: exclusivamente Basalt-Extended en commit `ddb3ec0495ea871c41bf69f71511ae10235bd4e3`; no carga en el Basalt upstream ni en vLLM, llama.cpp, Ollama o TGI según la información disponible.
- Toolchain: CUDA 13, CMake 3.30+, GCC 13+ en Linux.
- Disco: 50,0 GB; la tabla de n-gramas se lee durante la ejecución, por lo que se recomienda NVMe rápido.
- Configuración observada: `--max-context 262144 --kv fp16 --vision dynamic --max-running 1`; una petición por vez.
- Latencia y throughput para un usuario: no medidos.

## Comparativa con modelos similares

| Modelo | Contexto | Cuantización / formato | Licencia | Comentario |
|---|---|---|---|---|
| Este paquete (Agnes 3.1 Flash abliterated NVFP4-DQ8) | 262.144 (config. hasta 1.048.576) | NVFP4 + Q8_0, .basalt | apache-2.0 | Solo Basalt-Extended, Blackwell |
| genomechan/Agnes-3.1-Flash-abliterated | no disponible | BF16 sin cuantizar | apache-2.0 | Edición original sin cuantizar |
| L3Digital/Agnes-3.1-Flash-NVFP4-DQ8-Basalt-Extended | no disponible | NVFP4 + Q8_0 | apache-2.0 | Versión sin edición (stock) |
| L3Digital/Agnes-3.1-Pro-NVFP4-DQ8-MTP-Basalt-Extended | no disponible | NVFP4 + Q8_0 | apache-2.0 | Variante mayor (Pro) |

Los parámetros totales y activos de estos modelos no están disponibles en la información proporcionada.

## Limitaciones y advertencias
- Solo funciona en el fork Basalt-Extended en el commit indicado; el motor upstream Basalt no lo carga.
- Requiere GPU NVIDIA Blackwell y CUDA 13; sin soporte en GPUs inferiores.
- Al ser una edición abliterated, los sesgos y la fiabilidad en dominios sensibles no están evaluados; los rechazos no se han medido.
- Riesgo de alucinación no evaluado; los benchmarks estándar (GPQA Diamond, GSM8K, HumanEval, tool calling, refusals, velocidad) no habían terminado.
- Contexto por defecto de Basalt: 8.192 tokens; hay que fijar `--max-context` manualmente.
- Una petición simultánea (`--max-running 1`), apropiado solo para uso de un único usuario.
- 50 GB de disco y lectura continua de la tabla de n-gramas; impacto en rendimiento con almacenamiento lento.
- El chat template añade turnos propios antes del mensaje del sistema, incluida la identidad del fabricante.
- Thinking activado por defecto en `xhigh`; la latencia puede aumentar si no se reduce el esfuerzo.
- Licencia Apache 2.0, compatible con uso comercial, pero debe respetarse la atribución del modelo base.

## Enlaces
- Paquete en Hugging Face: https://huggingface.co/L3Digital/Agnes-3.1-Flash-abliterated-NVFP4-DQ8-Basalt-Extended
- Modelo base abliterated: https://huggingface.co/genomechan/Agnes-3.1-Flash-abliterated
- Modelo original Agnes 3.1 Flash: https://huggingface.co/Agnes-AI/Agnes-3.1-Flash
- Motor Basalt-Extended (fork): https://github.com/L3DigitalNet/basalt-extended
- Motor Basalt upstream: https://github.com/jesdga95/basalt
- Versión sin edición del paquete: https://huggingface.co/L3Digital/Agnes-3.1-Flash-NVFP4-DQ8-Basalt-Extended
- Versión Pro del paquete: https://huggingface.co/L3Digital/Agnes-3.1-Pro-NVFP4-DQ8-MTP-Basalt-Extended
- Dataset de comparación de modelos sin censura: https://huggingface.co/datasets/L3Digital/uncensored-local-model-tests
- Tests de este fichero: https://huggingface.co/L3Digital/Agnes-3.1-Flash-abliterated-NVFP4-DQ8-Basalt-Extended/blob/main/TESTS.md
- Notas de creación del paquete: https://gist.github.com/chrisdpurcell/eeab09df2f4056df3311d5409f027043
