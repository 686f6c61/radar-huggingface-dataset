# medalion-tech/pl-med-red-flag-triage

## Resumen

`pl-med-red-flag-triage` es un clasificador de texto en polaco desarrollado por medalion-tech, orientado a la triaje preliminar de mensajes de pacientes y descripciones de síntomas en entornos clínicos. Devuelve una de cuatro clases de urgencia (`EMERGENCY_112_SOR`, `URGENT_TODAY`, `ROUTINE_VISIT`, `ADMIN_NON_CLINICAL`) y, de forma multi-etiqueta, detecta hasta ocho categorías de síntomas de alarma (*red flags*) como síndrome coronario agudo, ictus, anafilaxia o sepsis pediátrica.

Se distribuye como modelo ONNX cuantizado en W8A32 de 311,9 MB, pensado para ejecución en CPU sin dependencias de `torch` ni `transformers` en tiempo de inferencia, con una latencia mediana declarada de 56,1 ms a 4 hilos. El codificador base es `jhu-clsp/mmBERT-base`, un modelo multilingüe de arquitectura transformer. La relevancia actual radica en que propone un componente de *safety gate* determinista y de bajo coste computacional para sistemas de enrutamiento clínico, aunque el propio autor advierte de que es un artefacto de I+D entrenado solo con datos sintéticos y no un producto sanitario certificado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (base: `jhu-clsp/mmBERT-base`) con cabeza de clasificación de 4 clases y cabeza multi-etiqueta de 8 *red flags* |
| Parametros totales | No disponible (repo de 0,3 GB; el modelo base mmBERT-base no detalla parámetros en la información proporcionada) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventana del encoder `max_len = 384` tokens (`<bos>` + hasta 382 de contenido + `<eos>`); en inferencia, ventana deslizante con `window_stride = 256` y hasta `max_chunks = 16` (≈ 4 200 tokens) |
| Tipos de cuantizacion | W8A32 (pesos en 8 bits, activaciones en 32 bits) sobre ONNX |
| Idiomas soportados | Polaco (`pl`) |
| Licencia | Apache-2.0 (pesos y código); codificador base `jhu-clsp/mmBERT-base` bajo MIT |
| Formato de pesos | ONNX (runtime `onnxruntime`), 311,9 MB |

## Arquitectura y entrenamiento

El modelo parte del codificador `jhu-clsp/mmBERT-base` y añade cabezas de clasificación: una de cuatro clases de urgencia y otra multi-etiqueta de ocho categorías de *red flags* (`cardio_acs`, `neuro_stroke`, `resp_anaphylaxis`, `sepsis_pediatric`, `obgyn_emergency`, `psych_crisis`, `acute_abdomen_bleeding`, `trauma_poisoning`). La inferencia se realiza con ventana deslizante solapada (`window_stride = 256`, hasta 16 fragmentos) que preserva `<bos>` y `<eos>` en cada ventana y mantiene obligatoriamente la ventana final, lo que permite cubrir mensajes de varias páginas.

El entrenamiento se realizó exclusivamente sobre datos clínicos sintéticos en polaco, según declara el autor. La versión v4 equilibra los ejemplos largos (≥ 384 tokens: 295 de `EMERGENCY`, 231 de `ADMIN`, 231 de `ROUTINE`, 154 de `URGENT`) y aplica muestreo aleatorio de ventanas internas para reducir falsos positivos en mensajes administrativos extensos sin perder detección de eventos graves al final del texto. No se detallan en la información disponible el número total de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

Como innovación destacable, el sistema separa la salida neuronal (`neural_red_flags`, umbrales calibrados `per_flag_thr`) de una capa determinista de guardas clínicas (`guard_red_flags`, `guard_triggered`), con la unión en `red_flags`. Las guardas cubren casos como fiebre neonatal (< 90 días y ≥ 38,0 °C), neutropenia febril con quimioterapia activa o ANC < 1,0, y síndrome de cola de caballo (NICE NG127), con manejo de negaciones, atribución al paciente correcto y rechazo de números que no son temperaturas. Existe además un estado protector `UNCLASSIFIABLE_INPUT` para entradas vacías, caracteres invisibles, emojis o texto incoherente, que fuerza `needs_human_review = True` y bloquea respuestas administrativas automáticas.

## Capacidades

- Clasificación de urgencia en cuatro clases (`EMERGENCY_112_SOR`, `URGENT_TODAY`, `ROUTINE_VISIT`, `ADMIN_NON_CLINICAL`).
- Detección multi-etiqueta de ocho categorías de *red flags* clínicas, emitidas solo cuando la clase es `EMERGENCY_112_SOR` y se superan umbrales calibrados o se activa una guarda clínica.
- Estado protector `UNCLASSIFIABLE_INPUT` con marca `needs_human_review` para entradas no clasificables.
- Procesamiento de mensajes largos mediante ventana deslizante de hasta aproximadamente 4 200 tokens.
- Guardas clínicas deterministas para fiebre neonatal, neutropenia febril y síndrome de cola de caballo, con soporte de negaciones y atribución de síntomas.
- Salida con probabilidades calibradas (`urgency_probs`, `red_flag_probs`, `confidence`) y trazabilidad de la procedencia de cada *red flag* (neuronal o de guarda).
- Ejecución en CPU con ONNX Runtime, sin `torch` ni `transformers` en tiempo de inferencia.
- No se declaran capacidades de generación de texto, tool calling, agentes, visión ni audio: es un clasificador.

