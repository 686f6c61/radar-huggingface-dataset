# mradermacher/Lino-01-Qwen3-4B-Instruct-2507-i1-GGUF

## Resumen
Lino-01-Qwen3-4B-Instruct-2507-i1-GGUF es una distribucion en formato GGUF del modelo Lino-01-Qwen3-4B-Instruct-2507, un derivado "abliterated" y "uncensored" de Qwen3-4B-Instruct-2507 (familia Qwen3, licencia Apache 2.0). El repositorio lo publica mradermacher, autor habitual de cuantizaciones GGUF, y aplica cuantizacion con matriz de importancia (imatrix) sobre la version base.

El modelo cuenta con 4.022.468.096 parametros totales segun los metadatos del Hub y se distribuye en un unico repo de 48,0 GB que agrupa mas de veinte variantes de cuantizacion (desde i1-IQ1_S de 1,2 GB hasta i1-Q6_K de 3,4 GB). El objetivo es ofrecer una version con las capas de rechazo atenuadas ("heretic"/"abliterated") ejecutable en hardware modesto mediante llama.cpp u otros motores compatibles con GGUF.

Es relevante por su tamano reducido (4B) frente a alternativas de 7B-70B, por su amplia matriz de cuantizaciones para ajustarse a presupuestos de VRAM muy distintos y por la licencia Apache 2.0 heredada de Qwen3. El modelo base declara soporte solo para ingles ("en"); las capacidades multilingues del derivado no estan verificadas en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen3-4B-Instruct-2507) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | No aplica (dense) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K_S, i1-Q2_K, i1-IQ3_XXS, i1-IQ3_XS, i1-Q3_K_S, i1-IQ3_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-IQ4_NL, i1-Q4_K_S, i1-Q4_K_M, i1-Q4_1, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K |
| Idiomas soportados | En (ingles) segun la model card; multilingue no verificado |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (tambien repo de pesos transformers en el modelo base) |

## Arquitectura y entrenamiento
El modelo es un derivado de lino-watch/Lino-01-Qwen3-4B-Instruct-2507, a su vez basado en Qwen3-4B-Instruct-2507. La arquitectura subyacente es un transformer decoder-only denso de 4.022.468.096 parametros. Los tags "heretic", "abliterated", "uncensored" y "decensored" indican una modificacion orientada a reducir las capas de rechazo frente a peticiones sensibles; el README no documenta el procedimiento exacto (por ejemplo, ablacion de direcciones de rechazo o fine-tuning selectivo).

La cuantizacion se ha realizado con matriz de importancia (imatrix) generada sobre el modelo base, lo que preserva mejor la perplejidad en cuantizaciones agresivas (IQ2/IQ3) frente a cuantizacion estatica. El README incluye el fichero imatrix (0,1 GB) para que el usuario pueda generar sus propias cuantizaciones. No hay informacion publicada sobre volumen de datos de entrenamiento, composicion del dataset ni uso de RLHF, DPO o tecnicas de razonamiento extendido.

## Capacidades
- Generacion de texto en ingles y conversacion multi-turno (tag "conversational").
- Razonamiento y generacion de codigo heredados del modelo base Qwen3-4B-Instruct-2507 (no cuantificado presente, sino inferido por ascendencia).
- Modo "desbloqueado": respuesta a peticiones habitualmente rechazadas (tag "uncensored"/"abliterated").
- Compatibilidad con endpoints de inferencia (tag "endpoints_compatible").
- Sin soporte de vision, audio ni multimodal declarado.
- Tool calling y agentes: no documentado en la model card; la ascendencia Qwen3 lo admite parcialmente, pero no esta verificado en este derivado.
- Etiquetas think de razonamiento: no documentadas expresamente en esta ficha.

