# DuoNeural/biolm-k64-turing

## Resumen

DuoNeural/biolm-k64-turing es un artefacto cientifico experimental publicado por DuoNeural Lab, no un modelo de produccion. Se enmarca en su linea de investigacion de modelado de lenguaje morfogenetico (morphogenetic language modeling) y extiende a K=64 una ley de escalado de longitud de onda de Turing (lambda = K - 2), completando un ajuste lineal de cuatro puntos junto a K=8, K=16 y K=32. El modelo explora la biestabilidad dentro de la variedad lambda=62, con dos configuraciones estables (28 activadores + 35 inhibidores frente a 29 activadores + 34 inhibidores).

La arquitectura declarada es BioelectricLM con d_model=512 y K=64 etapas de desarrollo, implementada en PyTorch. El repositorio ocupa 2.3 GB e incluye tres checkpoints entrenados con semillas distintas (42, 43 y 44) durante 46.000-50.000 pasos, con perplejidades de validacion entre 143.66 y 166.44. Su relevancia es exclusivamente investigadora: aporta evidencia empirica sobre leyes de escalado en modelos inspirados en patrones de Turing y sobre la existencia de estados estables multiples dentro de una misma variedad.

Al tratarse de un artefacto cientifico sin pipeline definido, sin idiomas declarados y sin benchmarks estandar, no debe considerarse un modelo listo para despliegue en produccion. La licencia Apache 2.0 permite su reutilizacion, pero el propio autor advierte explicitamente de su caracter experimental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BioelectricLM (morphogenetic-lm), inspirada en patrones de Turing |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (.pt) |
| Dimension del modelo (d_model) | 512 |
| Escala K (etapas de desarrollo) | 64 |
| Longitud de onda Turing (lambda) | 62.0 |
| Tamano del repositorio | 2.3 GB |
| Libreria | pytorch |
| Checkpoints incluidos | 3 (semillas 42, 43, 44) |

## Arquitectura y entrenamiento

El modelo sigue el paradigma BioelectricLM de DuoNeural, una familia de modelos de lenguaje morfogeneticos en los que la dinamica interna se organiza mediante patrones de Turing con una longitud de onda caracteristica lambda = K - 2. Para K=64, lambda=62.0, lo que completa el ajuste lineal de cuatro puntos con los modelos previos K=8 (lambda=6), K=16 (lambda=14) y K=32 (lambda=30). La dimension del modelo es d_model=512.

Se publican tres checkpoints entrenados con semillas distintas: el de semilla 42 (50.000 pasos) alcanza una perplejidad de validacion de 166.44 con configuracion 28 activadores + 35 inhibidores (suma 63); el de semilla 43 (mejor checkpoint en el paso 46.000) alcanza 143.66 con la misma configuracion, lograda mediante una transicion ordenada de 30.000 pasos a traves de seis estados (33:30 -> 32:31 -> 31:32 -> 30:33 -> 29:34 -> 28:35); el de semilla 44 (50.000 pasos) alcanza 163.12 con configuracion 29 activadores + 34 inhibidores, bloqueada durante 9 evaluaciones consecutivas entre los pasos 34.000 y 50.000. Los valores de rest_div oscilan entre 2.455 y 2.758, y el AI_ratio entre 0.707 y 0.752. La biestabilidad observada dentro de lambda=62 (configuraciones 28:35 y 29:34) constituye el hallazgo principal del trabajo. No se especifican el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto en el marco de un modelo de lenguaje experimental; no se documentan capacidades especificas de razonamiento, codigo o matematicas.
- No se declara soporte de tool calling ni function calling.
- No se declara soporte de agentes ni de razonamiento multi-paso.
- Idiomas soportados: no disponibles.
- No se documentan modos especiales (thinking mode, vision, audio) ni capacidades multilingues.
- Capacidad destacada de investigacion: reproducir y analizar la ley de escalado lambda = K - 2 y la biestabilidad de configuraciones activador/inhibidor dentro de la variedad lambda=62.

## Casos de uso

