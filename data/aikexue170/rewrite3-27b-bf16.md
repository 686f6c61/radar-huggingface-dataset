# aikexue170/rewrite3-27b-bf16

## Resumen

rewrite3-27B es un modelo de generacion de texto especializado en la reescritura ("rewrite") de novelas web en chino. Lo publica el usuario aikexue170 como un fine-tune de Qwen/Qwen3.8-27B, con 27.000 millones de parametros en formato BF16 y un repositorio de 54,7 GB. Su proposito es tomar texto degradado por generacion automatica (lo que la model card llama "AIGC") y reescribirlo para que suene fluido y con estilo humano, minimizando el plagio literal respecto al original.

La relevancia tecnica del modelo esta en su enfoque de entrenamiento guiado por un discriminador externo de estilo: la familia de modelos rewrite3 se entrena con una senal denominada JEV (una probabilidad a nivel de frase de que el texto sea "mala escritura" o "sabor a IA"), obtenida de un puntuador auxiliar jevnovel3 de 0,8 B. Ademas, el modelo incorpora decodificacion especulativa mediante MTP (Multi-Token Prediction) afinada, lo que acelera la generacion en vLLM y en llama.cpp.

El modelo solo soporta chino (`zh`) y esta pensado para un dominio muy concreto (novela web), no como modelo de proposito general. Es un caso de estudio interesante de como un modelo denso de 27 B de clase Apache 2.0 puede especializarse en una tarea de posprocesado linguistico con metricas propias (JEV, tasa de copia literal, desviacion del borrador).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso basado en Qwen3.8-27B (con MTP para decodificacion especulativa) |
| Parametros totales | 27 B (segun el nombre del modelo; el recuento de parametros del repo no esta verificado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible de forma explicita en la model card; el comando de ejemplo de vLLM usa `--max-model-len 16384` |
| Tipos de cuantizacion | BF16 (este repo), FP8 W8A8, NVFP4 W4A4, GGUF IQ4_XS / Q4_K_M / Q3_K_M / IQ3_XS |
| Idiomas soportados | chino (`zh`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16, compressed-tensors); GGUF en las variantes llama.cpp |

## Arquitectura y entrenamiento

La arquitectura es la de Qwen3.8-27B: un transformer denso de 27.000 millones de parametros con la cabecera `qwen3_5_text` y capacidades de Multi-Token Prediction (MTP) integradas. La model card indica que el modelo ha sido fine-tuneado para la tarea de reescritura en chino ("novel-rewrite") y que la MTP se ha afinado especificamente para mejorar la velocidad de generacion (TPS).

El proceso de entrenamiento se apoya en una idea interesante: usar un discriminador externo, denominado JEVnovel (o jevnovel3 0.8B), que asigna a nivel de frase una probabilidad de que el texto tenga "sabor a IA" o sea "ocho" (formulas repetitivas). La senal del discriminador se usa como guia de calidad en el proceso de generacion y se evalua continuamente como metrica de control. La model card menciona "cadena de pensamiento de reescritura especializada" (specialized rewrite chain of thought) para mejorar la generalizacion, aunque no detalla el dataset de entrenamiento, el numero de tokens ni si hubo RLHF o DPO. No se especifica si el proceso de entrenamiento empleo directamente preferencias o solo supervision.

## Capacidades

- Generacion de texto en chino, orientada especificamente a reescritura de prosa.
- Reescritura de novelas web: toma texto degradado y lo reescribe reduciendo el "sabor a IA" (JEV bajo) y evitando copia literal del original.
- Pensamiento especializado de reescritura (chain of thought): mejora la generalizacion a estilos nuevos.
- Decodificacion especulativa mediante MTP, con mejora de TPS.
- Conversacional (segun tags del modelo) y compatible con endpoints estandar (`endpoints_compatible`).
- Instrucciones configurables por prompt: la model card recomienda fijar la longitud deseada en el prompt para evitar "alargan las muestras".
- No se documentan capacidades de razonamiento, matematica, codigo, vision, audio, tool calling ni agentes.

## Casos de uso

- **Limpieza de manuscritos generados por IA**: el modelo reescribe fragmentos de novela generados por otros modelos y reduce la "sabor a IA" (JEV bajo) manteniendo la trama. Es el uso principal declarado.
- **Integracion en un backend de reescritura**: la model card recomienda el backend open source `bei-leng/rewrite`, que incluye deteccion de inicio de cuerpo (`locate`), puntuacion JEVnovel y exposicion de endpoint API. Es la forma mas directa de uso en produccion.
- **Asistencia de estilo para escritores**: reescritura de parrafos manteniendo "voz" personal, evitando copia literal del original (la model card impone la restriccion de no copiar mas de 15 caracteres seguidos).
- **Sustitucion de texto en editor online**: el backend admite uso web interactivo, con cambios "en vivo" del texto.
- **Conector de SillyTavern**: la model card menciona integracion directa con SillyTavern (bar/ST) para reescritura de texto de rol.
- **Servicio de API de reescritura**: para particulares o pequenos servidores que expongan reescritura de texto en chino a traves de un endpoint HTTP.
- **Evaluacion de calidad de texto en castellano**: no es un caso valido por ser modelo solo en chino; no se recomienda su uso en otros idiomas.

## Benchmarks y rendimiento

La model card proporciona una comparativa interna de la propia familia rewrite3 en seis prompts, con la metrica JEV (probabilidad de mala calidad; menor es mejor) y otras metricas de copia y desviacion.

| Formato | JEV ↓ | Desviacion ↑ | Copia maxima (caracteres) ↓ | Copia total ↓ | Longitud media | Muestras largas | Tiempo medio |
|---|---:|---:|---:|---:|---:|---:|---:|
| FP8 (W8A8) | 0,0966 | 0,844 | 31,2 | 54,2 | 1036 | 3/6 | 71 s |
| IQ4_XS (GGUF) | 0,0982 | 0,767 | 25,2 | 86,0 | 1007 | 0/6 | 41 s |
| NVFP4 (W4A4) | 0,1016 | 0,804 | 25,5 | 70,2 | 944 | 0/6 | 43 s |

El autor prioriza FP8 > IQ4_XS > NVFP4 para produccion. El BF16 (este repo) no tiene evaluacion propia en esta tabla y actua como referencia de calidad. No se han publicado resultados de benchmarks externos (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- **VRAM estimada (inferencia)**:
  - BF16 (54,7 GB de pesos): aproximadamente 60-70 GB de VRAM en funcion del KV cache.
  - FP8 (35,9 GB): aproximadamente 40-48 GB de VRAM.
  - NVFP4 (19,7 GB): aproximadamente 24-30 GB de VRAM (mejor en GPUs Blackwell).
  - IQ4_XS (15,5 GB): aproximadamente 18-22 GB de VRAM.
- **GPU recomendadas**: A100 80 GB o H100 H200 para BF16/FP8; RTX 4090 (24 GB) para IQ4_XS o NVFP4.
- **Cabe en GPU de consumo**: si, con IQ4_XS y NVFP4 en GPUs de 24 GB.
- **Opciones de despliegue**: vLLM >= 0.28 con `qwen3_5_mtp` como metodo de decodificacion especulativa; llama.cpp para las variantes GGUF (con `--spec-type draft-mtp` para activar MTP); el backend `bei-leng/rewrite` como capa de aplicacion.
- **Throughput**: la model card indica que IQ4_XS es "casi el doble de rapido" que FP8 (41 s frente a 71 s), con MTP activado.
- No se documentan latencias por token ni throughput en tokens/s.

## Comparativa con modelos similares

No disponible. La informacion proporcionada solo compara variantes de cuantizacion de la propia familia rewrite3. No se citan modelos comparables de la misma tarea (reescritura de novela web en chino).

## Limitaciones y advertencias

- Idioma unico: solo chino (`zh`). No apto para castellano ni otros idiomas.
- Dominio muy estrecho: reescritura de novela web en chino. Su rendimiento fuera de ese dominio no esta documentado.
- Riesgo de alucinacion y de "adicion de contenido": la model card advierte que ocasionalmente el modelo "anade contenido para cambiar la longitud" (alargan las muestras). Conviene fijar la longitud en el prompt.
- Restriccion de copia literal: el autor menciona una restriccion rigida de no copiar mas de 15 caracteres consecutivos; no obstante, la tabla muestra copia maxima de hasta 31,2 caracteres en un formato. El cumplimiento no es perfecto.
- Evaluacion con muestras muy pequenas (6 prompts), sin intervalos de confianza ni evaluacion externa.
- La licencia Apache 2.0 permite uso comercial, pero la model card no proporciona avisos legales sobre derechos de terceros en el corpus de novelas web empleado para el fine-tune.
- No se documentan sesgos de contenido; al ser un modelo especifico de reescritura, su produccion puede ser predeciblemente repetitiva si no se configura bien.
- El recuento de parametros no esta verificado; el tamano (54,7 GB) es coherente con 27 B en BF16.
- Las variantes NVFP4 y QQ4_K_M presentan recomendaciones del propio autor de no usarse ("no cabe en 16 GB; usar IQ4_XS").

## Enlaces

- Hugging Face del modelo (BF16): https://huggingface.co/aikexue170/rewrite3-27b-bf16
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Backend recomendado (GitHub): https://github.com/bei-leng/rewrite
- Variante FP8 (referencia en model card): https://huggingface.co/beileng/rewrite3-27b-fp8
- Variante IQ4_XS (referencia en model card): https://huggingface.co/beileng/rewrite3-27b-iq4xs
- Variante NVFP4 (referencia en model card): https://huggingface.co/beileng/rewrite3-27b-nvfp4
- Variante Q4_K_M (referencia en model card): https://huggingface.co/beileng/rewrite3-27b-q4km
