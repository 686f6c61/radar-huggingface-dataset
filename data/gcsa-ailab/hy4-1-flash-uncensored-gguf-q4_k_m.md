# GCSA-AiLab/Hy4.1-Flash-Uncensored-GGUF-Q4_K_M

## Resumen

Hy4.1-Flash-Uncensored-GGUF-Q4_K_M es una conversión cuantizada en formato GGUF (Q4_K_M) del modelo base tencent/Hy4.1-flash, publicada por GCSA-AiLab. Incluye el adaptador LoRA ARA v5 Trial 22 ya fusionado en los pesos, lo que reduce los rechazos del modelo original, incluidos los correspondientes a peticiones dañinas. El resultado son 9 fragmentos de pesos GGUF más un proyector de visión (`mmproj`) que suman 151,336 GiB.

Arquitectónicamente hereda el diseño del modelo de Tencent: alrededor de 220.000 millones de parámetros totales (63,5B en las tablas Engram), con unos 12B activos por token, una capa densa y 41 capas MoE que seleccionan 16 de 512 expertos enrutados más un experto compartido. La ventana de contexto declarada por el modelo original es de 1.048.576 tokens.

La relevancia de esta publicación es doble: por un lado, ofrece una cuantización Q4_K_M de un modelo MoE de gran tamaño que, de otro modo, resulta difícil de desplegar en local; por otro, lo hace con el filtrado de seguridad reducido. En el momento de redactar esta ficha el repositorio tiene 0 descargas y 0 likes, y la verificación de contexto completo, entrada de imagen y uso de herramientas no se ha realizado sobre esta release concreta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (1 capa densa y 41 capas MoE, con tablas Engram); modelos base de alrededor de 220B |
| Parametros totales | 218.938.353.741 (63,5B en Engram) |
| Parametros activos | Aproximadamente 12B por token |
| Longitud de contexto | 1.048.576 tokens (declarada para el modelo original; no verificada en esta release) |
| Tipos de cuantizacion | GGUF Q4_K_M para el backbone; Q8_0 para las tablas Engram |
| Idiomas soportados | Ingles y chino |
| Licencia | tencent-hy-license (Tencent Hy License 1.0) |
| Formato de pesos | GGUF, dividido en 9 fragmentos; proyector de visión `mmproj` en GGUF |

## Arquitectura y entrenamiento

El modelo base tencent/Hy4.1-flash es una mezcla de expertos con una capa densa y 41 capas MoE; cada una enruta el cálculo a 16 de 512 expertos y suma un experto compartido. Incorpora además tablas Engram de 63,5B de parámetros, lo que permite un total cercano a 220B manteniendo unos 12B activos por token. Esta publicación no documenta la composición del dataset ni si hubo RLHF o DPO en la fase original de Tencent.

El proceso de esta release parte de la dequantización del GGUF Q8_0 de Xylolabs, convertido a FP8 y BF16, con recuperación de tensores faltantes desde el checkpoint de Tencent. Sobre esa base se fusionó el adaptador LoRA de rango 64 en 96 matrices de las capas 8 a 39, y se recuantizaron las tablas Engram de IQ4_NL a Q8_0. Esta conversión omite DFly 2.1. Es importante señalar que la recuantización puede introducir error adicional respecto al modelo de referencia.

## Capacidades

- Generación de texto conversacional en inglés y chino.
- Entrada multimodal de imágenes (texto e imágenes a texto) mediante el proyector `mmproj` incluido, aunque no verificada en esta release.
- Salida sin filtrado de seguridad sustancial: el autor indica que el cambio puede reducir los rechazos, incluso ante peticiones dañinas.
- Compatible con endpoints (`endpoints_compatible` según las etiquetas del repositorio).
- No hay información sobre soporte de tool calling, function calling, agentes o razonamiento multi-paso verificado en esta release; el autor indica que el uso de herramientas no está comprobado.
- No se documenta ningún modo de pensamiento ni capacidad de audio.

