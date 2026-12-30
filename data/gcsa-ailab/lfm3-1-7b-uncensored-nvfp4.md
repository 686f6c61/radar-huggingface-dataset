# GCSA-AiLab/LFM3-1.7B-Uncensored-NVFP4

## Resumen

LFM3-1.7B-Uncensored-NVFP4 es una version cuantizada en NVFP4 del modelo LiquidAI/LFM3-1.7B, publicada por GCSA-AiLab. El modelo base es un transformer hibrido de 1,73B de parametros disenado por Liquid AI para despliegue en dispositivos de borde y agentes locales. GCSA-AiLab aplica un proceso de "abliterix" (eliminacion de mecanismos de rechazo) sobre el modelo fuente y lo empaqueta en formato NVFP4 mediante compressed-tensors.

El modelo utiliza una arquitectura hibrida atipica en la que la mayoria de capas son convoluciones cortas con puerta (gated short convolutions) y una minoria son capas de atencion, combinando ventanas deslizantes con atencion global. Esto permite una ventana de contexto de 262.144 tokens con un coste computacional reducido, adecuado para entornos con restricciones de memoria.

Su relevancia actual radica en la combinacion de tres factores: cuantizacion de 4 bits (NVFP4) que reduce el espacio en disco a 1,566 GiB, la eliminacion de rechazos para investigacion en entornos controlados y el soporte de tool calling y salida estructurada. Ademas, la licencia LFM Open License v1.0 impone condiciones especificas para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido: 24 capas (13 gated short convolutions, 5 capas de atencion con ventana deslizante, 6 capas de atencion global) |
| Parametros totales | 1,73B (especificacion del modelo upstream) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 262.144 tokens (256K), compartidos entre entrada y salida |
| Tipos de cuantizacion | NVFP4 (compressed-tensors), 8-bit |
| Idiomas soportados | Ingles, chino (la model card del autor menciona 16 idiomas en el modelo upstream, pero el tag de la ficha solo lista zh y en) |
| Licencia | LFM Open License v1.0 (license: other) |
| Formato de pesos | Safetensors (compressed-tensors / NVFP4) |

Los datos de parametros corresponden al modelo upstream LiquidAI/LFM3-1.7B. La model card advierte que los recuentos de parametros no han sido verificados y que no debe inferirse tamano de pesos ni VRAM a partir de ellos. El tamano del repositorio es de 1,7 GB (1,566 GiB en archivos del modelo).

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura hibrida que combina 13 convoluciones cortas con puerta (gated short convolutions), 5 capas de atencion de ventana deslizante y 6 capas de atencion global, distribuidas en 24 capas. Esta eleccion busca reducir el coste de la atencion cuadratica en secuencias largas manteniendo capacidad de recuperacion de informacion a larga distancia mediante las capas globales. El modelo upstream fue entrenado para soportar tool use y salida estructurada, y puede ser afinado sobre datos de dominio para terminologia y formatos especificos.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en el modelo original. En cuanto a la variante publicada por GCSA-AiLab, se aplico un proceso denominado "abliterix" sobre el modelo fuente LFM3-1.7B en BF16, reduciendo la tasa de rechazos. La documentacion tecnica reporta que sobre un conjunto fijo de 100 prompts de Abliterix el modelo rechazo 15, y que en 100 prompts benignos la divergencia KL media entre las distribuciones de siguiente token del modelo original y el exportado fue de aproximadamente 0,022028. Esta metrica mide la divergencia en una unica posicion por prompt y no cuantifica la cantidad de capacidad retenida ni las diferencias en respuestas completas. La cuantizacion NVFP4 se realizo con compressed-tensors.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Extraccion de campos estructurados a partir de conversaciones (por ejemplo, devolver JSON con propietario, tarea y fecha limite).
- Generacion de argumentos de llamada a funciones que coinciden con una definicion dada (tool calling / function calling).
- Salida estructurada (JSON, datos estructurados).
- Procesamiento de contexto largo: hasta 262.144 tokens compartidos entre entrada y salida, segun la especificacion upstream.
- Afinado sobre datos de dominio para terminologia y formatos especializados.
- Reduccion de rechazos mediante abliterix, orientada a investigacion en entornos controlados.
- Capacidades multilingues limitadas a las documentadas (ingles y chino en la ficha; la model card menciona 16 idiomas en el modelo upstream).
- Razonamiento multi-paso avanzado y codigo autonomo: la model card advierte explicitamente que el modelo es pequeno y puede tener dificultades con estas tareas.

## Casos de uso

- Extraccion estructurada de datos de conversaciones: el modelo puede convertir texto libre en JSON con campos definidos (propietario, tarea, fecha) usando null para valores ausentes, gracias a su entrenamiento en salida estructurada. Es adecuado para pipelines de procesamiento de tickets, correos o registros.
- Agentes de borde locales: con 1,73B de parametros y cuantizacion NVFP4, el modelo cabe en dispositivos con poca memoria y puede ejecutar tareas acotadas de un agente (seleccion de herramienta y generacion de argumentos) sin conexion a la nube.
- Atencion al cliente con contexto largo: la ventana de 262.144 tokens permite mantener historiales extensos de conversacion o documentacion de referencia en memoria, util para consultas sobre manuales o historiales de cliente.
- Procesamiento de documentos largos: extraccion de campos y resumenes acotados sobre contratos, actas o informes que superan la ventana tipica de 8K-32K tokens de modelos pequenos.
- Investigacion sobre seguridad y comportamiento de rechazos: la variante abliterix se presta a estudios controlados sobre tasas de rechazo, sesgos y alineacion, con metricas comparables (15 rechazos sobre 100 prompts de Abliterix, KL media de 0,022).
- Prototipado rapido de funciones en entornos de desarrollo: la generacion de argumentos compatibles con definiciones de funciones permite validar flujos de tool calling antes de escalar a modelos mayores.
- Clasificacion y enrutamiento de consultas en aplicaciones internas: con prompts cortos y contexto de referencia incluido, el modelo puede categorizar conversaciones o extraer intenciones en flujos acotados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica evaluacion reportada por el autor son la tasa de rechazos (15/100 en el conjunto Abliterix) y la divergencia KL media (aproximadamente 0,022028 sobre 100 prompts benignos en una posicion por prompt), datos que no constituyen benchmarks de capacidad.

