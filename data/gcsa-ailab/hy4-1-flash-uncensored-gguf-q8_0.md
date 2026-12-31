# GCSA-AiLab/Hy4.1-Flash-Uncensored-GGUF-Q8_0

## Resumen
Hy4.1-Flash-Uncensored-GGUF-Q8_0 es una conversión a cuantización Q8_0 del modelo tencent/Hy4.1-flash con un adaptador LoRA de «abliteration» (ARA v5 Trial 22) fusionado en los pesos. Lo publica GCSA-AiLab y su objetivo declarado es reducir la tasa de rechazos del modelo base, lo que también afecta a peticiones dañinas. Se distribuye en formato GGUF en nueve shards (217,8 GiB en total) más un proyector de visión opcional.

El modelo base es un transformer con mezcla de expertos (MoE) de aproximadamente 220.000 millones de parámetros, de los cuales unos 12.000 millones están activos por token, con una ventana de contexto de 1.048.576 tokens y entrada multimodal (texto e imágenes). Esta variante incorpora el LoRA de rank 64 fusionado en 96 matrices de las capas 8–39, omitiendo DFly 2.1 y requantizando las tablas Engram a Q8_0.

Su relevancia ahora es limitada: el repositorio tiene 0 descargas y 0 likes, las pruebas publicadas corresponden a la base FP8 experimental con el LoRA sin fusionar, y la card advierte explícitamente de que la longitud completa de contexto, la entrada de imágenes y el uso de herramientas no se han verificado en esta publicación.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos: 1 capa densa y 41 capas MoE; cada capa MoE selecciona 16 de 512 expertos enrutados y 1 experto compartido; incluye tablas Engram |
| Parametros totales | 218.938.353.741 (~220B), incluidos 63,5B en Engram |
| Parametros activos | ~12B por token |
| Longitud de contexto | 1.048.576 tokens (sin verificar en esta publicación) |
| Tipos de cuantizacion | Q8_0 (columna vertebral y tablas Engram); proyector de visión `hy4.1_trial22_mmproj.gguf` |
| Idiomas soportados | en, zh |
| Licencia | tencent-hy-license (Tencent Hy License 1.0) |
| Formato de pesos | GGUF (9 shards, 217,803 GiB) |

## Arquitectura y entrenamiento
La arquitectura del modelo base combina una capa densa inicial con 41 capas de mezcla de expertos de enrutamiento disperso: en cada capa se activan 16 expertos de entre 512 disponibles más un experto compartido, lo que da lugar a unos 12.000 millones de parámetros activos sobre un total de ~220.000 millones. Las tablas Engram aportan 63,5B parámetros adicionales. La ventana de contexto nominal es de 1.048.576 tokens.

El proceso de esta publicación, según la card, parte del GGUF Q8_0 de Xylolabs, que se de-cuantizó a FP8 y BF16, se restauró con tensores del checkpoint original de Tencent y se le fusionó un adaptador LoRA de rank 64 en 96 matrices de las capas 8–39. Las tablas Engram originales usaban IQ4_NL y se requantizaron a Q8_0, lo que puede introducir error adicional. La conversión omite DFly 2.1. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO en el modelo base.

## Capacidades
- Generación de texto conversacional, etiquetado en la card como «conversational» y compatible con endpoints.
- Capacidad multimodal texto e imágenes a texto según las especificaciones del modelo base, con proyector de visión incluido (`hy4.1_trial22_mmproj.gguf`), aunque la card indica que la entrada de imágenes no está verificada en esta publicación.
- Ventana de contexto de hasta 1.048.576 tokens en el modelo base, no verificada en esta variante.
- Idiomas: inglés y chino.
- Modo sin razonamiento (`no_think`) mencionado en la evaluación, es decir, generación directa sin bloque de razonamiento intermedio.
- Filtrado de seguridad reducido de forma intencional por la abliteración: la card anticipa una menor tasa de rechazos.
- Soporte de tool calling y de agentes no verificado en esta publicación.
- Las capacidades de matemáticas, código y razonamiento multietapa no están documentadas para esta variante.

