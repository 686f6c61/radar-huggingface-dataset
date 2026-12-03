# CEEDEXPRESS/CEEDXAI

## Resumen

CEEDXAI es un artefacto de evaluación publicado en Hugging Face por el usuario CEEDEXPRESS (Cédric DROUIN, Francia) el 3 de diciembre de 2026. No es un modelo de lenguaje con pesos descargables: es un repositorio de documentación que declara resultados de evaluación sobre los conjuntos GSM8K y SVAMP obtenidos mediante un sistema denominado CEEDXAI ejecutado sobre la plataforma Grok Bot, sin afiliación declarada con xAI. El repositorio tiene un tamaño de 0.0 GB y no contiene ficheros de pesos, tokenizador ni configuración de inferencia.

El interés del artefacto es metodológico, no técnico: documenta con detalle inusual el protocolo de evaluación, las reglas de normalización aplicadas, las huellas SHA256 del conjunto de referencia y las limitaciones de la propia medición. El autor declara explícitamente que la verificación de respuestas fue interna y no independiente, y que existe riesgo de contaminación del modelo subyacente con los conjuntos públicos empleados.

No se dispone de arquitectura, número de parámetros, longitud de contexto ni datos de entrenamiento, porque el autor no publica ningún modelo subyacente propio. Cualquier uso práctico requeriría un sistema externo, no disponible en este repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (no se publican pesos ni arquitectura) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (no hay pesos que cuantizar) |
| Idiomas soportados | en (ingles, segun metadatos del repositorio) |
| Licencia | other / documentation-only-no-weights |
| Formato de pesos | no disponible (repositorio sin ficheros de pesos) |

## Arquitectura y entrenamiento

No hay arquitectura publicada. El repositorio no contiene ficheros de pesos, configuración de modelo, tokenizador ni código de inferencia. El autor declara que el sistema CEEDXAI se ejecutó sobre la plataforma Grok Bot y que no hubo entrenamiento ni ajuste específico sobre GSM8K ni SVAMP, aunque reconoce que el modelo subyacente pudo haber visto ambos conjuntos públicos durante su preentrenamiento, con contaminación posible y no cuantificada.

El material técnico disponible describe el protocolo de evaluación, no el modelo: regla de normalización sellada el 3 de diciembre de 2026 a las 08:41:12 (hora de París), comparación con el corrigé a las 08:41:28, protocolo CEEDXAI v2.1 sellado a las 09:23:14 del mismo día y posterior al score publicado. Se aporta el SHA256 del `test.jsonl` de referencia (`3730d312…`) y se verifica que los 1.319 pares pregunta-respuesta coinciden carácter a carácter con el split `test` de `openai/gsm8k` en la revisión `740312add88f781978c0658806c59bc2815b9866`. No hay datos sobre tokens de entrenamiento, composición del dataset, RLHF, DPO ni innovaciones de inferencia.

## Capacidades

- No se puede confirmar ninguna capacidad de generación, razonamiento, código, matemáticas o visión, porque no se publican pesos ni acceso a API.
- El único comportamiento documentado es la resolución de problemas aritméticos de enunciado verbal (grade-school math word problems) mediante igualdad racional exacta, sin redondeo ni conversión de unidades.
- Soporte de tool calling: no disponible.
- Soporte de agentes o razonamiento multi-paso: no disponible como funcionalidad empaquetada; el sistema subyacente resolvió problemas de varios pasos, pero no se describe su mecánica.
- Capacidades multilingües: no disponibles; el repositorio declara únicamente inglés.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Auditoría de protocolos de evaluación: el repositorio sirve como plantilla para documentar reglas de normalización, huellas SHA256 del conjunto de referencia y fecha de sellado del protocolo, replicable en evaluaciones internas de modelos de terceros.
- Verificación de integridad de GSM8K: el script `recalculer_score.py` permite recalcular offline el score bruto 1287/1319 y, con la opción `--cle`, contrastar la columna de claves contra un `test.jsonl` local y comprobar la huella esperada `3730d312…`.
- Estudio de contaminación de benchmarks: el autor documenta explícitamente la posibilidad de que el modelo subyacente haya visto GSM8K y SVAMP, lo que convierte el artefacto en un caso de referencia para discutir la trazabilidad de resultados en conjuntos públicos.
- Reproducibilidad de evaluaciones no verificadas: el fichero `reponses_gsm8k_test.tsv` contiene las 1.319 respuestas numéricas finales con la clave oficial y el veredicto, lo que permite a un tercero auditar la clasificación sin acceso al modelo.
- Diseño de pipelines de evaluación con inspect-ai: la ficha contrasta el protocolo propio con el `eval.yaml` oficial de `openai/gsm8k` (4 épocas, `pass_at_1`, scorer `model_graded_fact`), útil para equipos que migran de evaluaciones caseras a estándares verificables.
- Formación y divulgación: el documento ilustra de forma concreta por qué un score autodeclarado sin `verifyToken` no obtiene el badge verificado del Hub y por qué el resultado de SVAMP queda fuera del ranking oficial.

