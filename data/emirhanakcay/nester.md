# emirhanakcay/nester

## Resumen

NEŞTER (que significa "bisturí" en turco) es una herramienta de edición de modelos de lenguaje desarrollada por emirhanakcay. Su objetivo no es ser un modelo generativo en sí, sino un sistema que predice los efectos secundarios de editar un modelo antes de realizar la edición: permite enseñar una forma gramatical concreta a un modelo causal y anticipar qué otras reglas o idiomas se verán alterados. El repositorio contiene únicamente el paquete `nester`, el predictor congelado y las frases de prueba; no incluye pesos de modelo.

La relevancia de la herramienta radica en que la edición de modelos suele provocar daños colaterales no deseados, y NEŞTER propone (1) predecir esos efectos mediante un proceso gaussiano entrenado con 2.899 observaciones de 123 ediciones, (2) proteger las reglas en riesgo, (3) aplicar la edición con LoRA y (4) verificar la predicción en formas no vistas durante el entrenamiento. Está orientada a modelos causales de hasta 5.000 millones de parámetros, con soporte para cinco idiomas (inglés, turco, húngaro, finés y español).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Herramienta de edición de modelos sobre modelos causales; el predictor es un proceso gaussiano. No es un modelo de lenguaje en sí. |
| Parámetros totales | No disponible (no contiene pesos de modelo) |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible |
| Idiomas soportados | en, tr, hu, fi, es |
| Licencia | MIT |
| Formato de pesos | No disponible (el repositorio contiene código y un archivo NPZ del predictor: `nester/arac/ongoru_tablosu.npz`) |

## Arquitectura y entrenamiento

NEŞTER no es un modelo de lenguaje, sino un pipeline de edición y predicción. El componente predictivo es un proceso gaussiano entrenado sobre 2.899 observaciones procedentes de 123 ediciones seguidas hasta el final en 13 familias de modelos. Para cada grupo de frases, el predictor lee ocho métricas del modelo sin editar (frecuencia de error, distancia entre respuestas, número de frases que cambian bajo una perturbación pequeña) y, tras un ensayo de 20 pasos, cómo han variado esas métricas. Devuelve el cambio esperado en respuestas incorrectas por cada cien frases, con rangos del 80 % y el 95 %, y la probabilidad de perder 5 puntos o más.

La edición se realiza con LoRA de rango 4 y como máximo 160 pasos sobre modelos causales de hasta 5.000 millones de parámetros. El flujo completo es: diagnóstico (`teşhis`), predicción (`öngör`), corrección (`düzelt`) y verificación en formas no vistas. La evaluación se llevó a cabo con 18 modelos nunca vistos (Gemma 4, Qwen3.5, Ministral 3, Apertus 1.1, Granite 4.1, SmolLM3 y otros) y 89 ediciones, con el código y las expectativas bloqueados mediante un sello temporal independiente y las palabras seleccionadas por una fuente aleatoria pública.

## Capacidades

- Diagnóstico de reglas gramaticales rotas en modelos causales de hasta 5.000 millones de parámetros.
- Predicción de efectos secundarios de una edición antes de entrenar, con y sin ensayo previo de 20 pasos.
- Protección automática de reglas en riesgo cuando la probabilidad de daño es igual o superior al 20 %.
- Aplicación de ediciones con LoRA (rango 4, hasta 160 pasos) y generación de adaptadores en formato PEFT.
- Verificación del pronóstico sobre formas lingüísticas no vistas durante el entrenamiento.
- Capacidad de enseñar deliberadamente una respuesta incorrecta (`--yon ters`) o limitar la edición a una sola forma (`--kapsam bicim`).
- Soporte de seis reglas gramaticales en cinco idiomas (en, tr, hu, fi, es).
- Generación de informes en HTML y Markdown, y registros JSON.
- No cubre hechos, opiniones ni seguridad.

## Casos de uso

- Edición controlada de modelos multilingües: antes de corregir una regla gramatical en español, NEŞTER predice qué reglas similares en turco o húngaro se verían afectadas, evitando daños colaterales en modelos que sirven a varios idiomas.
- Evaluación de riesgos en pipelines de fine-tuning: permite estimar el impacto de una edición concreta antes de consumir recursos de entrenamiento, con un ahorro energético del 2,5 % (sin pasos) o del 25,1 % (con ensayo) frente a intentar la edición a ciegas.
- Reparación de reglas gramaticales en modelos pequeños: el flujo `düzelt` corrige una regla rota y propaga la corrección a formas no enseñadas (de 31,7 % a 0,3 % de error en la forma enseñada y 14,5 puntos menos en las demás).
- Investigación en interpretabilidad y edición de modelos: el predictor basado en proceso gaussiano y las métricas de ocho dimensiones permiten estudiar cómo se reorganizan las representaciones tras una edición, con informes reproducibles.
- Control de calidad en modelos de bajo consumo: al funcionar en GPU NVIDIA, Apple silicon y CPU, permite auditar reglas gramaticales en modelos de hasta 5.000 millones de parámetros en entornos sin aceleradores dedicados.
- Protección selectiva de reglas en modelos de producción: cuando se necesita modificar una forma concreta sin alterar el resto del comportamiento, la opción `--kapsam bicim` limita el cambio a esa forma (diferencia de −0,4 puntos frente a una pérdida de 73,7 puntos sin la herramienta).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks convencionales (MMLU, HumanEval, GSM8K) en la información disponible, karena NEŞTER no es un modelo de lenguaje. Sí se publican los resultados de su evaluación propia:

