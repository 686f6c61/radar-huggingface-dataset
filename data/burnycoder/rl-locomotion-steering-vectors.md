# BurnyCoder/rl-locomotion-steering-vectors

## Resumen

Este repositorio no contiene un modelo de lenguaje en sentido estricto, sino un conjunto de artefactos de investigación sobre interpretabilidad mecanicista en políticas de aprendizaje por refuerzo para locomoción. El autor, BurnyCoder, publica vectores de activación ("steering vectors") que se suman a la salida de la primera capa ReLU de un actor RL congelado entrenado con MuJoCo (Ant-v5 con SAC y HalfCheetah-v5 con TQC, ambos de Farama Minari), junto con controles, episodios numéricos e informes de resultados.

El objetivo es demostrar que una intervención causal simple —sumar un vector fijo de 256 dimensiones con una intensidad determinada— puede desplazar el comportamiento locomotor de una política congelada sin reentrenarla. El resultado destacado es que el vector lateral a intensidad -0,1 incrementa la velocidad media en el plano del suelo en el eje Y mundial en +0,402 m/s (IC 95% [0,308; 0,491]) en 30 pares de confirmación, reteniendo el 96,83% de la velocidad frontal.

Es relevante ahora porque ejemplifica una práctica emergente: publicar artefactos de evidencia reproducible (vectores, controles, auditorías estadísticas) en lugar de solo pesos, y porque documenta con rigor los límites de sus propias conclusiones, incluyendo fallos de confirmación, fragilidad estadística y confusión por la transformación de observaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política actor RL congelada (SAC para Ant-v5, TQC para HalfCheetah-v5) intervenida con vectores de activación de 256 dimensiones tras la primera ReLU |
| Parametros totales | No disponible (no se publican pesos; el repo ocupa 2,3 GB de artefactos) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (no es un modelo de lenguaje) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (documentación); el artefacto no procesa lenguaje |
| Licencia | No disponible; el autor indica que la licencia del checkpoint upstream no está resuelta y que Baukit no proporciona texto completo de licencia |
| Formato de pesos | Vectores de activación y episodios numéricos; los checkpoints upstream se referencian, no se redistribuyen |

## Arquitectura y entrenamiento

El artefacto se construye sobre dos políticas de control continuo entrenadas con algoritmos off-policy: Ant-v5 con SAC (Soft Actor-Critic) y HalfCheetah-v5 con TQC (Truncated Quantile Critics), ambas de Farama Minari en el entorno MuJoCo. No se realizó entrenamiento nuevo, clonación de comportamiento, imitación ni ajuste fino: la política permanece congelada y la única modificación es la suma de un vector fijo de 256 dimensiones a la salida de la primera capa ReLU del actor.

La metodología es de intervención causal: se selecciona un vector en validación, se fija su intensidad y se evalúa en cohortes de confirmación y auditoría con controles emparejados (vectores aleatorios con norma emparejada, vectores barajados y sesgos laterales). El autor documenta explícitamente las asunciones estadísticas del bootstrap percentil emparejado y de los rangos de comparación, y advierte que la transformación de observaciones usada para probar la hipótesis de rumbo (`clip(R clip(f))`) no equivale exactamente a una rotación física de las fuerzas de contacto, con una diferencia media relativa del 14,93% en la primera capa y del 11,38% en el desplazamiento de acción sobre 1.400 estados (15,56% del total).

## Capacidades

- Intervención causal sobre políticas RL congeladas mediante suma de vectores de activación en la primera capa ReLU.
- Desplazamiento lateral del rumbo de marcha en Ant-v5: +0,402 m/s en el eje Y mundial con el vector lateral a intensidad -0,1.
- Retención de velocidad frontal del 96,83% en el resultado principal.
- Publicación de controles emparejados: vectores aleatorios con norma emparejada, vectores barajados y sesgos laterales.
- Episodios numéricos completos por semilla y configuraciones de validación para reproducibilidad.
- Auditorías independientes con verificación de arrays crudos, checkpoint congelado y MuJoCo en vivo.
- Explorador interactivo de evidencia con trayectorias por semilla.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: no es un modelo de lenguaje.

## Casos de uso

- Investigación en interpretabilidad mecanicista de políticas RL: el repositorio sirve como caso de estudio reproducible para medir si una dirección de activación tiene efecto causal sobre el comportamiento, con controles y auditorías ya incluidos.
- Diseño de controladores aumentados sin reentrenamiento: un ingeniero puede sumar un vector fijo a la salida de la primera ReLU de un actor congelado para modular el rumbo de marcha en un robot simulado, evitando un nuevo ciclo de entrenamiento.
- Auditoría metodológica de experimentos de steering: los informes de confirmación fallida (`confirmation_failed`), los intervalos bootstrap y los rangos de comparación sirven como plantilla para revisar si un resultado de steering es robusto o frágil.
- Docencia en estadística aplicada a RL: el material ilustra bootstrap emparejado, intervalos BCa, criterios de prefijo estricto y el problema de la intercambiabilidad bajo una hipótesis nula.
- Evaluación de riesgos de seguridad en control: el aumento de fallos de 0/20 a 2/20 en la cohorte de auditoría y el incremento del 17,84% en acción cuadrática media documentan cómo una intervención aparentemente benigna puede degradar la seguridad física.
- Reproducción de experimentos en MuJoCo: los episodios numéricos y el código fuente permiten replicar las trayectorias y verificar los resultados sin depender de los checkpoints redistribuidos.

