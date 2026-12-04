# hugeparrot/singing-forensics-binary-small

## Resumen

Singing Forensics: R20 binary compact model es un modelo de clasificacion binaria de audio orientado a forense de voz cantada (singing forensics), desarrollado por el usuario hugeparrot. Su tarea es discriminar entre audio bona fide (autentico) y audio spoof (falsificado o sintetizado) en el dominio del canto, un subconjunto del anti-spoofing de voz que resulta especialmente dificil por las caracteristicas acusticas del canto (vibrato, sostenimiento de notas, dinamica amplia).

El modelo es un student de 95.763.574 parametros (FP32, 383.540.845 bytes) construido sobre una arquitectura WavLM/Nes2Net con adaptacion de tarea de bajo rango (low-rank task adaptation) y continuacion con etiquetas duras (hard-label continuation). Se distribuye como un asset compacto de 0.4 GB que incluye unicamente el state final y la configuracion de runtime necesaria, sin estados de optimizador, logs ni modelos descartados.

Es relevante porque reporta metricas concretas sobre la vista X del corpus CtrSVDD (64.734 trials): EER de 9,579723%, AP bona fide de 0,897113800 y PR-AUC trapezoidal de 0,897108826. Su licencia es de uso exclusivamente investigador y sujeta a terminos de terceros, por lo que no es apto para produccion comercial sin revision legal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | WavLM/Nes2Net student con low-rank task adaptation (R18 physical low-rank) |
| Parametros totales | 95.763.574 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (audio; evaluacion por crops de 42/43) |
| Tipos de cuantizacion | no disponible (asset distribuido en FP32) |
| Idiomas soportados | zh, en |
| Licencia | research-use-and-upstream-terms (other) |
| Formato de pesos | no disponible (asset PyTorch FP32; no se especifica safetensors ni GGUF) |

## Arquitectura y entrenamiento

El modelo es un student compacto derivado de una linea de destilacion/adaptacion sobre arquitecturas WavLM y Nes2Net. Segun la model card, la lineage final usa adaptacion de tarea de bajo rango (low-rank task adaptation) con continuacion mediante etiquetas duras (hard-label continuation). El autor advierte explicitamente que este linaje final no debe describirse como destilacion directa exitosa del sistema de fusion R19.

La evaluacion se realiza con un esquema fijo de doble crop (42/43) sobre la media de logits crudos, lo que implica que el modelo procesa dos segmentos del audio de entrada y promedia las salidas antes de la decision binaria. No se especifica en la informacion disponible el numero de tokens de audio de entrenamiento, la composicion del dataset mas alla de CtrSVDD, ni si hubo RLHF/DPO (no aplicable en clasificacion binaria de audio). Tampoco se detalla el esquema de aumentacion de datos ni las tecnicas de regularizacion empleadas.

## Capacidades

- Clasificacion binaria de audio: distingue entre audio bona fide y spoof en el dominio del canto.
- Procesamiento de audio en formato WAV mediante el script de inferencia incluido (`p9_lightweight_r20_infer.py`).
- Soporte de doble crop fijo (42/43) para reproducir las metricas reportadas.
- Modo de cobertura (coverage mode) para archivos largos, aunque este modo no hereda las metricas X reportadas.
- Idiomas de trabajo: chino (zh) e ingles (en).
- No soporta tool calling, function calling, agentes ni razonamiento multi-step (es un clasificador, no un LLM).
- No dispone de modo thinking, vision ni audio generativo.

## Casos de uso

