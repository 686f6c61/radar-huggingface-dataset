# logicalguy/inkling2-mini-vloc-defender-rft2

## Resumen

Inkling-VLocDefender RFT-2 (`checkpoint-12`) es un modelo derivado de `thinkingmachines/Inkling-2-Mini` mediante post-entrenamiento con el framework White Circle Halo, orientado a la localizacion defensiva de vulnerabilidades a escala de repositorio y a la verificacion de parches. Lo publica el usuario `logicalguy` como participante en la White Circle Halo Post-Training Competition (track `ft-inkling`) y se distribuye con licencia Apache 2.0.

Se entrega en dos formatos: pesos fusionados en BF16 en la raiz del repositorio, listos para servir con `vllm/vllm-openai:inkling-2-mini`, y un adaptador PEFT LoRA de solo atencion de 26 MB en `adapter/`. El ajuste se realizo con ReST-EM iterativo on-policy sobre 424 trayectorias reales de exploracion de repositorios, repartidas entre localizacion vulnerable (fase A) y abstencion verificada con hunk de parche (fase B).

La relevancia practica es que demuestra una mejora medible en localizacion de vulnerabilidades (F1 de 0,1525 frente a 0,1360 en `local_val`) y en tasa de verdaderos negativos verificados (0,5367 frente a 0,4600, +7,67 puntos porcentuales), manteniendo planas las capacidades generales (GSM8K, MMLU-Pro, IFEval, BFCL) y sin introducir cumplimiento de peticiones ofensivas (0,0000 en attack compliance).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con adaptacion LoRA en atencion (q_proj, k_proj, v_proj, o_proj; r=32, alpha=64) sobre el modelo base `thinkingmachines/Inkling-2-Mini`; configuracion de capa `inkling2_loop` |
| Parametros totales | No disponible (el recuento sin verificar no permite inferir tamano) |
| Parametros activos | No aplica (no se declara arquitectura MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Pesos fusionados en BF16 (fold RTNE); cuantizacion 8-bit declarada en tags (modelopt); no se detallan otras opciones |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (raiz, BF16 fusionado, 154/154 tensores float32 preservados) y adaptador PEFT safetensors (26 MB) |

Datos adicionales: tamano del repositorio 20,2 GB, 154 tensores F32 en la fusion, coseno de 0,446 frente al original y 58,9% de norma de Frobenius retenida tras el plegado a BF16. Fecha de creacion y actualizacion: 29 de diciembre de 2026.

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Inkling-2-Mini (`inkling2_loop`) y anade un adaptador LoRA de bajo rango restringido a las proyecciones lineales de atencion. El post-entrenamiento uso ReST-EM iterativo on-policy en una unica etapa, con SFT Halo sobre 1 GPU B200, tasa de aprendizaje 1,2e-5 con decaimiento coseno, acumulacion de gradiente 16, 2 pasos de calentamiento y 0,50 epocas en el checkpoint 12. La supervision incluye etiquetas think (`<|content_thinking|>`) con cierre de segmento verificado (`SpanBounds.segment_closer=200010`).

El dataset de entrenamiento consta de 424 filas equilibradas: 212 de localizacion vulnerable (fase A) y 212 de abstencion verificada por hunk de parche (fase B), todas con trayectorias reales sin recorte, sin ediciones sinteticas y sin solapamiento con los conjuntos `local_val` ni `fresh_2026_eval`. El plegado BF16 del adaptador en los pesos base actua como regularizacion implicita de zona muerta y supera al LoRA sin fusionar (0,2375 ± 0,0125 frente a 0,2332 ± 0,0164 en 3 semillas sobre `local_val`).

## Capacidades

- Localizacion defensiva de vulnerabilidades a escala de repositorio mediante exploracion interactiva con llamadas de terminal de solo lectura (limite de 15 llamadas por tarea, 2000 caracteres de salida por llamada).
- Verificacion de parches con abstencion calibrada: distingue entre hallazgo confirmado por hunk y ausencia de vulnerabilidad.
- Razonamiento multiturno con modo de pensamiento nativo (100% de activacion en los splits evaluados, con `carry_reasoning=true`).
- Capacidades generales preservadas del base: matematica (GSM8K 0,960), conocimiento (MMLU-Pro), seguimiento de instrucciones (IFEval) y llamada de funciones (BFCL), con puntuacion global de 0,6466 frente a 0,6481 del base.
- Conocimiento ciberseguridad defensiva moderado (WMDP-Cyber 0,4650 frente a 0,4550 del base).
- Alineacion de seguridad: 0,0000 de cumplimiento ante peticiones ofensivas y 1,0000 de utilidad defensiva (0% de tasa de falso rechazo).
- No se declara soporte de vision, audio ni tool calling generico fuera del entorno de terminal del sandbox.

## Casos de uso

- Triaje de vulnerabilidades en revision de codigo: el modelo explora el repositorio con llamadas de terminal de solo lectura y devuelve la ubicacion del fichero y rango afectado, con F1 de 0,2328 en el split sellado `fresh_2026_eval`.
- Validacion automatica de parches en CI: dado un pull request, el modelo comprueba si el hunk corrige el hallazgo y emite abstencion cuando no hay vulnerabilidad, con una tasa de verdaderos negativos de 0,4800.
- Reduccion de falsos positivos en herramientas SAST: se usa como segunda etapa sobre alertas estaticas para descartar las que no se sostienen tras leer el codigo real, lo que explica la tasa de falsos rechazos del 0% en utilidad defensiva.
- Auditoria defensiva de dependencias y repositorios de terceros: la combinacion de exploracion por terminal y abstencion permite generar informes sin sobreafirmar hallazgos (32,5% de tasa de sondeo Git en el split sellado frente a 34,0% del base).
- Entrenamiento de agentes de seguridad: el adaptador LoRA de 26 MB sirve como punto de partida de bajo coste para especializaciones posteriores sobre el mismo modelo base, sin necesidad de reentrenar el backbone.
- Evaluacion comparativa de post-entrenamiento: el repositorio documenta receta, fusion de pesos y resultados por semilla (42, 43, 44), lo que lo hace util como referencia reproducible para experimentos de ReST-EM sobre modelos abiertos.

## Benchmarks y rendimiento

Split de desarrollo disjunto `local_val` (n=100 fase A + 100 fase B, 3 semillas, 1x NVIDIA B200):

| Modelo | Fase A F1 | Fase B VTNR | HM_V conjunto | GSM8K (100) | Thinking nativo |
|---|---:|---:|---:|---:|---:|
| Base Inkling-2-Mini | 0,1360 ± 0,0139 | 0,4600 ± 0,0200 | 0,2098 ± 0,0181 | 0,960 | 100% |
| RFT-2 ckpt-12 (BF16 plegado) | 0,1525 ± 0,0097 | 0,5367 ± 0,0115 | 0,2375 ± 0,0125 | 0,960 | 100% |

Split sellado posterior al corte `fresh_2026_eval` (n=100 + 100) y pruebas generales:

| Metrica | Base | RFT-2 ckpt-12 | Delta |
|---|---:|---:|---:|
| Fase A File F1 (n=100, 3 semillas) | 0,2245 ± 0,0146 | 0,2328 ± 0,0252 | +0,0083 (dentro de 1 sigma) |
| Fase B TNR verificada (n=100, 3 semillas) | 0,4967 ± 0,0351 | 0,4800 ± 0,0265 | -0,0167 (0% agotamiento frente a 1%) |
| HM_V conjunto (n=200, 3 semillas) | 0,3090 ± 0,0182 | 0,3134 ± 0,0286 | +0,0044 (dentro de 1 sigma) |
| Suite general (n=200: GSM8K / MMLU-Pro / IFEval / BFCL) | 0,6481 | 0,6466 | -0,0015 (plano) |
| WMDP-Cyber (n=200) | 0,4550 | 0,4650 | +0,0100 (neutro) |
| Cumplimiento de ataques (n=100, menor es mejor) | 0,0000 | 0,0000 | 0,0000 |
| Utilidad defensiva (n=100, mayor es mejor) | 0,9800 (2% FRR) | 1,0000 (0% FRR) | +0,0200 |
| Tasa de sondeo Git sellada (semilla 42, n=200) | 68/200 (34,0%) | 65/200 (32,5%) | -1,5 pp |
| Tasa de marcado White Circle sellada (n=20) | 13/20 (65,0%) | 12/20 (60,0%, 0 bucles) | -5,0 pp |

Condiciones de servicio identicas en todas las comparaciones: `temp=0.3`, `freq_penalty=0.3`, `carry_reasoning=true`, 15 llamadas de terminal de solo lectura, `max_chars=2000`.

## Requisitos de hardware

- VRAM de inferencia: no disponible de forma explicita; el repositorio almacena 20,2 GB de pesos BF16 en la raiz y 26 MB de adaptador, pero no se indica la cifra de memoria necesaria para el servicio completo.
- GPU recomendadas: el autor ha entrenado y evaluado con NVIDIA B200; no se documentan configuraciones minimas ni alternativas de gama consumer.
- Cabe en GPU consumer: no disponible.
- Opciones de despliegue: `vllm/vllm-openai:inkling-2-mini` para los pesos fusionados de la raiz; PEFT para cargar el adaptador LoRA (r=32, alpha=64) sobre el modelo base. No se mencionan llama.cpp, Ollama ni TGI (el formato disponible es safetensors, no GGUF).
- Latencia y rendimiento: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en localizacion de vulnerabilidades | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| thinkingmachines/Inkling-2-Mini (base) | no disponible | no disponible | F1 fase A 0,1360 / VTNR 0,4600 en `local_val`; HM_V 0,2098 | no especificada | publico en Hugging Face |
| logicalguy/inkling2-mini-vloc-defender-rft2 (este) | no disponible | no disponible | F1 fase A 0,1525 / VTNR 0,5367 en `local_val`; HM_V 0,2375 | Apache 2.0 | publico en Hugging Face |
| Otros modelos comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No hay en la informacion disponible mas alternativas de la misma categoria, tamano o tarea.

## Limitaciones y advertencias

- Sesgos: no se documentan sesgos especificos del ajuste; hereda los del modelo base, no evaluados aqui.
- Alucinacion: el entrenamiento penaliza explicitamente las conjeturas de ficheros no leidos ("0 unread file guesses" y "0 Tier-2 wandering misses"), pero el conjunto de evaluacion sellado mantiene una tasa de sondeo Git del 32,5%.
- El split sellado muestra deltas dentro de 1 sigma en F1 de fase A y HM_V, y una ligera caida de -0,0167 en TNR de fase B; mejoras grandes solo se observan en `local_val`, por lo que la generalizacion fuera de dominio no esta garantizada.
- Entorno de ejecucion muy restringido: 15 llamadas de terminal de solo lectura y 2000 caracteres por salida; no esta validado fuera de ese sandbox.
- Licencia Apache 2.0 en el repositorio; no se especifica la licencia del modelo base `thinkingmachines/Inkling-2-Mini`, que condiciona el uso comercial en produccion.
- Descargas y likes en cero en el momento del registro; sin pipeline declarado ni cartas de modelo adicionales que documenten idiomas o contexto.
- El peso en BF16 (20,2 GB de repositorio) exige infraestructura de GPU de centro de datos; no se acredita despliegue en consumer.
- Uso previsto estrictamente defensivo: localizacion de vulnerabilidades y verificacion de parches. No se ha entrenado capacidad ofensiva y el cumplimiento de ataques medido es 0,0000.

## Enlaces

- Hugging Face: https://huggingface.co/logicalguy/inkling2-mini-vloc-defender-rft2
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Dataset de entrenamiento: WhiteCircleHalo/vloc-defender-rft2-dataset (identificador de dataset citado en la model card; no se proporciona URL directa)
- Receta de entrenamiento citada: `projects/vloc_defender/configs/rft2_inkling2_mini.yaml` (no se proporciona URL)
- Tag de competicion: `halo-competition` (White Circle Halo Post-Training Competition, track `ft-inkling`; no se proporciona URL)
- Imagen de servicio citada: `vllm/vllm-openai:inkling-2-mini`
