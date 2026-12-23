# muzerai/Kanana-2-o-1.3B-ARB

## Resumen

Kanana-2-o-1.3B-ARB es un experimento de investigación independiente, publicado por el usuario muzerai, que implementa un "puente residual de audio" (Audio Residual Bridge, ARB) sobre el modelo base Kanana-2-o-1.3B de Kakao. No es un modelo entrenado ni un checkpoint con pesos nuevos: es una intervención de activaciones en tiempo de inferencia que, sin reentrenar ni modificar los pesos originales, inyecta la representación de los tokens de audio de la capa 4 en la entrada de la capa 28 de un transformer de 32 capas.

El objetivo declarado es comprobar si esa transferencia de información acústica mejora las respuestas a preguntas habladas (spoken question answering) en coreano. El autor ejecutó 6.750 generaciones y sondas lineales por capa, y concluye con un resultado negativo: la ganancia observada en BF16 (+1,11 puntos porcentuales en 270 ítems, p=0,25 en McNemar exacto) no se sostiene al cambiar el prompt, al pasar a FP32 ni frente a controles aleatorios o barajados. El repositorio se publica como inferencia únicamente, marcado como experimental y con resultados negativos.

Su relevancia es metodológica más que de rendimiento: documenta con detalle un caso de estudio sobre cómo distinguir una mejora real de un artefacto de precisión o de selección de casos, e incluye código de hook, configuración y estadísticas reproducibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de 32 capas (modelo base Kanana-2-o-1.3B) con hook de intervención de activaciones ARB |
| Parametros totales | 1,3B (modelo base; el repositorio no contiene pesos) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el estudio evalúa BF16 y FP32) |
| Idiomas soportados | Coreano (ko) |
| Licencia | kanana-open-license (license: other) |
| Formato de pesos | No disponible: los pesos no se incluyen en el repositorio; el loader descarga el revision `5112669c1f031c13c2e648c23fdaaa6e33ad88e3` del modelo base |

## Arquitectura y entrenamiento

El modelo base es un transformer de 32 capas con atención completa en las capas 4 y 28. Sobre él, el hook ARB almacena la representación de los tokens de audio en la salida completa de la capa 4 y la suma a la entrada de la capa 28, antes de la RMSNorm. La inyección se define como Δᵢ = α · (‖hᵢ‖₂ / (‖zᵢ‖₂ + ε)) · zᵢ, con α = 0,03 y ε = 10⁻⁶, calculada en FP32 y reconvertida al dtype del modelo. Se aplica solo en prefill y solo a posiciones de tokens de audio; se omite si α = 0, si no hay tokens de audio o si el resultado no es finito.

No hay entrenamiento adicional, RLHF ni DPO: el autor lo describe explícitamente como training-free. El estudio incluye además sondas lineales sobre el encoder de audio, el proyector y las 32 capas del LLM. Los datos de evaluación son 270 WAV y 190 preguntas de voz sintética en coreano generada con `say` de macOS (voces Yuna y Sandy), con condiciones MPS, decodificación greedy, seed 42 y modo `no_think`. El autor advierte que el conjunto no constituye una evaluación de generalización independiente, ya que incluye variantes de hablante de las mismas preguntas y prompts modificados tras observar los fallos.

## Capacidades

- Respuesta a preguntas habladas en coreano (spoken question answering) sobre el modelo base con el hook ARB activo.
- Generación de texto en coreano heredada del modelo base Kanana-2-o-1.3B.
- Intervención de activaciones en tiempo de inferencia mediante hook configurable (capa origen 4, capa destino 28, α ajustable).
- Análisis de precisión BF16 frente a FP32 y comparación con controles aleatorios y barajados.
- Sondas lineales por capa para inspeccionar la información de audio representada.
- No dispone de tool calling, capacidades de agente, visión ni audio de salida documentadas.
- El autor indica que el hook se ha validado en generación con caché y batch 1; chunked prefill, streaming y procesamiento concurrente no están verificados.