- Investigacion en anti-spoofing de canto: el modelo sirve como baseline reproducible sobre la vista X de CtrSVDD para comparar nuevos detectores de deepfakes cantados, gracias a sus metricas publicadas (EER 9,58%, PR-AUC 0,897).
- Evaluacion de sistemas de sintesis de voz cantada: permite medir la detectabilidad de audios generados por modelos TTS de canto, integrandose en pipelines de evaluacion de calidad y robustez de dichos sistemas.
- Auditoria de catalogos musicales: deteccion de grabaciones potencialmente sinteticas o manipuladas en archivos de audio largos mediante el modo de cobertura, aunque sin heredar las metricas X.
- Verificacion forense en entornos de investigacion academica: analisis de evidencia de audio cantado en estudios de autenticidad, siempre bajo licencia de uso investigador.
- Reproduccion de experimentos: el script de inferencia con `--sample-id` y `--threads` permite reproducir los dos crops y validar resultados frente a las metricas publicadas.
- Desarrollo de contramedidas: el modelo puede emplearse como atacante/detector de referencia para entrenar sistemas de proteccion contra suplantacion en contenido musical.
- Formacion y docencia: ejemplo compacto (0,4 GB) de pipeline de forense de audio para cursos de seguridad en biometria y audio.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto |
|---|---|---|
| EER | 9,579723% | CtrSVDD vista X (64.734 trials) |
| AP bona fide | 0,897113800 | CtrSVDD vista X |
| PR-AUC trapezoidal | 0,897108826 | CtrSVDD vista X |

No se han publicado resultados comparativos con otros modelos en la informacion disponible. El autor indica que la clasificacion binaria no tiene frame AP ni event mAP, y que estas son mediciones existentes, no un envio nuevo a un challenge.

## Requisitos de hardware

- VRAM estimada para inferencia: el asset FP32 ocupa 383.540.845 bytes (aproximadamente 0,36 GB de pesos), por lo que la VRAM necesaria es modesta, en torno a 1-2 GB incluyendo activaciones y buffers de audio.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; tarjetas consumer como GTX 1650, RTX 3050, RTX 4060 o superiores son suficientes.
- Cabe en GPU consumer: si, practicamente cualquier GPU consumer moderna.
- Tambien puede ejecutarse en CPU con `--threads 1` segun el comando de la model card, aunque la latencia sera mayor.
- Opciones de despliegue: el script propio `scripts/p9_lightweight_r20_infer.py` con PyTorch; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye comparaciones con otros modelos de anti-spoofing de audio ni con alternativas de la misma categoria (por ejemplo, sistemas AASIST, RawNet2 o variantes de WavLM para anti-spoofing), por lo que no es posible establecer una comparativa rigurosa sin inventar datos.

## Limitaciones y advertencias

- Licencia de uso exclusivamente investigador (`research-use-and-upstream-terms`): no apta para uso comercial sin revision de los terminos de terceros enlazados en la model card.
- El modelo solo ha sido evaluado sobre la vista X de CtrSVDD; su generalizacion a otros corpus, idiomas o condiciones acusticas no esta documentada.
- El modo de cobertura para archivos largos no hereda las metricas X reportadas, por lo que su rendimiento en ese escenario es desconocido.
- La decision se basa en la media de logits de dos crops fijos (42/43); usar otro esquema de segmentacion puede alterar los resultados.
- Riesgo de sesgo hacia las caracteristicas acusticas del corpus de entrenamiento (CtrSVDD), con posible degradacion en cantos de otros generos, idiomas o calidades de grabacion.
- Riesgo de falsos positivos y falsos negativos inherente a un EER de aproximadamente 9,58%, que no es despreciable en aplicaciones forenses reales.
- No se distribuyen datos de audio, secretos, logs ni estados de optimizador, lo que limita la reproducibilidad completa del entrenamiento.
- El autor advierte que este linaje no debe describirse como destilacion directa exitosa del sistema de fusion R19, lo que implica que su relacion con dicho sistema es de adaptacion, no de destilacion directa.

## Enlaces

- Hugging Face: https://huggingface.co/hugeparrot/singing-forensics-binary-small
- Terminos de terceros: https://huggingface.co/hugeparrot/singing-forensics-binary-small/blob/main/Singing_Forensics/THIRD_PARTY_TERMS.md
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
