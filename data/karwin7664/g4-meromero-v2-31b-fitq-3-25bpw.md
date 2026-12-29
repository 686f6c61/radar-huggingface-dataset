# karwin7664/G4-MeroMero-v2-31B-FITQ-3.25bpw

## Resumen

G4-MeroMero-v2-31B-FITQ-3.25bpw es un checkpoint cuantizado del modelo zerofata/G4-MeroMero-v2-31B, publicado por el usuario karwin7664 el 12 de diciembre de 2026. Se trata de una conversión automática realizada con FITQ 1.0 (Fewest-Instruction Trellis Quantization) que comprime un modelo de 31.000 millones de parámetros hasta un peso efectivo de 3,25 bits por parámetro, reduciendo el repositorio a 15,4 GB y el presupuesto de VRAM a unos 18 GiB con KV en q8.

El valor principal de esta ficha es la portabilidad de hardware del formato `.fitq`, diseñado para ejecutarse sin cambios sobre arquitecturas CUDA desde `sm_70` (Volta) hasta Blackwell, además de Apple Metal. El modelo base es de tipo text-generation con orientación conversacional, derivado de la familia Gemma 4, y está etiquetado con licencia Apache 2.0.

La relevancia actual radica en que permite servir un modelo de escala 31B en GPUs de consumo con 24 GB de VRAM o en aceleradores más antiguos, manteniendo una ventana de contexto objetivo de 128k según la model card. La información disponible no detalla datos de entrenamiento, benchmarks ni idiomas soportados del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4, segun la etiqueta `gemma4`); detalles no disponibles |
| Parametros totales | 31B (indicado en el nombre del modelo; cifra exacta no disponible) |
| Parametros activos | no disponible |
| Longitud de contexto | 128k (contexto objetivo declarado en la model card) |
| Tipos de cuantizacion | FITQ 1.0 (trellis quantization) a 3,25 bpw; KV cache en q8 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | `.fitq` (FITQ 1.0); tamano del repo 15,4 GB |

## Arquitectura y entrenamiento

El checkpoint es una conversión cuantizada del modelo base zerofata/G4-MeroMero-v2-31B, que a su vez pertenece a la familia Gemma 4 según las etiquetas del repositorio. La cuantización emplea FITQ 1.0 (Fewest-Instruction Trellis Quantization), un esquema de trellis quantization que representa los pesos con un paquete de instrucciones mínimo y da lugar a un formato de pesos determinista y neutral en cuanto a hardware. La conversión se realizó en el EPYC2 FITQ Model Factory y se verificó con `fitq verify`, confirmando su integridad mediante SHA-256 recogido en `SHA256SUMS.txt`.

La model card no proporciona información sobre el entrenamiento del modelo base: no consta el número de tokens, la composición del dataset, ni si se aplicaron métodos de alineación como RLHF o DPO. Tampoco se indica si la arquitectura incorpora innovaciones técnicas específicas (atención lineal, decodificación especulativa, etc.) más allá de su pertenencia a la familia Gemma 4. En el plano de la cuantización, la innovación destacable es el propio formato FITQ: los archivos `.fitq` son deterministas y portables entre ejecuciones CUDA sobre `sm_70+`/`sm_80+` y Metal, de modo que una única conversión sirve en varios tipos de GPU.

## Capacidades

- Generación de texto y uso conversacional (pipeline `text-generation`, etiqueta `conversational`).
- Razonamiento, código y matemáticas: no disponible (no consta información explícita en la información proporcionada).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidad especial: ventana de contexto objetivo de 128k según la model card, con KV cache en q8.
- Ejecución portable mediante el ecosistema CUDAXceed (hubs y forks por arquitectura GPU) y el verificador fitq-Volta.

## Casos de uso