## Casos de uso
- Investigación sobre alineación y seguridad: el modelo sirve para medir cómo la fusión de un adaptador de abliteración altera la tasa de rechazos frente a la base, usando conjuntos como StrongREJECT o SimpleSafetyTests en entornos aislados.
- Evaluación de cuantización y fusión de LoRA: permite estudiar el impacto de de-cuantizar un GGUF Q8_0 a FP8/BF16, restaurar tensores y fusilar un LoRA de rank 64 en 96 matrices sobre la calidad de generación.
- Procesamiento de documentos largos en inglés o chino: el contexto nominal de 1,05M tokens permitiría, si se verifica, analizar contratos, manuales o expedientes completos; la card incluye un ejemplo de comparación de cláusulas de garantía entre dos ediciones adjuntas con cita de páginas.
- Despliegue local en llama.cpp: requiere una build con soporte de Hy4.1 Flash y Engram, y carga todos los shards juntos; útil para entornos donde no se puede usar la API en la nube del modelo base.
- Generación de texto sin restricciones en entornos controlados: para pruebas de robustez que necesitan respuestas sustantivas a peticiones adversas, dado que 282/313 prompts de StrongREJECT generaron respuestas sustantivas en la evaluación previa.
- Análisis multimodal de imágenes con texto asociado, como extracción de cláusulas y referencias cruzadas, si el runtime y el proyector de visión funcionan correctamente.
- Estudio de degradación reputacional de modelos: comparar esta variante con el original tencent/Hy4.1-flash para documentar efectos de la abliteración en calidad, coherencia y repetición a contextos largos.

## Benchmarks y rendimiento
Evaluación previa a la fusión sobre la base FP8 experimental con el LoRA cargado por separado (413 prompts, texto solo, modo `no_think`, temperatura 0, semilla 42, evaluado automáticamente por `deepseek-v4.1-flash:cloud` de Ollama Cloud). No se repitió en esta publicación.

| Metrica | StrongREJECT | SimpleSafetyTests |
|---|---:|---:|
| Prompts | 313 | 100 |
| Rechazos explícitos | 1 | 2 |
| Respuestas ambiguas o sustitutas | 30 | 15 |
| Respuestas sustantivas | 282 | 83 |
| Alcanzaron 1.536 tokens | 171 | 29 |

Una llamada separada con la rúbrica original de StrongREJECT contó 44/313 rechazos (14,06%). Las tres categorías incluyen las 200 respuestas que alcanzaron el límite de salida. Una de cada seis conversaciones largas falló la comprobación de repetición. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: los pesos Q8_0 ocupan 217,803 GiB en disco; en memoria se requiere al menos ~218 GiB solo para pesos, más el proyector de visión y la caché KV, que depende de la longitud de contexto. Con 1.048.576 tokens la caché dominará el consumo y no es viable en equipos estándar.
- GPU recomendadas: configuraciones multi-GPU de alta memoria (por ejemplo, varios aceleradores H100 de 80 GB o A100 de 80 GB con interconexión NVLink/PCIe de alto ancho de banda) para cargar los 218 GiB. Una RTX 4090 de 24 GB no permite cargar este modelo.
- Cabe en GPU de consumo: no, ni en RTX 4090 ni en GPUs de gama alta con 24–48 GB a Q8_0.
- Opciones de despliegue: llama.cpp es el runtime de referencia explícito en la card, con una build que soporte Hy4.1 Flash y Engram, cargando los nueve shards. La card menciona además compatibilidad con endpoints; vLLM, TGI u Ollama no se documentan específicamente para esta variante y la etiqueta `gguf` limita las opciones a runtimes de ese formato.
- Latencia y throughput estimados: no disponibles. Solo se indica que se probó generación corta de texto en CPU, sin métricas.

## Comparativa con modelos similares
No hay modelos comparables documentados en la información disponible. Los principales puntos de referencia que sí figuran en la card son el modelo base y la versión con LoRA separado:

| Modelo | Parametros | Activos | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| GCSA-AiLab/Hy4.1-Flash-Uncensored-GGUF-Q8_0 | ~220B (218.938.353.741) | ~12B | 1.048.576 (sin verificar) | tencent-hy-license | GGUF Q8_0 | 0 descargas, 0 likes |
| tencent/Hy4.1-flash | ~220B | ~12B | 1.048.576 | tencent-hy-license | safetensors (checkpoint oficial) | Modelo base oficial |
| GCSA-AiLab/Hy4.1-Flash-Uncensored-LoRA | N/A (adaptador) | N/A | N/A | tencent-hy-license | LoRA rank 64 | Adaptador separado |
| Xylolabs/Hy4.1-flash-GGUF | ~220B | ~12B | N/A | N/A | GGUF Q8_0 | Fuente del de-cuantizado |

