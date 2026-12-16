# davia1337/FonLume-4-ASR-2B

## Resumen

FonLume 4 ASR 2B es un adaptador de investigación para el modelo de reconocimiento automático del habla Cohere Transcribe 2.0, publicado por el usuario davia1337 bajo licencia Apache 2.0. No es un modelo completo, sino un conjunto de matrices de adaptación (16.777.216 coeficientes densos) que modifican las proyecciones de query y value de ocho capas de cross-attention del modelo base, manteniendo congelados el resto de pesos. Su objetivo es medir cuánto puede cambiar un reconocedor fuerte con un corpus pequeño y equilibrado de grabaciones en portugués e inglés.

El adaptador se entrenó sobre 4.096 clips (2.048 por idioma), equivalentes a 11,846 horas de audio procedente de FLEURS, MLS, AMI y un índice de voz propio. Los resultados son esencialmente neutros: de las seis comparaciones de habla limpia, los intervalos de confianza del 95% emparejados incluyen cero en todos los casos, con una recuperación de 16 errores de palabra en LibriSpeech test-other y un error adicional en MLS portugués. El autor recomienda explícitamente el modelo base para dictado cotidiano.

Su relevancia es metodológica más que de producto: documenta un experimento reproducible, con scripts de análisis, intervalos de confianza y ablaciones, sobre la eficacia real de adaptadores ligeros en ASR multilingüe, incluyendo un experimento de ruido que fracasó y queda documentado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador sobre transformer de cross-attention (base: Cohere Transcribe 2.0); se actualizan query y value en 8 capas de cross-attention |
| Parametros totales | 16.777.216 coeficientes densos entrenados (adaptador); pesos del backbone congelados |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Backbone de voz en 6 bits (MLX) en la demo; entrenamiento en BF16 |
| Idiomas soportados | Portugues (pt-BR) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Matrices de adaptador para MLX; requiere cargador personalizado (custom loader) |

## Arquitectura y entrenamiento

El adaptador actúa únicamente sobre las proyecciones de query y value de ocho capas de cross-attention del modelo base Cohere Transcribe 2.0, cuyos pesos permanecen congelados. El entrenamiento se realizó en BF16 durante tres épocas sobre 4.096 clips (2.048 por idioma), 11.846 horas en total, procedentes de FLEURS, MLS, AMI y el índice de voz davia1337/FonLume-4-Voice-Index. El portugués está dominado por audiolibros de cinco lectores estimados como brasileños; el inglés incluye reuniones de rol de AMI. La selección de checkpoint se hizo minimizando el WER macro sobre 128 clips de desarrollo en condiciones limpias y ruidosas; la rama entrenada solo con audio limpio ganó en el paso 256 de 384, con 108 errores de desarrollo frente a 109 del modelo base (diferencia de un solo error).

El experimento de ruido falló: la variante con vistas limpias y corrompidas y profesor congelado produjo un WER del 16,023% en EdAcc frente al 15,314% del base; un único clip aportó 122 de los 205 errores extra y, eliminándolo, quedaban aún 83 errores adicionales. Un experimento posterior de proyección acústica se detuvo antes de verificar los artefactos completos y queda excluido de la selección. Los benchmarks se ejecutaron en BF16 sobre ocho A100 SXM4 (primeras seis filas) y en MLX sobre un M4 Pro (últimas dos).

## Capacidades

- Reconocimiento automático del habla (transcripción) en portugués e inglés.
- Dictado de una sola locución con comparación directa entre modelo base y adaptador en la demo local.
- Evaluación en condiciones limpias y ruidosas (las filas ruidosas reutilizan grabaciones de FLEURS con 12 dB).
- Soporte de decodificación con normalización que conserva dígitos y acentos.
- Integración con MLX en Apple Silicon mediante cargador personalizado.
- No se documentan capacidades de tool calling, agentes, visión, audio generativo ni modo de razonamiento.

## Casos de uso

- Investigación sobre adaptadores ligeros en ASR: el repositorio permite reproducir el protocolo completo (índice de voz, scripts de análisis, intervalos de confianza) para evaluar cuánto cambia un reconocedor fuerte con pocos datos etiquetados.
- Dictado comparativo en Apple Silicon: la demo local graba una locución y ejecuta el modelo base y el adaptador sobre la misma grabación, útil para estudiar diferencias cualitativas sin repetir la entrada.
- Evaluación de robustez al ruido: las filas con 12 dB de FLEURS permiten medir si un adaptador mejora o degrada la transcripción en condiciones degradadas antes de desplegarlo.
- Análisis de dominios difíciles: los conjuntos NURC-SP y EdAcc (conversación espontánea, WER del 12,3% y 15,3%) sirven para estudiar el impacto de adaptadores en habla conversacional, mucho más dura que la lectura.
- Docencia y reproducibilidad: el informe técnico, el PDF y verify.py permiten auditar tablas y conclusiones en un curso o seminario de evaluación de modelos.
- Referencia negativa en ingeniería de modelos: documenta un caso donde un adaptador de 16,7 M de parámetros no supera al base, útil como ejemplo de criterios de aceptación (intervalos de confianza, regresiones limpias) en proyectos internos.

## Benchmarks y rendimiento