## Casos de uso
- Inferencia local en portatiles con 8-16 GB de RAM: la cuantizacion i1-Q4_K_M (2,6 GB) cabe sin GPU discreta con llama.cpp, permitiendo prototipado offline de asistentes conversacionales.
- Generacion de codigo en entornos sin conexion: usar i1-Q5_K_M (3,0 GB) para autocompletado o explicacion de funciones en IDE offline donde no se permite enviar codigo a APIs externas.
- Servicios de chat con requisitos de baja latencia: desplegar i1-Q4_K_S (2,5 GB) en una RTX 3060/4070 o en una CPU moderna con Ollama para respuestas en tiempo real en aplicaciones internas.
- Investigacion academica sobre seguridad y alineamiento: el tag "abliterated" permite comparar respuestas frente a la version Qwen3 original para estudiar deriva de comportamiento o utilidad en tareas que requieren contenido no filtrado.
- Generacion de contenido creativo sin restricciones de filtro: escritura de ficcion o redaccion tecnica de dominios sensibles (por ejemplo, seguridad ofensiva documentada) donde los guardarrailes de modelos comerciales resultan problematicos.
- Despliegue multiinstancia en servidores modestos: por el tamano (2-3 GB por cuantizacion Q4/Q5), se pueden servir varias instancias en una misma GPU de 24 GB (A10G, L4, RTX 4090) hasta ocupar la VRAM con paralelizacion.
- Pipeline de agentes locales con contexto largo: si el modelo base soporta contexto extendido (no confirmado en esta ficha), se puede emplear en agentes que consultan documentos largos; conviene verificar la longitud real antes de produccion.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada (inferencia): desde ~1,5 GB en i1-IQ2_XS hasta ~4 GB en i1-Q6_K; para uso conversacional se recomienda i1-Q4_K_M o i1-Q5_K_M (2,6-3,0 GB).
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas (GTX 1650, RTX 3050, RTX 4060, RTX 4090); en datacenter funcionan A10G, L4, A100, H100 sin aprovechar su capacidad completa.
- Cabe en consumer GPU: si, practicamente cualquier GPU de 4 GB o mas, e incluso en CPU con llama.cpp.
- Despliegue: llama.cpp, Ollama, LM Studio, y motores compatibles con GGUF (vLLM tiene soporte GGUF experimental); el repo incluye el fichero imatrix para cuantizacion personalizada.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; al tratarse de 4B en cuantizaciones Q4-Q5 se esperan decenas de tokens/s en CPU moderna y cientos en GPU consumer, pero no hay medidas publicadas.
- Almacenamiento: el repo completo pesa 48 GB; solo es necesario descargar la cuantizacion elegida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| Lino-01-Qwen3-4B-Instruct-2507-i1-GGUF | 4,02B | no disponible | Apache 2.0 | Derivado abliterated/uncensored, GGUF imatrix |
| Qwen/Qwen3-4B-Instruct-2507 | ~4B | no disponible en este ficha | Apache 2.0 | Modelo oficial con guardarrailes |
| mradermacher/Lino-01-Qwen3-4B-Instruct-2507-GGUF | 4,02B | no disponible | Apache 2.0 | Cuantizaciones estaticas (sin imatrix) |
| mradermacher/Lino-01-Qwen3-4B-Instruct-2507-i1-GGUF | 4,02B | no disponible | Apache 2.0 | Este repositorio (imatrix) |

Los tres primeros comparten arquitectura de base; las diferencias sustanciales se concentran en el procedimiento de cuantizacion (imatrix frente a estatico) y en la modificacion "abliterated" del modelo base.

## Limitaciones y advertencias
- La modificacion "abliterated"/"uncensored" degrada las capas de rechazo; puede producir contenido sensible o inadecuado sin aviso: no es apto para entornos publicos sin moderacion adicional.
- Riesgo de alucinacion inherente a modelos de 4B; mayor que en 7B-70B.
- Soporte multilingue no confirmado; la model card solo declara ingles. El castellano de Espana no esta garantizado.
- Contexto maximo no documentado en esta ficha; conviene consultar la model card del modelo base antes de planificar tareas de documentos largos.
- La licencia Apache 2.0 heredada permite uso comercial, pero la modificacion "abliterated" puede entrar en conflicto con las politicas de algunos proveedores y con la Ley de IA de la UE: revisar los requisitos de transparencia si el despliegue se realiza en la UE.
- Cuantizaciones IQ1/IQ2 marcadas por el autor como "for the desperate" o "very low quality": no recomendadas para produccion.
- El repo completo ocupa 48 GB; en entornos con cuota de almacenamiento reducida, descargar solo el fichero GGUF deseado mediante enlace directo (por ejemplo, resolve/main).
- No se han publicado benchmarks que verifiquen el efecto de la cuantizacion imatrix sobre la calidad conversacional en la version abliterated.

## Enlaces
- Repositorio Hugging Face (este modelo): https://huggingface.co/mradermacher/Lino-01-Qwen3-4B-Instruct-2507-i1-GGUF
- Modelo base: https://huggingface.co/lino-watch/Lino-01-Qwen3-4B-Instruct-2507
- Version de cuantizaciones estaticas: https://huggingface.co/mradermacher/Lino-01-Qwen3-4B-Instruct-2507-GGUF
- Modelo Qwen3-4B-Instruct-2507 oficial (licencia): https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507/blob/main/LICENSE
- Modelo original Qwen3-4B-Instruct-2507: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Resumen de cuantizaciones y descargas: https://hf.tst.eu/model#Lino-01-Qwen3-4B-Instruct-2507-i1-GGUF
- Guia sobre ficheros GGUF multi-parte (ejemplo de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