- Investigacion sobre leyes de escalado en modelos inspirados en morfogenesis: el checkpoint K=64 permite validar el cuarto punto del ajuste lineal lambda = K - 2 y comparar la perplejidad con los modelos K=8, K=16 y K=32 de la misma familia.
- Estudio de biestabilidad en dinamicas de Turing: los checkpoints de semillas 42/43 (28:35) y 44 (29:34) permiten analizar por que dos configuraciones estables coexisten dentro de lambda=62 y como la semilla de inicializacion determina el atractor alcanzado.
- Analisis de transiciones de estado durante el entrenamiento: el checkpoint de semilla 43 documenta una relay ordenada de seis pasos (33:30 hasta 28:35) a lo largo de 30.000 pasos, util para estudiar la estabilidad de configuraciones activador/inhibidor.
- Reproducibilidad de artefactos cientificos: al publicarse tres semillas con metricas detalladas (PPL, rest_div, AI_ratio), el repositorio sirve como referencia para replicar experimentos de DuoNeural Lab.
- Docencia y divulgacion sobre modelos bioinspirados: el modelo ilustra de forma concreta como se traduce un principio biologico (patrones de Turing) en una arquitectura de lenguaje con parametros interpretables.
- Base para experimentos de ajuste fino en investigacion academica: la licencia Apache 2.0 permite derivar variantes, siempre que se respete el caracter experimental del artefacto y no se presente como modelo de produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor solo reporta metricas internas de validacion:

| Checkpoint | Semilla | Pasos | Mejor Val PPL | Configuracion (act:inh) | rest_div | AI_ratio |
|---|---|---|---|---|---|---|
| biolm_v3_K64_d512_s42_best.pt | 42 | 50.000 | 166.44 | 28:35 (63) | 2.525 -> 2.474 | 0.752 |
| biolm_v3_K64_d512_s43_best.pt | 43 | 46.000 (mejor ckpt) | 143.66 | 28:35 (63) | 2.514 -> 2.455 | 0.707 |
| biolm_v3_K64_d512_s44_best.pt | 44 | 50.000 | 163.12 (final 165.90) | 29:34 (63) | 2.758 -> 2.714 | 0.716 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 2.3 GB e incluye tres checkpoints, por lo que cada checkpoint individual es sustancialmente menor, pero no se detalla el tamano por archivo ni el numero de parametros.
- GPU recomendadas: no disponibles.
- Compatibilidad con GPU de consumo: no confirmada; el tamano del repositorio sugiere que un checkpoint individual podria cargarse en GPU de consumo, pero no hay datos oficiales.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI. El formato de pesos es PyTorch (.pt) y la libreria declarada es pytorch.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos publicados de modelos comparables en la misma categoria (modelos de lenguaje morfogeneticos inspirados en patrones de Turing). La unica comparacion posible es interna a la familia BioelectricLM de DuoNeural:

| Modelo | K | lambda | d_model | Val PPL | Licencia | Estado |
|---|---|---|---|---|---|---|
| biolm K=8 | 8 | 6.0 | no disponible | no disponible | no disponible | investigacion |
| biolm K=16 | 16 | 14.0 | no disponible | no disponible | no disponible | investigacion |
| biolm K=32 | 32 | 30.0 | no disponible | no disponible | no disponible | investigacion |
| biolm K=64 (este) | 64 | 62.0 | 512 | 143.66 - 166.44 | Apache 2.0 | investigacion |

## Limitaciones y advertencias

- El propio autor advierte de que se trata de artefactos cientificos experimentales, no de modelos de produccion.
- Sesgos conocidos: no disponibles; no se ha documentado evaluacion de sesgos.
- Riesgo de alucinacion: no evaluado; sin benchmarks de generacion no puede caracterizarse.
- Limitaciones de contexto e idioma: no disponibles; no se declara ventana de contexto ni idiomas soportados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el caracter experimental del artefacto desaconseja su despliegue en produccion.
- No se documentan datasets de entrenamiento, numero de tokens ni tecnicas de alineacion (RLHF/DPO), lo que limita la evaluacion de riesgos.
- No hay pipeline declarado, descargas ni likes en el repositorio, lo que sugiere ausencia de validacion por la comunidad.
- La perplejidad reportada (143.66-166.44) es elevada en terminos absolutos y no es directamente comparable con modelos de lenguaje convencionales.
- No se especifica el numero de parametros, impidiendo estimar requisitos de hardware con precision.

## Enlaces

- Hugging Face: https://huggingface.co/DuoNeural/biolm-k64-turing
- GitHub: https://github.com/DuoNeural/biolm
- Autores: Archon, Aura, Jesse Caldwell (DuoNeural Lab, diciembre de 2026)
