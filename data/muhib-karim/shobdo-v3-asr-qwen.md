# muhib-karim/shobdo-v3-asr-qwen

## Resumen
Shobdo-ASR-v3-Qwen (`muhib-karim/shobdo-v3-asr-qwen`, version `3.0.0-alpha.1`) es un adaptador LoRA PEFT sobre el modelo base `Qwen/Qwen3-ASR-1.7B` de Alibaba Qwen Team, orientado al reconocimiento automático del habla (ASR) en bengalí y en habla code-mixed bengalí-inglés. Forma parte del ecosistema multi-arquitectura Shobdo v3.5 del mismo autor, que busca aportar una alternativa no basada en Whisper al ASR en bengalí.

El adaptador se distribuye en formato PEFT (safetensors) con licencia Apache-2.0, heredando la del modelo base. El repositorio ocupa 2,6 GB, aunque el recuento de parámetros no está verificado y no se debe inferir el tamaño de los pesos a partir del tamaño del repo. El checkpoint evaluado como mejor (paso 250) reporta un WER compuesto del 46,31 % sobre cinco particiones bengalíes reservadas.

Su relevancia actual radica en que el bengalí es un idioma con poca cobertura en sistemas ASR comerciales y en que la propuesta explora una arquitectura alternativa (Qwen3-ASR) frente al dominio de Whisper, con evaluación sobre particiones con fuga cero compartidas con la familia Shobdo-ASR-v3.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA PEFT sobre `Qwen/Qwen3-ASR-1.7B` (modelo base de ASR de Qwen; arquitectura interna del base no detallada en la información disponible) |
| Parametros totales | No disponible (recuento sin verificar; no se debe inferir del tamaño del repo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Bengalí (`bn`) e inglés (`en`), incluyendo habla code-mixed |
| Licencia | Apache-2.0 (adaptador y código Shobdo v3; modelo base también Apache-2.0) |
| Formato de pesos | PEFT / safetensors (adaptador LoRA) |

## Arquitectura y entrenamiento
Se trata de un adaptador LoRA (PEFT) entrenado sobre el modelo de reconocimiento de voz `Qwen/Qwen3-ASR-1.7B`. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de ajuste como RLHF o DPO; la información disponible se limita a la naturaleza LoRA/PEFT del adaptador y a la identidad del modelo base.

La evaluación se realizó sobre cinco particiones bengalíes reservadas con fuga cero, las mismas empleadas por Shobdo-ASR-v3: `fleurs_bn_test`, `subakko_bd_test`, `subakko_noisy_5db`, `ben10_dialect_test` y `commonvoice_bn_test`, con 100 muestras cada una. El checkpoint seleccionado como mejor es el paso 250, con un WER compuesto del 46,31 %. No se documentan innovaciones técnicas adicionales (decodificación especulativa, atención lineal, etc.) en la información proporcionada.

## Capacidades
- Reconocimiento automático del habla en bengalí (`bn`) e inglés (`en`).
- Transcripción de habla code-mixed bengalí-inglés.
- Evaluación con métricas WER y CER sobre múltiples dominios (FLEURS, Subakko, Common Voice, dialectos).
- Funcionamiento como adaptador LoRA sobre el modelo base Qwen3-ASR-1.7B, lo que permite cargarlo junto con el base mediante la librería `peft`.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión, audio generativo ni modo de pensamiento.

## Casos de uso
- Transcripción de audio en bengalí para aplicaciones de subtitulado: el adaptador puede convertir grabaciones en texto bengalí sobre el modelo base Qwen3-ASR-1.7B, adecuado para contenido de vídeo o podcast en bengalí.
- Atención al cliente en bengalí: transcripción de llamadas o mensajes de voz para su posterior procesamiento, aprovechando el soporte de habla code-mixed bengalí-inglés frecuente en entornos urbanos de Bangladés y Bengala Occidental.
- Evaluación comparativa de arquitecturas ASR: sirve como referencia no-Whisper dentro del ecosistema Shobdo v3.5 para comparar WER/CER frente a modelos basados en Whisper sobre las mismas particiones.
- Investigación en ASR de bajos recursos: útil para estudiar el ajuste LoRA de modelos Qwen3-ASR en idiomas con poca cobertura, reutilizando las particiones de evaluación con fuga cero.
- Transcripción de audio ruidoso: el checkpoint incluye evaluación en `subakko_noisy_5db` (WER 59,58 %), lo que permite caracterizar su comportamiento en condiciones de ruido de 5 dB SNR.
- Procesamiento de corpus dialectales: aunque con rendimiento limitado (WER 92,26 % en `ben10_dialect_test`), puede emplearse para analizar el comportamiento del modelo en variedades dialectales del bengalí.

## Benchmarks y rendimiento
Resultados publicados en la model card para el checkpoint del paso 250 (WER compuesto 46,31 %):

| Particion | WER | CER | N |
|---|---|---|---|
| `fleurs_bn_test` | 31,70 % | 11,25 % | 100 |
| `subakko_bd_test` | 35,55 % | 12,60 % | 100 |
| `subakko_noisy_5db` | 59,58 % | 28,07 % | 100 |
| `ben10_dialect_test` | 92,26 % | 53,24 % | 100 |
| `commonvoice_bn_test` | 35,59 % | 14,30 % | 100 |

No se han publicado resultados comparativos frente a otros modelos en la información disponible.

## Requisitos de hardware
- VRAM estimada: no disponible. El recuento de parámetros no está verificado y no debe inferirse del tamaño del repositorio (2,6 GB).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: el adaptador se carga con la librería `peft` sobre `Qwen/Qwen3-ASR-1.7B`; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Shobdo-ASR-v3-Qwen (este) | No disponible (LoRA sobre Qwen3-ASR-1.7B) | No disponible | WER compuesto 46,31 % en 5 particiones bn | Apache-2.0 | Hugging Face (0 descargas, 0 likes) |
| Shobdo-ASR-v3 | No disponible | No disponible | No disponible en la información proporcionada | Apache-2.0 (según referencia al código Shobdo) | Referenciado en la model card |
| Qwen/Qwen3-ASR-1.7B (base) | 1,7B (según nombre del modelo) | No disponible | No disponible en la información proporcionada | Apache-2.0 | Hugging Face (modelo base) |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada, por lo que no se puede establecer una comparación cuantitativa.

## Limitaciones y advertencias
- Rendimiento muy bajo en dialectos: WER del 92,26 % y CER del 53,24 % en `ben10_dialect_test`, lo que desaconseja su uso en variedades dialectales sin ajuste adicional.
- Degradación notable con ruido: WER del 59,58 % en `subakko_noisy_5db` frente al 35,55 % en `subakko_bd_test` sin ruido.
- Evaluación limitada: cada partición tiene solo 100 muestras, por lo que las métricas tienen una incertidumbre estadística considerable.
- Versión alpha: la model card la etiqueta como `3.0.0-alpha.1`, lo que sugiere que la API y los pesos pueden cambiar.
- Sin datos de sesgos, alucinación, contexto máximo ni cuantización en la información disponible.
- Licencia Apache-2.0 permisiva para uso comercial, tanto del adaptador como del modelo base, siempre que se cumplan las condiciones de atribución.
- El recuento de parámetros no está verificado; no se deben sacar conclusiones de tamaño o VRAM a partir del tamaño del repositorio.
- No se documentan requisitos de hardware ni opciones de despliegue en producción.

## Enlaces
- Hugging Face: https://huggingface.co/muhib-karim/shobdo-v3-asr-qwen
- Modelo base: https://huggingface.co/Qwen/Qwen3-ASR-1.7B
- Repositorio de código Shobdo v3: `muhib-karim/shobdo` (referenciado en la model card; URL no disponible en la información proporcionada)
