# interwebguy/smoltrino

## Resumen

smoltrino es una compresión por poda de Neutrino-2, un modelo de lenguaje de tipo mixture-of-experts (MoE) de 18,65B parámetros totales y 17,67B activos, desarrollado por el usuario interwebguy a partir del modelo base FermionResearch/Neutrino-2. El objetivo es reducir el tamaño en disco y en memoria manteniendo el rendimiento en benchmarks: smoltrino ocupa 3,77 GB frente a los 4,80 GB de Neutrino-2.

La compresión se basa en eliminar unidades de expertos sin reentrenamiento: se eliminan el 34,4% de los expertos (685 de 3.072) y se recortan el 15,5% de las unidades internas de los expertos supervivientes, manteniendo bit a bit los pesos que permanecen. El autor reporta un promedio de 81,6% de aciertos frente al 82,8% de Neutrino-2 en su conjunto de pruebas, lo que equivale a 21,6 puntos por GB frente a 17,3.

El modelo solo funciona con el motor de inferencia propio del autor, smolcore, y usa un formato de pesos propietario (`.ncut3`), por lo que no es compatible con llama.cpp, transformers ni el motor de Fermion. Está publicado el 27 de diciembre de 2026 y no cuenta con descargas ni likes en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer mixture-of-experts (MoE) podado, derivada de FermionResearch/Neutrino-2 |
| Parametros totales | 18,65B |
| Parametros activos | 17,67B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | No disponible (el autor utiliza su propio formato de pesos `.ncut3` con niveles numéricos y rotaciones definidos por smolcore) |
| Idiomas soportados | no disponible |
| Licencia | Fermion Community License 1.1 (`license: other`) |
| Formato de pesos | `.ncut3` (propietario de smolcore); archivo auxiliar `smolcore_side.pt` con rotaciones y niveles numéricos |

## Arquitectura y entrenamiento

smoltrino es una versión podada de Neutrino-2, que a su vez deriva de Inkling-2-Mini de Thinking Machines Lab (licencia Apache 2.0). La arquitectura es mixture-of-experts: el modelo original contiene 3.072 expertos, de los cuales se eliminan completamente 685 (34,4%). Sobre los expertos que sobreviven se recorta el 15,5% de las unidades internas. No hay reentrenamiento ni ajuste fino: la poda es estructural y los pesos restantes son bit a bit idénticos a los de Neutrino-2.

Los detalles de composición del dataset de entrenamiento original, número de tokens vistos, técnicas de alineación (RLHF/DPO) y cualquier innovación de atención o decodificación no están disponibles en la información proporcionada. La decodificación requiere el motor smolcore, que lee el formato `.ncut3` junto con `smolcore_side.pt` para aplicar las rotaciones y niveles numéricos necesarios para reconstruir las representaciones de los pesos.

## Capacidades

- Generación de texto en inglés (los benchmarks reportados son MMLU-Pro, Global-MMLU, IFEval, TriviaQA, MATH-500, HumanEval+ y BFCL).
- Razonamiento de conocimiento general y multilingüe evaluado mediante MMLU-Pro y Global-MMLU.
- Seguimiento de instrucciones (IFEval).
- Resolución de problemas matemáticos (MATH-500).
- Generación de código (HumanEval+).
- Tool calling / function calling (BFCL).
- Capacidades conversacionales multi-turno a través de cliente compatible con OpenAI expuesto en local.
- No se reportan capacidades de visión, audio ni modo de razonamiento explícito (thinking).
- Idiomas soportados: no disponible (aunque los benchmarks multilingües sugieren cobertura de varios idiomas, no se detalla cuáles).

## Casos de uso

- Atención al cliente automatizada: el modelo puede atender conversaciones multi-turno expuesto mediante la API compatible con OpenAI de smolcore en `http://127.0.0.1:8000`, con una huella de memoria de 4,72 GB pico que cabe en tarjetas de consumo.
- Generación de código asistida: HumanEval+ con 89,0% de aciertos y soporte de tool calling (BFCL 93,5%) permiten integrarlo en asistentes de programación o pipelines que requieran llamadas a herramientas.
- Agentes con llamadas a funciones: BFCL de 93,5% indica capacidad razonable para flujos de agentes que invocan funciones estructuradas, siempre que se despliegue con smolcore.
- Asistentes de matemáticas educativas: MATH-500 al 95,0%, adecuado para tutoría y resolución paso a paso de problemas de nivel medio-alto.
- Investigación en compresión de modelos: el modelo sirve como caso de estudio reproducible de poda MoE sin reentrenamiento, con métricas comparadas frente al modelo base.
- Evaluación de motores de inferencia: al ser un formato propietario (`.ncut3`), es útil para probar y comparar el motor smolcore en tarjetas de consumo (RTX 5070 reportada).
- Razonamiento de conocimiento general en entornos con recursos limitados: MMLU-Pro 79,3% y Global-MMLU 75,8% con solo 3,77 GB en disco lo hacen adecuado para despliegues locales en consumo.
- Q&A sobre conocimiento factual (TriviaQA 45,3%) para aplicaciones ligeras de consulta, aunque con margen inferior al modelo base.

## Benchmarks y rendimiento

El autor reporta resultados sobre subconjuntos fijos de cada benchmark ejecutados en el motor de Fermion (versión 0.3.24), por lo que no son comparables con puntuaciones publicadas. La comparación es con Neutrino-2 ejecutado en el mismo hardware y motor.