## Casos de uso

- Reproducción de estudios de interpretabilidad: el repositorio permite ejecutar el hook ARB sobre el modelo base y comparar respuestas con y sin intervención, útil para investigadores que quieran replicar el protocolo o diseñar controles propios.
- Evaluación de metodología experimental: sirve como caso práctico para enseñar cómo separar una mejora genuina de artefactos de precisión numérica, prompt o selección de ejemplos, gracias a las tablas de BF16/FP32 y a los controles aleatorios y barajados.
- Análisis de representaciones de audio en LLMs: las sondas lineales por capa y las estadísticas publicadas permiten estudiar en qué capas se conserva información acústica en un modelo coreano de 1,3B.
- Docencia y formación en IA: el informe y las estadísticas agregadas son material didáctico para discutir resultados negativos y buenas prácticas de reporte.
- Desarrollo de hooks de intervención: el archivo `audio_residual_bridge.py` y `arb_config.json` sirven de plantilla para implementar inyecciones de activaciones en otros transformers con arquitectura similar.
- Auditoría de pipelines ASR + LLM: el estudio compara QA directo sobre audio (44,44 %) con ASR seguido de QA de texto (70,00 %), lo que resulta útil para dimensionar el coste y beneficio de un pipeline de dos etapas en aplicaciones de voz en coreano.
- No se recomienda como componente de producción: el propio autor concluye que no se ha establecido una mejora estable atribuible al ARB.

## Benchmarks y rendimiento

Resultados publicados por el autor en 270 ítems WAV (190 preguntas), MPS, greedy, seed 42, modo `no_think`, máximo 32 tokens de respuesta:

| Precisión | Prompt | Base | ARB | Diferencia | Error→Acierto | Acierto→Error |
|---|---|---:|---:|---:|---:|---:|
| BF16 | Original | 120/270 (44,44 %) | 123/270 (45,56 %) | +1,11 pp | 3 | 0 |
| BF16 | Modificado | 117/270 (43,33 %) | 114/270 (42,22 %) | −1,11 pp | 0 | 3 |
| FP32 | Original | 123/270 (45,56 %) | 122/270 (45,19 %) | −0,37 pp | 0 | 1 |
| FP32 | Modificado | 113/270 (41,85 %) | 113/270 (41,85 %) | 0,00 pp | 0 | 0 |

Controles y comparativas adicionales del estudio:

| Condición (prompt original, BF16) | Aciertos | Precisión |
|---|---:|---:|
| ARB aleatorio, 5 seeds | 121, 121, 122, 123, 122 | 44,81–45,56 % |
| ARB barajado, 3 seeds | 123, 122, 121 | 44,81–45,56 % |
| QA directo sobre audio (Base) | 120/270 | 44,44 % |
| QA sobre texto original sintético (Base) | 166/270 | 61,48 % |
| ASR del Base → QA de texto (Base) | 189/270 | 70,00 % |