WER en porcentaje (menor es mejor). Cada fila usa el mismo audio, idioma, decodificación y normalización de referencia para ambos sistemas. Son repeticiones del proyecto, no envíos oficiales a leaderboards.

| Evaluacion | Clips | Base WER | FonLume 4 WER | Cambio en errores de palabra |
|---|---:|---:|---:|---:|
| FLEURS pt_br | 919 | 2,897 | 2,934 | +8 |
| FLEURS en_us | 647 | 3,644 | 3,679 | +5 |
| FLEURS pt_br, 12 dB | 919 | 3,162 | 3,107 | −12 |
| FLEURS en_us, 12 dB | 647 | 3,967 | 4,008 | +6 |
| MLS Portuguese test | 871 | 3,375 | 3,378 | +1 |
| LibriSpeech test-other | 2.939 | 2,944 | 2,914 | −16 |
| NURC-SP via Tarsila-ASR, shard 0 | 3.654 | 12,324 | 12,391 | +32 |
| EdAcc validation, shard 5 | 1.641 | 15,314 | 15,320 | +2 |

Intervalos de confianza del 95%: FLEURS ruidoso, cambio medio de −0,007 puntos con intervalo [−0,138; +0,090]; audiolibros en inglés [−0,066; +0,002] y en portugués [−0,040; +0,062] (solo diez lectores de test en portugués); conversaciones NURC-SP [−0,016; +0,148] y EdAcc [−0,111; +0,084]. Los seis primeros pares usaron BF16 en ocho A100 SXM4; los dos últimos, MLX en un M4 Pro.

## Requisitos de hardware

- Inferencia del adaptador: requiere el backbone Cohere Transcribe 2.0 (2B) más las matrices de adaptador; la VRAM concreta no está disponible en la documentación.
- La demo usa un backbone de voz cuantizado a 6 bits en MLX, pensado para Apple Silicon; el autor lo ejecutó en un M4 Pro.
- Entrenamiento y evaluación: BF16 sobre ocho A100 SXM4 (80 GB) para las seis primeras comparaciones.
- Despliegue: MLX con cargador personalizado (custom loader); no se documentan soportes para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER de referencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FonLume 4 ASR 2B (adaptador) | 16,7 M entrenados sobre backbone 2B | No disponible | FLEURS pt_br 2,934; LibriSpeech test-other 2,914 | Apache 2.0 | Hugging Face (MLX, cargador personalizado) |
| Cohere Transcribe 2.0 (base) | 2B (según nombre del modelo) | No disponible | FLEURS pt_br 2,897; LibriSpeech test-other 2,944 | No disponible en la información | Hugging Face |
| Tarsila-ASR | No disponible | No disponible | NURC-SP 12,324 (usado como referencia en la tabla) | No disponible | No disponible |

El adaptador no supera de forma consistente al base: mejora en LibriSpeech test-other y en FLEURS pt_br con 12 dB, y empeora ligeramente en el resto. Para dictado cotidiano, el modelo base sigue siendo la opción recomendada por el propio autor.

## Limitaciones y advertencias

- Los intervalos de confianza del 95% de las seis comparaciones de habla limpia incluyen cero: no hay evidencia de mejora estadísticamente significativa.
- El experimento de ruido fracasó (16,023% frente a 15,314% en EdAcc) y un experimento de proyección acústica quedó sin verificar; ambos están documentados como negativos.
- Datos de entrenamiento sesgados: portugués dominado por audiolibros de cinco lectores brasileños; inglés con reuniones de rol de AMI. Esto limita la generalización a habla regional, dictado espontáneo, code-switching y micrófonos diversos.
- El rendimiento en corpus completos y la independencia respecto a hablantes no vistos siguen siendo desconocidos; NURC-SP no exponía identificadores de sesión fiables y se agruparon clips contiguos de 50.
- El habla conversacional es sustancialmente más difícil que la lectura (WER del 12,3% y 15,3% en NURC-SP y EdAcc).
- El repositorio solo contiene los offsets de voz y su documentación; exige un cargador personalizado y no funciona con pipelines estándar sin adaptación.
- Las tasas de WER preceden a la edición de texto; el editor de texto es un componente separado.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Cohere Transcribe 2.0 tiene condiciones propias que deben verificarse antes de producción.
- Riesgo de alucinación y sesgos específicos no documentados en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/davia1337/FonLume-4-ASR-2B
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Colección FonLume 4: https://huggingface.co/collections/davia1337/fonlume-4-6b2096cc96a09ce3b5ced3a5
- Demo local: https://github.com/davi-1337/fonlume-3-demo
- Índice de voz (dataset): https://huggingface.co/datasets/davia1337/FonLume-4-Voice-Index
- Editor de texto: https://huggingface.co/davia1337/FonLume-4-Edit-3B
- Informe técnico: https://github.com/davi-1337/nexo-model/blob/main/research/fonlume4/paper.md
- PDF: https://github.com/davi-1337/nexo-model/blob/main/research/fonlume4/paper.pdf
- Script de verificación: https://github.com/davi-1337/nexo-model/blob/main/research/fonlume4/verify.py
- Scripts de análisis: https://github.com/davi-1337/nexo-model/tree/main/lab/fonlume4/speech_analysis
