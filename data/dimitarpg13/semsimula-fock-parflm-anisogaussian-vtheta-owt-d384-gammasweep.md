# dimitarpg13/semsimula-fock-parflm-anisogaussian-vtheta-owt-d384-gammasweep

## Resumen

`semsimula-fock-parflm-anisogaussian-vtheta-owt-d384-gammasweep` es un conjunto de ocho checkpoints de investigación (3.000 pasos de entrenamiento cada uno) de una arquitectura de lenguaje no-transformer denominada Fock-PARFLM v2.1 (FockMultiXiPARFLM), desarrollada por el autor independiente dimitarpg13 dentro del proyecto semsimula. El modelo sustituye el bloque de atención por una dinámica conservativa basada en mecánica lagrangiana: un potencial escalar aprendido V_theta gaussiano anisotrópico, condicionado por profundidad y multi-contexto, con regularización de acoplamiento de Fock y coeficiente de amortiguamiento gamma.

El modelo se entrenó sobre OpenWebText en inglés con dimensión oculta d=384 y L=16 capas. El repositorio contiene el barrido de ocho valores de damping (gamma entre 0,05 y 0,50) empleado para seleccionar el coeficiente óptimo antes del entrenamiento completo de 100.000 pasos. Su relevancia es experimental: documenta de forma explícita que el mínimo de perplejidad y el mínimo del residuo geodésico coinciden en gamma=0,100, e incluye una corrección posterior que retira la interpretación de las trayectorias como geodésicas.

No es un modelo listo para producción: la model card indica explícitamente que los checkpoints están apenas entrenados (PPL entre 244 y 632) y que el residuo geodésico medido no certifica el comportamiento geodésico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FockMultiXiPARFLM v2.1 (no-transformer, sin bloque de atención): potencial escalar lagrangiano V_theta gaussiano anisotrópico, condicionado por profundidad y multi-contexto; canales xi múltiples, registros virtuales, canal inverso, enrutamiento disperso, residual geodésico con métrica de Jacobi (Riemann) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (`en`) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | no disponible (librería PyTorch; tamaño del repositorio 7,4 GB, ocho checkpoints) |

## Arquitectura y entrenamiento

Fock-PARFLM v2.1 es un modelo de lenguaje de arquitectura propia sin bloques de self-attention. Cada capa propone una dinámica conservativa derivada de un potencial escalar V_theta que es una mezcla de gaussianas anisotrópicas de precisión de bajo rango, acotada y con gradiente analítico. El potencial está condicionado por la profundidad de la capa y por múltiples canales de contexto (multi-channel xi), e incorpora registros virtuales, un canal inverso, enrutamiento disperso y regularización de acoplamiento en espacio de Fock. El paso de capa se modela como una integración amortiguada de las ecuaciones de Newton en ese potencial, con un coeficiente de damping gamma; el residual geodésico se modela sobre la métrica de Jacobi inducida por el propio potencial, empleando residual de tipo Jacobi y análisis de geodésicas riemannianas.

El repositorio contiene ocho ejecuciones de 3.000 pasos, una por cada valor de gamma en {0,05; 0,10; 0,15; 0,20; 0,25; 0,30; 0,40; 0,50}, con d=384 y L=16, entrenadas sobre OpenWebText. No es un modelo final: servía para elegir gamma antes de un entrenamiento completo de 100.000 pasos a esa misma escala. No se documenta el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de preferencia (RLHF/DPO). Como referencia de contraste, la model card menciona un Fock-PARFLM completamente conservativo entrenado con el integrador CfC+BAOAB (sin canal inverso, OpenWebText, d=384, L=2, 32.500 pasos) cuyo paso de capa es exactamente el paso geodésico amortiguado de V_theta seguido de LayerNorm, con una deflexión de 0,0003.

## Capacidades

- Generación de texto autorregresiva en inglés, exclusivamente como modelo de investigación.
- Modelado de lenguaje de tipo energy-based con dinámica conservativa: el autor lo etiqueta como modelo de lenguaje conservativo y físico-informado.
- Interpretabilidad estructural: gradientes analíticos del potencial acotado, registros virtuales e enrutamiento disperso permiten inspeccionar la dinámica interna.
- Diagnóstico de geometría de estados ocultos: la ficha describe un residual geodésico de forma cerrada que compara la trayectoria de estados ocultos con la geodésica de la métrica de Jacobi del propio modelo.
- Analítica de barrido de hiperparámetros: los ocho checkpoints permiten analizar el efecto del damping gamma sobre la perplejidad y sobre el residual geodésico.
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso, visión, audio, multilingüismo ni modo de razonamiento explícito.

## Casos de uso