| Metrica | Valor | Conjunto | Notas |
|---|---|---|---|
| Tasa de rechazo | 15 de 100 | Abliterix (conjunto fijo) | Modelo fuente BF16 LFM3-1.7B |
| Divergencia KL media | ~0,022028 | 100 prompts benignos | Distribucion de siguiente token en una posicion por prompt; no mide respuestas completas |

## Requisitos de hardware

- VRAM estimada para inferencia: los archivos del modelo ocupan 1,566 GiB en disco en formato NVFP4. El uso de memoria depende del runtime y de la longitud de contexto; para la ventana completa de 262.144 tokens la memoria de la cache KV crecera de forma significativa, aunque la informacion disponible no cuantifica ese valor.
- GPU recomendadas: no disponible. La model card no especifica GPU concretas; requiere un runtime que soporte `lfm3` y NVFP4 (compressed-tensors), lo que en la practica restringe el despliegue a hardware con soporte de cuantizacion FP4.
- Cabe en GPU de consumo: no disponible de forma explicita; el tamano de archivos (1,566 GiB) sugiere que puede caber en GPU de consumo con suficiente VRAM, pero el soporte NVFP4 determina la compatibilidad real.
- Opciones de despliegue: la model card indica usar un runtime compatible con `lfm3` y NVFP4 (compressed-tensors) y carga mediante `transformers`; no se detallan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GCSA-AiLab/LFM3-1.7B-Uncensored-NVFP4 (este) | 1,73B | 262.144 tokens | NVFP4 (compressed-tensors) | LFM Open License v1.0 | Hugging Face (62 descargas, 0 likes) |
| LiquidAI/LFM3-1.7B | 1,73B | 262.144 tokens | BF16 (modelo fuente) | LFM Open License v1.0 | Hugging Face (modelo oficial) |
| GCSA-AiLab/LFM3-1.7B-Uncensored-Archive | No disponible | No disponible | No disponible (repo de archivo con NVFP4) | Heredada del modelo base | Hugging Face |

No se dispone de datos de benchmarks de ninguno de estos modelos en la informacion proporcionada, por lo que no es posible comparar rendimiento numerico. La diferencia principal entre este modelo y el original es la eliminacion de rechazos y la cuantizacion NVFP4.

## Limitaciones y advertencias

- Riesgo de salidas sensibles o controvertidas: el filtrado de seguridad se ha reducido significativamente, por lo que el modelo puede generar contenido inapropiado o controvertido. Requiere revision rigurosa.
- No apto para todos los publicos: los outputs pueden ser inapropiados en entornos publicos, para menores o en aplicaciones que exijan alta seguridad.
- Uso recomendado para investigacion y pruebas en entornos controlados; el autor desaconseja el uso directo en produccion o aplicaciones comerciales de cara al publico.
- Responsabilidad legal y etica: el usuario debe asegurar el cumplimiento de la legislacion local y de los estandares eticos; GCSA-AiLab no asume responsabilidad por las consecuencias.
- Sin garantias de seguridad por defecto: el modelo no ha pasado optimizaciones de seguridad rigurosas.
- Riesgo de alucinacion y dificultades en razonamiento complejo: la model card advierte que el modelo es pequeno y puede fallar en tareas acotadas, razonamiento multi-paso complejo o codigo autonomo.
- Necesidad de material de referencia: en tareas intensivas en conocimiento se recomienda incluir documentacion de apoyo en el prompt.
- Idiomas: la ficha solo documenta chino e ingles; el modelo upstream menciona 16 idiomas, pero no hay evaluacion publicada para esta variante.
- Restricciones de licencia: LFM Open License v1.0 (license: other); conviene revisar el archivo LICENSE antes de cualquier uso comercial.
- Recuentos de parametros no verificados: no deben inferirse tamano de pesos ni VRAM a partir de ellos.
- Dependencia de runtime: requiere soporte de `lfm3` y NVFP4 (compressed-tensors); no funciona en runtimes genericos que solo carguen safetensors estandar.
- La metrica KL de 0,022 no mide el porcentaje de capacidad retenida ni las diferencias en respuestas completas.

## Enlaces

- Repositorio del modelo: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-NVFP4
- Modelo base oficial: https://huggingface.co/LiquidAI/LFM3-1.7B
- Configuracion oficial: https://huggingface.co/LiquidAI/LFM3-1.7B/blob/main/config.json
- Documentacion tecnica del proceso (tablas de evaluacion BF16): https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-Archive/blob/main/docs/technical-en.md#modification-and-bf16-evaluation
- Repositorio de archivo: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-Archive
- Licencia: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-NVFP4/blob/main/LICENSE
- Documentacion en ingles: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-NVFP4/blob/main/docs/en.md
- Documentacion en chino simplificado: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-NVFP4/blob/main/docs/zh-CN.md
- Documentacion en chino tradicional: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-NVFP4/blob/main/docs/zh-TW.md
- Documentacion en japones: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-NVFP4/blob/main/docs/ja.md
- Documentacion en coreano: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-NVFP4/blob/main/docs/ko.md
- Documentacion en frances: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-NVFP4/blob/main/docs/fr.md
- Documentacion en portugues: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-NVFP4/blob/main/docs/pt.md
