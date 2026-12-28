# Helsinki-NLP/opus-mt-tc-big-zls-itc

## Resumen
opus-mt-tc-big-zls-itc es un modelo de traducción automática neuronal desarrollado por el grupo Helsinki-NLP (Universidad de Helsinki), dentro de la familia OPUS-MT. Pertenece a los modelos de la serie "tc-big" (transformer, big), entrenados sobre corpora paralelos multilingües, y cubre las direcciones entre lenguas eslavas meridionales (búlgaro, croata, macedonio, serbio, esloveno y serbocroata) y lenguas itálicas (español, francés, italiano, portugués y rumano). Con aproximadamente 237 millones de parámetros, es un modelo de tamaño intermedio orientado a la traducción de alta calidad entre estos idiomas europeos de baja y media disponibilidad de recursos.

El modelo resuelve un problema clásico: la traducción entre lenguas eslavas meridionales y romances, una combinación con escasez de datos paralelos comparada con las grandes lenguas (inglés, español, francés). Al agrupar varios idiomas en un único modelo multilingüe, el entrenamiento aprovecha transferencia entre lenguas emparentadas y reduce la huella de despliegue frente a mantener un modelo por par de idiomas.

Es relevante porque ofrece licencia permisiva, tamaños de repositorio manejables (3,1 GB), compatibilidad con el ecosistema transformers y, según la model card, resultados publicados en flores101-devtest para las direcciones búlgaro→francés/italiano/portugués/rumano/español, entre otras, con BLEU entre 21,5 y 35,2 en las combinaciones notificadas.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Marian (transformer encoder-decoder seq2seq) |
| Parametros totales | ~237.255.701 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (pesos disponibles en safetensors, PyTorch y TF) |
| Idiomas soportados | bg, es, fr, hr, it, mk, pt, ro, sh, sl, sr (BCP47: sr_Cyrl, sr_Latn) |
| Licencia | apache-2.0 / cc-by-4.0 |
| Formato de pesos | safetensors, pytorch, tensorflow |

## Arquitectura y entrenamiento
El modelo emplea una arquitectura transformer encoder-decoder de Marian (la misma base que el resto de la familia OPUS-MT), implementada y entrenada mediante el toolkit Marian NMT y exportada al formato transformers. Con 237 millones de parámetros totales, se trata de la variante "big" de la familia tc-big, pensada para maximizar calidad de traducción a costa de un tamaño mayor que los modelos OPUS-MT estándar.

El modelo forma parte de los entrenamientos de la serie tc-big, que combinan grandes cantidades de datos paralelos procedentes de corpus OPUS y otros conjuntos multilingües. Los detalles concretos sobre número de tokens de entrenamiento, composición exacta del dataset y técnicas de refinamiento (como possible backtranslation o fine-tuning) no están disponibles en la información proporcionada. La model card oficial documenta resultados en flores101-devtest para varias direcciones desde lenguas eslavas meridionales hacia lenguas romances.

## Capacidades
- Traducción automática neural multilingüe entre lenguas eslavas meridionales (búlgaro, croata, macedonio, serbio, esloveno, serbocroata) y lenguas romances (español, francés, italiano, portugués, rumano).
- Generación de texto condicionada a la tarea de texto-tarea (text2text-generation) propia de los modelos seq2seq de Marian.
- Soporte de script latino y cirílico en serbocroata (sr_Cyrl, sr_Latn) según los metadatos.
- Una única instancia del modelo cubre múltiples pares de idiomas, lo que reduce el coste de despliegue en comparación con modelos monolingües per-pair.
- Conectividad con el ecosistema transformers (pipeline de traducción) y con los formatos safetensors, PyTorch y TensorFlow.
- No dispone de tool calling, capacidades de agente, visión, audio ni modo de razonamiento explícito; es un modelo puramente de traducción.

## Casos de uso
- Traducción de documentación técnica entre países de los Balcanes y mercados romances: el modelo permite traducir manuales y notas técnicas de búlgaro, croata o macedonio a español, francés o italiano en pipelines de localización.
- Subtitulado y post-edición en plataformas de streaming: sirve como motor de traducción automática de bajo coste para bienes audiovisuales entre lenguas eslavas meridionales y romances, con salida revisable por humanos.
- Atención al cliente en líneas de servicios regionales: por ejemplo, un operador que atiende consultas en serbio o esloveno y las traduce a español o italiano para agentes en plantilla.
- Procesamiento de contenido corporativo multilingüe (correos, informes internos): integrado en pipelines de categorización y archivado donde el texto debe normalizarse a un idioma común antes de otros procesos.
- Investigación lingüística comparada: uso del modelo para traducir corpus paralelos y evaluar diferencias gramaticales entre eslavo meridional y romance con flores101 como base de referencia.
- Despliegue en entornos con poca huella de memoria: con 237 millones de parámetros y pesos de 3,1 GB, puede servirse en una GPU de consumo o incluso en CPU mediante conversión a cuantizaciones (previa conversión a formatos compatibles), para traducciones por lotes sin necesidad de un acelerador.

## Benchmarks y rendimiento
Los siguientes resultados provienen de la model card del autor, evaluados sobre flores101-devtest (BLEU y chr-F). No están verificados oficialmente:

| Dirección | BLEU | chr-F |
|---|---|---|
| bul-fra | 34.4 | 0.6064 |
| bul-ita | 24.0 | 0.54135 |
| bul-por | 32.4 | 0.59322 |
| bul-ron | 27.1 | 0.55558 |
| bul-spa | 22.4 | 0.50962 |
| hrv-fra | 33.1 | 0.59349 |
| hrv-ita | 23.5 | 0.52980 |
| hrv-por | 30.2 | 0.57402 |
| hrv-ron | 25.9 | 0.53650 |
| hrv-spa | 21.5 | 0.50161 |
| mkd-fra | 35.2 | 0.60801 |
| mkd-ita | 23.9 | 0.53543 |
| mkd-por | 33.9 | 0.59648 |
| mkd-ron | 28.0 | 0.54998 |
| mkd-spa | 22.8 | 0.51079 |
| slv-fra | 31.5 | 0.58233 |
| slv-ita | 22.4 | 0.52390 |
| slv-por | 29.0 | 0.56436 |