## Casos de uso

- **Triaje previo en portales de paciente**: el modelo clasifica mensajes entrantes en las cuatro clases de urgencia y marca *red flags*, permitiendo enrutar a `112`/SOR, a atención urgente del día o a consulta programada sin revisión manual inicial.
- **Barrera de seguridad (*fail-closed*) antes de un router de especialidades**: el autor lo plantea como etapa obligatoria previa a `pl-med-aos-specjalizacion-router`, de modo que ningún mensaje con posible emergencia llegue a un enrutador administrativo o de especialidad.
- **Detección de fiebre neonatal y neutropenia febril en formularios de síntomas**: las guardas clínicas escalan automáticamente casos de recién nacido con fiebre o pacientes oncológicos con neutropenia, incluso en mensajes mixtos que también contienen consultas administrativas.
- **Filtrado de mensajes administrativos en volumen**: con la ventana deslizante y el equilibrio de ejemplos largos, mensajes extensos sobre facturas, citas o recetas sin síntomas nuevos se clasifican como `ADMIN_NON_CLINICAL` sin falsos alarmes por longitud.
- **Protección frente a entradas basura en producción**: el estado `UNCLASSIFIABLE_INPUT` bloquea respuestas automáticas ante mensajes vacíos, con caracteres invisibles, emojis o texto incoherente, derivando a revisión humana.
- **Monitorización y auditoría de decisiones**: la separación entre `neural_red_flags` y `guard_red_flags`, junto con `guard_triggered` y las probabilidades calibradas, facilita registrar por qué se escaló cada caso en un sistema de trazabilidad clínica.
- **Despliegue en entornos con recursos limitados**: al ejecutarse en CPU con ONNX W8A32 y 56,1 ms de mediana a 4 hilos, es viable en servidores sin GPU o en infraestructura de un centro de atención primaria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento declarado es la latencia mediana de inferencia: `p50 = 56,1 ms` a 4 hilos de CPU, con un tamaño de artefacto de 311,9 MB.

## Requisitos de hardware

- **VRAM**: no aplica; el modelo está diseñado para CPU con ONNX Runtime W8A32. El artefacto ocupa 311,9 MB en disco.
- **GPU recomendadas**: no disponibles ni necesarias para el modo declarado; el autor no documenta despliegue en GPU.
- **GPU de consumo**: irrelevante para el caso de uso principal, ya que la inferencia es en CPU.
- **Opciones de despliegue**: ONNX Runtime (librería declarada, sin `torch` ni `transformers` en runtime). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un clasificador ONNX de este tipo.
- **Latencia y throughput**: latencia mediana de 56,1 ms a 4 hilos de CPU; el throughput no está disponible en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparaciones publicadas frente a otros clasificadores de triaje clínico en polaco. Como referencia estructural, el modelo se apoya en `jhu-clsp/mmBERT-base` (licencia MIT), pero no se ofrecen métricas comparativas con alternativas.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| `pl-med-red-flag-triage` | No disponible (base mmBERT-base) | 384 tokens por ventana; hasta ≈ 4 200 con ventana deslizante | Apache-2.0 (base MIT) | Hugging Face, ONNX |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- **Datos sintéticos**: entrenado y evaluado únicamente con datos clínicos sintéticos en polaco, no con datos prospectivos de EHR o SOR reales; el rendimiento en producción real no está validado.
- **No es producto sanitario**: carece de certificación CE y no sustituye la evaluación de un médico ni de un operador de emergencias.
- **Marco regulatorio**: su uso en la UE como sistema de triaje o priorización de pacientes puede cualificarse como SaMD bajo el Reglamento (UE) 2017/745 (MDR, art. 2.1 y anexo VIII regla 11) y como sistema de IA de alto riesgo bajo el EU AI Act (anexo III, punto 5, letra d), con obligaciones para proveedor (art. 16) y para el usuario (art. 26).
- **Idioma único**: solo polaco; no hay soporte declarado para otros idiomas.
- **Contexto limitado por ventana**: el encoder trabaja con 384 tokens por ventana; los mensajes muy largos dependen de la ventana deslizante y de hasta 16 fragmentos, con posible pérdida de información más allá de ese límite.
- **Riesgo de alucinación y falsos positivos/negativos**: al ser un clasificador, el riesgo se traduce en clasificaciones erróneas; el autor mitiga con guardas deterministas y umbrales calibrados, pero no se publican tasas de error.
- **Sesgos**: no se documentan análisis de sesgo; el entrenamiento sintético puede no reflejar la distribución real de expresión de síntomas.
- **Estado `UNCLASSIFIABLE_INPUT`**: bloquea respuestas automáticas y fuerza revisión humana, lo que puede incrementar la carga operativa en entradas mal formadas.
- **Licencia**: Apache-2.0 para pesos y código, con aviso `NOTICE` por la licencia MIT del codificador base; el uso comercial está permitido por licencia, pero sujeto a las obligaciones regulatorias sanitarias descritas.

## Enlaces

- Hugging Face: https://huggingface.co/medalion-tech/pl-med-red-flag-triage
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
- Aviso de licencias del repositorio: `NOTICE` en el repositorio de Hugging Face (referenciado en la model card)
- No se han encontrado otros enlaces (papers, blogs, repos o demos) en la información proporcionada.