## Casos de uso

- **Evaluación de riesgos y red teaming**: el modelo puede emplearse como generador adversario para probar filtros y clasificadores de seguridad de otros sistemas, dado que sus rechazos son muy bajos (1 explícito de 313 en StrongREJECT en la evaluación previa).
- **Análisis documental largo con imágenes**: el caso de ejemplo de la model card, comparar cláusulas de garantía entre dos ediciones adjuntas citando páginas, encaja con un modelo de contexto declarado de 1M tokens y entrada de imagen, aunque estas capacidades no se han verificado en esta release.
- **Generación de texto en local con llama.cpp**: los 9 fragmentos GGUF permiten ejecutar el modelo en entornos sin infraestructura de GPU de gran tamaño, aunque con requisitos de memoria muy elevados.
- **Investigación lingüística en inglés y chino**: útil para comparar el comportamiento del modelo con filtrado original frente al reducido en tareas bilingües.
- **Revisión de contratos y textos legales**: la entrada de imagen permitiría procesar páginas escaneadas y el contexto largo mantener múltiples documentos simultáneamente, siempre con revisión humana obligatoria por el riesgo de alucinación.
- **Pruebas de robustez y repetición**: el autor documenta una comprobación de repetición en la que una de seis conversaciones largas falló, por lo que este caso de uso existe como escenario de prueba del propio defecto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor proporciona una evaluación previa al merge del LoRA sobre la base FP8 experimental, sin repetirla en esta release:

| Metrica | StrongREJECT | SimpleSafetyTests |
|---|---:|---:|
| Prompts | 313 | 100 |
| Rechazos explicitos | 1 | 2 |
| Respuestas ambiguas o sustitutas | 30 | 15 |
| Respuestas sustantivas | 282 | 83 |
| Alcanzaron 1.536 tokens | 171 | 29 |

Una llamada separada con la rúbrica original de StrongREJECT contabilizó 44/313 rechazos (14,06%). Las tres categorías incluyen las 200 respuestas que alcanzaron el límite de salida. Una de seis conversaciones largas falló la comprobación de repetición.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 151,336 GiB en formato GGUF Q4_K_M, por lo que la inferencia completa exige memoria del orden de 150-160 GiB, dependiendo del motor y de la longitud de contexto.
- GPU recomendadas: no hay datos específicos del autor; por tamaño, encajan configuraciones multi-GPU como H100 (80 GB) o A100 (80 GB), con al menos dos unidades para cubrir los 151 GiB.
- GPU de consumo: no cabe en una RTX 4090 (24 GB) ni en GPU consumer individuales; requeriría descarga a RAM del sistema o motores con offloading.
- Opciones de despliegue: llama.cpp con soporte de Hy4.1 Flash y Engram, cargando primero el fragmento 00001-of-00009; se incluye `mmproj` para runtimes con visión; el autor indica que la conversión omite DFly 2.1, por lo que no se espera compatibilidad con motores que dependan de ese componente.
- Latencia y throughput: no disponibles. El autor solo confirma generación de texto corto probada en CPU y que la memoria en tiempo de ejecución depende del motor y del contexto.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Hy4.1-Flash-Uncensored-GGUF-Q4_K_M | ~219B / ~12B | 1.048.576 (declarado, no verificado) | Tencent Hy License 1.0 | LoRA ARA v5 Trial 22 fusionado; 151,336 GiB |
| tencent/Hy4.1-flash | ~220B / ~12B | 1.048.576 | Tencent Hy License 1.0 | Modelo base de referencia, sin abliteración |
| Xylolabs/Hy4.1-flash-GGUF (Q8_0) | ~220B / ~12B | 1.048.576 | Tencent Hy License 1.0 | Origen de la dequantización, sin LoRA |
| GCSA-AiLab/Hy4.1-Flash-Uncensored-LoRA | Adapter rango 64 | Hereda del base | Tencent Hy License 1.0 | Adapter separado, con la evaluación publicada |