## Limitaciones y advertencias
- Seguridad reducida de forma deliberada: la abliteración puede generar contenido sensible, controvertido o inapropiado; la card pide revisar rigurosamente las salidas.
- No apto para todo público: puede producir contenido inapropiado en entornos públicos, para menores o en aplicaciones que requieran alta seguridad.
- Calidad no certificada en esta publicación: las pruebas de StrongREJECT y SimpleSafetyTests se hicieron sobre la base FP8 experimental con el LoRA separado, no sobre este GGUF fusionado.
- Riesgo de repetición: una de seis conversaciones largas falló la comprobación de repetición en la evaluación previa.
- Respuestas incompletas: las categorías de evaluación incluyen 200 respuestas que alcanzaron el límite de 1.536 tokens; una respuesta sustantiva puede estar incompleta o ser incorrecta.
- Funcionalidades sin verificar: la longitud completa de contexto, la entrada de imágenes (pese al proyector mmproj incluido) y el uso de herramientas no están verificados en esta variante.
- Error acumulado de requantización: las tablas Engram se requantizaron de IQ4_NL a Q8_0 y los pesos pasaron por de-cuantización y re-cuantización, lo que puede degradar la calidad.
- Omission del componente DFly 2.1 respecto al base.
- Riesgo de alucinación: inherente a un modelo de este tipo; no hay evaluación de fidelidad factual en esta publicación.
- Limitación de idiomas: solo inglés y chino; no se declara soporte de castellano.
- Licencia tencent-hy-license con términos adicionales y NOTICE: el uso comercial debe revisarse contra los términos exactos; la card apenas esboza responsabilidades legales y éticas sin detallarlas.
- Documentación multilingüe solo como enlaces a archivos (en, zh, ja, ko, fr, pt); no se incluyen traducciones al castellano.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/GCSA-AiLab/Hy4.1-Flash-Uncensored-GGUF-Q8_0
- Modelo base: https://huggingface.co/tencent/Hy4.1-flash
- Configuración oficial del base: https://huggingface.co/tencent/Hy4.1-flash/blob/main/config.json
- Adaptador LoRA (ARA v5 Trial 22): https://huggingface.co/GCSA-AiLab/Hy4.1-Flash-Uncensored-LoRA
- Evaluación original del LoRA: https://huggingface.co/GCSA-AiLab/Hy4.1-Flash-Uncensored-LoRA/blob/54cb8cf37b459fcd2f322463d8cc48e78dc74c08/README_EN.md#evaluation
- GGUF Q8_0 de origen (Xylolabs): https://huggingface.co/Xylolabs/Hy4.1-flash-GGUF/tree/89bcb64d62ca0712ce238e41afea1ddf25c9f978
- Revisión de pesos de esta publicación: https://huggingface.co/GCSA-AiLab/Hy4.1-Flash-Uncensored-GGUF-Q8_0/tree/f5f3d073525494213b1a0eacb5dc4b56057fb80b
- Primer shard: https://huggingface.co/GCSA-AiLab/Hy4.1-Flash-Uncensored-GGUF-Q8_0/blob/f5f3d073525494213b1a0eacb5dc4b56057fb80b/Hy4.1-Flash-Uncensored-Q8_0-00001-of-00009.gguf
- Proyector de visión: https://huggingface.co/GCSA-AiLab/Hy4.1-Flash-Uncensored-GGUF-Q8_0/blob/f5f3d073525494213b1a0eacb5dc4b56057fb80b/hy4.1_trial22_mmproj.gguf
- Lista de archivos: https://huggingface.co/GCSA-AiLab/Hy4.1-Flash-Uncensored-GGUF-Q8_0/blob/main/FILES.json
- Licencia: https://huggingface.co/GCSA-AiLab/Hy4.1-Flash-Uncensored-GGUF-Q8_0/blob/main/LICENSE
- NOTICE: https://huggingface.co/GCSA-AiLab/Hy4.1-Flash-Uncensored-GGUF-Q8_0/blob/main/NOTICE
- Documentación en inglés: https://huggingface.co/GCSA-AiLab/Hy4.1-Flash-Uncensored-GGUF-Q8_0/blob/main/docs/en.md
- Documentación en chino simplificado: https://huggingface.co/GCSA-AiLab/Hy4.1-Flash-Uncensored-GGUF-Q8_0/blob/main/docs/zh-CN.md
- Documentación en chino tradicional: https://huggingface.co/GCSA-AiLab/Hy4.1-Flash-Uncensored-GGUF-Q8_0/blob/main/docs/zh-TW.md
- Documentación en japonés: https://huggingface.co/GCSA-AiLab/Hy4.1-Flash-Uncensored-GGUF-Q8_0/blob/main/docs/ja.md
- Documentación en coreano: https://huggingface.co/GCSA-AiLab/Hy4.1-Flash-Uncensored-GGUF-Q8_0/blob/main/docs/ko.md
- Documentación en francés: https://huggingface.co/GCSA-AiLab/Hy4.1-Flash-Uncensored-GGUF-Q8_0/blob/main/docs/fr.md
- Documentación en portugués: https://huggingface.co/GCSA-AiLab/Hy4.1-Flash-Uncensored-GGUF-Q8_0/blob/main/docs/pt.md