| Benchmark (preguntas) | smoltrino (3,77 GB) | Neutrino-2 (4,80 GB) |
|---|---|---|
| MMLU-Pro (300) | 79,3 | 78,7 |
| Global-MMLU (240) | 75,8 | 75,4 |
| IFEval (150) | 93,3 | 92,7 |
| TriviaQA (150) | 45,3 | 46,0 |
| MATH-500 (100) | 95,0 | 98,0 |
| HumanEval+ (100) | 89,0 | 92,0 |
| BFCL (200) | 93,5 | 96,5 |
| Promedio | 81,6 | 82,8 |
| Puntos por GB | 21,6 | 17,3 |

Rendimiento en RTX 5070 (tarjeta de consumo): smoltrino alcanza 139,4 tokens/s sostenidos con picos de 145,1 en pasos individuales, frente a 138,8 tokens/s sostenidos y 142,5 en picos de Neutrino-2. Memoria pico durante escritura: 4,72 GB para smoltrino frente a 5,77 GB para Neutrino-2 en el mismo motor.

## Requisitos de hardware

- VRAM estimada: el autor indica que se necesitan unos 6 GB de memoria libre en GPU NVIDIA para ejecutar smoltrino; el pico reportado es de 4,72 GB.
- GPU probada: RTX 5070 exclusivamente (el autor no ha probado otras).
- Cabe en GPU de consumo: sí, con ~6 GB libres; compatible con tarjetas de gama media con al menos 6 GB de VRAM, aunque solo se ha verificado en RTX 5070.
- Sistema operativo: Linux obligatorio.
- Python: 3.11 o superior.
- Motor de despliegue: únicamente smolcore (repositorio `justanotherinternetguy/smolcore`), instalable vía `pip install git+https://github.com/justanotherinternetguy/smolcore`.
- Compatibilidad con vLLM, llama.cpp, Ollama, TGI o transformers: no disponible; el formato `.ncut3` no es compatible.
- Latencia / throughput: 139,4 tokens/s sostenidos en RTX 5070; picos de 145,1 tokens/s.
- Interfaz de uso: servidor local en `http://127.0.0.1:8000` con API compatible con OpenAI.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (promedio reportado) | Licencia | Formato / motor |
|---|---|---|---|---|---|
| smoltrino | 18,65B totales / 17,67B activos | no disponible | 81,6% (subconjuntos fijos) | Fermion Community License 1.1 | `.ncut3` / smolcore |
| Neutrino-2 | no disponible | no disponible | 82,8% (subconjuntos fijos) | Fermion Community License 1.1 | Formato Fermion / motor Fermion |
| Inkling-2-Mini (Thinking Machines Lab) | no disponible | no disponible | no disponible | Apache 2.0 | no disponible |

Neutrino-2 es el único comparable directo con datos reportados. Inkling-2-Mini es el origen del linaje según la licencia NOTICE, pero no se proporcionan especificaciones ni rendimiento en la información disponible. Para otros modelos de tamaño similar no hay datos disponibles en la información proporcionada.

## Limitaciones y advertencias

- Restricciones de licencia: Fermion Community License 1.1 permite uso personal, investigación y educativo, y para organizaciones con ingresos y financiación inferiores a 1 millón de USD. El uso comercial debe registrarse previamente con Fermion. Deriva de Inkling-2-Mini bajo Apache 2.0, con aviso NOTICE obligatorio.
- No es trabajo oficial de Fermion Research; el autor lo declara independiente.
- Solo funciona con el motor propietario smolcore y el formato `.ncut3`; llama.cpp, transformers y el motor de Fermion no pueden abrirlo. Esto bloquea el despliegue estándar y el uso en stacks convencionales.
- Solo verificado en Linux con RTX 5070 y Python 3.11+; no hay garantía de funcionamiento en otras GPU, sistemas operativos o versiones de Python.
- Poda no reentrenada: se eliminan el 34,4% de expertos y el 15,5% de unidades internas, lo que introduce pérdida de capacidad en tareas sensibles como matemáticas (98,0 → 95,0) y tool calling (96,5 → 93,5).
- Los benchmarks usan subconjuntos fijos con pocas preguntas (100–300) y ejecutados en un motor concreto; no son comparables con puntuaciones publicadas y tienen mayor varianza.
- TriviaQA al 45,3% sugiere capacidad factual limitada frente a tareas de razonamiento; riesgo de alucinación en preguntas abiertas.
- Sin datos sobre idiomas, sesgos, contexto máximo ni alineación de seguridad; no hay evaluación de riesgos de contenido dañino.
- Repositorio sin descargas ni likes en el momento de la consulta; madurez y soporte comunitario inexistentes.

## Enlaces

- Hugging Face: https://huggingface.co/interwebguy/smoltrino
- Writeup del autor: https://internetguy.dev/smoltrino.html
- Motor smolcore: https://github.com/justanotherinternetguy/smolcore
- Modelo base: https://huggingface.co/FermionResearch/Neutrino-2
- Licencia: https://huggingface.co/interwebguy/smoltrino/blob/main/LICENSE.md
- Aviso NOTICE: https://huggingface.co/interwebguy/smoltrino/blob/main/NOTICE
- Licencia Apache 2.0 del linaje: https://huggingface.co/interwebguy/smoltrino/blob/main/LICENSE-APACHE-2.0.txt