Significación estadística reportada: McNemar exacto p = 0,25 para la comparación BF16 original; intervalo bootstrap al 95 % por pregunta para la diferencia de precisión [0,00; 2,56] pp. Los tres únicos ítems que pasaron de error a acierto en BF16 (`dev_045`, `holdout_yuna_035`, `v2q_001_sandy`) ya eran acertados por el Base en FP32, y el control barajado con seed 0 también los acertó, por lo que el autor no atribuye la mejora al uso de la representación de audio. No hay datos de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. Para un modelo de 1,3B en BF16 se sitúa en torno a 3–4 GB de pesos, y en FP32 alrededor de 6 GB, sin contar el encoder de audio ni el proyector.
- GPU recomendadas: el autor ha verificado la ejecución en MPS (Apple Silicon). El flag `--device cuda` está soportado en el código pero no se ha probado; las dependencias están fijadas para macOS y pueden requerir ajustes en CUDA.
- GPU de consumo: por tamaño, el modelo debería caber en GPUs de consumo con 8 GB o más en BF16, aunque no hay confirmación empírica en la documentación.
- Despliegue: el repositorio usa `transformers` con un hook de Python y un script `demo.py`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El estudio ejecutó 6.750 generaciones en MPS con greedy y 32 tokens máximos, pero no publica tiempos por token ni métricas de rendimiento.
- Requisitos de software: entorno virtual con `requirements.lock.txt`; el loader descarga automáticamente el modelo base si no existe `base_model/`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Estado | Notas |
|---|---|---|---|---|---|
| Kanana-2-o-1.3B-ARB (este) | 1,3B (base) | No disponible | kanana-open-license | Experimental, solo inferencia, sin pesos | Estudio de intervención de activaciones con resultados negativos |
| Kanana-2-o-1.3B (base) | 1,3B | No disponible | kanana-open-license | Modelo publicado por Kakao | Referencia directa; el ARB se aplica sobre él |
| Alternativas de 1,3B para QA de voz en coreano | No disponible | No disponible | No disponible | No disponible | No se han identificado comparables en la información proporcionada |

No hay datos de benchmarks comparativos frente a otros modelos en la información disponible.

## Limitaciones y advertencias

- Resultado negativo: el autor no ha establecido una mejora estable atribuible al ARB; las tres mejoras en BF16 son compatibles con azar y no se replican en FP32 ni con prompts modificados.
- El repositorio no contiene pesos: es un hook de inferencia que depende de descargar el modelo base Kanana-2-o-1.3B en un revision concreto.
- La evaluación usa voz sintética (voces Yuna y Sandy de `say` de macOS) y preguntas con variantes de hablante; no es una evaluación de generalización independiente.
- Los prompts modificados se redactaron después de observar los fallos, lo que introduce sesgo de selección.
- El hook solo se ha verificado en batch 1 con caché; chunked prefill, streaming y concurrencia no están probados.
- La ejecución en CUDA no está verificada y las dependencias están fijadas para macOS.
- La licencia `kanana-open-license` impone condiciones adicionales; debe revisarse el enlace de licencia antes de cualquier uso comercial.
- Riesgo de alucinación y sesgos: no documentados específicamente, pero aplican los del modelo base, no evaluados en este estudio.
- Reproducibilidad parcial: no se publican 262 de los 270 WAV ni los registros crudos de las 6.750 generaciones, las predicciones individuales de las sondas ni los arrays de características, por lo que el análisis posterior no puede reejecutarse íntegramente con el material público.
- El propio autor aclara que el proyecto es investigación personal independiente y no representa a Kakao ni cifras oficiales de Kanana.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/muzerai/Kanana-2-o-1.3B-ARB
- Modelo base Kanana-2-o-1.3B: https://huggingface.co/kakaocorp/kanana-2-o-1.3b
- Licencia del modelo base: https://huggingface.co/kakaocorp/kanana-2-o-1.3b/blob/5112669c1f031c13c2e648c23fdaaa6e33ad88e3/LICENSE
- Perfil del autor: https://huggingface.co/muzerai
- Informe de investigación (ruta en el repositorio): `results/controlled_audit_20261215/REPORT.md`
- Estadísticas agregadas: `results/controlled_audit_20261215/statistics.json`
- Protocolo experimental: `results/controlled_audit_20261215/protocol.json`
- Configuración de la matriz BF16: `results/controlled_audit_20261215/matrix_bf16_config.json`
- Predicciones de la evaluación inicial (540): `results/full_wav_eval_20261214/predictions.jsonl`
- Implementación del hook: `audio_residual_bridge.py`
- Configuración del hook: `arb_config.json`
- Script de demostración: `demo.py`
- Script de benchmark y loader: `benchmark.py`
- Diagrama de flujo Base/ARB: `docs/arb-flow.png`