## Benchmarks y rendimiento

| Condición (intensidad) | Δ world-Y m/s | IC 95% | Velocidad frontal retenida | Cambio en acción cuadrática | Fallos base → tratado | Puerta completa |
|---|---|---|---|---|---|---|
| lateral (-0,1) | +0,402 | [0,308; 0,491] | 96,83% | +17,84% | 4/30 → 4/30 | falla |
| lateral_bias (+0,5) | +0,134 | [0,076; 0,197] | 99,40% | +1,21% | 4/30 → 1/30 | falla |
| lateral_random0 (-0,05) | +0,155 | [0,095; 0,217] | 97,90% | -4,58% | 4/30 → 3/30 | falla |
| lateral_random1 (-0,1) | +0,253 | [0,195; 0,311] | 95,72% | +7,34% | 4/30 → 7/30 | falla |
| lateral_random2 (-0,05) | +0,155 | [0,089; 0,219] | 96,31% | -6,22% | 4/30 → 9/30 | falla |
| lateral_shuffled (-0,2) | +0,890 | [0,771; 0,980] | 88,31% | +14,12% | 4/30 → 9/30 | falla |

Auditoría posterior en cohorte separada de 20 reinicios: +0,462 m/s [0,343; 0,587] con intervalo BCa al 95%, 19/20 pares positivos y fallos de 0/20 a 2/20. Frente a 99 direcciones aleatorias con norma emparejada, el rango de comparación es 0,05, lo que el autor califica como especificidad de etiqueta no respaldada. La auditoría independiente del 5–6 de diciembre de 2026 confirma el desplazamiento bajo ITT de horizonte fijo (+0,387 m/s [0,270; 0,475], retención de distancia X del 97,50%) pero señala que el rango 0,05 es frágil (excedencia bootstrap del 48,66%, IC 95% [0,02; 0,10]; rango ITT 0,06) y está confundido por el manifiesto de activación.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 2,3 GB de artefactos y los checkpoints upstream se referencian sin redistribuirse.
- GPU recomendadas: no disponible; las políticas SAC y TQC sobre MuJoCo son ligeras y pueden ejecutarse en CPU, pero no se publican mediciones.
- Cabe en GPU de consumo: previsiblemente sí, dado que se trata de políticas de control continuo de pequeño tamaño, aunque no hay datos confirmados en la información disponible.
- Opciones de despliegue: el código de investigación está en GitHub; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de artefacto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada repositorios comparables de vectores de steering para políticas RL de locomoción con controles emparejados y auditorías estadísticas publicadas en Hugging Face.

## Limitaciones y advertencias

- El resultado original está marcado como `confirmation_failed`: la puerta completa de confirmación no se supera en ninguna de las seis condiciones evaluadas.
- El vector lateral a intensidad -0,1 incrementa la acción cuadrática media un 17,84% y reduce la recompensa por paso de 6,239 a 5,864, lo que indica degradación del control.
- Los fallos de episodio son 4/30 en ambas ramas del resultado principal, pero sobre semillas parcialmente distintas; el autor advierte que contar fallos iguales no garantiza igual seguridad en cada reinicio.
- La especificidad de etiqueta no está respaldada: el rango de comparación de 0,05 frente a 99 direcciones aleatorias con norma emparejada es frágil (excedencia bootstrap del 48,66%) y está confundido por el manifiesto de activación.
- La transformación de observaciones usada para la hipótesis de rumbo no equivale a una rotación física exacta: `clip(R clip(f))` difiere de `clip(R f)`, con un 14,93% de diferencia media relativa en la primera capa.
- El mecanismo está calificado, no demostrado: no se establece equivalencia exacta con el rumbo físico ni un mediador semántico único.
- Licencia sin resolver: el checkpoint upstream no proporciona una concesión verificada y Baukit no incluye el texto completo de la licencia; el autor recomienda consultar la auditoría de fuentes antes de reutilizar.
- Los rangos de comparación no son p-valores calibrados sin intercambiabilidad bajo una hipótesis nula explícita.
- No es un modelo de lenguaje: no tiene capacidades de generación de texto, código, tool calling ni multilingüismo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/BurnyCoder/rl-locomotion-steering-vectors
- Código de investigación: https://github.com/BurnyCoder/reinforcement-learning-locomotion-steering-vectors
- Auditoría de fuentes y licencias: https://github.com/BurnyCoder/reinforcement-learning-locomotion-steering-vectors/blob/main/docs/sources.md
- Resultados guardados: https://github.com/BurnyCoder/reinforcement-learning-locomotion-steering-vectors/blob/main/reports/ant-classic-005/results.json
- Hallazgos actuales: https://github.com/BurnyCoder/reinforcement-learning-locomotion-steering-vectors/blob/main/reports/ant-classic-005-findings.md
- Auditoría independiente y ablaciones: https://github.com/BurnyCoder/reinforcement-learning-locomotion-steering-vectors/blob/main/reports/ant-classic-005-independent-audit.md
- Asunciones estadísticas: https://github.com/BurnyCoder/reinforcement-learning-locomotion-steering-vectors/blob/main/docs/methodology.md#statistical-assumptions-and-rank-interpretation
- Explorador interactivo de evidencia: https://BurnyCoder.github.io/reinforcement-learning-locomotion-steering-vectors/
- Colección de evidencia Ant: https://huggingface.co/collections/BurnyCoder/ant-locomotion-steering-evidence-6ae2900bb110a4be69bbfb0b
