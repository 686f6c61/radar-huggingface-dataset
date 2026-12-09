# Avifenesh/Nemotron-3.5-Lightning-30B-A3B-Tether

## Resumen

Nemotron-3.5-Lightning-30B-A3B-Tether es un modelo borrador (drafter) de decodificación especulativa desarrollado por Avifenesh para el modelo objetivo nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16, en el marco de la competición White Circle Halo Post-Training Competition (pista ft-nemotron). No es un modelo generativo autónomo: es un componente auxiliar de 85,16 millones de parámetros que propone tokens candidatos para que el modelo grande los verifique, acelerando así la inferencia sin alterar la distribución de salida (decodificación sin pérdida).

Su innovación principal es una arquitectura de cuatro capas en bloque paralelo que no mantiene caché KV ni caché SSM propia: lee directamente las cachés NoPE-GQA paginadas y congeladas del modelo objetivo en las cuatro capas de atención completa superiores (índices 19, 26, 33 y 42) mediante atención cruzada de copia cero. Además, proyecta los K slots del borrador a través del lm_head congelado del objetivo y restringe los candidatos a las 64 filas más probables (344 KB frente a 704 MB del vocabulario completo), reduciendo el tráfico de memoria HBM en un factor de 2.048.

El modelo es relevante porque demuestra que un borrador de tamaño muy reducido puede superar en velocidad a los borradores publicados por NVIDIA (DSpark-BF16 de 570M y el MTP de 1,30B) manteniendo una tasa de aceptación alta (tau = 3,912) y sin consumir bloques KV adicionales (retiene el 96,9 %). Está publicado con licencia NVIDIA Open Model License y formato safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de 4 capas en bloque paralelo con atención cruzada a la caché KV del objetivo (_TargetKvCrossAttention) y celda de retroalimentación de tokens (_TokenFeedbackCell) |
| Parametros totales | 85.157.376 (162,42 MiB en BF16, 61 tensores) |
| Parametros activos | No aplica (no es MoE; el modelo objetivo sí es MoE 30B-A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16) |
| Idiomas soportados | no disponible |
| Licencia | nvidia-open-model-license |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El borrador es un transformer de 4 capas en bloque paralelo que genera K tokens candidatos por paso. En lugar de mantener su propia caché KV o SSM, realiza atención cruzada de copia cero sobre las cachés NoPE-GQA paginadas del modelo objetivo en las capas [19, 26, 33, 42], usando flash_attn_varlen_func o SDPA. Para la propuesta de tokens, proyecta los K slots una sola vez a través del lm_head congelado del objetivo, selecciona las 64 filas candidatas más probables y refina secuencialmente los slots 1..K-1 a partir de la representación del token anterior mediante _TokenFeedbackCell. El repositorio incluye también un brazo de ablación (arm2_dual_state_ssm_gqa_tf.safetensors, 106,15M parámetros, 81 tensores) que añade lectura de estados recurrentes Mamba-2 en las capas [18, 25, 32, 41] junto a la GQA, con emparejamiento "preceding".

El entrenamiento se realizó con el dataset Avifenesh/nemotron-tether-onpolicy-multidomain, descrito como on-policy y multidominio (prosa, código, agentic y estructurado). No se especifica en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO. La innovación técnica destacable es la eliminación total de caché KV/SSM adicional (0,00 bytes) y de tablas de proyección de vocabulario (0 tablas extra), frente a los 256+ MiB de tablas Markov de otros borradores.

## Capacidades

- Generación de tokens candidatos para decodificación especulativa sobre el modelo objetivo Nemotron-3.5-Lightning-30B-A3B-BF16.
- Decodificación sin pérdida: la verificación por el modelo objetivo preserva la distribución de salida original.
- Propuesta de bloques de K tokens con refinamiento secuencial mediante retroalimentación de tokens.
- Selección restringida al Top-64 del vocabulario del objetivo, con 2.048x menos tráfico de memoria HBM.
- Cero consumo adicional de bloques KV (retiene el 96,9 % de los bloques disponibles).
- Compatibilidad con vLLM (halo:vllm-0.32.0) y con el verificador standalone de Halo.
- No es un modelo de chat, razonamiento, código ni visión por sí mismo: su función es exclusivamente acelerar la inferencia del modelo objetivo.

## Casos de uso

- Servicio de inferencia de alto rendimiento: desplegar el modelo objetivo en vLLM con este borrador para aumentar el throughput en producción, con una ganancia media de 1,296x sobre decodificación autorregresiva simple en la matriz de 116 celdas.
- Escenarios de alta concurrencia: con C >= 48 peticiones simultáneas mantiene una ventaja de 1,203x (dinámico) o 1,269x (estático K=2, pico de 3.712 tok/s), adecuado para APIs con muchos usuarios concurrentes.
- Despliegue con memoria limitada: al no reservar caché KV propia, permite servir el modelo objetivo en GPUs donde un borrador convencional consumiría bloques valiosos (retiene el 96,9 % frente al 75-82 % de los borradores de NVIDIA).
- Generación de código en pipelines: el dominio "code" forma parte de la matriz de evaluación, por lo que el borrador está validado en cargas de trabajo de generación de código.
- Flujos agénticos multi-turno: evaluado en configuraciones de 1 a 4 turnos y en el dominio "agentic", adecuado para asistentes que encadenan llamadas a herramientas.
- Salidas estructuradas: el dominio "structured" está incluido en la evaluación, útil para generación de JSON, SQL u otros formatos con esquema fijo.
- Verificación y benchmarking de decodificación especulativa: el repositorio incluye scripts de verificación standalone (nemotron_dual_state_verify.py) para medir tasas de aceptación y latencia en entornos controlados.