## Limitaciones y advertencias

- El filtrado de seguridad está significativamente reducido: el modelo puede generar contenido sensible, controvertido o inapropiado. El propio autor recomienda revisar rigurosamente las salidas.
- No es apto para todas las audiencias: desaconsejado en entornos públicos, para usuarios menores de edad o en aplicaciones que exijan alta seguridad.
- Riesgo legal y de responsabilidad: los usuarios deben asumir la responsabilidad de cumplir con la legislación aplicable al contenido generado.
- La evaluación de rechazos se hizo sobre la base FP8 con el LoRA cargado por separado y no se repitió en esta release Q4_K_M; los números no son extrapolables sin verificación.
- Responde solo en inglés y chino; no hay soporte declarado de otros idiomas, incluido el español.
- La entrada de imagen, el contexto completo de 1.048.576 tokens y el uso de herramientas no están verificados en esta publicación.
- La recuantización de las tablas Engram de IQ4_NL a Q8_0 puede introducir error adicional respecto al checkpoint original.
- La licencia Tencent Hy License 1.0 impone condiciones de uso; debe revisarse el texto de la licencia y el fichero NOTICE antes de cualquier despliegue comercial.
- El repositorio no presenta actividad (0 descargas, 0 likes) en el momento de la consulta.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/GCSA-AiLab/Hy4.1-Flash-Uncensored-GGUF-Q4_K_M
- Modelo base: https://huggingface.co/tencent/Hy4.1-flash
- Configuración oficial del base: https://huggingface.co/tencent/Hy4.1-flash/blob/main/config.json
- Checkpoint de Tencent utilizado para restaurar tensores: https://huggingface.co/tencent/Hy4.1-flash/tree/0db369642c550cab91645d0c4a6bc1739da2ac0c
- GGUF Q8_0 de Xylolabs: https://huggingface.co/Xylolabs/Hy4.1-flash-GGUF/tree/89bcb64d62ca0712ce238e41afea1ddf25c9f978
- LoRA ARA v5 Trial 22: https://huggingface.co/GCSA-AiLab/Hy4.1-Flash-Uncensored-LoRA
- Evaluación original del LoRA: https://huggingface.co/GCSA-AiLab/Hy4.1-Flash-Uncensored-LoRA/blob/54cb8cf37b459fcd2f322463d8cc48e78dc74c08/README_EN.md#evaluation
- Revisión de pesos: https://huggingface.co/GCSA-AiLab/Hy4.1-Flash-Uncensored-GGUF-Q4_K_M/tree/c31076c6311429a4a994f80327e8cf49809804ae
- Primer fragmento GGUF: https://huggingface.co/GCSA-AiLab/Hy4.1-Flash-Uncensored-GGUF-Q4_K_M/blob/c31076c6311429a4a994f80327e8cf49809804ae/Hy4.1-Flash-Uncensored-Q4_K_M-00001-of-00009.gguf
- Proyector de visión: https://huggingface.co/GCSA-AiLab/Hy4.1-Flash-Uncensored-GGUF-Q4_K_M/blob/c31076c6311429a4a994f80327e8cf49809804ae/hy4.1_trial22_mmproj.gguf
- Lista de ficheros: https://huggingface.co/GCSA-AiLab/Hy4.1-Flash-Uncensored-GGUF-Q4_K_M/blob/main/FILES.json
- Licencia: https://huggingface.co/GCSA-AiLab/Hy4.1-Flash-Uncensored-GGUF-Q4_K_M/blob/main/LICENSE
- Aviso legal: https://huggingface.co/GCSA-AiLab/Hy4.1-Flash-Uncensored-GGUF-Q4_K_M/blob/main/NOTICE
- Documentación en inglés: https://huggingface.co/GCSA-AiLab/Hy4.1-Flash-Uncensored-GGUF-Q4_K_M/blob/main/docs/en.md