No se han publicado en la información disponible resultados para otras direcciones (spa, ita, por, fra, ron) ni otras métricas (COMET, BLEU de sacreBLEU con otra tokenización). Tampoco se han publicado resultados para los idiomas serbio/serbocroata en el fragmento disponible.

## Requisitos de hardware
- Inferencia en precisión completa (fp32): aproximadamente 950 MB para pesos (237 M × 4 bytes), más activaciones; en la práctica, peso del repo completo 3,1 GB incluye múltiples formatos.
- Inferencia en fp16/bf16: aproximadamente 475 MB solo de pesos; encaja sin problema en GPUs de consumo.
- Cuantización a int8 (mediante conversión previa a formatos tipo GGUF/ONNX o cuantización dinámica en PyTorch): puede reducirse por debajo de 300 MB y ejecutarse en CPU.
- GPU recomendadas: cualquier GPU consumer reciente (RTX 3060, RTX 4070, RTX 4090) funciona con holgura; también A100, H100, L4 o T4 en despliegue de servidor.
- Cabe en consumer GPU (incluso en una GTX 1060 o superior con fp16) y en CPU con latencia mayor.
- Opciones de despliegue: transformers (pipeline de traducción), TensorFlow, ONNX (previa conversión), llama.cpp no aplica (no es un modelo GGUF publicado), vLLM/TGI no soportan directamente Marian con pipeline estándar; lo habitual es transformers con servidor propio o integración en pipelines batch.
- Latencia y throughput estimados: no disponibles en la información proporcionada. Al ser un transformer seq2seq de 237 M con decodificación autoregresiva, el throughput típico en GPU es del orden de decenas de frases por segundo con batch, pero esto no está respaldado por datos oficiales del modelo.

## Comparativa con modelos similares
| Modelo | Parámetros | Idiomas | Licencia | Observaciones |
|---|---|---|---|---|
| Helsinki-NLP/opus-mt-tc-big-zls-itc | ~237 M | 11 idiomas eslavo meridional+romance | apache-2.0 / cc-by-4.0 | Modelo multilingüe "big" para pares eslavo meridional-romance |
| Helsinki-NLP/opus-mt-tc-big-zls-eng | no disponible | eslavas meridionales → inglés | no disponible | Variante hacia inglés, no comparable en dirección |
| M2M-100 (Facebook, 418M) | ~418 M | 100 idiomas | MIT | Modelo multilingüe de mayor cobertura, pero de mayor tamaño y orientado a todos los idiomas |
| NLLB-200 (distilled 600M) | ~600 M | 200 idiomas | CC-BY-NC-4.0 | Cobertura mucho mayor pero licencia no comercial y mayor tamaño |
| OPUS-MT estándar (e.g., opus-mt-bg-es) | ~70-80 M | par único | MIT/apache | Modelos pequeños pero monolingües por par, no aprovechan agregación |

No se dispone de datos de benchmarks comparativos entre estos modelos en la información proporcionada. La ventaja del zls-itc frente a los OPUS-MT estándar es su carácter multilingüe agregado y el tamaño "big"; frente a M2M-100 y NLLB-200, tiene menor cobertura pero licencia permisiva y tamaño reducido. NLLB-200 incluye cláusula no comercial, lo que limita su uso en producción.

## Limitaciones y advertencias
- Sesgos conocidos derivados de los datos de OPUS (predominantemente textos públicos europeos); posibles sesgos de género, culturales y terminológicos.
- Riesgo de alucinación en contenido altamente especializado (términos técnicos, jurídicos o médicos poco representados en OPUS), con tendencia a traducciones literales o mal alineadas.
- La cobertura idiomática se limita a 11 idiomas (bg, es, fr, hr, it, mk, pt, ro, sh, sl, sr); no cubre otras lenguas eslavas ni dialectos.
- Restricciones de licencia: apache-2.0 y cc-by-4.0, permisivas para uso comercial, pero hay que revisar la model card oficial para determinar cuál aplica a cada peso/componente; en caso de duda, consultar con el autor.
- En documentos largos, al ser un modelo seq2seq clásico, pueden aparecer truncamientos o pérdidas de coherencia en oraciones muy largas; conviene segmentar por frase o párrafo.
- Modelo de fecha 2022 (última actualización del repositorio en 2026), por lo que puede quedar por detrás de modelos más recientes en calidad en pares concretos; evaluar en el dominio objetivo antes de sustituir motores actuales.
- La model card no detalla el número de tokens de entrenamiento ni la composición del dataset, lo que dificulta reproducir o auditar el modelo.
- Los benchmarks publicados no están marcados como verificados (verified=false en el model-index) y no cubren todas las direcciones; no deben tomarse como garantía de rendimiento en producción sin validación propia.

## Enlaces
- Hugging Face: https://huggingface.co/Helsinki-NLP/opus-mt-tc-big-zls-itc
- Repositorio OPUS-MT (Helsinki-NLP): no disponible en la información proporcionada
- Model card oficial del modelo: https://huggingface.co/Helsinki-NLP/opus-mt-tc-big-zls-itc/raw/main/README.md
- Referencia de la familia OPUS-MT: no disponible en la información proporcionada
- Dataset FLORES-101 (para replicar benchmarks): no disponible en la información proporcionada