## Benchmarks y rendimiento

Matriz de 116 celdas en halo:vllm-0.32.0, 1x RTX PRO 6000 Blackwell 96 GB, con C en {1, 2, 4, 8, 16, 32, 48, 64, 96, 128}, P en {64, 512, 2048, 8192}, turnos 1..4 y 4 dominios:

| Brazo de servicio | Parametros | Geomean 116 celdas (tok/s) | Aceleracion vs plain | Bloques KV (% retenido) | Geomean C >= 48 |
|---|---:|---:|---:|---:|---:|
| Tether (dinamico 1-16:3, 17-128:2) | 85,2M | 688,83 | 1,296x | 1.919 (96,9 %) | 1,203x |
| Tether Dual-State (ablacion) | 106,2M | 682,54 | 1,284x | 1.915 (96,7 %) | 1,193x |
| Tether (estatico K=2) | 85,2M | 679,80 | 1,279x (116/116 victorias) | 1.938 (97,9 %) | 1,269x (pico 3.712 tok/s) |
| DSpark-BF16 de NVIDIA (ajustado) | 570M | 666,89 | 1,255x | 1.632 (82,4 %) | 0,693x |
| MTP Release de NVIDIA 1,30B (K=1) | 1.300M | 634,90 | 1,195x | 1.484 (75,0 %) | 1,185x |
| DFlash-BF16 de NVIDIA (ajustado) | 570M | 556,25 | 1,047x | 845 (42,7 %) | 0,734x |
| vLLM plain (sin decodificacion especulativa) | — | 531,44 | 1,000x | 1.980 (100,0 %) | 1,000x |

Verificación eager standalone en halo:blackwell-1.3.0 (3 repeticiones, 16 prompts disjuntos x 128 tokens, temperature=0.0): 81,818 ± 0,529 tok/s (2,016x frente a 40,585 ± 0,158 tok/s en autorregresivo simple, con tau = 3,912 tokens aceptados de media).

## Requisitos de hardware

- VRAM del borrador: 162,42 MiB en BF16 (model.safetensors); 202,47 MiB para el brazo de ablación Dual-State.
- VRAM total: la del modelo objetivo Nemotron-3.5-Lightning-30B-A3B-BF16 más 162,42 MiB del borrador; no requiere bloques KV adicionales.
- GPU validadas: 1x RTX PRO 6000 Blackwell 96 GB (entorno de referencia de los benchmarks).
- GPU recomendadas: cualquier GPU con memoria suficiente para el modelo objetivo de 30B (A100 80 GB, H100, H200, RTX PRO 6000 Blackwell); el borrador en sí cabe en cualquier GPU consumer.
- Despliegue: vLLM (halo:vllm-0.32.0) con serve_vllm_zero_kv; verificación standalone con nemotron_dual_state_verify.py.
- Latencia y throughput: 688,83 tok/s de geomean en la matriz de 116 celdas (dinámico) y pico de 3.712 tok/s con C >= 48 en configuración estática K=2.

## Comparativa con modelos similares

| Modelo | Parametros | Aceleracion (geomean) | Bloques KV retenidos | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| Tether (este modelo) | 85,2M | 1,296x | 96,9 % | nvidia-open-model-license | Hugging Face |
| DSpark-BF16 (NVIDIA) | 570M | 1,255x | 82,4 % | no disponible en la informacion | incluido en el ecosistema NVIDIA |
| MTP Release 1,30B (NVIDIA) | 1.300M | 1,195x | 75,0 % | no disponible en la informacion | incluido en el ecosistema NVIDIA |
| DFlash-BF16 (NVIDIA) | 570M | 1,047x | 42,7 % | no disponible en la informacion | incluido en el ecosistema NVIDIA |

Tether logra la mayor aceleración con el menor número de parámetros (6,7x menos que DSpark y 15,3x menos que el MTP de 1,30B) y el mayor porcentaje de bloques KV retenidos, lo que deja más memoria disponible para el modelo objetivo.

## Limitaciones y advertencias

- No es un modelo autónomo: solo funciona acoplado a nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16 (rev a9904d24bcc1d289a1950fa9d2b978c47cf903b9); no puede usarse con otros modelos objetivo.
- Dependencia de la implementación: requiere el runtime Halo y vLLM 0.32.0 (halo:vllm-0.32.0); no se documenta compatibilidad con llama.cpp, Ollama, TGI u otros motores.
- Resultados medidos en una única GPU (RTX PRO 6000 Blackwell 96 GB); el rendimiento en otras GPU no está verificado en la información disponible.
- La aceleración es modesta en el agregado (1,296x) y cae a 1,203x con alta concurrencia en el modo dinámico; el modo estático K=2 rinde mejor en C >= 48 (1,269x) pero peor en el agregado.
- Sin datos publicados de sesgos, alucinación o limitaciones idiomáticas propias; al ser un borrador verificado por el objetivo, la calidad de salida depende del modelo objetivo.
- Sin información sobre el volumen ni la composición del dataset de entrenamiento más allá de su carácter on-policy y multidominio.
- Licencia NVIDIA Open Model License: revisar sus términos para uso comercial y redistribución antes de desplegar en producción.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria independiente.

## Enlaces

- Hugging Face: https://huggingface.co/Avifenesh/Nemotron-3.5-Lightning-30B-A3B-Tether
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16
- Dataset de entrenamiento: https://huggingface.co/datasets/Avifenesh/nemotron-tether-onpolicy-multidomain
- Licencia NVIDIA Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
- Paper, blog, repositorio de código y demos: no disponibles en la información proporcionada.