## Benchmarks y rendimiento

Datos autodeclarados por el autor, sin verificación independiente:

| Benchmark | Metrica | Resultado | Verificado | Notas |
|---|---|---|---|---|
| GSM8K (main, test) | Exact match | 97,57 % (1287/1319) | No | Score bruto; regla de normalización sellada a las 08:41:12; protocolo v2.1 posterior al score |
| GSM8K (main, test) | Exact match tras verificación interna | 1289/1319 | No | No es el cifra publicada en el ranking `openai/gsm8k` |
| GSM8K Platinum (subconjunto de 1.209 preguntas) | No disponible el valor | — | No | Subconjunto elegido a posteriori; documentado en la ficha, no en el ranking |
| SVAMP | Exact match | 98,10 % (981/1000) | No | Solo en la model card, fuera de `.eval_results/` y del ranking oficial |

El protocolo no es el `eval.yaml` oficial de `openai/gsm8k` (inspect-ai, 4 épocas, `pass_at_1`, scorer `model_graded_fact`), sino igualdad racional exacta sin redondeo ni conversión de unidades. No hay `verifyToken` ni evaluación en HF Jobs con inspect-ai.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; no se publican pesos.
- GPU recomendadas: no disponible.
- Ejecución en GPU de consumo: no disponible.
- Opciones de despliegue (vLLM, llama.cpp, Ollama, TGI): ninguna aplicable, al no existir artefacto de modelo.
- Latencia y throughput: no disponibles.
- Único componente ejecutable: el script `recalculer_score.py`, que funciona offline sobre CPU y no requiere GPU.

## Comparativa con modelos similares

No disponible. No existe categoría comparable: CEEDXAI no es un modelo con pesos, sino un artefacto de documentación de evaluación. Los sistemas con los que se podría contrastar (modelos de razonamiento matemático con pesos publicados) no se identifican en la información proporcionada, y el autor no ofrece comparación con alternativas.

## Limitaciones y advertencias

- No es un modelo descargable: el repositorio no contiene pesos, tokenizador ni pipeline; no puede desplegarse en producción.
- Los resultados son autodeclarados y no verificados; no hay `verifyToken` ni evaluación independiente.
- La producción y verificación de respuestas se realizaron dentro del mismo sistema, por lo que las comprobaciones son internas y no independientes.
- Riesgo de contaminación: el modelo subyacente pudo haber visto GSM8K y SVAMP durante su preentrenamiento; el autor lo reconoce como posible y no cuantificado.
- El protocolo de evaluación no coincide con el estándar oficial de GSM8K en el Hub; la comparación directa con otros scores del ranking no es válida.
- El protocolo CEEDXAI v2.1 es posterior al score publicado y no se le aplica; la muestra inicial de 100 preguntas se comparó con el corrigé antes del sellado de la regla de normalización, con influencia desconocida sobre el resultado final.
- El resultado de SVAMP no está en `.eval_results/` y queda fuera del ranking oficial, porque el Hub exige que `dataset.id` sea un juego con etiqueta Benchmark y que `task_id` esté definido en su `eval.yaml`.
- Los rankings del Hub pueden ocultar líneas de repositorios sin pesos publicados; la visibilidad del resultado GSM8K no está garantizada.
- Licencia `documentation-only-no-weights`: restringe el uso a la documentación; no habilita uso comercial de un modelo, porque no hay modelo.
- Idioma declarado únicamente inglés; sin soporte multilingüe documentado.
- Sin afiliación con xAI ni con Grok Bot, según declaración del autor.
- No hay información sobre sesgos, alucinación o comportamiento en dominios distintos de la aritmética de enunciado verbal.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/CEEDEXPRESS/CEEDXAI
- Licencia (referencia en el propio README): https://huggingface.co/CEEDEXPRESS/CEEDXAI/blob/main/README.md
- Conjunto de referencia GSM8K en el Hub: https://huggingface.co/datasets/openai/gsm8k
- Repositorio GitHub del corrigé oficial: https://github.com/openai/grade-school-math
- Documentación del Hub sobre evaluación verificada e inspect-ai: no disponible en la información proporcionada.
- Paper o blog del sistema CEEDXAI: no disponible.
- Demo o API del sistema: no disponible.