| Expectativa | Veredicto |
|---|---|
| El resultado se puede predecir tras el ensayo | Confirmado: error de 6,2 puntos frente a 11,5 de la media de grupos similares; mejor en 18 de 18 modelos |
| Se puede predecir sin entrenamiento | Confirmado: error de 8,4 puntos; mejor en 15 de 18 modelos |
| Los intervalos de confianza son honestos | No confirmado: el rango del 95 % cubrió el 87 % de los casos; se exigía al menos el 88 % |
| Un error real se repara y se propaga a formas no mostradas | Confirmado: 31,7 % → 0,3 % de error en la forma enseñada; 14,5 [11,6; 17,4] puntos menos en las demás |
| La protección evita el daño | Confirmado: las reglas protegidas perdieron 16,2 puntos sin la herramienta y ganaron 7,8 con ella |
| Las reparaciones no dañan otras reglas | Confirmado: el 0,8 % de los grupos empeoró 5 puntos o más |
| Predecir cuesta mucha menos energía que intentar | Confirmado: 2,5 % sin pasos, 25,1 % con ensayo |
| Bajo petición solo cambia una forma | Confirmado: el resto de la regla perdió 73,7 puntos sin la herramienta y se mantuvo con ella (−0,4) |

## Requisitos de hardware

- El repositorio no contiene pesos de modelo; los requisitos dependen del modelo causal sobre el que se aplique (hasta 5.000 millones de parámetros según la model card).
- Ejecuta en GPU NVIDIA, Apple silicon y, de forma lenta, en CPU.
- No se indican cifras de VRAM, GPU recomendadas ni latencia o throughput concretos.
- El flujo completo de edición cuesta 1,11 [0,97; 1,24] veces un intento simple sin protección; el ahorro proviene de conocer el resultado antes de intentarlo.
- Opciones de despliegue: instalación mediante `pip install -e ".[llm]"` tras descargar el repositorio con `hf download emirhanakcay/nester --local-dir nester`.

## Comparativa con modelos similares

No disponible. NEŞTER no es un modelo de lenguaje comparable a otros modelos generativos; es una herramienta de edición y predicción de efectos secundarios sobre modelos causales. No se han identificado en la información proporcionada herramientas equivalentes de predicción de efectos secundarios de ediciones con las que comparar.

## Limitaciones y advertencias

- Vigila seis reglas gramaticales en cinco idiomas, medidas sobre palabras inventadas; no dice nada sobre hechos, opiniones ni seguridad.
- Solo se ha probado una receta de edición (LoRA, rango 4, máximo 160 pasos) y modelos de hasta 5.000 millones de parámetros; otros métodos y modelos mayores no están probados.
- El daño más grave se subestima: seis grupos que perdieron 60 puntos o más habían sido pronosticados con una pérdida de unos 36; la herramienta sí los marcó y protegió todos.
- En reparaciones, donde los efectos son pequeños, el pronóstico no es mejor que la media simple de grupos similares.
- Los intervalos de confianza no cumplen el criterio exigido: el rango del 95 % cubrió el 87 % de los casos frente a un mínimo del 88 %.
- El pipeline completo cuesta 1,11 veces un intento sin protección; el ahorro energético proviene de predecir el resultado antes de intentar, no de reducir el coste total de una edición.
- Nadie ajeno al proyecto lo ha revisado ni ha repetido el experimento todavía.
- Licencia MIT: permite uso comercial y modificación con atribución, sin restricciones adicionales conocidas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/emirhanakcay/nester
- Demo en el navegador (Space): https://huggingface.co/spaces/emirhanakcay/nester
- Código y estudio completo (GitHub): https://github.com/emirhanakcay001-ai/nester
- Mediciones (dataset): https://huggingface.co/datasets/emirhanakcay/nester-results
- Modelo reparado con la herramienta: https://huggingface.co/emirhanakcay/Qwen3-0.6B-Base-nester-es-gender