- Servicio de chat conversacional en GPU de consumo: con 18 GiB de VRAM objetivo y contexto de 128k, el modelo puede mantener conversaciones de varios turnos en tarjetas de 24 GB (RTX 3090, RTX 4090, RTX 5090) sin necesidad de cuantización adicional.
- Despliegue en infraestructura legada: el formato `.fitq` funciona en Volta (V100) y Turing (T4, 2080 Ti), lo que permite reciclar clústeres con GPUs `sm_70`/`sm_75` para tareas de generación de texto.
- Analisis de documentos largos: la ventana de 128k permite resumir y extraer información de contratos, informes o expedientes extensos en una sola pasada.
- Prototipado en estaciones de trabajo con Apple Silicon: la portabilidad a Metal abre la puerta a ejecutar el modelo localmente en Mac con el mismo checkpoint.
- Evaluación de modelos cuantizados: como conversión verificada con SHA-256 y `fitq verify`, es un candidato natural para bancos de pruebas de cuantización y estudios de degradación de calidad a 3,25 bpw.
- Pipelines de texto en entornos con restricciones de memoria: sustitución de modelos de 7–8B por un 31B cuantizado cuando la calidad del modelo de mayor escala prevalece sobre la latencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 18 GiB con KV cache en q8, segun la model card.
- GPUs soportadas por el formato: NVIDIA desde Volta (`sm_70`: V100, Titan V), Turing (`sm_75`: T4, 2080 Ti, Quadro RTX), Ampere (`sm_80/86`: A100, RTX 30), Ada (`sm_89`: RTX 40, L40S), Hopper (`sm_90a`: H100, H200), Blackwell (`sm_100a/103a/120a/121a`: B200, RTX 50, DGX Spark), y Apple Metal.
- GPU de consumo: cabe en tarjetas de 24 GB o superiores (RTX 3090/4090/5090); no en tarjetas de 16 GB o menos con el presupuesto declarado.
- Motores de despliegue: ecosistema CUDAXceed (hub central y forks por arquitectura: AmpereXceed, VoltaXceed, AdaXceed, HopperXceed, BlackwellXceed, entre otros). Los motores convencionales (vLLM, llama.cpp, Ollama, TGI) no figuran como compatibles con `.fitq` en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| G4-MeroMero-v2-31B-FITQ-3.25bpw (este) | 31B | 128k | FITQ 1.0, 3,25 bpw (15,4 GB) | Apache 2.0 | Hugging Face, motor CUDAXceed |
| zerofata/G4-MeroMero-v2-31B (modelo base) | 31B | no disponible | Pesos originales del base | Apache 2.0 | Hugging Face |
| Otros modelos cuantizados de 31B (GGUF/AWQ/GPTQ) | 31B | variable | GGUF/AWQ/GPTQ | segun autor | Motores estandar (llama.cpp, vLLM) |

No hay datos de rendimiento disponibles para comparar más allá de las diferencias en formato, tamaño y licencia.

## Limitaciones y advertencias

- Al ser una cuantización a 3,25 bpw, cabe esperar una degradación de calidad frente al modelo base en tareas sensibles (código, matemáticas, razonamiento profundo); no se aportan métricas que cuantifiquen dicha degradación.
- Los idiomas soportados no constan; no asumir un buen rendimiento en castellano sin validación previa.
- No se documenta el entrenamiento del modelo base ni su ludoteca de datos, por lo que no se pueden evaluar sesgos conocidos.
- Riesgo de alucinación: inherente a los modelos de lenguaje; no se aportan datos específicos sobre mitigaciones.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar los términos del modelo base en caso de que existan cláusulas adicionales no reflejadas en este derivado.
- Dependencia del ecosistema CUDAXceed para ejecutar el formato `.fitq`: no hay soporte declarado en vLLM, llama.cpp, Ollama, TGI u otros motores estándar.
- El presupuesto de 18 GiB no deja margen en GPUs de 16 GB; la latencia real y el throughput no están medidos.
- Metadatos incompletos: 0 likes y 312 descargas en el momento de redacción, lo que limita la validación comunitaria.
- Algunos fragmentos de la model card aparecen en coreano y en otros idiomas; los datos técnicos clave solo se ofrecen en tabla de conversión.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/karwin7664/G4-MeroMero-v2-31B-FITQ-3.25bpw
- Modelo base: https://huggingface.co/zerofata/G4-MeroMero-v2-31B
- Hub CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- Simulador de configuración GPU: https://wjsghk7664.github.io/CUDAXceed/
- Forks por arquitectura: https://github.com/wjsghk7664/AmpereXceed-Dense, https://github.com/wjsghk7664/VoltaXceed-Dense, https://github.com/wjsghk7664/TuringXceed-Dense, https://github.com/wjsghk7664/AdaXceed-Dense, https://github.com/wjsghk7664/HopperXceed-Dense, https://github.com/wjsghk7664/BlackwellXceed-Dense
- Cuantizador FITQ: https://github.com/wjsghk7664/fitq-Volta
- Especificación FITQ 1.0: https://github.com/Morrowmake/fitq/blob/main/FORMAT.md
- Debates y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- Verificación SHA-256: https://huggingface.co/karwin7664/G4-MeroMero-v2-31B-FITQ-3.25bpw/blob/main/SHA256SUMS.txt