- Investigación en arquitecturas alternativas a transformers: el repositorio permite reproducir el barrido de gamma con d=384 y L=16 sobre OpenWebText y comparar el mínimo de perplejidad con el mínimo del residual geodésico.
- Estudio de dinámica lagrangiana aprendida en modelos de lenguaje: los checkpoints permiten medir el residual de deflexión geodésica por capa usando el gradiente analítico del potencial gaussiano anisotrópico.
- Validación de diagnósticos geométricos: sirve para calibrar la implementación del residual (el propio autor documenta en la corrección que el residuo, tal como está codificado, no puede detectar una geodésica en este régimen) frente a la trayectoria de referencia `geodesic_residual_calibration.py`.
- Exploración de modelos de energía con potencial acotado: los ocho valores de gamma permiten aislar el efecto del coeficiente de amortiguamiento sin cambiar la arquitectura.
- Reproducción de resultados de un paper: el repositorio se enlaza con el proyecto `semsimula-paper` y las notas complementarias sobre geodésicas con el integrador CfC+BAOAB.
- Prototipado académico de enrutamiento disperso y registros virtuales en sustitución de la atención, con un coste de entrenamiento de 3.000 pasos por candidato.

## Benchmarks y rendimiento

Solo se han declarado resultados de perplejidad en el split de validación de OpenWebText, no verificados (`verified: false`).

| Metrica | Dataset | Valor | Notas |
|---|---|---|---|
| Validation Perplexity | OpenWebText (validation) | 278,27 | gamma=0,10, mejor de 8 candidatos del barrido; barrido corto de 3.000 pasos, no es un modelo totalmente entrenado |

La model card añade que la perplejidad del conjunto de los ocho checkpoints oscila entre 244 y 632, y que el residual geodésico medio R barra de 0,671 a 1,540, con 4 de 8 checkpoints por debajo del nulo (el mejor, 0,671, con gamma=0,100). También indica que gamma_geo se agrupa en torno a 0,96–0,98 de forma independiente del gamma de entrenamiento, lo que el autor atribuye a un artefacto del diagnóstico.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. La model card no publica el número de parámetros; el repositorio ocupa 7,4 GB con los ocho checkpoints completos, por lo que el tamaño por checkpoint no se puede derivar con fiabilidad (incluye pesos, optimizador y posiblemente estados de entrenamiento).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no disponible. La librería declarada es PyTorch, pero la arquitectura no-transformer no tiene soporte documentado en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. El autor no publica comparaciones contra modelos de la misma categoría, y la muestra contiene ocho checkpoints del mismo modelo (barrido de gamma) en lugar de arquitecturas distintas.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| semsimula-fock-parflm-anisogaussian-vtheta-owt-d384-gammasweep | no disponible | no disponible | PPL 278,27 en OpenWebText val (mejor de 8, 3.000 pasos) | CC-BY-4.0 | Hugging Face, repo 7,4 GB |
| Fock-PARFLM conservativo CfC+BAOAB (d=384, L=2, 32.500 pasos) | no disponible | no disponible | Deflexión de 0,0003; perplejidad no indicada | no disponible | mencionado en notas complementarias del paper |
| Alternativas de misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No es un modelo final: la model card lo define como el barrido diagnóstico de 3.000 pasos para elegir gamma; la perplejidad de los checkpoints va de 244 a 632.
- El autor retira explícitamente la lectura del barrido como demostración de trayectorias geodésicas y la descripción del checkpoint que minimiza R como "geométricamente fiel" en términos absolutos.
- El residuo geodésico, tal como está codificado, no puede detectar una geodésica en este régimen: omite el término de reparametrización (∇V · ẋ / (E − V))·ẋ y congela E en la capa 0; R barra entre 0,671 y 1,540 con 4 de 8 checkpoints por debajo del nulo.
- El valor de gamma_geo (0,96–0,98) es un artefacto del diagnóstico, no una propiedad del modelo; la calibración sobre una geodésica amortiguada conocida devuelve gamma_geo = 0,93 / 0,82 / 0,75 para dampings reales de 0,05 / 0,10 / 0,30.
- Los checkpoints son tan cortos (3.000 pasos) que la geometría medida está cerca de la inicialización, lo que limita cualquier conclusión sobre el comportamiento entrenado.
- Idioma e idoneidad: solo dato para inglés; no hay evaluaciones de sesgo, alucinación ni robustez distintas de la perplejidad.
- Licencia CC-BY-4.0: exige atribución; no se documentan términos adicionales ni restricciones específicas para uso comercial en la información disponible.
- No se publica el número de parámetros, el contexto soportado, el formato de pesos ni herramientas de despliegue estándar, lo que dificulta estimar coste y latencia de producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/dimitarpg13/semsimula-fock-parflm-anisogaussian-vtheta-owt-d384-gammasweep
- Repositorio base de la arquitectura (V_theta gaussiano anisotrópico con regularización de Fock): https://huggingface.co/dimitarpg13/semsimula-fock-parflm-anisogaussian-vtheta
- Proyecto del paper (incluye el script de calibración del residuo geodésico): https://github.com/dimitarpg13/semsimula-paper
- Script de calibración: https://github.com/dimitarpg13/semsimula-paper/blob/main/notebooks/conservative_arch/scaleup/geodesic_residual_calibration.py
- Notas complementarias sobre geodésicas con el integrador CfC+BAOAB: https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/Geodesic_Experiments_with_CfC_BAOAB.md
- Dataset de entrenamiento: https://huggingface.co/datasets/Skylion007/openwebtext
